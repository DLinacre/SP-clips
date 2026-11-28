#!/usr/bin/env python3
"""Offline checks for the web review builder (no video render required)."""
from __future__ import annotations

import json
import re
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from unittest import mock

import build_review_site as builder


class Elements(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.elements = []

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


class ReviewSiteTests(unittest.TestCase):
    def setUp(self):
        self.timing, self.shots, self.video = builder.load_inputs()

    def test_committed_timeline_and_chapters(self):
        self.assertEqual(len(self.shots), 51)
        self.assertEqual(len(self.video["chapters"]), 17)
        self.assertEqual(self.shots[-1]["end_sample"], self.timing["duration_samples"])
        self.assertAlmostEqual(self.video["runtime_seconds"], self.timing["duration_samples"] / self.timing["sample_rate"], places=3)

    def test_invalid_shot_gap_is_rejected(self):
        shots = [dict(shot) for shot in self.shots]
        shots[1]["start_sample"] += 1
        with mock.patch.object(builder.json, "loads", side_effect=[self.timing, shots, self.video]):
            with self.assertRaisesRegex(ValueError, "gap"):
                builder.load_inputs()

    def test_invalid_chapter_order_is_rejected(self):
        video = dict(self.video, chapters=list(reversed(self.video["chapters"])))
        with mock.patch.object(builder.json, "loads", side_effect=[self.timing, self.shots, video]):
            with self.assertRaises(ValueError):
                builder.load_inputs()

    def test_vtt_preserves_all_phrase_cues_and_times(self):
        srt = (builder.EPISODE / "captions/captions.srt").read_text(encoding="utf-8")
        vtt = builder.webvtt(srt)
        self.assertTrue(vtt.startswith("WEBVTT\n\n"))
        self.assertEqual(vtt.count(" --> "), len(self.timing["cues"]))
        self.assertIsNone(re.search(r"\d{2}:\d{2}:\d{2},\d{3}", vtt))
        self.assertEqual(vtt.count(" --> "), 125)

    def test_chapter_labels_are_escaped_and_have_fallback_links(self):
        markup = builder.chapter_markup([{"start_seconds": 0, "label": "<script>"}])
        self.assertNotIn("<script>", markup)
        self.assertIn("&lt;script&gt;", markup)
        self.assertIn(".mp4#t=0.000", markup)

    def test_generated_html_resources_and_chapter_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "site"
            with mock.patch.object(builder, "OUTPUT", output):
                builder.prepare_site(self.video)
            page = (output / "index.html").read_text(encoding="utf-8")
            self.assertNotIn("<!-- CHAPTERS -->", page)
            self.assertIn("not a finished master", page)
            parser = Elements()
            parser.feed(page)
            links = [attrs for tag, attrs in parser.elements if tag == "a" and "data-start" in attrs]
            self.assertEqual(len(links), len(self.video["chapters"]))
            self.assertEqual(float(links[0]["data-start"]), 0)
            self.assertEqual(float(links[-1]["data-start"]), self.video["chapters"][-1]["start_seconds"])
            for rel in ["styles.css", "app.js", "media/poster.png", "media/captions.vtt", "media/captions.srt", "docs/sources.md", "docs/voiceover.txt"]:
                self.assertTrue((output / rel).is_file(), rel)
            self.assertEqual((output / "media/captions.vtt").read_text(encoding="utf-8").count(" --> "), 125)
            tracks = [attrs for tag, attrs in parser.elements if tag == "track"]
            self.assertEqual(len(tracks), 1)
            self.assertEqual(tracks[0]["kind"], "captions")
            self.assertIn("default", tracks[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
