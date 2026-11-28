#!/usr/bin/env python3
"""Timeline, visual and audio helpers for the Episode 001 web review recut.

The old original-graphics master is deliberately left intact. This module
conforms a separate, faster review cut from its sample-timed narration and an
explicitly unlicensed reference-still register. It does not establish that a
source episode was played, a source timecode was checked, or media was cleared.
"""
from __future__ import annotations

import bisect
import hashlib
import json
import math
import textwrap
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EPISODE = ROOT / "production/episode-001"
STILLS_DIR = EPISODE / "review-stills"
FONT = EPISODE / "graphics/fonts/DejaVuSans-Bold.ttf"


def load_recut(timing: dict) -> tuple[dict, dict]:
    config = json.loads((EPISODE / "editing/web-recut.json").read_text(encoding="utf-8"))
    stills = json.loads((STILLS_DIR / "stills.json").read_text(encoding="utf-8"))["assets"]
    if not 1 <= config["speed"] <= 1.2 or not 0 <= config["section_gap_seconds"] <= 1:
        raise ValueError("Unsafe recut speed or section gap")
    if not 1 <= config["max_shot_seconds"] <= 4:
        raise ValueError("Invalid max shot duration")
    indices = [cue["index"] for cue in timing["cues"]]
    if indices != list(range(len(indices))):
        raise ValueError("Original cues are not contiguous")
    removed = config["removed_cues"]
    if len(removed) != len(set(removed)) or any(i not in indices for i in removed):
        raise ValueError("Invalid removed-cue list")
    events = config["visuals"]
    event_indices = [event["cue"] for event in events]
    if not events or event_indices[0] != 0 or event_indices != sorted(set(event_indices)):
        raise ValueError("Visual events must start at cue zero and be strictly ordered")
    if any(i not in indices or i in removed for i in event_indices):
        raise ValueError("A visual event refers to an absent cue")
    for event in events:
        if not event["title"].strip():
            raise ValueError("Visual event needs a title")
        for asset in event["assets"]:
            if asset not in stills:
                raise ValueError(f"Unknown still: {asset}")
    for name, asset in stills.items():
        path = (ROOT / asset["path"]).resolve()
        if not path.is_relative_to(STILLS_DIR.resolve()) or not path.is_file():
            raise ValueError(f"Missing or unexpected still: {name}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != asset["sha256"]:
            raise ValueError(f"Still hash mismatch: {name}")
        if asset["rights"] != "NOT CLEARED" or not asset["source_page"].startswith("https://"):
            raise ValueError(f"Missing still provenance or clearance status: {name}")
    if not FONT.is_file():
        raise ValueError("Bundled, licensed DejaVu font is missing")
    return config, stills


def conform(timing: dict, video: dict, config: dict) -> dict:
    """Create a cut list and map original sample positions to the web timeline.

    Each retained run is cut at phrase boundaries. A short section pause is
    inserted at the three edit joins, then the whole take is time-stretched.
    Caption/shot/chapter positions are scaled by exactly the same factor.
    """
    rate = timing["sample_rate"]
    speed = config["speed"]
    pause = config["section_gap_seconds"]
    original = timing["cues"]
    removed = set(config["removed_cues"])
    kept = [cue for cue in original if cue["index"] not in removed]
    if not kept or kept[0]["index"] != 0 or kept[-1]["index"] != len(original) - 1:
        raise ValueError("A recut must preserve the beginning and end")
    groups: list[list[dict]] = []
    for cue in kept:
        if not groups or cue["index"] != groups[-1][-1]["index"] + 1:
            groups.append([])
        groups[-1].append(cue)
    raw_offset = 0.0
    runs = []
    cues = []
    for n, group in enumerate(groups):
        start = group[0]["start_sample"] / rate
        end = (group[-1]["end_sample"] / rate if n < len(groups) - 1 else timing["duration_samples"] / rate)
        if end <= start:
            raise ValueError("Empty audio run")
        gap = pause if n < len(groups) - 1 else 0.0
        runs.append({"start": start, "end": end, "pause": gap})
        for cue in group:
            begin = (raw_offset + cue["start_sample"] / rate - start) / speed
            finish = (raw_offset + cue["end_sample"] / rate - start) / speed
            cues.append({**cue, "start": begin, "end": finish})
        raw_offset += end - start + gap
    duration = raw_offset / speed
    if any(a["end"] > b["start"] for a, b in zip(cues, cues[1:])):
        raise ValueError("Conformed captions overlap")
    section_starts = {}
    for cue in cues:
        section_starts.setdefault(cue["section"], cue["start"])
    sections = timing["sections"]
    if len(sections) != len(video["chapters"]) or any(sec["id"] not in section_starts for sec in sections):
        raise ValueError("A chapter lost all its narration")
    chapters = [
        {"start_seconds": section_starts[sec["id"]], "label": chapter["label"]}
        for sec, chapter in zip(sections, video["chapters"])
    ]
    events = config["visuals"]
    event_indices = [event["cue"] for event in events]
    shots = []
    for n, cue in enumerate(cues):
        start = cue["start"]
        end = cues[n + 1]["start"] if n + 1 < len(cues) else duration
        event = events[bisect.bisect_right(event_indices, cue["index"]) - 1]
        count = max(1, math.ceil((end - start) / config["max_shot_seconds"]))
        for part in range(count):
            a = start + (end - start) * part / count
            b = start + (end - start) * (part + 1) / count
            # Cycle within the same topical event; every listed image is context
            # for that portion of the script, never a randomly selected frame.
            assets = event["assets"]
            asset = assets[(cue["index"] + part) % len(assets)] if assets else None
            shots.append({"start": a, "end": b, "section": cue["section"],
                          "cue": cue["index"], "title": event["title"],
                          "note": event.get("note", ""), "asset": asset,
                          "variant": len(shots) % 3})
    if not shots or abs(shots[0]["start"]) > 1e-7 or abs(shots[-1]["end"] - duration) > 1e-7:
        raise ValueError("Visual schedule doesn't cover the recut")
    return {"runs": runs, "cues": cues, "chapters": chapters, "duration": duration, "shots": shots}


def clock(seconds: float, separator: str = ",") -> str:
    ms = round(seconds * 1000)
    hours, ms = divmod(ms, 3600000)
    minutes, ms = divmod(ms, 60000)
    seconds, ms = divmod(ms, 1000)
    return f"{hours:02}:{minutes:02}:{seconds:02}{separator}{ms:03}"


def captions(timeline: dict) -> str:
    parts = []
    for number, cue in enumerate(timeline["cues"], 1):
        lines = textwrap.wrap(cue["text"], width=48, break_long_words=False, break_on_hyphens=False)
        if len(lines) > 2:
            raise ValueError(f"Caption too long: {cue['text']}")
        parts.append(f"{number}\n{clock(cue['start'])} --> {clock(cue['end'])}\n" + "\n".join(lines))
    return "\n\n".join(parts) + "\n"


def spoken_text(timeline: dict) -> str:
    sections: list[list[str]] = []
    last = None
    for cue in timeline["cues"]:
        if cue["section"] != last:
            sections.append([])
            last = cue["section"]
        sections[-1].append(cue["text"])
    return "\n\n".join(" ".join(section) for section in sections) + "\n"


def image_credits(stills: dict) -> str:
    lines = [
        "# Episode 001 — reference stills, review only", "",
        "These are third-party South Park images found on the linked public pages. "
        "They are used in this review cut as episode context or to discuss the cited detail, "
        "not as proof of an authenticated release or timecode. The underlying show imagery "
        "belongs to its respective rights holders; the listed pages are discovery sources, "
        "not necessarily owners or licensors. No image has been cleared. Public accessibility "
        "does not grant reuse rights. Obtain permissions or a case-specific legal review "
        "before further distribution or publication; replace/remove anything that cannot be cleared.", "",
        "The stills are not moving clips and have no episode audio. "
        "The source episode releases were not independently played. "
        "Some images are photographs of screens or single frames extracted from GIF references; "
        "the frame or edition must not be presented as authenticated.", "",
        "| Asset | On-screen context | Scope / limitation | Discovery page | SHA-256 |",
        "|---|---|---|---|---|",
    ]
    for name, item in stills.items():
        lines.append(f"| `{name}` | {item['label']} | {item['scope']} | {item['source_page']} | `{item['sha256']}` |")
    return "\n".join(lines) + "\n"


def _font(size: int):
    from PIL import ImageFont
    return ImageFont.truetype(str(FONT), size)


def _fit_text(draw, text: str, max_width: int, size: int, min_size: int = 29):
    font = _font(size)
    while draw.textbbox((0, 0), text, font=font, stroke_width=0)[2] > max_width and size > min_size:
        size -= 2
        font = _font(size)
    return font


def _layout_title(draw, title: str, max_width: int, size: int):
    """Fit each title part, wrapping long phrases before they cross the image."""
    result = []
    for index, text in enumerate(part.strip() for part in title.split("/") if part.strip()):
        font = _fit_text(draw, text, max_width, size, 28)
        if draw.textbbox((0, 0), text, font=font)[2] <= max_width:
            result.append((text, font, index))
            continue
        # For long side-panel lines, use a readable size and wrap whole words.
        # Preserve the part index so continuation lines keep the correct colour.
        wrap_font = _font(32)
        lines, current = [], ""
        for word in text.split():
            candidate = f"{current} {word}".strip()
            if current and draw.textbbox((0, 0), candidate, font=wrap_font)[2] > max_width:
                lines.append(current)
                current = word
            else:
                current = candidate
        if current:
            lines.append(current)
        for line in lines:
            font = _fit_text(draw, line, max_width, 32, 20)
            if draw.textbbox((0, 0), line, font=font)[2] > max_width:
                raise ValueError(f"Title word does not fit: {line}")
            result.append((line, font, index))
    return result


def _picture(asset: dict, size: tuple[int, int], variant: int = 0, highlight: bool = False):
    from PIL import Image, ImageDraw, ImageEnhance, ImageOps
    image = Image.open(ROOT / asset["path"]).convert("RGB")
    # Editorial rings are added to the two reference screenshots only when the
    # narrator is discussing the visible detail; they do not authenticate a release.
    if highlight:
        marker = (502, 104, 563, 184) if asset["path"].endswith("lab.png") else (269, 153, 332, 235)
        ImageDraw.Draw(image).ellipse(marker, outline=(255, 198, 75), width=4)
    if "crop" in asset:
        image = image.crop(tuple(asset["crop"]))
    # Cropping is an editorial reframing of the reference, not a source-timecode
    # verification. Zoom less on the visual clue images so their detail remains.
    zoom = 1.0 if asset["path"].endswith(("lab.png", "limo.png", "spooky.jpg")) else (1.0 + 0.045 * (variant % 3))
    w, h = size
    image = ImageOps.fit(image, (round(w * zoom), round(h * zoom)), method=Image.Resampling.LANCZOS,
                         centering=(0.50 + 0.05 * ((variant % 3) - 1), 0.48))
    if zoom > 1:
        x, y = (image.width - w) // 2, (image.height - h) // 2
        image = image.crop((x, y, x + w, y + h))
    if asset["path"].endswith("limo.png"):
        image = ImageEnhance.Brightness(image).enhance(1.18)
    return image


def draw_shot(shot: dict, stills: dict, progress: float):
    """Compose one 1280x720 editorial frame; FFmpeg adds motion between cuts."""
    from PIL import Image, ImageDraw
    W, H = 1280, 720
    accent = (255, 198, 75)
    navy = (11, 17, 28)
    asset = stills.get(shot["asset"]) if shot["asset"] else None
    variant = shot["variant"]
    highlight = (shot.get("asset") == "lab" and shot.get("cue") in (5, 6, 7, 8)) or (
        shot.get("asset") == "limo" and shot.get("cue") in (11, 13, 14))
    image = Image.new("RGB", (W, H), navy)
    if asset and variant != 1:
        image.paste(_picture(asset, (W, H), variant, highlight), (0, 0))
        # Composite these as separate gradients so their alphas add smoothly;
        # replacing the first layer below y=440 would create a visible seam.
        shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shade)
        for x in range(W):
            alpha = max(0, int(185 * (1 - x / 820)))
            if alpha:
                sd.line((x, 0, x, H), fill=(5, 10, 16, alpha))
        image = Image.alpha_composite(image.convert("RGBA"), shade)
        shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shade)
        for y in range(440, H):
            alpha = int(160 * ((y - 440) / (H - 440)) ** 1.4)
            sd.line((0, y, W, y), fill=(5, 10, 16, alpha))
        image = Image.alpha_composite(image, shade).convert("RGB")
        # Keep the headline above the bottom-caption safe area.
        text_x, text_y, max_width = 76, 322, 1060
    elif asset:
        # One alternate layout creates a strong visual change without pretending
        # that a still is moving footage. The scene remains the dominant element.
        draw = ImageDraw.Draw(image)
        draw.rectangle((390, 31, 1250, 602), fill=(255, 198, 75))
        image.paste(_picture(asset, (844, 555), variant, highlight), (398, 39))
        draw = ImageDraw.Draw(image)
        draw.rectangle((0, 0, 386, H), fill=(10, 19, 30))
        draw.rectangle((0, 0, 14, H), fill=accent)
        text_x, text_y, max_width = 76, 308, 302
    else:
        draw = ImageDraw.Draw(image)
        for i in range(9):
            x = 820 + 48 * i
            draw.line((x, -80, x - 290, 760), fill=(24 + i * 2, 36 + i * 2, 48 + i * 2), width=18)
        draw.ellipse((720, 105, 1110, 495), outline=(52, 71, 78), width=5)
        draw.ellipse((770, 155, 1060, 445), outline=(52, 71, 78), width=4)
        text_x, text_y, max_width = 76, 342, 1030
    draw = ImageDraw.Draw(image)
    section = shot["section"]
    tag = "THE SOUTH PARK FILES" if section in ("hook", "outro") else f"SECRET {int(section):02} / 15"
    tag_font = _font(20)
    tag_width = draw.textbbox((0, 0), tag, font=tag_font)[2]
    draw.rounded_rectangle((72, 42, 102 + tag_width, 81), radius=5, fill=accent)
    draw.text((87, 50), tag, font=tag_font, fill=(11, 17, 28))
    review = "REVIEW COPY · RIGHTS NOT CLEARED"
    review_font = _font(15)
    review_width = draw.textbbox((0, 0), review, font=review_font)[2]
    draw.rounded_rectangle((W - review_width - 74, 37, W - 40, 75), radius=4, fill=(10, 18, 26))
    draw.text((W - review_width - 57, 48), review, font=review_font, fill=(242, 242, 237))
    title_lines = _layout_title(draw, shot["title"], max_width, 72 if variant != 1 else 56)
    line_y = text_y
    for text, font, part in title_lines:
        draw.text((text_x, line_y), text, font=font, fill=(255, 255, 248) if part == 0 else accent,
                  stroke_width=3, stroke_fill=(4, 8, 13))
        line_y += max(54, font.size + 5)
    if line_y > 525:
        raise ValueError(f"Title enters the bottom-caption safe area: {shot['title']}")
    label = asset["label"] if asset else "ORIGINAL EDITORIAL GRAPHIC"
    label_font = _fit_text(draw, label, 1120, 19, 13)
    # Source and context stay near the top, away from native captions and controls.
    draw.rounded_rectangle((70, 98, min(1235, 95 + int(draw.textlength(label, font=label_font))), 131), radius=3, fill=(8, 15, 23))
    draw.text((80, 104), label, font=label_font, fill=(248, 248, 242))
    note = shot.get("note", "")
    if highlight:
        note = (note + " · " if note else "") + "EDITORIAL HIGHLIGHT"
    if note:
        f = _fit_text(draw, note, 1110, 15, 11)
        draw.text((80, 138), note, font=f, fill=(255, 255, 255), stroke_width=2, stroke_fill=(5, 10, 16))
    draw.rectangle((0, 711, W, 719), fill=(22, 29, 38))
    draw.rectangle((0, 711, int(max(0.0, min(1.0, progress)) * W), 719), fill=accent)
    return image


