#!/usr/bin/env python3
"""Check a set of colors against the color rules in ACCESSIBILITY.md. Needs Python 3 and nothing else.

    python3 tools/check_colors.py --on "#FFFFFF" "#6A1A49" "#528F6C"             # chart colors that appear together
    python3 tools/check_colors.py --on "#6A1A49" --labeled "#91CFA7" "#FFE587"   # same, when every mark has a label or pattern
    python3 tools/check_colors.py --on "#6A1A49" --text "#FFFFFF"                # small text

Exits 0 if every rule passes and 1 if any fails, naming each failure. The same file is in the CPUF and BPN brand kits.

Distance is CIELAB delta E (CIE76): the lowest of normal vision and simulated protan, deutan and tritan vision
(Machado 2009, severity 1.0). Scores from tools that use CIEDE2000 are on a different scale and can't be compared.
"""
import argparse
import itertools
import math
import re
import sys

MARK, TEXT = 3.0, 4.5
TIERS = {"strict": (1.5, 20.0), "labeled": (1.2, 12.0)}  # lightness ratio, color distance
VISION = {
    "normal": [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    "protan": [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
    "deutan": [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
    "tritan": [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]],
}


def linear(color):
    values = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in values]


def contrast(a, b):
    """WCAG contrast. Between two marks, the same formula is their lightness ratio."""
    low, high = sorted(sum(w * v for w, v in zip((.2126, .7152, .0722), linear(c))) for c in (a, b))
    return (high + .05) / (low + .05)


def lab(color, vision):
    rgb = linear(color)
    r, g, b = [min(1, max(0, sum(m * v for m, v in zip(row, rgb)))) for row in VISION[vision]]
    xyz = ((.4124564 * r + .3575761 * g + .1804375 * b) / .95047, .2126729 * r + .7151522 * g + .0721750 * b,
           (.0193339 * r + .1191920 * g + .9503041 * b) / 1.08883)
    x, y, z = [t ** (1 / 3) if t > 216 / 24389 else (24389 / 27 * t + 16) / 116 for t in xyz]
    return 116 * y - 16, 500 * (x - y), 200 * (y - z)


def distance(a, b):
    """(lowest distance, the vision type it comes from)"""
    return min((math.dist(lab(a, v), lab(b, v)), v) for v in VISION)


def hex_color(text):
    if not re.fullmatch(r"#?[0-9a-fA-F]{6}", text):
        raise argparse.ArgumentTypeError(f"{text!r} is not a six-digit hex color such as #6A1A49")
    return "#" + text.lstrip("#").upper()


def check(colors, background, tier="strict", text=False):
    """Every failure as a sentence. Empty means the colors pass."""
    need = TEXT if text else MARK
    fails = [f"{c} on {background}: contrast {contrast(c, background):.2f}:1, needs {need}:1" for c in colors if contrast(c, background) < need]
    if not text:
        min_light, min_distance = TIERS[tier]
        for a, b in itertools.combinations(colors, 2):
            light, (dist, vision) = contrast(a, b), distance(a, b)
            if light < min_light:
                fails.append(f"{a} and {b}: lightness {light:.2f}:1, needs {min_light}:1 (they look alike in grayscale)")
            if dist < min_distance:
                fails.append(f"{a} and {b}: distance {dist:.1f} in {vision} vision, needs {min_distance:.0f}")
    return fails


def main():
    p = argparse.ArgumentParser(description="Check colors against the rules in ACCESSIBILITY.md.")
    p.add_argument("colors", nargs="+", type=hex_color, metavar="COLOR", help="six-digit hex, in quotes")
    p.add_argument("--on", required=True, type=hex_color, metavar="COLOR", help="the background color")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--labeled", action="store_true", help="every mark also has a direct label or a pattern")
    mode.add_argument("--text", action="store_true", help="the colors are for small text")
    a = p.parse_args()
    fails = check(a.colors, a.on, "labeled" if a.labeled else "strict", a.text)
    for f in fails:
        print("FAIL  " + f)
    if fails and not a.text and not a.labeled and not check(a.colors, a.on, "labeled"):
        print("These colors pass if every mark also has a direct label or a pattern (--labeled).")
    if not fails:
        print("PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
