# LIN4CRE Episode 001 — production package

**Status: original-graphics review cut, not publication-ready.** The 15 findings are supported at the cited documentary/guide level. No full source episode, film or game release was played, no source-episode timecode was measured, and no third-party footage is cleared. The review cut does not contain South Park footage, stills, dialogue, fan art or music. Original diagrams are explicitly labelled as illustrations, not visual proof. Review all claims, narration, captions, rights and the final mix before publishing.

## What is here

- [Project audit](research/project-audit.md) and [evidence matrix](research/sources.md) — 15 scoped findings, URLs, confidence and unresolved claims.
- [Master script](script/final-script.md) and [spoken-only voiceover](script/voiceover.txt); the exact root aliases are `production/episode-001-script.md` and `production/episode-001-voiceover.txt`. The machine-readable master is `script/beats.json`.
- [Footage list](footage/footage-list.csv), [storyboard](storyboard/storyboard.md), [editing timeline](editing/editing-timeline.md) and [shot manifest](editing/shot-manifest.json). All source footage remains `NOT ACQUIRED / NOT CLEARED`; source timecodes are `UNKNOWN`. The original illustrations in `graphics/cards/` are the actual review-cut shots.
- [Narration MP3](audio/narration.mp3), [original underscore and cues](audio/underscore-and-cues.mp3), [audio/rights plan](audio/audio-plan.md), [sample-derived timing manifest](audio/timing.json) and [SRT captions](captions/captions.srt). Both audio assets share a timeline origin. Captions follow individual generated phrases, not a word-level forced alignment. The review MP4 has burned-in captions and no embedded selectable track (to avoid automatic duplicates); the SRT is provided separately for editing/upload. A human should listen and inspect the full take.
- `export/episode-001-review-cut.mp4` is the local review render, deliberately excluded from normal Git history because it is a generated video. It is not a substitute for a cleared, professionally reviewed documentary. If it is absent from a fresh clone, regenerate it using the commands below.
- [YouTube metadata](publishing/youtube-metadata.md), [original thumbnail](graphics/thumbnail.png), [thumbnail concept](publishing/thumbnail-concept.md), and [Kenny](publishing/short-01-kenny.md), [aliens](publishing/short-02-aliens.md) and [Cartman](publishing/short-03-cartman.md) short scripts. The shorts have estimated timing and are not rendered videos. `data/episode-001-video.json` is unpublished future-facing metadata: its video URL is null.
- [QC report](editing/qc-report.md) records what was actually tested and what still needs human approval. The separate [web review QC](editing/web-review-qc.md) covers the 720p web transcode and its selectable captions. Some common filenames are duplicated at the episode root for convenience; the build keeps the copies consistent.

## How to rebuild on the tested platform

The tested environment was Linux x86-64, Python 3.11, Node 22 and DejaVu Sans fonts. Install the system font package if `/usr/share/fonts/truetype/dejavu/DejaVuSans*.ttf` is missing. The setup downloads free software/model data from npm and PyPI and a small public tokenizer blob from GitHub's API without credentials; it does **not** download episode footage. Check the model card and all licences before distribution or commercial deployment. Tool packages, model weights and intermediate audio are stored under ignored `.cache/`; the local MP4 is separately ignored in `export/`.

```sh
bash scripts/setup_episode_001.sh
export PYTHONPATH="$PWD/.cache/episode-001/python"
export LIN4CRE_NODE_DIR="$PWD/.cache/episode-001/node"
export LIN4CRE_MODEL_DIR="$PWD/.cache/episode-001/model"
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1
node scripts/episode_001_synthesize.mjs       # resumable; local model; phrase-level audio
python3 scripts/episode_001_graphics.py       # editable original cards + thumbnail
python3 scripts/build_episode_001.py package # narration, captions, CSV, timeline, metadata
python3 scripts/build_episode_001.py test-render
python3 scripts/build_episode_001.py render  # 1080p review MP4; can take several minutes
python3 scripts/validate_episode_001.py --require-video
python3 scripts/test_validate_episode_001.py # isolated negative/mutation tests
```

The npm lockfile is `editing/toolchain/package-lock.json`; the setup checks the q8 model, tokenizer and bundled voice SHA-256 values. A clean toolchain setup and one-phrase synthesis smoke test were run successfully; a full clean 10-minute rebuild has not been independently repeated. The code refuses to assemble stale narration when its phrase text no longer matches the master, checks the 8–10 minute runtime and 15–20 second hook, and recreates captions/chapters from sample counts. Synthesis can vary between systems; rerun the packaging and QC after any change. `imageio-ffmpeg` provides a static FFmpeg binary on the tested platform, or set `FFMPEG_BINARY` to a compatible local build with libx264, libass, AAC and MP3 support. DejaVu Sans is used for graphic typography; its [font licence](https://github.com/dejavu-fonts/dejavu-fonts/blob/master/LICENSE) applies if distributing the font itself.

## Before publication

1. Verify key claims and potential shots against lawful copies of the exact release. Record version and source in/out timecodes; investigate conflicting platform order and any disputed guide claim.
2. For each third-party excerpt or still, document an actual permission or case-specific legal basis and obtain human legal/editorial review. Public availability alone is not reuse permission; UK fair dealing and US fair use are not automatic. Do not source restricted episodes from unauthorized uploads.
3. Listen to the full voiceover for diction, pronunciation and pacing; approve or replace it with a human recording. Inspect every caption against the take, remix and measure final loudness/true peak, and retime chapters after changes.
4. Decide whether a documentary made only from original graphics is editorially strong enough, or obtain appropriate licensed visual evidence. Never represent a schematic as a real frame. For each verified Visitor clip, show its full context before a precise freeze, zoom and highlight.
5. Approve the thumbnail, description, music attribution and three shorts; export and independently QC the final master before uploading. No publication is implied by this package.
