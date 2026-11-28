#!/usr/bin/env python3
"""Validate the research package without downloading media or accessing the network.

This checks structure, cross-references, timing and local links. It is not a
fact-check, a source-availability test, or a copyright/clearance decision.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
STATUSES = ("CONFIRMED", "STRONGLY SUPPORTED", "UNVERIFIED", "FALSE OR MISLEADING")
REQUIRED = (
    "README.md",
    "research/research-index.md",
    "research/confirmed-discoveries.md",
    "research/hidden-aliens.md",
    "research/character-secrets.md",
    "research/continuity-quirks.md",
    "research/production-secrets.md",
    "research/name-changes.md",
    "research/source-register.md",
    "data/discoveries.json",
    "data/episodes.json",
    "data/aliens.json",
    "data/sources.json",
    "production/episode-001-concept.md",
    "production/episode-001-research.md",
    "production/episode-001-video-outline.md",
    "production/episode-001-footage-list.md",
)
errors = []


def require(condition, message):
    if not condition:
        errors.append(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def https_url(value):
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme == "https" and bool(parsed.netloc) and " " not in value


def load(relative):
    try:
        with (ROOT / relative).open(encoding="utf-8") as file:
            value = json.load(file)
        if not isinstance(value, dict):
            errors.append(f"{relative}: root must be an object")
            return {}
        return value
    except (OSError, ValueError) as exc:
        errors.append(f"{relative}: {exc}")
        return {}


def records(document, key):
    value = document.get(key)
    if not isinstance(value, list):
        errors.append(f"{key}: must be an array")
        return []
    if not all(isinstance(record, dict) for record in value):
        errors.append(f"{key}: every record must be an object")
        return [record for record in value if isinstance(record, dict)]
    return value


def unique_index(records, name):
    result = {}
    for record in records:
        identifier = record.get("id")
        if not nonempty(identifier):
            errors.append(f"{name}: record without ID")
        elif identifier in result:
            errors.append(f"{name}: duplicate ID {identifier}")
        else:
            result[identifier] = record
    return result


for path in REQUIRED:
    require((ROOT / path).is_file(), f"missing required file: {path}")

documents = load("data/discoveries.json")
media_document = load("data/episodes.json")
alien_document = load("data/aliens.json")
source_document = load("data/sources.json")
facts = records(documents, "discoveries")
media = records(media_document, "episodes")
aliens = records(alien_document, "aliens")
sources = records(source_document, "sources")
by_fact = unique_index(facts, "discoveries")
by_media = unique_index(media, "media")
by_alien = unique_index(aliens, "aliens")
by_source = unique_index(sources, "sources")

require(len(facts) >= 100, f"only {len(facts)} candidates; at least 100 required")
require(set(by_fact) == {f"D{i:03d}" for i in range(1, len(facts) + 1)}, "discovery IDs must be unique and consecutive from D001")
require(set(by_alien) == {f"A{i:03d}" for i in range(1, len(aliens) + 1)}, "alien IDs must be unique and consecutive from A001")
for package, name in ((documents, "discoveries"), (media_document, "episodes"), (alien_document, "aliens"), (source_document, "sources")):
    require(nonempty(package.get("schema_version")), f"{name}: missing schema version")
    require(package.get("research_as_of") == "2026-11-28", f"{name}: inconsistent research date")

for source in sources:
    sid = source.get("id", "?")
    for field in ("title", "source_type", "assessment"):
        require(nonempty(source.get(field)), f"{sid}: missing {field}")
    require(https_url(source.get("url")), f"{sid}: invalid HTTPS source URL")
    # A blanket access date was not recorded for every locator. Do not silently
    # turn the research cutoff into a per-source retrieval claim.
    require("accessed" not in source, f"{sid}: unsubstantiated per-source access date")
known_source_urls = {source.get("url") for source in sources if isinstance(source.get("url"), str)}
require("not a claim" in source_document.get("note", ""), "source register must explain the cutoff/access-date distinction")

for item in media:
    mid = item.get("id", "?")
    for field in ("title", "media_type", "numbering_system", "legal_access_note"):
        require(nonempty(item.get(field)), f"{mid}: missing {field}")
    access_url = item.get("legal_access_url")
    require(https_url(access_url) and access_url in known_source_urls, f"{mid}: invalid/unregistered access locator")
    metadata_urls = item.get("metadata_source_urls")
    require(isinstance(metadata_urls, list) and bool(metadata_urls), f"{mid}: no metadata source")
    if isinstance(metadata_urls, list):
        require(all(https_url(url) and url in known_source_urls for url in metadata_urls), f"{mid}: invalid/unregistered metadata source URL")
    season, number, code = item.get("season"), item.get("episode_number"), item.get("production_code")
    if season is not None:
        require(isinstance(season, int) and season > 0, f"{mid}: invalid season")
    if number is not None:
        require(isinstance(number, int) and number > 0, f"{mid}: invalid episode number")
    if code is not None:
        require(isinstance(code, str) and bool(re.fullmatch(r"\d{4}", code)), f"{mid}: invalid production code")
    if item.get("media_type") in {"feature film", "video game", "streaming event"}:
        require(season is None and number is None, f"{mid}: non-episode should not have TV numbering")
    if season is not None and number is None:
        require(nonempty(item.get("numbering_note")), f"{mid}: unresolved number needs an explanation")

for fact in facts:
    fid = fact.get("id", "?")
    for field in ("title", "category", "explanation", "evidence", "limitations"):
        require(nonempty(fact.get(field)), f"{fid}: missing {field}")
    require(fact.get("status") in STATUSES, f"{fid}: invalid status")
    require(fact.get("confidence") in {"HIGH", "MEDIUM", "LOW"}, f"{fid}: invalid confidence")
    ids = fact.get("media_ids")
    valid_media_ids = isinstance(ids, list) and bool(ids) and all(isinstance(mid, str) and mid in by_media for mid in ids)
    require(valid_media_ids, f"{fid}: missing/invalid media IDs")
    if valid_media_ids:
        first = by_media[ids[0]]
        require(fact.get("season") == first.get("season") and fact.get("episode") == first.get("episode_number"), f"{fid}: primary episode mismatch")
        require(fact.get("media_titles") == [by_media[mid]["title"] for mid in ids], f"{fid}: media-title mismatch")
    source_ids = fact.get("source_ids")
    valid_source_ids = isinstance(source_ids, list) and bool(source_ids) and all(isinstance(sid, str) and sid in by_source for sid in source_ids)
    require(valid_source_ids, f"{fid}: missing/invalid source IDs")
    if valid_source_ids:
        require(fact.get("source_urls") == [by_source[sid]["url"] for sid in source_ids], f"{fid}: source URL/ID mismatch")
    score = fact.get("interestingness")
    if not isinstance(score, dict):
        errors.append(f"{fid}: interestingness must be an object")
        score = {}
    require(isinstance(score.get("score_out_of_10"), int) and 1 <= score["score_out_of_10"] <= 10, f"{fid}: invalid interest score")
    require(nonempty(score.get("reason")), f"{fid}: missing interest rationale")
    footage = fact.get("suggested_footage")
    if not isinstance(footage, dict):
        errors.append(f"{fid}: suggested footage must be an object")
        footage = {}
    footage_url = footage.get("viewing_url")
    require(nonempty(footage.get("scene_locator")) and https_url(footage_url) and footage_url in known_source_urls, f"{fid}: missing/unregistered scene or access locator")
    require(nonempty(footage.get("link_scope")) and nonempty(footage.get("timecode_basis")), f"{fid}: missing footage caveats")
    # All source times in this research snapshot are unknown. Revise this
    # rule and document the inspected release if verified times are later added.
    require("verified_timecode" in footage and footage["verified_timecode"] is None, f"{fid}: source timecode must be explicit null until verified with an edition")
    selected = fact.get("selected_for_episode_001_segment")
    if selected is not None:
        require(isinstance(selected, int) and 1 <= selected <= 15, f"{fid}: invalid segment number")
        require(fact.get("status") != "UNVERIFIED", f"{fid}: unverified finding selected for the script")
        if fact.get("status") == "FALSE OR MISLEADING":
            require(fact.get("explanation", "").startswith(("FALSE:", "MISLEADING:")), f"{fid}: selected myth must state its correction")

counts = Counter(fact.get("status") for fact in facts)
require(documents.get("status_counts") == {status: counts.get(status, 0) for status in STATUSES}, "discovery status counts do not match records")
require(set(documents.get("status_definitions", {})) == set(STATUSES), "status definitions missing")
require(sum(1 for fact in facts if fact.get("best_25")) == 25, "best-25 flag count is not 25")
require({fact.get("selected_for_episode_001_segment") for fact in facts if fact.get("selected_for_episode_001_segment") is not None} == set(range(1, 16)), "selected records do not cover all 15 segments")

seen_alien_facts = set()
for alien in aliens:
    aid = alien.get("id", "?")
    fid, mid = alien.get("discovery_id"), alien.get("media_id")
    require(fid in by_fact and mid in by_media, f"{aid}: invalid discovery/media cross-reference")
    require(fid not in seen_alien_facts, f"{aid}: duplicate alien discovery reference")
    seen_alien_facts.add(fid)
    if fid in by_fact and mid in by_media:
        fact, item = by_fact[fid], by_media[mid]
        require(fact.get("category") == "Hidden Visitors" and fact.get("media_ids") == [mid], f"{aid}: not linked to its Visitor discovery")
        require(alien.get("verification_status") == fact.get("status") and alien.get("confidence") == fact.get("confidence"), f"{aid}: verification mismatch")
        require(alien.get("title") == item.get("title") and alien.get("season") == item.get("season") and alien.get("episode") == item.get("episode_number"), f"{aid}: episode metadata mismatch")
        require(alien.get("source_urls") == fact.get("source_urls"), f"{aid}: source URLs mismatch")
    for field in ("timestamp_basis", "scene_location", "appearance", "difficulty", "classification", "independent_verification", "screenshot_reference_rights", "screenshot_access_note", "rights_holder_screenshot_note", "limitations"):
        require(nonempty(alien.get(field)), f"{aid}: missing {field}")
    require("approx_timestamp_seconds" in alien and alien["approx_timestamp_seconds"] is None, f"{aid}: timestamp must be explicit null until verified with an edition")
    image = alien.get("screenshot_reference_url")
    require("screenshot_reference_url" in alien and (image is None or https_url(image)), f"{aid}: invalid/missing screenshot reference")
    official_image = alien.get("rights_holder_screenshot_page_url")
    require("rights_holder_screenshot_page_url" in alien and (official_image is None or (https_url(official_image) and official_image in alien.get("source_urls", []))), f"{aid}: invalid/unregistered rights-holder screenshot page")
    viewing = alien.get("legal_viewing_url")
    require(https_url(viewing) and viewing in known_source_urls, f"{aid}: invalid/unregistered viewing locator")
require(seen_alien_facts == {f["id"] for f in facts if f.get("category") == "Hidden Visitors"}, "Visitor discoveries and alien records differ")
alien_counts = Counter(alien.get("verification_status") for alien in aliens)
require(alien_document.get("status_counts") == {status: alien_counts.get(status, 0) for status in STATUSES}, "alien status counts do not match records")
require({"television episode", "television special", "feature film", "video game", "streaming event"} <= {x.get("media_type") for x in media}, "media coverage is incomplete")

outline_path = ROOT / "production/episode-001-video-outline.md"
outline = outline_path.read_text(encoding="utf-8") if outline_path.exists() else ""
segments = re.findall(r"^## (.+?) — (\d\d:\d\d)–(\d\d:\d\d)\n(.*?)(?=^## |\Z)", outline, re.MULTILINE | re.DOTALL)
require(len(segments) == 17, f"outline has {len(segments)} timed sections, expected hook + 15 + closing")
require([int(match.group(1)) for title, *_ in segments if (match := re.match(r"(\d+)\. ", title))] == list(range(1, 16)), "outline must contain numbered beats 1–15")


def seconds(stamp):
    minute, second = map(int, stamp.split(":"))
    require(second < 60, f"invalid time {stamp}")
    return minute * 60 + second


def referenced_discoveries(text):
    """Expand explicit ranges such as D058–D060, not just their endpoints."""
    found = set()
    for match in re.finditer(r"\b(D\d{3})(?:\s*[–-]\s*(D\d{3}))?\b", text):
        first = int(match.group(1)[1:])
        last = int(match.group(2)[1:]) if match.group(2) else first
        if first > last or last - first > 50:
            errors.append(f"invalid discovery range: {match.group(0)}")
            continue
        found.update(f"D{number:03d}" for number in range(first, last + 1))
    return found


# These are review markers for the four selected myth corrections, not an
# automated proof of factual accuracy. Update them when the narration changes.
myth_corrections = {
    "D058": r"no,\s+there is not an alien hidden in every",
    "D066": r"female pet pig[—-]not\s+Kyle[’']s elephant",
    "D073": r"not a present-day death count",
    "D080": r"Cartman arranged.*Farmer Denkins shot",
}

previous = 0
word_total = 0
rates = []
for index, (title, start, end, body) in enumerate(segments):
    start_seconds, end_seconds = seconds(start), seconds(end)
    require(start_seconds == previous, f"timeline gap/overlap before {title}")
    require(end_seconds > start_seconds, f"nonpositive duration: {title}")
    duration = end_seconds - start_seconds
    if index == 0:
        require(15 <= duration <= 20, f"hook is {duration}s, expected 15–20s")
    previous = end_seconds
    blocks = re.findall(r"<!-- narration:start -->(.*?)<!-- narration:end -->", body, re.DOTALL)
    require(len(blocks) == 1 and nonempty(blocks[0] if blocks else None), f"{title}: missing/duplicate narration")
    if blocks and duration > 0:
        words = len(re.findall(r"\b[\w’'-]+\b", blocks[0]))
        word_total += words
        rates.append(words * 60 / duration)
        require(90 <= rates[-1] <= 180, f"{title}: implausible narration pace {rates[-1]:.1f} wpm")
    numbered = re.match(r"(\d+)\. ", title)
    if numbered:
        beat = int(numbered.group(1))
        expected = {fact["id"] for fact in facts if fact.get("selected_for_episode_001_segment") == beat}
        referenced = referenced_discoveries(body)
        require(referenced == expected, f"{title}: discovery IDs differ from selected records")
        require("**Edit:**" in body and re.search(r"\*\*Sources?:\*\*", body) and "https://" in body, f"{title}: needs an edit instruction and source link")
        for fid in referenced:
            if fid in by_fact and by_fact[fid].get("status") == "FALSE OR MISLEADING":
                pattern = myth_corrections.get(fid)
                require(bool(pattern) and bool(blocks) and bool(re.search(pattern, blocks[0], re.IGNORECASE | re.DOTALL)), f"{title}: myth {fid} must appear as a reviewed correction")
        for aid in re.findall(r"\bA\d{3}\b", body):
            require(aid in by_alien and by_alien[aid].get("discovery_id") in referenced, f"{title}: Visitor ID {aid} does not match its discovery")
require(7 * 60 <= previous <= 10 * 60, f"timeline is {previous}s, outside 7–10 minutes")
require(1000 <= word_total <= 1300, f"outline has {word_total} narrated words, outside planning budget")
for fid in referenced_discoveries(outline):
    require(fid in by_fact and by_fact[fid].get("status") != "UNVERIFIED", f"outline references an invalid/unverified discovery: {fid}")

# Check local Markdown links, not remote availability or semantic correctness.
for path in [ROOT / "README.md", *sorted((ROOT / "research").glob("*.md")), *sorted((ROOT / "production").glob("*.md"))]:
    text = path.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^\s)]+)", text):
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        relative = unquote(target.split("#", 1)[0].split("?", 1)[0])
        if relative:
            require((path.parent / relative).exists(), f"{path.relative_to(ROOT)}: broken local link {target}")

# The original research snapshot was text-only. The older master has original
# assets; the newer web review explicitly includes third-party, uncleared stills.
# Allow only paths listed in the still manifest (with hashes and rights status),
# plus the derived web poster and bundled licensed font. This checks the register,
# not authenticity, legal permission or source-episode playback.
episode_dir = ROOT / "production/episode-001"
registered_stills = set()
still_manifest = load("production/episode-001/review-stills/stills.json")
still_assets = still_manifest.get("assets")
require(isinstance(still_assets, dict) and bool(still_assets), "missing web review still register")
if isinstance(still_assets, dict):
    for name, item in still_assets.items():
        if not isinstance(item, dict) or not isinstance(item.get("path"), str):
            errors.append(f"{name}: malformed still entry")
            continue
        path = (ROOT / item["path"]).resolve()
        valid_path = path.is_relative_to((episode_dir / "review-stills").resolve()) and path.suffix.lower() in {".png", ".jpg", ".jpeg"} and path.is_file()
        require(valid_path, f"{name}: invalid still path")
        if valid_path:
            registered_stills.add(path)
            require(hashlib.sha256(path.read_bytes()).hexdigest() == item.get("sha256"), f"{name}: still hash mismatch")
        require(item.get("rights") == "NOT CLEARED" and https_url(item.get("source_page")) and nonempty(item.get("scope")), f"{name}: missing still source/scope/uncleared status")
root_production_text = {"episode-001-voiceover.txt", "episode-001-footage-list.csv"}
for directory in ("data", "research", "production"):
    for path in (ROOT / directory).rglob("*"):
        if not path.is_file():
            continue
        allowed = path.suffix in {".json", ".md"}
        if path.parent == ROOT / "production" and path.name in root_production_text:
            allowed = True
        if episode_dir in path.parents:
            relative = path.relative_to(episode_dir).as_posix()
            allowed = allowed or path.suffix in {".txt", ".csv", ".srt"}
            allowed = allowed or relative in {"graphics/thumbnail.png", "publishing/thumbnail.png", "audio/narration.mp3", "audio/underscore-and-cues.mp3", "export/episode-001-review-cut.mp4", "graphics/web-review-poster.jpg", "graphics/fonts/DejaVuSans-Bold.ttf"}
            allowed = allowed or bool(re.fullmatch(r"graphics/cards/(?:hook|outro|\d{2})-[123]\.png", relative))
            allowed = allowed or path.resolve() in registered_stills
        require(allowed, f"unexpected non-text/media file: {path.relative_to(ROOT)}")

if errors:
    print("VALIDATION FAILED:")
    for message in errors:
        print(f"- {message}")
    sys.exit(1)
print(f"OK: {len(facts)} discoveries, {len(aliens)} Visitor leads, {len(media)} media records, {len(sources)} sources.")
print("Discovery status counts:", ", ".join(f"{status}={counts.get(status, 0)}" for status in STATUSES))
print("Visitor status counts:", ", ".join(f"{status}={alien_counts.get(status, 0)}" for status in STATUSES))
print(f"Outline: 15 beats, {previous // 60}:{previous % 60:02d} target, {word_total} narrated words; {min(rates):.0f}–{max(rates):.0f} words/minute per section.")
print("All source timecodes are null; local links checked. External availability, factual accuracy and rights were not automatically verified.")
