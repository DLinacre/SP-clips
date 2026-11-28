#!/usr/bin/env python3
"""Offline structural/timing/media validation; not factual or legal clearance."""
import csv, hashlib, json, re, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
EP=ROOT/'production/episode-001'
errors=[]; warnings=[]
def check(condition,message):
    if not condition: errors.append(message)
def norm(x): return re.sub(r'\s+',' ',x).strip()
def read(p): return p.read_text(encoding='utf-8')
def time(s):
    h,m,rest=s.split(':');sec,ms=rest.split(',');return int(h)*3600+int(m)*60+int(sec)+int(ms)/1000

data=json.loads(read(EP/'script/beats.json')); timing=json.loads(read(EP/'audio/timing.json'))
sections=data['sections']; cases=[b for b in sections if b.get('number')]
check([b['number'] for b in cases]==list(range(1,16)),'Discovery numbering must be 1–15')
check(len(sections)==17,'Must contain hook, 15 discoveries and closing')
for b in cases:
    check(bool(b.get('sources')) and all(u.startswith('https://') for u in b['sources']),f"Missing HTTPS source: {b['id']}")
    check(bool(b.get('locator')) and bool(b.get('status')) and bool(b.get('visual')),f"Missing evidence/visual metadata: {b['id']}")
check(hashlib.sha256((EP/'script/beats.json').read_bytes()).hexdigest()==timing['beats_sha256'],'Narration timing is stale relative to beats')
spoken=' '.join(s for b in sections for s in b['sentences'])
check(norm(spoken)==norm(read(EP/'script/voiceover.txt')),'Voiceover differs from master spoken text')
for canonical,aliases in [
    ('script/final-script.md',['final-script.md','../episode-001-script.md']),
    ('script/voiceover.txt',['voiceover.txt','../episode-001-voiceover.txt']),
    ('footage/footage-list.csv',['footage-list.csv','../episode-001-footage-list.csv']),
    ('captions/captions.srt',['captions.srt']),('research/sources.md',['sources.md']),
    ('storyboard/storyboard.md',['storyboard.md']),('editing/editing-timeline.md',['editing-timeline.md']),
    ('publishing/youtube-metadata.md',['youtube-metadata.md']),
    ('publishing/thumbnail-concept.md',['thumbnail-concept.md']),
    ('publishing/short-01-kenny.md',['short-01-kenny.md']),('publishing/short-02-aliens.md',['short-02-aliens.md']),
    ('publishing/short-03-cartman.md',['short-03-cartman.md'])]:
    for alias in aliases:
        p=EP/alias;check(p.exists() and (EP/canonical).read_bytes()==p.read_bytes(),f'Out-of-sync alias: {p}')

sr=timing['sample_rate'];duration=timing['duration_samples']/sr
check(sr==24000 and abs(duration-timing['duration_seconds'])<0.001,'Incorrect sample/duration accounting')
check(480<=duration<=600,f'Duration is not 8–10 minutes: {duration}')
segs=timing['sections'];check(segs[0]['start_sample']==0 and segs[-1]['end_sample']==timing['duration_samples'],'Timeline does not span full audio')
for i,seg in enumerate(segs):
    check(seg['end_sample']>seg['start_sample'],f"Empty section {seg['id']}")
    if i: check(seg['start_sample']==segs[i-1]['end_sample'],f"Timeline gap or overlap at {seg['id']}")
    check(len(seg['card_samples'])==3 and sorted(seg['card_samples'])==seg['card_samples'],f"Bad card markers {seg['id']}")
hook=(segs[0]['end_sample']-segs[0]['start_sample'])/sr
check(15<=hook<=20,f'Hook outside 15–20 seconds: {hook}')

cues=timing['cues'];srt=read(EP/'captions/captions.srt').strip().split('\n\n')
check(len(cues)==len(srt),'Caption and audio phrase count differ')
texts=[];last=0
for i,(block,cue) in enumerate(zip(srt,cues),1):
    lines=block.splitlines(); check(len(lines)>=3 and lines[0]==str(i),f'Bad SRT index {i}')
    if len(lines)<3: continue
    m=re.fullmatch(r'(\d\d:\d\d:\d\d,\d{3}) --> (\d\d:\d\d:\d\d,\d{3})',lines[1]);check(bool(m),f'Bad SRT timing {i}')
    if not m: continue
    a,z=map(time,m.groups());check(0<=a<z<=duration+0.001 and a>=last-0.001,f'Overlapping/invalid caption {i}')
    check(abs(a-cue['start_sample']/sr)<=0.001 and abs(z-cue['end_sample']/sr)<=0.001,f'Caption {i} not measured to audio')
    check(len(lines[2:])<=2 and all(len(line)<=48 for line in lines[2:]),f'Caption {i} is too long')
    texts.append(' '.join(lines[2:]));last=z
