#!/usr/bin/env python3
"""Offline checks for both the untouched master and the conformed web recut."""
from __future__ import annotations

import copy
import importlib.util
import re
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest import mock

import build_review_site as builder
import review_recut as recut


class Elements(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.elements = []

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


class ReviewSiteTests(unittest.TestCase):
    def setUp(self):
        self.timing, self.original_shots, self.video = builder.load_inputs()
        self.config, self.stills = recut.load_recut(self.timing)
        self.timeline = recut.conform(self.timing, self.video, self.config)

    def test_original_master_is_preserved(self):
        self.assertEqual(len(self.original_shots), 51)
        self.assertEqual(len(self.video["chapters"]), 17)
        self.assertEqual(self.original_shots[-1]["end_sample"], self.timing["duration_samples"])
        self.assertAlmostEqual(self.video["runtime_seconds"], self.timing["duration_samples"] / self.timing["sample_rate"], places=3)

    def test_invalid_original_shot_gap_is_rejected(self):
        shots = [dict(shot) for shot in self.original_shots]
        shots[1]["start_sample"] += 1
        with mock.patch.object(builder.json, "loads", side_effect=[self.timing, shots, self.video]):
            with self.assertRaisesRegex(ValueError, "gap"):
                builder.load_inputs()

    def test_invalid_original_chapter_order_is_rejected(self):
        video = dict(self.video, chapters=list(reversed(self.video["chapters"])))
        with mock.patch.object(builder.json, "loads", side_effect=[self.timing, self.original_shots, video]):
            with self.assertRaises(ValueError):
                builder.load_inputs()

    def test_recut_timeline_covers_all_15_findings(self):
        timeline = self.timeline
        self.assertEqual(len(timeline["chapters"]), 17)
        self.assertEqual(len(timeline["runs"]), 4)
        self.assertEqual(len(timeline["cues"]), 119)
        self.assertTrue(8 * 60 <= timeline["duration"] < 9 * 60)
        self.assertGreaterEqual(timeline["chapters"][1]["start_seconds"], 15)
        self.assertEqual(set(c["section"] for c in timeline["cues"]),
                         {s["id"] for s in self.timing["sections"]})
        for chapter, section in zip(timeline["chapters"], self.timing["sections"]):
            first = next(c for c in timeline["cues"] if c["section"] == section["id"])
            self.assertAlmostEqual(chapter["start_seconds"], first["start"], places=8)
        self.assertTrue(all(a["end"] <= b["start"] for a, b in zip(timeline["cues"], timeline["cues"][1:])))
        self.assertNotIn("So our diagram is an illustration", recut.spoken_text(timeline))
        self.assertIn("without playback we won't pretend", recut.spoken_text(timeline))

    def test_shots_are_contiguous_fast_and_relevant(self):
        shots = self.timeline["shots"]
        self.assertGreater(len(shots), 200)
        self.assertEqual(shots[0]["start"], 0)
        self.assertAlmostEqual(shots[-1]["end"], self.timeline["duration"])
        self.assertTrue(all(abs(a["end"] - b["start"]) < 1e-8 for a, b in zip(shots, shots[1:])))
        self.assertTrue(all(0 < s["end"] - s["start"] <= self.config["max_shot_seconds"] + 1e-8 for s in shots))
        self.assertGreaterEqual(len({s["asset"] for s in shots if s["asset"]}), 25)
        self.assertTrue(all(s["asset"] is None or s["asset"] in self.stills for s in shots))

    @unittest.skipUnless(importlib.util.find_spec("PIL"), "Pillow is required for visual layout checks")
    def test_titles_fit_their_panel_and_stay_above_caption_area(self):
        from PIL import Image, ImageDraw
        draw = ImageDraw.Draw(Image.new("RGB", (1280, 720)))
        for shot in self.timeline["shots"]:
            side_panel = shot["asset"] and shot["variant"] == 1
            width = 302 if side_panel else 1060 if shot["asset"] else 1030
            y = 308 if side_panel else 322 if shot["asset"] else 342
            lines = recut._layout_title(draw, shot["title"], width, 56 if shot["variant"] == 1 else 72)
            self.assertTrue(lines, shot["title"])
            for text, font, _part in lines:
                self.assertLessEqual(draw.textbbox((0, 0), text, font=font)[2], width, shot["title"])
                y += max(54, font.size + 5)
            self.assertLessEqual(y, 525, shot["title"])

    def test_invalid_event_or_uncleared_status_is_rejected(self):
        bad = copy.deepcopy(self.config)
        bad["visuals"][0]["assets"] = ["imaginary"]
        with mock.patch.object(recut.json, "loads", side_effect=[bad, {"assets": self.stills}]):
            with self.assertRaisesRegex(ValueError, "Unknown still"):
                recut.load_recut(self.timing)
        bad_stills = copy.deepcopy(self.stills)
        bad_stills["lab"]["rights"] = "CLEARED"
        with mock.patch.object(recut.json, "loads", side_effect=[self.config, {"assets": bad_stills}]):
            with self.assertRaisesRegex(ValueError, "provenance or clearance"):
                recut.load_recut(self.timing)

    def test_vtt_preserves_all_conformed_cues_and_times(self):
        srt = recut.captions(self.timeline)
        vtt = builder.webvtt(srt)
        self.assertTrue(vtt.startswith("WEBVTT\n\n"))
        self.assertEqual(vtt.count(" --> "), len(self.timeline["cues"]))
        self.assertIsNone(re.search(r"\d{2}:\d{2}:\d{2},\d{3}", vtt))
        for cue in self.timeline["cues"]:
            self.assertIn(recut.clock(cue["start"], ".") + " --> " + recut.clock(cue["end"], "."), vtt)

    def test_audio_edit_and_source_register(self):
        filters = builder.audio_filters(self.timeline["runs"], self.config["speed"])
        self.assertEqual(filters.count("atrim="), 8)
        self.assertEqual(filters.count("atempo=1.1200"), 2)
        self.assertIn("apad=pad_dur=0.420000", filters)
        self.assertIn("[3:a]volume=3.0[beat]", filters)
        self.assertIn("[v][b][beat]amix=inputs=3", filters)
        credits = recut.image_credits(self.stills)
        self.assertIn("No image has been cleared", credits)
        for name, image in self.stills.items():
            self.assertIn(f"`{name}`", credits)
            self.assertIn(image["source_page"], credits)

    def test_chapter_labels_are_escaped_and_have_fallback_links(self):
        markup = builder.chapter_markup([{"start_seconds": 0, "label": "<script>"}])
        self.assertNotIn("<script>", markup)
        self.assertIn("&lt;script&gt;", markup)
        self.assertIn(".mp4#t=0.000", markup)

    def test_generated_site_resources_and_retimed_chapters(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            with mock.patch.object(builder, "OUTPUT", output):
                builder.prepare_site(self.timeline, self.stills)
            page = (output / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("<!-- CHAPTERS -->", page)
            self.assertNotIn("<!-- RUNTIME -->", page)
            self.assertIn("08:25", page)
            self.assertIn("not been cleared", page)
            parser = Elements()
            parser.feed(page)
            links = [attrs for tag, attrs in parser.elements if tag == "a" and "data-start" in attrs]
            self.assertEqual(len(links), 17)
            self.assertEqual(float(links[0]["data-start"]), 0)
            self.assertAlmostEqual(float(links[-1]["data-start"]), self.timeline["chapters"][-1]["start_seconds"], places=3)
            for rel in ["styles.css", "app.js", "media/poster.jpg", "media/captions.vtt", "media/captions.srt", "docs/sources.md", "docs/voiceover.txt", "docs/image-credits.md"]:
                self.assertTrue((output / rel).is_file(), rel)
            self.assertEqual((output / "media/captions.vtt").read_text(encoding="utf-8").count(" --> "), 119)
            tracks = [attrs for tag, attrs in parser.elements if tag == "track"]
            self.assertEqual(len(tracks), 1)
            self.assertEqual(tracks[0]["kind"], "captions")
            self.assertIn("default", tracks[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
