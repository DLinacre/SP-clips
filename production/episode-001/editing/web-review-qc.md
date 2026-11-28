# Episode 001 — revised web review

**Status: stills-and-motion review copy, not a publication master.** This is a separate 720p edit, not the earlier original-graphics 1080p master described in `qc-report.md`. It contains third-party South Park reference stills which have **not** been cleared. It also uses original graphics, a non-impersonating synthetic narrator and original electronic music/SFX; it contains no source-episode audio or moving episode clips. A public review link is not a rights clearance.

## What changed

- 33 curated reference stills and a faster visual schedule (224 cuts, none longer than 2.8 seconds); episode labels and specific caveats distinguish episode context from an exact claimed frame. The visual crops move, with editorial highlight rings on the lab and limousine images. The stills are third-party images, not independently authenticated release frames.
- Six process-focused narration phrases were removed at phrase boundaries; the remaining narration and original underscore are time-stretched to 1.12× and the edit has a new original electronic beat. All 15 findings remain. Evidence limits, rights status, and applicable caveats remain on screen, on the page and in the linked source and image registers.
- Chapters and all 119 remaining phrase-level captions are conformed to the new timeline: about 08:25. The on-site voiceover is generated from the retained cues, not the older 09:56 master script. Captions are selectable in the web player; the recut SRT is also downloadable.
- `editing/web-recut.json` is the editable cut specification, `review-stills/stills.json` records source pages and SHA-256 hashes, and `review-stills/image-credits.md` is the human-readable register. A photo/GIF/screenshot or a public page is not permission to use it; the original source release and timecodes remain unverified.

## Local checks

- On 2026-11-28, `bash scripts/build_review_site.sh` generated a 33,340,502-byte MP4: H.264 1280×720 at 30 fps, AAC 48 kHz stereo, approximately 504.63 seconds. A complete video-and-audio decode finished without errors. The local mix measured approximately −17.6 LUFS integrated and −3.0 dB true peak; measurement is not a listening review.
- Eleven offline web tests passed with Pillow available, along with research validation and the six older-master mutation tests. The layout check verifies the current titles fit above the caption-safe area. Representative rendered frames were inspected, not every frame.
- Headless Chromium locally loaded all 119 caption cues and 17 chapters, played the video, sought to a late chapter and matched nine sampled active captions to the conformed script. Desktop (1440 px) and mobile (390 px) layouts had no horizontal overflow; a local range request returned HTTP 206. This is an automated smoke test, not a real-device watch or subjective accessibility review. Hosted playback must be checked separately.

## Review gates

Watch and listen to the whole recut on real devices; check pronunciation, joins, music balance, caption timing and readability. Verify each substantive claim, image identity, source edition and relevant timecode against a lawfully accessed release. Obtain permission or a case-specific human legal review for every third-party image before any further distribution/publication; replace or remove images that cannot be cleared. The hosted page is publicly reachable, so treat it as a review link, not private or an approved release. The Vercel project is not Git-linked; changes require a new pinned deployment.
