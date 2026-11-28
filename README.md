# SP-clips

LIN4CRE research and production for **South Park Secrets & Hidden Details**. The repository contains structured research, an original-graphics master and a revised Episode 001 web review. The web recut includes third-party episode reference stills that are **not rights-cleared**; it is not a publication-ready documentary.

## Start here

1. [Episode 001 production package](production/episode-001/production-readme.md): the measured review cut, 15-finding script, narration, captions, original graphics, thumbnail, timeline and next steps.
2. [Episode 001 evidence matrix](production/episode-001/research/sources.md): documentary-scope verification, unknown source timecodes and footage/rights limitations.
3. [Research index](research/research-index.md): methodology, exact status counts, best 25 candidates and all discovery IDs; [Visitor database](research/hidden-aliens.md) separates published-still references from leads.
4. Earlier planning is preserved: [concept](production/episode-001-concept.md), [selected research](production/episode-001-research.md), [superseded 15-fact outline](production/episode-001-video-outline.md), and [research-only footage plan](production/episode-001-footage-list.md).
5. [Source register](research/source-register.md); further thematic research lives in `research/`.

## Data

- [`data/discoveries.json`](data/discoveries.json) — 125 candidate records, evidence, URLs, status, confidence, footage lead and subjective interest score.
- [`data/aliens.json`](data/aliens.json) — 57 individual Visitor leads; unknown timestamps are `null`.
- [`data/episodes.json`](data/episodes.json) — 99 referenced media entries, including features, events and games, with production codes and numbering caveats.
- [`data/sources.json`](data/sources.json) — structured source and access-locator register.
- [`data/episode-001-video.json`](data/episode-001-video.json) — metadata and measured chapter positions for the earlier original-graphics master. The separate web recut automatically conforms its own chapters and captions; no YouTube link is claimed.

**Evidence boundary:** research cutoff 2026-11-28 is based on cited sources and selected published stills; it is not a per-link access date. No rights-holder episode, film or game playback, edition or exact footage timecode was independently verified. “CONFIRMED” means confirmed at the explicitly stated still/documentary level, not that a particular current stream was watched. `UNVERIFIED` leads must not be presented as established facts. Only two Visitor records identify rights-holder pages embedding the target image; one raw image failed retrieval. Other public screenshot links are leads, not verified authorized hosting or reuse rights.

## Web review site

The static screening page builds a separate 720p **stills-and-motion web recut**, with 33 episode reference images, faster cuts, a tighter 1.12× narration edit, original electronic music, selectable English captions and retimed chapter links. It is not the earlier 1080p original-graphics master. Its third-party stills are **not cleared**; it contains no episode audio or moving episode clips. The [image register](production/episode-001/review-stills/image-credits.md), [recut plan](production/episode-001/editing/web-recut.json) and [web review QC](production/episode-001/editing/web-review-qc.md) document the sources, limitations and remaining checks.

```sh
bash scripts/build_review_site.sh    # installs pinned FFmpeg, Pillow and NumPy; builds ignored site-build/
python3 scripts/test_review_site.py # offline manifest, captions and page checks
npx --yes http-server site-build -p 4173 # optional local preview
```

The Vercel deployment uses a small build bootstrap to download a **pinned commit** from this public repository. The Vercel GitHub connection did not have permission to link this repo, so pushes do **not** automatically update the deployment. To enable Git deployments later, grant the Vercel integration access to `DLinacre/SP-clips`, link the project, set its build command to `bash scripts/build_review_site.sh` and output directory to `site-build`. The production `.vercel.app` review domain is publicly accessible; do not treat it as a private or rights-cleared release.

## Legal and production status

Viewing links and publicly accessible screenshot references do not convey reuse rights. The revised web cut and its poster include **uncleared third-party show stills**; see the [still-by-still provenance register](production/episode-001/review-stills/image-credits.md). No show audio or moving clips are included. The narration and music are separately documented in the [audio plan](production/episode-001/audio/audio-plan.md). Before further distribution or publication, verify the specific release and frame, obtain permission or a case-specific human legal review, and replace or omit anything that cannot be cleared. The older [footage plan](production/episode-001/footage/footage-list.csv) describes prospective moving footage and remains unresolved. UK/US provider availability and episode numbering can differ; use the title and production code.

## Rebuild the research records

The research is plain text and JSON. With Python 3 (standard library only):

```sh
python3 scripts/build_research.py
python3 scripts/validate_research.py
```

The builder regenerates the four JSON datasets and research Markdown files from the curated source records; it does not regenerate the manually edited production documents or this README. The offline validator checks IDs, references, status counts, null timestamps, local links and the 15-beat timeline. Its myth-correction checks are review markers, not semantic fact-checking. Recheck sources, footage and rights manually before publishing.
