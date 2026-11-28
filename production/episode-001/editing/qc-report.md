# Episode 001 — review-cut QC

**Historical report for the earlier original-graphics 1080p master, not the newer web recut.** Checked 2026-11-28, Linux x86-64. **Status: PARTIALLY COMPLETE — review cut, not a publication master.** The separately revised web cut includes uncleared episode stills; see `web-review-qc.md`. Automated checks are not an editorial, accessibility or copyright approval.

## Research and rights

- **15 narrowly framed, documentary-supported findings** are accounted for in `../research/sources.md`; this means the listed documents were checked for the stated propositions. It does **not** mean 15 episode scenes were authenticated through playback, that all studio assertions have independent corroboration, or that any media may be reused.
- No episode, film or game release was played; no edition-specific source in/out timecode was measured. All proposed show footage is `NOT ACQUIRED / NOT CLEARED`; edit times in the CSV/timeline are not source times. Published reference stills are not permissions.
- The review cut contains **no show footage, show stills, dialogue, fan art or show music**. Its 51 branded cards, procedural underscore and cues are original project assets. The narrator is a local, non-impersonating Kokoro preset. Model, training-data and font provenance appear in `../audio/audio-plan.md` and `../publishing/youtube-metadata.md`.
- Human approval is required for factual wording, the TTS preset and its terms, the original-asset edit, thumbnail, metadata, and any proposed third-party excerpt. Legal use is context-specific; neither UK fair dealing nor US fair use is assumed.

## Measured delivery

- `../export/episode-001-review-cut.mp4`: 26,360,037 bytes; SHA-256 `70f15c60161171b051add7b2994c5a13e4a6516d960f90b0ff0749c06bd2d26f`. The generated MP4 is intentionally ignored by Git but available in the workspace; the package includes the code and assets needed to rebuild it, subject to the clean-rebuild limitation below.
- Container/video duration **595.567 s (09:55.567)**; narration/edit timeline **595.555 s (09:55.555)**; hook **17.380 s**. The 11.7 ms video/audio difference is less than one 30 fps frame.
- H.264 High, YUV420p, 1920×1080, 30 fps, **17,867** continuous presentation timestamps; AAC stereo at 48 kHz. A full FFmpeg audio/video decode completed without errors. At blackdetect's `pix_th=0.015`, `pic_th=0.999`, `d=0.1` there were no near-black runs of 0.1 seconds or more. This is a threshold test, not a complete aesthetic review.
- FFmpeg EBU R128 measured the final mix at **−17.2 LUFS integrated**, **2.9 LU** range and **−4.3 dBFS true peak**. At `silencedetect=-70dB:d=0.5`, there were no fully silent runs; the quiet music bed could mask missing speech, so this does not establish speech intelligibility. Audio-versus-source cross-correlation at 20, 250 and 500 seconds showed approximately **+5 ms** encoded lag at each sample.
- **125 caption cues** match the spoken-only text and sample boundaries, with no overlap, at most two lines and at most 48 characters per line. Maximum measured cue text rate was approximately **15.5 characters/second**. The video burns these captions in; the SRT is separately supplied, rather than embedding an auto-enabled duplicate track. Cue boundaries are phrase-level and do not prove word-level alignment or pronunciation. FFmpeg logged a libass Unicode-wrap-feature warning; sampled English frames displayed correctly, but all captions still need human inspection.
- The final render was visually spot-checked at 25, 466 and 590 seconds, plus the original thumbnail. Labels, large text and burned captions were legible in those frames. This is not an end-to-end viewing or mobile accessibility test.

## Reproduction and automated checks

- `python3 scripts/validate_research.py`: passed for 125 research records, 57 Visitor leads, 99 media records and 154 source records. Its 19 `CONFIRMED` research labels are defined at the documented/published-still scope, not release playback.
- `PYTHONPATH="$PWD/.cache/episode-001/python" python3 scripts/validate_episode_001.py --require-video`: passed structural, alias, source-status, caption, timeline, thumbnail/card and stream/PTS checks for this render.
- `python3 scripts/test_validate_episode_001.py`: six isolated mutation tests passed: stale master, mismatched alias, invalid caption bounds, unsupported clearance, shot gap and falsely published metadata were rejected.
- `bash scripts/setup_episode_001.sh` completed after a clean toolchain install and again using the unauthenticated public tokenizer fetch. Model, bundled `bf_emma` voice and tokenizer hashes passed. A phrase synthesized from that setup was byte-identical to the original first audio chunk. Cached synthesis, full packaging, a 6-second test render, and the final render completed. A second cached package build reproduced 11 key artifacts byte-for-byte, and rebuilding the inherited research reproduced its datasets/documents byte-for-byte. A full **fresh-cache** 10-minute re-synthesis has not been independently repeated. See `../production-readme.md` for commands and dependencies.

## Outstanding publication gates

1. A human must listen to the entire narration and mix on speakers and headphones, checking joins, synthetic pacing, names, dropped words and intelligibility. No full subjective listen has been performed.
2. Inspect every caption against the approved audio, including mobile-safe presentation and TTS pronunciation. Replace or approve the narration and regenerate captions, timing, chapters and render after any change.
3. Independently verify contentious episode claims on lawful, identified editions; record real source timecodes if footage is to be used. Acquire permissions or obtain case-specific human legal review before including any third-party material.
4. Decide whether this original-graphics-only review has sufficient visual evidence and pacing; create approved refinements or licensed footage where needed. Review the title, description, credits, thumbnail and three short scripts. The shorts have not been recorded or rendered.
5. Export and independently review a publication master only after all editorial, accessibility, attribution and rights gates have been approved. No video is published and no public URL has been invented.
