# Episode 001 — web review QC

**Status: review copy, not a publication master.** This is a separate 720p web transcode created from the committed narration MP3, original underscore MP3 and 51 original graphic cards. It is not byte-identical to the 1080p review cut described in `qc-report.md`, which was assembled from the original WAV intermediates. No source-episode footage or stills are included. The web transcode has selectable WebVTT captions instead of burned-in subtitles; the original SRT remains downloadable.

## Local build and checks

- `bash scripts/build_review_site.sh` built the static site and 15,658,593-byte local MP4 using `imageio-ffmpeg` 0.6.0 (FFmpeg 7.0.2). The render, dependencies and build directory are Git-ignored.
- FFmpeg reported H.264/yuv420p, 1280×720 at 30 fps, AAC 48 kHz stereo, and 595.567 seconds. A full video and audio decode completed without errors. The local web mix measured approximately −17.68 LUFS integrated and −4.46 dB true peak. These figures are for this local transcode, not a claim about a different deployment or a human listening review.
- `python3 scripts/test_review_site.py` checked manifest continuity, chapter positions, HTML generation, links and conversion of all 125 phrase captions to WebVTT. The existing research and episode structural validators also passed; the separate ignored 1080p render was not present for revalidation.
- In local headless Chromium, the page loaded at 1440-pixel desktop and 390-pixel mobile widths without horizontal overflow or script errors; the 17 chapter links rendered, the video played and a late chapter seek worked. The default English caption track loaded all 125 cues. This was an automated smoke test, not a full watch or subjective accessibility review.

## Remaining gates

- Watch and listen to the entire web transcode and check all captions, pronunciation, pacing and mix on actual devices. Check playback and captions in the intended browsers.
- Verify claims and source footage/timecodes against lawful copies of the correct releases. Review attribution and rights before public distribution. The underlying research and audio plan state the precise scope and unresolved issues.
- A Vercel preview can require Vercel sign-in. The original GitHub connection did not have permission to link the repository; the initial deployment is pinned to a commit and will not update automatically on push.
