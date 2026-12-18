"""Tests for wcag.py. Expected values come from the WCAG definition of
contrast ratio and its commonly cited reference pairs, not from the code."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import wcag  # noqa: E402


class Contrast(unittest.TestCase):
    def test_black_on_white_is_the_maximum_ratio(self):
        self.assertAlmostEqual(wcag.contrast_ratio("#000", "#fff"), 21.0, places=2)

    def test_identical_colours_have_no_contrast(self):
        self.assertAlmostEqual(wcag.contrast_ratio("#336699", "#336699"), 1.0, places=6)

    def test_767676_is_the_lightest_grey_that_passes_aa_on_white(self):
        self.assertTrue(wcag.evaluate_contrast("#767676", "#ffffff")["passes_AA"])
        self.assertFalse(wcag.evaluate_contrast("#777777", "#ffffff")["passes_AA"])

    def test_large_text_and_ui_use_the_lower_threshold(self):
        # #949494 on white is about 3.03:1: fails body text, passes large text and UI.
        self.assertFalse(wcag.evaluate_contrast("#949494", "#fff", "text")["passes_AA"])
        self.assertTrue(wcag.evaluate_contrast("#949494", "#fff", "large")["passes_AA"])
        self.assertTrue(wcag.evaluate_contrast("#949494", "#fff", "ui")["passes_AA"])

    def test_translucent_text_is_composited_before_measuring(self):
        # 50% black over white becomes a mid grey, far below opaque black.
        self.assertLess(wcag.contrast_ratio("#00000080", "#ffffff"), wcag.contrast_ratio("#000000", "#ffffff") / 3)

    def test_order_of_colours_does_not_matter(self):
        self.assertAlmostEqual(wcag.contrast_ratio("#123456", "#fedcba"), wcag.contrast_ratio("#fedcba", "#123456"))

    def test_invalid_colour_is_an_error_not_a_crash(self):
        for bad in ("", "#12", "zzzzzz", "#1234567"):
            with self.assertRaises(ValueError):
                wcag.parse(bad)


class Target(unittest.TestCase):
    def test_smallest_side_decides(self):
        self.assertFalse(wcag.evaluate_target(48, 20)["passes_AA"])
        self.assertTrue(wcag.evaluate_target(24, 24)["passes_AA"])
        self.assertFalse(wcag.evaluate_target(24, 24)["passes_AAA"])

    def test_spacing_exception_rescues_a_small_target_at_aa_only(self):
        r = wcag.evaluate_target(16, 16, spacing_ok=True)
        self.assertTrue(r["passes_AA"])
        self.assertFalse(r["passes_AAA"])


class Suggest(unittest.TestCase):
    def test_suggestion_passes_and_stays_close(self):
        fg, bg = "#8a8a8a", "#ffffff"
        best = wcag.suggest(fg, bg)
        self.assertGreaterEqual(wcag.contrast_ratio(best, bg), 4.5)
        # Closer to the original than black is.
        self.assertGreater(wcag.luminance(best), wcag.luminance("#000000"))
        self.assertLess(wcag.luminance(best), wcag.luminance(fg))

    def test_a_passing_colour_is_its_own_suggestion(self):
        self.assertEqual(wcag.suggest("#000000", "#ffffff"), "#000000")

    def test_on_a_mid_grey_background_aaa_text_can_be_impossible(self):
        # Mid grey sits below 7:1 against both black and white.
        self.assertIsNone(wcag.suggest("#777777", "#777777", level="AAA"))


if __name__ == "__main__":
    unittest.main()
