#!/usr/bin/env python3
"""Build the Episode 001 static review site from the committed production assets.

The web video is a separate 720p transcode of the committed MP3 tracks and
original graphic cards. It is not the original 1080p review master. Captions
are a selectable WebVTT track rather than burned into this web transcode.
No episode footage or model download is needed.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EPISODE = ROOT / "production/episode-001"
OUTPUT = ROOT / "site-build"
VIDEO_NAME = "episode-001-web-review.mp4"


def ffmpeg_binary() -> str:
    if os.environ.get("FFMPEG_BINARY"):
        return os.environ["FFMPEG_BINARY"]
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        binary = shutil.which("ffmpeg")
        if binary:
            return binary
        raise SystemExit("FFmpeg is missing. Use scripts/build_review_site.sh or set FFMPEG_BINARY.")


def load_inputs() -> tuple[dict, list[dict], dict]:
    timing = json.loads((EPISODE / "audio/timing.json").read_text(encoding="utf-8"))
    shots = json.loads((EPISODE / "editing/shot-manifest.json").read_text(encoding="utf-8"))
    video = json.loads((ROOT / "data/episode-001-video.json").read_text(encoding="utf-8"))
    rate = timing["sample_rate"]
    if not shots or rate <= 0 or timing["duration_samples"] <= 0:
        raise ValueError("The shot or timing manifest is empty or invalid")
    expected = 0
    for shot in shots:
        if shot["start_sample"] != expected or shot["end_sample"] <= expected:
            raise ValueError("Shot manifest has a gap, overlap or empty shot")
        image = (ROOT / shot["image"]).resolve()
        if not image.is_relative_to((EPISODE / "graphics/cards").resolve()) or not image.is_file():
            raise ValueError(f"Missing or unexpected shot image: {image}")
        expected = shot["end_sample"]
    if expected != timing["duration_samples"]:
        raise ValueError("Shot manifest does not cover the narration timeline")
    for filename in ("narration.mp3", "underscore-and-cues.mp3"):
        if not (EPISODE / "audio" / filename).is_file():
            raise ValueError(f"Missing audio track: {filename}")
    chapters = video["chapters"]
    if not chapters or chapters[0]["start_seconds"] != 0:
        raise ValueError("The chapter list must start at zero")
    if any(not 0 <= item["start_seconds"] < timing["duration_samples"] / rate for item in chapters):
        raise ValueError("Chapter lies outside the timeline")
    if any(a["start_seconds"] >= b["start_seconds"] for a, b in zip(chapters, chapters[1:])):
        raise ValueError("Chapters must be strictly ordered")
    return timing, shots, video


def webvtt(srt: str) -> str:
    """Convert the package's simple phrase-level SRT cues to valid WebVTT."""
    text = re.sub(r"(\d{2}:\d{2}:\d{2}),(\d{3})", r"\1.\2", srt.strip())
    return "WEBVTT\n\n" + text + "\n"


def chapter_markup(chapters: list[dict]) -> str:
    rows = []
    for index, chapter in enumerate(chapters):
        seconds = chapter["start_seconds"]
        minutes, seconds_whole = divmod(int(seconds), 60)
        time = f"{minutes:02}:{seconds_whole:02}"
        title = chapter["label"]
        if re.match(r"^\d{2} ", title):
            title = title[3:]
        badge = "IN" if index == 0 else "OUT" if index == len(chapters) - 1 else f"{index:02}"
        rows.append(
            f'<li><a class="chapter" href="media/{VIDEO_NAME}#t={seconds:.3f}" '
            f'data-start="{seconds:.3f}"><span class="chapter-number">{badge}</span>'
            f'<span class="chapter-title">{html.escape(title)}</span>'
            f'<span class="chapter-time">{time}</span></a></li>'
        )
    return "\n".join(rows)


def prepare_site(video: dict) -> None:
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    shutil.copytree(ROOT / "web", OUTPUT)
    media = OUTPUT / "media"
    docs = OUTPUT / "docs"
    media.mkdir()
    docs.mkdir()
    shutil.copy2(EPISODE / "graphics/thumbnail.png", media / "poster.png")
    srt = (EPISODE / "captions/captions.srt").read_text(encoding="utf-8")
    (media / "captions.srt").write_text(srt, encoding="utf-8")
    (media / "captions.vtt").write_text(webvtt(srt), encoding="utf-8")
    shutil.copy2(EPISODE / "research/sources.md", docs / "sources.md")
    shutil.copy2(EPISODE / "script/voiceover.txt", docs / "voiceover.txt")
    shutil.copy2(EPISODE / "editing/qc-report.md", docs / "original-qc-report.md")
    index = OUTPUT / "index.html"
    page = index.read_text(encoding="utf-8")
    marker = "<!-- CHAPTERS -->"
    if page.count(marker) != 1:
        raise ValueError("The web page must contain exactly one chapter marker")
    index.write_text(page.replace(marker, chapter_markup(video["chapters"])), encoding="utf-8")


def render_video(output: Path, timing: dict, shots: list[dict], duration: float) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    rate = timing["sample_rate"]
    with tempfile.TemporaryDirectory(prefix="lin4cre-web-") as temp:
        concat = Path(temp) / "cards.ffconcat"
        lines = ["ffconcat version 1.0"]
        for shot in shots:
            path = str((ROOT / shot["image"]).resolve()).replace("'", "'\\''")
            lines += [f"file '{path}'", "option framerate 30", f'duration {(shot["end_sample"] - shot["start_sample"]) / rate:.9f}']
        lines += [f"file '{path}'", "option framerate 30"]
        concat.write_text("\n".join(lines) + "\n", encoding="utf-8")
        # The narration MP3 has already been filtered/normalized in the package.
        # The web render mixes it with the committed, original underscore. It
        # intentionally does not claim to be byte-identical to the WAV-based master.
        audio = "[1:a][2:a]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.89:attack=5:release=50[mix]"
        visual = (
            "scale=1280:720:flags=lanczos,fps=30,"
            "zoompan=z='1.02+0.018*sin(on/260)':"
            "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=30,format=yuv420p"
        )
        cmd = [
            ffmpeg_binary(), "-hide_banner", "-loglevel", "warning", "-y",
            "-f", "concat", "-safe", "0", "-i", str(concat),
            "-i", str(EPISODE / "audio/narration.mp3"),
            "-i", str(EPISODE / "audio/underscore-and-cues.mp3"),
            "-filter_complex", audio, "-vf", visual, "-map", "0:v:0", "-map", "[mix]",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "27", "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
            "-metadata", "title=LIN4CRE Episode 001 - 720p Web Review",
            "-movflags", "+faststart", "-t", f"{duration:.3f}", str(output),
        ]
        print("Rendering web review:", " ".join(cmd), flush=True)
        subprocess.run(cmd, check=True)
    print(f"Wrote {output.relative_to(ROOT)} ({output.stat().st_size:,} bytes)", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample-seconds", type=float, help="Render a short local smoke test instead of the full site")
    args = parser.parse_args()
    timing, shots, video = load_inputs()
    full_duration = timing["duration_samples"] / timing["sample_rate"]
    if args.sample_seconds is not None:
        if not 0 < args.sample_seconds <= full_duration:
            parser.error("--sample-seconds must be positive and within the episode")
        render_video(ROOT / ".cache/episode-001-web-sample.mp4", timing, shots, args.sample_seconds)
    else:
        prepare_site(video)
        render_video(OUTPUT / "media" / VIDEO_NAME, timing, shots, full_duration)


if __name__ == "__main__":
    main()
