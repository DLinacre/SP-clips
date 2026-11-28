#!/usr/bin/env python3
"""Build the Episode 001 720p screening site and faster stills-and-motion recut.

The web cut is separate from the original 1080p, original-graphics master.
It uses committed, UNCLEARED third-party reference stills, selected phrase edits,
1.12x time-stretched synthetic narration, original music/SFX and selectable
captions. No source-episode audio or moving clips are included. It is a review,
not a rights-cleared or independently verified publication master.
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

import review_recut as recut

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
    """Validate the untouched original timeline before conforming the new cut."""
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


def prepare_site(timeline: dict, stills: dict) -> None:
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    shutil.copytree(ROOT / "web", OUTPUT)
    media = OUTPUT / "media"
    docs = OUTPUT / "docs"
    media.mkdir()
    docs.mkdir()
    shutil.copy2(EPISODE / "graphics/web-review-poster.jpg", media / "poster.jpg")
    srt = recut.captions(timeline)
    (media / "captions.srt").write_text(srt, encoding="utf-8")
    (media / "captions.vtt").write_text(webvtt(srt), encoding="utf-8")
    shutil.copy2(EPISODE / "research/sources.md", docs / "sources.md")
    (docs / "voiceover.txt").write_text(recut.spoken_text(timeline), encoding="utf-8")
    (docs / "image-credits.md").write_text(recut.image_credits(stills), encoding="utf-8")
    shutil.copy2(EPISODE / "editing/web-review-qc.md", docs / "review-qc.md")
    index = OUTPUT / "index.html"
    page = index.read_text(encoding="utf-8")
    if page.count("<!-- CHAPTERS -->") != 1 or page.count("<!-- RUNTIME -->") != 1:
        raise ValueError("The web page must contain exactly one chapter and runtime marker")
    seconds = round(timeline["duration"])
    minutes, seconds = divmod(seconds, 60)
    page = page.replace("<!-- CHAPTERS -->", chapter_markup(timeline["chapters"]))
    page = page.replace("<!-- RUNTIME -->", f"{minutes:02}:{seconds:02}")
    index.write_text(page, encoding="utf-8")


def audio_filters(runs: list[dict], speed: float) -> str:
    filters = []
    for stream, name in ((1, "v"), (2, "b")):
        outputs = []
        for i, run in enumerate(runs):
            out = f"{name}{i}"
            # Input MP3s use 48 kHz; times come from the original 24 kHz
            # sample-derived cue manifest. apad inserts a clean edit pause.
            pause = f",apad=pad_dur={run['pause']:.6f}" if run["pause"] else ""
            filters.append(f"[{stream}:a]atrim=start={run['start']:.9f}:end={run['end']:.9f},asetpts=PTS-STARTPTS{pause}[{out}]")
            outputs.append(f"[{out}]")
        filters.append("".join(outputs) + f"concat=n={len(runs)}:v=0:a=1,atempo={speed:.4f}[{name}]")
    # Bring the new beat forward enough to be heard beneath the narration;
    # the final limiter still leaves headroom for transient peaks.
    filters.append("[3:a]volume=3.0[beat]")
    filters.append("[v][b][beat]amix=inputs=3:duration=longest:dropout_transition=0:normalize=0,"
                   "alimiter=limit=0.89:attack=5:release=50[mix]")
    return ";".join(filters)


def render_video(output: Path, timeline: dict, config: dict, stills: dict, duration: float) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="lin4cre-recut-") as temp:
        directory = Path(temp)
        concat = directory / "shots.ffconcat"
        lines = ["ffconcat version 1.0"]
        last_path = None
        count = 0
        for shot in timeline["shots"]:
            if shot["start"] >= duration:
                break
            path = directory / f"shot-{count:04}.jpg"
            recut.draw_shot(shot, stills, shot["start"] / timeline["duration"]).save(path, quality=90, subsampling=0)
            last_path = path
            escaped = str(path).replace("'", "'\\''")
            seconds = min(shot["end"], duration) - shot["start"]
            lines += [f"file '{escaped}'", "option framerate 30", f"duration {seconds:.9f}"]
            count += 1
        if last_path is None:
            raise ValueError("No visual shots to render")
        escaped = str(last_path).replace("'", "'\\''")
        lines += [f"file '{escaped}'", "option framerate 30"]
        concat.write_text("\n".join(lines) + "\n", encoding="utf-8")
        rhythm = directory / "rhythm.wav"
        recut.write_rhythm(rhythm, duration)
        visual = (
            "fps=30,zoompan=z='1.02+0.032*abs(sin(on/85))':"
            "x='(iw-iw/zoom)*(0.5+0.12*sin(on/110))':"
            "y='(ih-ih/zoom)*(0.5+0.12*cos(on/130))':"
            "d=1:s=1280x720:fps=30,format=yuv420p"
        )
        cmd = [
            ffmpeg_binary(), "-hide_banner", "-loglevel", "error", "-y",
            "-f", "concat", "-safe", "0", "-i", str(concat),
            "-i", str(EPISODE / "audio/narration.mp3"),
            "-i", str(EPISODE / "audio/underscore-and-cues.mp3"),
            "-i", str(rhythm),
            "-filter_complex", audio_filters(timeline["runs"], config["speed"]),
            "-vf", visual, "-map", "0:v:0", "-map", "[mix]",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "25", "-pix_fmt", "yuv420p", "-r", "30", "-threads", "4",
            "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
            "-metadata", "title=LIN4CRE Episode 001 - Stills and Motion Web Review",
            "-movflags", "+faststart", "-t", f"{duration:.6f}", str(output),
        ]
        print(f"Rendering {duration:.2f}s with {count} cuts and {config['speed']:.2f}x narration", flush=True)
        subprocess.run(cmd, check=True)
    print(f"Wrote {output.relative_to(ROOT)} ({output.stat().st_size:,} bytes)", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample-seconds", type=float, help="Render a short local smoke test instead of the full site")
    args = parser.parse_args()
    timing, _, video = load_inputs()
    config, stills = recut.load_recut(timing)
    timeline = recut.conform(timing, video, config)
    full_duration = timeline["duration"]
    if args.sample_seconds is not None:
        if not 0 < args.sample_seconds <= full_duration:
            parser.error("--sample-seconds must be positive and within the recut")
        render_video(ROOT / ".cache/episode-001-web-sample.mp4", timeline, config, stills, args.sample_seconds)
    else:
        prepare_site(timeline, stills)
        render_video(OUTPUT / "media" / VIDEO_NAME, timeline, config, stills, full_duration)


if __name__ == "__main__":
    main()