check(norm(' '.join(texts))==norm(spoken),'Captions do not match the spoken script')

with (EP/'footage/footage-list.csv').open(encoding='utf-8',newline='') as f: footage=list(csv.DictReader(f))
check(len(footage)==15,'Footage list must contain 15 cases')
for row in footage:
    check(row['source_timecode_in']=='UNKNOWN' and row['source_timecode_out']=='UNKNOWN',f"Unverified source timecode: {row['id']}")
    check(row['acquisition']=='NOT ACQUIRED' and row['rights_status'].startswith('NOT CLEARED'),f"Unexpected acquisition/rights claim: {row['id']}")
shots=json.loads(read(EP/'editing/shot-manifest.json'));check(len(shots)==51,'Expected 51 original shot cards')
for i,shot in enumerate(shots):
    check((ROOT/shot['image']).exists(),f"Missing card {shot['image']}")
    check(shot['end_sample']>shot['start_sample'],'Empty shot')
    if i: check(shot['start_sample']==shots[i-1]['end_sample'],'Shot gap/overlap in edit manifest')
check(shots[-1]['end_sample']==timing['duration_samples'],'Shot manifest does not reach audio end')
video=json.loads(read(ROOT/'data/episode-001-video.json'))
check(video['published'] is False and video['youtube_url'] is None,'Unpublished metadata must not claim a URL')
check(len(video['chapters'])==17,'Incorrect chapter count')
for a,b in zip(video['chapters'],segs): check(abs(a['start_seconds']-b['start_sample']/sr)<0.001,'Stale chapter timestamp')

try:
    from PIL import Image
    with Image.open(EP/'graphics/thumbnail.png') as im: check(im.size==(1280,720),'Thumbnail must be 1280x720')
    for shot in shots:
        with Image.open(ROOT/shot['image']) as im: check(im.size==(1920,1080),f"Bad card dimensions {shot['image']}")
except ImportError: warnings.append('Pillow unavailable: image dimensions not checked')

mp4=EP/'export/episode-001-review-cut.mp4'
if '--skip-video' in sys.argv:
    warnings.append('Video inspection intentionally skipped')
elif not mp4.exists():
    if '--require-video' in sys.argv: errors.append('Review MP4 is missing')
    else: warnings.append('Review MP4 is absent (ignored by Git); render it before media validation')
else:
    try:
        import av
        with av.open(str(mp4)) as c:
            videos=[x for x in c.streams if x.type=='video'];audios=[x for x in c.streams if x.type=='audio'];subs=[x for x in c.streams if x.type=='subtitle']
            check(len(videos)==1 and len(audios)==1,'Expected one video and one audio stream')
            if videos and audios:
                v=videos[0];a=audios[0]
                check(v.codec_context.name=='h264' and (v.width,v.height)==(1920,1080) and float(v.average_rate)==30,'Incorrect video codec, dimensions or frame rate')
                check(v.codec_context.format.name=='yuv420p','Video pixel format is not yuv420p')
                check(a.codec_context.name=='aac' and a.codec_context.sample_rate==48000,'Audio must be AAC / 48 kHz')
                check(len(subs)==0,'Review captions are burned in; avoid auto-enabled duplicate subtitle tracks (external SRT is provided)')
                check(abs((c.duration or 0)/1e6-duration)<0.10,'Container runtime differs from timeline')
                pts=[]
                for packet in c.demux(v):
                    if packet.pts is not None: pts.append(packet.pts)
                pts.sort(); step=round((1/30)/float(v.time_base))
                check(bool(pts) and pts[0]==0 and all(y-x==step for x,y in zip(pts,pts[1:])),'Video has missing/duplicated presentation timestamps')
                check(abs(len(pts)-duration*30)<=2,f'Unexpected frame count: {len(pts)}')
                print(f'Video: {len(pts)} frames, 1920x1080/30, H.264 + AAC, {c.duration/1e6:.3f}s')
    except ImportError:
        if '--require-video' in sys.argv: errors.append('PyAV unavailable: required video stream/PTS inspection could not run')
        else: warnings.append('PyAV unavailable: video stream/PTS inspection skipped')
    except Exception as exc: errors.append(f'Unable to inspect review MP4: {exc}')

for w in warnings: print('WARNING:',w)
for e in errors: print('ERROR:',e)
print(f"Checked {len(cases)} documented cases, {len(cues)} captions, {len(shots)} shots; duration {duration:.2f}s, hook {hook:.2f}s.")
print('This validator checks structure and media timing, not truth, pronunciation, accessibility or rights.')
sys.exit(1 if errors else 0)
