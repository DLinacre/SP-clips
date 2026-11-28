# Episode 001 — project audit

**Audit date:** 2026-11-28. **Branch:** `arena/5050114e-sp-clips`, based on `09250f0e20929cf5c516b900d5c942fe05a29599`. This is a production audit, not a rights opinion.

## What existed

- GitHub's default branch contained only `README.md`; the checked-out branch also had the user's previous, uncommitted research package. GitHub CLI identified the authenticated account as the repository owner and reported push permission. No branch was switched or renamed.
- The working tree included a modified `README.md`, `.gitignore`, `scripts/build_research.py`, `scripts/validate_research.py`, four datasets under `data/`, eight generated research documents, and four earlier episode-planning documents under `production/`. These were preserved rather than reset or replaced.
- `python3 scripts/build_research.py` and `python3 scripts/validate_research.py` previously rebuilt/validated 125 discoveries, 57 Visitor leads, 99 media records and 154 source records. Its 19 `CONFIRMED` classifications mean the previously stated **documentary or published-still** level, not that a complete episode was played. The earlier 8:36 outline is a draft with estimated timing.
- There was no website, editing project, finished footage, narration, captions, music, thumbnail or MP4. No episode, film or game playback was verified. A source link, a public still and a web player listing are not permissions to reuse material.

## Repairs and editorial decisions

- Reopened source pages independently for the new selection. The new episode has 15 distinct, narrowly worded findings; the evidence matrix specifies exactly what each source establishes. The source count is 15 **document-supported findings**, not 15 personally viewed scenes. This is not an assertion that independent sources corroborate every studio's own production claim.
- Replaced the earlier draft's movie banknote and Satan material with the paper-texture and Shelley/deleted-scene findings: these are more directly supported by the sources used here and serve the requested production and character coverage. The old outline remains intact as historical planning, not a current master.
- Removed the unsupported precise Fluffy hallway claim from the narration. The studio character guide lists the return, while a fan transcript is only a locator lead. We do not show a claimed episode frame.
- Kept the limitation that the 2009 alien omission applied to the website **during that entry period**, not to current editions. Corrected the universal alien myth. The 2008 and 2009 promotions are separate.
- The Shelley cut-fire detail is attributed to the historical guide; the surviving puddle is not asserted as independently seen. The previous research's future-timeline Shelley death remains outside the edit because we could not verify the two specials by lawful playback.
- The Towelie Visitor is attributed to the studio guide; the existing research's fan-posted still does not authenticate a release. The Cow Days studio still is documentary visual reference, not a license. The Spookyfish guide describes an intentional seam; no released shot has been played.
- Avoided a present-day Kenny death tally and an absolute no-memory rule; `Cartmanland` provides a counterexample. Cartman orchestrated the Tenorman trap but did not personally shoot the parents. The 2010 paternity reveal is a retcon, not established in the 2001 story.
- Season and episode labels in catalogues sometimes differ from production order. We use titles and production codes for disputed cases. No source timecode has been fabricated.

## Technical and rights inventory

- The sandbox initially had no FFmpeg, professional TTS engine or editing application on PATH. A static FFmpeg distribution and Pillow were installed temporarily outside the repository; the local Kokoro TTS toolchain was sourced from npm. Kokoro was chosen after the preferred Piper model download led to an inaccessible GitHub asset host, and after checking the separate model card/licence. Temporary dependencies and weights are not committed.
- Original typography, diagrams and procedural audio are the only intended visual/music/SFX assets in the review cut. Narration is generated using a non-impersonating preset. No full episodes, ripped clips, third-party stills, fan art or South Park soundtrack are included.
- Available source descriptions and images do not confer audiovisual rights. Any proposed excerpt requires lawful acquisition, verified edition/frame/timecode, a recorded rights basis and human legal/editorial approval before inclusion. UK fair dealing and US fair use are context-dependent; neither is presumed.
- The original-graphics version is a **review cut**, not a claim that authentic source scenes have been inspected or cleared. See `sources.md`, the footage list and production QC for release gates.

## Navigation

Master content: `../script/beats.json`; generated production script and voiceover: `../script/final-script.md` and `../script/voiceover.txt`; source-by-source audit: `sources.md`; earlier lead set: `../../../research/research-index.md`. Root-level production aliases are maintained by the build script.
