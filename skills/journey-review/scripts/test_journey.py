"""Tests for keel's patches to the vendored ui-journey-review builder:
one theme is enough, an empty capture set is refused, and no font ships."""

import hashlib
import json
import os
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent


def png(path, width=40, height=80):
    raw = b"".join(b"\x00" + b"\xff\xff\xff" * width for _ in range(height))
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))
    return hashlib.sha256(path.read_bytes()).hexdigest()


def journey(base, themes):
    (base / "assets").mkdir()
    variants = {}
    for theme in themes:
        src = f"assets/home-{theme}.png"
        variants[theme] = {
            "src": src, "width": 40, "height": 80, "sha256": png(base / src),
            "provenance": {"sourceRevision": "abc123", "device": "Chrome 375x812", "runtime": "Chromium",
                           "locale": "pt-BR", "captureDate": "2026-12-29T12:00:00-03:00", "fixture": True, "theme": theme},
        }
    data = {
        "schemaVersion": 2, "id": "test", "title": "Test", "screens": {"home": {"title": "Home", "variants": variants}},
        "graph": {"width": 400, "height": 300, "nodes": [{"id": "home", "kind": "screen", "screen": "home", "title": "Home", "x": 10, "y": 10}], "edges": []},
    }
    (base / "journey.json").write_text(json.dumps(data))
    return base / "journey.json"


def build(path, out):
    return subprocess.run([sys.executable, str(HERE / "build.py"), str(path), "-o", str(out)], capture_output=True, text=True)


class Themes(unittest.TestCase):
    def test_a_product_with_one_theme_builds(self):
        with tempfile.TemporaryDirectory() as d:
            r = build(journey(Path(d), ["light"]), Path(d) / "out")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue((Path(d) / "out" / "index.html").exists())

    def test_both_themes_still_build(self):
        with tempfile.TemporaryDirectory() as d:
            r = build(journey(Path(d), ["light", "dark"]), Path(d) / "out")
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_a_screen_with_no_capture_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            r = build(journey(Path(d), []), Path(d) / "out")
            self.assertNotEqual(r.returncode, 0)


class Export(unittest.TestCase):
    def test_the_export_ships_no_font(self):
        with tempfile.TemporaryDirectory() as d:
            build(journey(Path(d), ["light"]), Path(d) / "out")
            out = Path(d) / "out"
            self.assertFalse(any(p.suffix in (".woff", ".woff2") for p in out.rglob("*")))
            self.assertNotIn("font/woff2", (out / "index.html").read_text())

    def test_a_tampered_capture_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            path = journey(Path(d), ["light"])
            png(Path(d) / "assets/home-light.png", width=41)
            r = build(path, Path(d) / "out")
            self.assertNotEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
