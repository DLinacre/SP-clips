#!/usr/bin/env python3
"""Assemble the original-graphics review cut from measured local narration.

Run `package` after `episode_001_synthesize.mjs`, then `render`. The source
clips, model weights and third-party show media are never downloaded here.
"""
from __future__ import annotations
import csv, hashlib, json, math, os, re, shutil, struct, subprocess, sys, textwrap, wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
EP = ROOT/'production/episode-001'
CACHE = ROOT/'.cache/episode-001'
BEATS = EP/'script/beats.json'
SR = 24000

def write(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8', newline='\n')

def copy_text(src: Path, *destinations: Path):
    text=src.read_text(encoding='utf-8')
    for dest in destinations: write(dest,text)

def ffmpeg():
    if os.environ.get('FFMPEG_BINARY'): return os.environ['FFMPEG_BINARY']
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        value=shutil.which('ffmpeg')
        if value: return value
        raise SystemExit('Install imageio-ffmpeg or set FFMPEG_BINARY')

def run(cmd):
    print('+', ' '.join(map(str,cmd)), flush=True)
    subprocess.run(list(map(str,cmd)),check=True)

def timestamp(t, decimals=False):
    ms=round(t*1000)
    h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f'{h:02}:{m:02}:{s:02}.{ms:03}' if decimals else (f'{h:02}:{m:02}:{s:02}' if h else f'{m:02}:{s:02}')

def srt_time(t): return timestamp(t,True).replace('.',',')

def read_float_wav(path, expected_samples):
    """Read Kokoro's IEEE-float WAV without clipping; make headroom for PCM16."""
    import numpy as np
    raw=path.read_bytes()
    if raw[:4]!=b'RIFF' or raw[8:12]!=b'WAVE': raise ValueError(f'Not a WAV: {path}')
    pos=12; fmt=None; payload=None
    while pos+8<=len(raw):
        ident=raw[pos:pos+4]; size=struct.unpack_from('<I',raw,pos+4)[0]; pos+=8
        chunk=raw[pos:pos+size]; pos+=size+(size%2)
        if ident==b'fmt ': fmt=struct.unpack_from('<HHIIHH',chunk)
        if ident==b'data': payload=chunk
    if not fmt or payload is None or (fmt[0],fmt[1],fmt[2],fmt[5])!=(3,1,SR,32):
        raise ValueError(f'Expected 24 kHz mono float32 WAV: {path}')
    samples=np.frombuffer(payload,dtype='<f4')
    if len(samples)!=expected_samples or not np.isfinite(samples).all(): raise ValueError(f'Bad sample data: {path}')
    # Kokoro float output can legitimately peak slightly above 1.0. Attenuate
    # before conversion, rather than hard-clipping those peaks.
    if np.max(np.abs(samples)) >= 2.0: raise ValueError(f'Unexpectedly high source peak: {path}')
    return np.rint(samples*0.5*32767).astype('<i2').tobytes()

def assemble(data):
    manifest = CACHE/'audio/chunks.json'
    chunks = json.loads(manifest.read_text(encoding='utf-8'))
    all_expected = ' '.join(s for b in data['sections'] for s in b['sentences'])
    all_chunked = ' '.join(c['text'] for c in chunks)
    if re.sub(r'\s+',' ',all_expected).strip() != re.sub(r'\s+',' ',all_chunked).strip():
        raise ValueError('Narration chunks do not match beats.json. Re-run synthesis first.')
    if [x['index'] for x in chunks] != list(range(len(chunks))): raise ValueError('Non-contiguous audio chunk manifest')
    raw = CACHE/'narration.wav'; raw.parent.mkdir(parents=True,exist_ok=True)
    pos=0; cues=[]; silence=b'\0\0'
    with wave.open(str(raw),'wb') as out:
        out.setnchannels(1); out.setsampwidth(2); out.setframerate(SR)
        for i,ch in enumerate(chunks):
            wav=Path(ch['wav'])
            samples=ch['samples']; audio=read_float_wav(wav,samples)
            start=pos; out.writeframesraw(audio); pos += samples
            cues.append({'index':i,'section':ch['section'],'text':ch['text'],'start_sample':start,'end_sample':pos,'wav_sha256':hashlib.sha256(audio).hexdigest()})
            next_section = i+1 < len(chunks) and chunks[i+1]['section'] != ch['section']
            pause=round(SR*(0.42 if next_section else 0.07))
            if i==len(chunks)-1: pause=round(SR*0.35)
            out.writeframesraw(silence*pause); pos+=pause
    sections=[]
    for b in data['sections']:
        seq=[c for c in cues if c['section']==b['id']]
        if len(seq)<3: raise ValueError(f'Need at least three graphic cues for {b["id"]}')
        stages=[seq[0]['start_sample'],seq[len(seq)//3]['start_sample'],seq[(2*len(seq))//3]['start_sample']]
        sections.append({'id':b['id'],'start_sample':seq[0]['start_sample'],'card_samples':stages})
    for i,sec in enumerate(sections):
        sec['end_sample']=sections[i+1]['start_sample'] if i+1<len(sections) else pos
    result={'sample_rate':SR,'duration_samples':pos,'duration_seconds':pos/SR,'narration_voice':'Kokoro bf_emma','synthesis_speed':0.90,
            'model_sha256':'fbae9257e1e05ffc727e951ef9b9c98418e6d79f1c9b6b13bd59f5c9028a1478',
            'beats_sha256':hashlib.sha256(BEATS.read_bytes()).hexdigest(),'raw_wav_sha256':hashlib.sha256(raw.read_bytes()).hexdigest(),
            'note':'Cue times derive from concatenated audio samples; gaps are intentional editorial pauses. Phrase-level, not word-level alignment.',
            'sections':sections,'cues':cues}
    write(EP/'audio/timing.json',json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    return result,raw

def captions(timing):
    parts=[]
    for i,cue in enumerate(timing['cues'],1):
        lines=textwrap.wrap(cue['text'],width=48,break_long_words=False,break_on_hyphens=False)
        if len(lines)>2: raise ValueError(f'Caption exceeds two lines: {cue["text"]}')
        parts.append(f"{i}\n{srt_time(cue['start_sample']/SR)} --> {srt_time(cue['end_sample']/SR)}\n"+'\n'.join(lines))
    result='\n\n'.join(parts)+'\n'
    write(EP/'captions/captions.srt',result)
    write(EP/'captions.srt',result)

def soundtrack(timing):
    # Original low-volume score and sound accents. No borrowed samples.
    import numpy as np
    dest=CACHE/'original-bed.wav'; total=timing['duration_samples']; sections=timing['sections']
    cues=[(s['start_sample'],i) for i,s in enumerate(sections) if i>0]
    chords=[(55.0,82.4069,110.0,164.8138),(65.4064,98.0,130.8128,196.0),
            (49.0,73.4162,98.0,146.8324),(58.2705,87.3071,116.541,174.6141)]
    with wave.open(str(dest),'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        for start in range(0,total,SR):
            n=min(SR,total-start); t=(start+np.arange(n,dtype=np.float64))/SR
            # Cross-fading harmonics, with no recognizable borrowed melody.
            a=np.zeros(n,dtype=np.float64)
            # Seven-second chord rotation, a gentle bed rather than a tune.
            step=np.floor(t/14).astype(int); phase=(t%14)/14
            fader=np.sin(np.pi*phase)**2
            for j,chord in enumerate(chords):
                mask=(step%4==j)
                if np.any(mask):
                    tt=t[mask]; env=fader[mask]*0.55+0.45
                    a[mask]+=env*(0.005*np.sin(2*np.pi*chord[0]*tt)+0.004*np.sin(2*np.pi*chord[1]*tt)+0.003*np.sin(2*np.pi*chord[2]*tt)+0.002*np.sin(2*np.pi*chord[3]*tt))
            a*=np.clip(t/2.0,0,1)*np.clip((total/SR-t)/2.0,0,1)
            for at,index in cues:
                if at >= start+n or at+int(0.7*SR) < start: continue
                dt=(start+np.arange(n)-at)/SR
                mask=(dt>=0)&(dt<0.7)
                if np.any(mask):
                    z=dt[mask]; freq=520+(index%5)*95
                    # Soft bell pulse plus an optional pair of faint ticks.
                    fx=0.013*np.sin(2*np.pi*freq*z)*np.exp(-z*13)
                    if index%3==0:
                        for delay in (0.18,0.34):
                            q=z-delay; fx+=np.where(q>=0,0.005*np.sin(2*np.pi*(freq+200)*np.maximum(q,0))*np.exp(-np.maximum(q,0)*22),0)
                    a[mask]+=fx
            w.writeframesraw(np.clip(a*32767,-32767,32767).astype('<i2').tobytes())
    return dest

def voiceover_and_script(data,timing):
    voice='\n\n'.join(' '.join(s['sentences']) for s in data['sections'])+'\n'
    write(EP/'script/voiceover.txt',voice)
    write(EP/'voiceover.txt',voice)
    write(ROOT/'production/episode-001-voiceover.txt',voice)
    sections={x['id']:x for x in timing['sections']}
    lines=['# LIN4CRE Episode 001 — master script','',
           '**Title:** 15 South Park Secrets You Probably Never Noticed  ',
           f"**Measured review-cut runtime:** {timestamp(timing['duration_seconds'])} ({timing['duration_seconds']:.3f} seconds). Timings are edit positions, never source-episode timecodes.  ",
           '**Status:** original-graphics review cut. Published sources were checked; episodes were not played and no third-party footage has been cleared. Full verification and approval remain required.','',
           'Narration below is the spoken master; source and edit notes are not spoken. See `voiceover.txt` for speech-only text and `research/sources.md` for evidence caveats.','']
    for b in data['sections']:
        t=sections[b['id']]; num=f"{b['number']:02d}. " if b['number'] else ''
        lines += [f"## {num}{b['title']} — {timestamp(t['start_sample']/SR,True)}–{timestamp(t['end_sample']/SR,True)}",'',
                  '**Narration:**','', ' '.join(b['sentences']),'',
                  f"**On screen:** {b['label']} · {b['year']} · {b['evidence'].rstrip('.')}.  "]
        if b.get('locator'):
            lines += [f"**Episode / scene:** {b['locator']}  ", f"**Evidence:** {b['status']}.  ",
                      f"**Review visual:** Original `{b['motif']}` motif and headline cards; slow push and hard cuts. No episode frame.  ",
                      f"**Proposed visual refinement:** {b['visual']} {b['edit']}  ",
                      f"**SFX plan:** {b['sfx']} (current review mix uses restrained procedural pulses/ticks, not literal source audio).  ",
                      '**Sources:** ' + ' · '.join(f'[{i}]({u})' for i,u in enumerate(b['sources'],1)), '']
        else:
            lines += ['**Review visual:** Three original investigation headline cards with a slow push; no episode frame.  ',
                      '**Edit / sound:** Hard cuts, restrained original pulse and the music bed.','']
    # Turn the planned Markdown hard breaks into paragraphs, keeping readable
    # source files without trailing whitespace or an extra EOF blank line.
    out='\n'.join(lines).replace('  \n','\n\n').rstrip()+'\n'
    write(EP/'script/final-script.md',out); write(EP/'final-script.md',out); write(ROOT/'production/episode-001-script.md',out)


def video_plan(data,timing):
    cards=json.loads((EP/'graphics/cards.json').read_text(encoding='utf-8'))
    ts={x['id']:x for x in timing['sections']}
    storyboard=['# Episode 001 — storyboard','',f"**Actual review timeline:** {timestamp(timing['duration_seconds'])}; visual positions below are edit time, not source timecodes.",
                'All 51 still cards are original editorial graphics. Every card is labelled as illustration, and no South Park footage is embedded. The detailed visual/edit refinements are proposals, not claims about the review render.','']
    edit=['# Episode 001 — editing timeline','',
          'Master: 1920×1080, 30 fps, H.264/YUV420p and AAC. A gentle center push runs across the original cards; no source footage is in the review cut.',
          'The list below uses sample-derived narration boundaries. Captions occupy the lower safe area. The bed and section cues are procedurally generated; narration is foregrounded.','',
          '| Edit in | Edit out | Original graphic | On-screen headline |', '|---|---|---|---|']
    concat=['ffconcat version 1.0']; planned=[]
    for b in data['sections']:
        t=ts[b['id']]; starts=t['card_samples']; ends=starts[1:]+[t['end_sample']]
        storyboard += [f"## {b['id']} — {b['title']} ({timestamp(t['start_sample']/SR)}–{timestamp(t['end_sample']/SR)})",'',
                       f"**Narration/evidence:** {b['evidence'].rstrip('.')}. **Actual review graphic:** original `{b['motif']}` motif and headline cards below.",
                       f"**Proposed visual refinement:** {b.get('visual','Original magnifying-glass graphic and branded title.')} {b.get('edit','Slow push and a restrained text transition.')}",
                       f"**Proposed SFX:** {b.get('sfx','original quiet pulse')}; the review uses the procedural pulses/ticks described in the audio plan.",'']
        for stage,(a,z) in enumerate(zip(starts,ends),1):
            image=EP/f"graphics/cards/{b['id']}-{stage}.png"
            if not image.exists(): raise ValueError(f'Missing original graphic {image}; run episode_001_graphics.py')
            text=cards[b['id']][stage-1].replace('|',' / ')
            edit.append(f"| {timestamp(a/SR,True)} | {timestamp(z/SR,True)} | `graphics/cards/{b['id']}-{stage}.png` | {text} |")
            storyboard.append(f"- {timestamp(a/SR,True)}–{timestamp(z/SR,True)}: card {stage}, **{text}**; slow push; overlay `ORIGINAL GRAPHICS`.")
            # Paths are generated inside this workspace; escaped for ffconcat syntax.
            concat += [f"file '{str(image).replace(chr(39), chr(39)+chr(92)+chr(39)+chr(39))}'",'option framerate 30',f'duration {(z-a)/SR:.9f}']
            planned.append({'section':b['id'],'card':stage,'start_sample':a,'end_sample':z,'image':str(image.relative_to(ROOT)),'headline':text})
        storyboard.append('')
    concat += [f"file '{image}'",'option framerate 30']
    write(CACHE/'cards.ffconcat','\n'.join(concat)+'\n')
    write(EP/'editing/shot-manifest.json',json.dumps(planned,indent=2,ensure_ascii=False)+'\n')
    storyboard += ['## Replacing graphics with licensed source material','',
                   'Only after lawful access, independently view the correct release, log exact source in/out timecodes and version, then obtain the appropriate permission or documented legal basis. For a Visitor, show the full original scene, search, verified zoom and precise highlight in context. Until then the diagrams are illustrations—not reconstructions or proof of a specific frame.']
    edit += ['', '## Tracks', '',
             '- V1: 51 contiguous original graphics, with a subtle continuous zoom. Hard cuts are deliberate; no black filler.',
             '- V2: burn-in captions from `captions/captions.srt`. The SRT is also supplied separately; no extra MP4 subtitle track is auto-enabled over the burned captions.',
             '- A1: local synthetic narration, high-pass/low-pass and normalized; A2: original low music/pulse bed. Master: output limiter; review levels and intelligibility by ear.',
             '- Source-episode footage: none. Each prospective third-party item is `NOT ACQUIRED / NOT CLEARED` in the footage CSV.',
             '', '## Conform', '',
             'Regenerate narration, captions, this timeline, chapter marks and the video whenever spoken text or delivery changes. Frame-accurate source in/out points must be recorded only after viewing the exact authorized edition.']
    write(EP/'storyboard/storyboard.md','\n'.join(storyboard)+'\n'); copy_text(EP/'storyboard/storyboard.md',EP/'storyboard.md')
    write(EP/'editing/editing-timeline.md','\n'.join(edit)+'\n'); copy_text(EP/'editing/editing-timeline.md',EP/'editing-timeline.md')
    return planned

def footage(data,timing):
    ts={x['id']:x for x in timing['sections']}
    path=EP/'footage/footage-list.csv';path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',newline='',encoding='utf-8') as f:
        fields=['id','edit_in','edit_out','discovery','episode_and_scene_locator','source_timecode_in','source_timecode_out','edition','verification_status','reference_urls','proposed_source_use_if_cleared','current_original_fallback','acquisition','rights_status']
        writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader()
        for b in data['sections']:
            if not b['number']: continue
            t=ts[b['id']]
            writer.writerow({'id':b['id'],'edit_in':timestamp(t['start_sample']/SR,True),'edit_out':timestamp(t['end_sample']/SR,True),
                'discovery':b['title'],'episode_and_scene_locator':b['locator'],'source_timecode_in':'UNKNOWN','source_timecode_out':'UNKNOWN',
                'edition':'NOT VERIFIED','verification_status':b['status'],'reference_urls':' | '.join(b['sources']),
                'proposed_source_use_if_cleared':'Short context and evidence only after lawful access, release-specific timecode verification and human rights review',
                'current_original_fallback':f"Original {b['motif']} motif and headline cards; no verified episode frame. Possible refinement: {b['visual']}",
                'acquisition':'NOT ACQUIRED','rights_status':'NOT CLEARED / HUMAN REVIEW REQUIRED'})
    text=path.read_text(encoding='utf-8')
    write(EP/'footage-list.csv',text);write(ROOT/'production/episode-001-footage-list.csv',text)

def publishing(data,timing):
    ts={x['id']:x for x in timing['sections']}
    chapter=[]
    for b in data['sections']:
        s=ts[b['id']]['start_sample']/SR
        m,sec=divmod(int(s),60)
        title='Introduction' if b['id']=='hook' else ('Closing' if b['id']=='outro' else f"{b['number']:02d} {b['title']}")
        chapter.append((f'{m:02d}:{sec:02d}',title,s))
    source_urls=[]
    for b in data['sections']:
        for u in b.get('sources',[]):
            if u not in source_urls: source_urls.append(u)
    lines=['# YouTube metadata — proposed, not published','',
      '## Title variants', '',
      '1. 15 South Park Secrets You Probably Never Noticed',
      '2. 15 South Park Details Hiding in Plain Sight',
      '3. South Park’s Hidden Details, Continuity Twists and Production Secrets', '',
      '## Description', '',
      'A hidden Visitor, Kenny’s unusual continuity, Cartman’s family tree and the six-day schedule behind South Park. We investigate 15 details using studio guides, historical announcements and reporting.', '',
      'Spoilers and adult themes. This review cut uses original illustrations, not episode footage. Episode sources were not independently played; source descriptions and publication rights still require human review. Independent fan commentary; not affiliated with or endorsed by South Park Studios, Paramount or Comedy Central.', '',
      '### Chapters', '', '```text']
    lines += [f'{t} {name}' for t,name,_ in chapter]
    lines += ['```', '', '### Sources and acknowledgments', '']
    lines += [f'- {u}' for u in source_urls]
    lines += ['',
      'Narration: Kokoro-82M by hexgrad, `bf_emma` synthetic preset, Apache 2.0; model card: https://huggingface.co/hexgrad/Kokoro-82M. Training-data credits per the model card: Koniwa / tnc, https://github.com/koniwa/koniwa, CC BY 3.0 https://creativecommons.org/licenses/by/3.0/; SIWIS French Speech Synthesis Database by Yamagishi, Honnet, Garner and Lazaridis, https://doi.org/10.7488/ds/1705, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/. The model uses these datasets for training; the edit does not reproduce their recordings.',
      'Original score, effects, diagrams and edit generated for LIN4CRE. Typography: DejaVu Sans / Bitstream Vera licence; see the audio plan and production README.', '',
      '### Tags', '',
      'South Park, South Park secrets, South Park Easter eggs, hidden aliens, Kenny, Mysterion, Eric Cartman, Scott Tenorman, Towelie, Craig, Tweek, animation history, LIN4CRE', '',
      '### Hashtags', '', '#SouthPark #EasterEggs #Animation', '',
      '**Publishing gate:** Review this metadata, pronunciation, audio/captions and all legal/editorial issues. Do not imply that the original-graphics review cut contains verified source footage. No published video URL exists.']
    write(EP/'publishing/youtube-metadata.md','\n'.join(lines)+'\n');copy_text(EP/'publishing/youtube-metadata.md',EP/'youtube-metadata.md')
    video={'id':'episode-001','title':data['title'],'channel':'LIN4CRE','status':'review_cut_unpublished','published':False,'youtube_url':None,
           'runtime_seconds':round(timing['duration_seconds'],3),'thumbnail_path':'production/episode-001/graphics/thumbnail.png',
           'chapters':[{'start_seconds':round(s,3),'label':name} for _,name,s in chapter],
           'notes':['Original graphics only','No source-episode playback verified','Human editorial and rights review required']}
    write(ROOT/'data/episode-001-video.json',json.dumps(video,indent=2,ensure_ascii=False)+'\n')

def aliases():
    copy_text(EP/'research/sources.md',EP/'sources.md')
    for name in ['thumbnail-concept.md','short-01-kenny.md','short-02-aliens.md','short-03-cartman.md']:
        copy_text(EP/'publishing'/name,EP/name)

def make_narration(raw):
    dest=EP/'audio/narration.mp3';dest.parent.mkdir(parents=True,exist_ok=True)
    run([ffmpeg(),'-hide_banner','-loglevel','warning','-y','-i',raw,'-af','highpass=f=70,lowpass=f=11500,loudnorm=I=-18:TP=-2.5:LRA=9',
         '-ar','48000','-ac','1','-c:a','libmp3lame','-b:a','128k',dest])

def package():
    data=json.loads(BEATS.read_text(encoding='utf-8'))
    if len([b for b in data['sections'] if b.get('number')])!=15: raise ValueError('Expected exactly 15 discoveries')
    timing,raw=assemble(data)
    print(f"Measured narration timeline: {timing['duration_seconds']:.3f}s",flush=True)
    if not 480 <= timing['duration_seconds'] <= 600: raise ValueError('Edit is outside the requested 8–10 minute range; adjust the actual take and rebuild')
    hook=timing['sections'][0]
    print(f"Hook: {(hook['end_sample']-hook['start_sample'])/SR:.3f}s",flush=True)
    if not 15 <= (hook['end_sample']-hook['start_sample'])/SR <= 20: raise ValueError('Hook is outside requested 15–20 seconds; revise/re-synthesize')
    captions(timing);voiceover_and_script(data,timing);video_plan(data,timing);footage(data,timing);publishing(data,timing);aliases()
    bed=soundtrack(timing);make_narration(raw)
    run([ffmpeg(),'-hide_banner','-loglevel','warning','-y','-i',bed,'-ar','48000','-ac','1','-c:a','libmp3lame','-b:a','96k',EP/'audio/underscore-and-cues.mp3'])
    print('Package complete.',flush=True)

def render(test=False):
    timing=json.loads((EP/'audio/timing.json').read_text())
    out=(CACHE/'render-test.mp4') if test else (EP/'export/episode-001-review-cut.mp4')
    out.parent.mkdir(parents=True,exist_ok=True)
    srt=EP/'captions/captions.srt'; concat=CACHE/'cards.ffconcat'
    style='FontName=DejaVu Sans,FontSize=18,PrimaryColour=&H00FFFFFF,OutlineColour=&H000A1018,BackColour=&HBD101820,BorderStyle=3,Outline=1,Shadow=0,Alignment=2,MarginV=24'
    vf=f"fps=30,zoompan=z='1.02+0.018*sin(on/260)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30,subtitles='{srt}':fontsdir='/usr/share/fonts/truetype/dejavu':force_style='{style}',format=yuv420p"
    # Disable amix's default 1/N attenuation: narration was already normalized.
    # The SRT is burned in and also delivered separately; a mov_text track in
    # MP4 can be auto-enabled despite disposition=0, duplicating the captions.
    af='[1:a]highpass=f=70,lowpass=f=11500,loudnorm=I=-18:TP=-2.5:LRA=9[voice];[2:a]volume=1[bed];[voice][bed]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.89:attack=5:release=50[mix]'
    cmd=[ffmpeg(),'-hide_banner','-loglevel','warning','-y','-f','concat','-safe','0','-i',concat,
         '-i',CACHE/'narration.wav','-i',CACHE/'original-bed.wav',
         '-filter_complex',af,'-vf',vf,'-map','0:v:0','-map','[mix]',
         '-c:v','libx264','-preset','veryfast','-crf','27','-pix_fmt','yuv420p','-r','30',
         '-c:a','aac','-b:a','160k','-ar','48000','-ac','2',
         '-metadata','title=LIN4CRE Episode 001 - Original Graphics Review Cut',
         '-movflags','+faststart','-t',str(6 if test else timing['duration_seconds']),out]
    run(cmd);print('Rendered',out,flush=True)

if __name__=='__main__':
    if len(sys.argv)!=2 or sys.argv[1] not in {'package','render','test-render'}:
        raise SystemExit('Usage: build_episode_001.py {package|render|test-render}')
    {'package':package,'render':lambda:render(False),'test-render':lambda:render(True)}[sys.argv[1]]()