def create_poster(stills: dict, path: Path) -> None:
    from PIL import ImageDraw
    shot = {"asset": "spooky", "variant": 0, "section": "hook",
            "title": "15 SOUTH PARK / SECRETS", "note": "STILLS-AND-MOTION REVIEW CUT"}
    image = draw_shot(shot, stills, 0)
    draw = ImageDraw.Draw(image)
    draw.text((79, 264), "THE DETAILS YOU MISSED", font=_font(25), fill=(255, 255, 245),
              stroke_width=2, stroke_fill=(4, 8, 13))
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, quality=92, optimize=True)


def write_rhythm(path: Path, duration: float) -> None:
    """Write an original low-level electronic beat; no imported show sounds."""
    import numpy as np
    sample_rate = 24000
    total = math.ceil(duration * sample_rate)
    beat = 60.0 / 112.0
    rng = np.random.default_rng(1001)
    with wave.open(str(path), "wb") as output:
        output.setnchannels(1)
        output.setsampwidth(2)
        output.setframerate(sample_rate)
        for start in range(0, total, sample_rate):
            n = min(sample_rate, total - start)
            t = (start + np.arange(n, dtype=np.float64)) / sample_rate
            phase = np.mod(t, beat)
            number = np.floor(t / beat).astype(np.int64)
            # Short pitch-dropping kick, backbeat and eighth-note hats. Modest
            # amplitudes keep the spoken narration well in the foreground.
            kick = 0.045 * np.sin(2 * np.pi * (48 * phase + 3.0 * (1 - np.exp(-phase * 20)))) * np.exp(-phase * 19)
            backbeat = ((number % 4 == 1) | (number % 4 == 3))
            noise = rng.standard_normal(n)
            snare = 0.010 * noise * np.exp(-phase * 27) * backbeat
            eighth = np.mod(t, beat / 2)
            hats = 0.0045 * noise * np.exp(-eighth * 65)
            bass_freq = np.choose((np.floor(t / (beat * 8)).astype(np.int64)) % 4, [55.0, 65.406, 49.0, 58.27])
            bass = 0.010 * np.sin(2 * np.pi * bass_freq * t) * np.exp(-phase * 3.5)
            fade = np.minimum(1.0, np.minimum(t / 0.6, (duration - t) / 0.8))
            audio = np.clip((kick + snare + hats + bass) * np.maximum(fade, 0), -0.95, 0.95)
            output.writeframesraw((audio * 32767).astype("<i2").tobytes())
