#!/usr/bin/env python3
"""Exact WCAG 2.2 checks for keel's ux-review: contrast, target size, and the
nearest colour that passes.

Adapted from the owner's audit-a11y script. Contrast is a formula, not a visual
estimate: two colours that look fine can sit at 3.8:1. Use this whenever real
colour values are known (Figma variables, computed styles, tokens).

    wcag.py contrast "#767676" "#ffffff"              # text, normal size
    wcag.py contrast "#767676" "#ffffff" --kind large # large text
    wcag.py contrast "#8a8a8a" "#ffffff" --kind ui    # UI component or focus ring
    wcag.py contrast "#00000080" "#ffffff"            # alpha is composited over the background
    wcag.py target 32 20                              # pointer target in CSS px
    wcag.py suggest "#8a8a8a" "#ffffff"               # nearest foreground that passes AA

Importable: contrast_ratio, evaluate_contrast, evaluate_target, suggest.
"""

import argparse
import colorsys
import sys

# WCAG 2.x thresholds. "large" text: at least 24 CSS px regular, or 18.66 CSS px bold.
THRESHOLDS = {
    "text": {"AA": 4.5, "AAA": 7.0},   # 1.4.3, 1.4.6
    "large": {"AA": 3.0, "AAA": 4.5},  # 1.4.3, 1.4.6
    "ui": {"AA": 3.0},                 # 1.4.11 non-text contrast, 2.4.13 focus appearance uses 3:1 too
}
TARGETS = {"AA": 24, "AAA": 44}       # 2.5.8 Target Size (Minimum), 2.5.5 Target Size (Enhanced)


def parse(color):
    """Return (r, g, b, a) with r, g, b in 0..255 and a in 0..1."""
    h = color.strip().lstrip("#")
    if len(h) in (3, 4):
        h = "".join(ch * 2 for ch in h)
    if len(h) not in (6, 8) or any(c not in "0123456789abcdefABCDEF" for c in h):
        raise ValueError(f"not a hex colour: {color!r}")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    return r, g, b, a


def to_hex(r, g, b):
    return "#{:02x}{:02x}{:02x}".format(*(max(0, min(255, round(v))) for v in (r, g, b)))


def composite(fg, bg):
    """Composite a possibly translucent foreground over an opaque background."""
    fr, fg_, fb, fa = parse(fg)
    br, bg_, bb, ba = parse(bg)
    if ba < 1:
        raise ValueError("the background must be opaque; composite it over what is behind it first")
    return to_hex(fr * fa + br * (1 - fa), fg_ * fa + bg_ * (1 - fa), fb * fa + bb * (1 - fa))


def _linear(channel):
    c = channel / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(color):
    r, g, b, _ = parse(color)
    return 0.2126 * _linear(r) + 0.7152 * _linear(g) + 0.0722 * _linear(b)


def contrast_ratio(fg, bg):
    fg = composite(fg, bg)
    l1, l2 = luminance(fg), luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def evaluate_contrast(fg, bg, kind="text"):
    ratio = contrast_ratio(fg, bg)
    levels = THRESHOLDS[kind]
    result = {"fg": fg, "bg": bg, "kind": kind, "ratio": round(ratio, 2)}
    for level, minimum in levels.items():
        # Compare unrounded: 4.499 fails 4.5 even though it prints as 4.5.
        result[f"passes_{level}"] = ratio >= minimum
        result[f"min_{level}"] = minimum
    return result


def evaluate_target(width, height, spacing_ok=False):
    """Target size in CSS px. spacing_ok: a 24 px circle centred on the target
    does not intersect another target or its circle (the 2.5.8 spacing exception)."""
    smallest = min(width, height)
    return {
        "width": width,
        "height": height,
        "passes_AA": smallest >= TARGETS["AA"] or spacing_ok,
        "passes_AAA": smallest >= TARGETS["AAA"],
        "min_AA": TARGETS["AA"],
        "min_AAA": TARGETS["AAA"],
    }


def suggest(fg, bg, kind="text", level="AA"):
    """Nearest foreground (same hue and saturation, lightness moved as little as
    possible) that meets the threshold against bg. None if none exists."""
    minimum = THRESHOLDS[kind][level]
    r, g, b, _ = parse(composite(fg, bg))
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    best = None
    for step in range(0, 1001):
        for direction in (-1, 1):
            nl = l + direction * step / 1000
            if not 0 <= nl <= 1:
                continue
            cr, cg, cb = colorsys.hls_to_rgb(h, nl, s)
            candidate = to_hex(cr * 255, cg * 255, cb * 255)
            if contrast_ratio(candidate, bg) >= minimum:
                best = candidate
                break
        if best:
            break
    return best


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("contrast")
    c.add_argument("fg")
    c.add_argument("bg")
    c.add_argument("--kind", choices=list(THRESHOLDS), default="text")
    t = sub.add_parser("target")
    t.add_argument("width", type=float)
    t.add_argument("height", type=float)
    t.add_argument("--spacing-ok", action="store_true")
    s = sub.add_parser("suggest")
    s.add_argument("fg")
    s.add_argument("bg")
    s.add_argument("--kind", choices=list(THRESHOLDS), default="text")
    s.add_argument("--level", choices=["AA", "AAA"], default="AA")
    a = p.parse_args(argv)

    if a.cmd == "contrast":
        r = evaluate_contrast(a.fg, a.bg, a.kind)
        print(f"{r['fg']} on {r['bg']} ({r['kind']}): {r['ratio']}:1")
        for level in ("AA", "AAA"):
            if f"passes_{level}" in r:
                verdict = "pass" if r[f"passes_{level}"] else "FAIL"
                print(f"  {level} (min {r[f'min_{level}']}:1): {verdict}")
    elif a.cmd == "target":
        r = evaluate_target(a.width, a.height, a.spacing_ok)
        print(f"target {a.width:g}x{a.height:g} px")
        print(f"  AA  2.5.8 (min {r['min_AA']} px or spacing): {'pass' if r['passes_AA'] else 'FAIL'}")
        print(f"  AAA 2.5.5 (min {r['min_AAA']} px): {'pass' if r['passes_AAA'] else 'FAIL'}")
    else:
        if a.kind == "ui" and a.level == "AAA":
            p.error("non-text contrast has no AAA level")
        best = suggest(a.fg, a.bg, a.kind, a.level)
        if best is None:
            print(f"no colour with the hue of {a.fg} reaches {a.level} on {a.bg}")
            return 1
        print(f"{best} ({round(contrast_ratio(best, a.bg), 2)}:1 on {a.bg})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
