#!/usr/bin/env python3
"""Search for chart color sets with more than two colors, on each chart background.

    python3 tools/chart_color_sets.py            # print the table
    python3 tools/chart_color_sets.py --write    # also write tokens/chart-sets.json
    python3 tools/chart_color_sets.py --check    # exit 1 if tokens/chart-sets.json is stale

Two tiers, each an exhaustive search over the 11 brand colors:

  strict   every mark has >= 3:1 contrast with the background, any two marks differ by >= 1.5:1 in
           lightness, and by >= 20 CIELAB delta E under each color-blind simulation (Machado 2009,
           severity 1.0: protanopia, deuteranopia, tritanopia). These are the rules the two-color
           styles were chosen under, so a chart in this tier needs nothing beyond the colors.
  labeled  the same, but lightness >= 1.2:1 and color-blind delta E >= 12. Colors can be told apart
           by most people, but not reliably in grayscale or with color blindness, so every mark
           must ALSO be identified another way: a direct label on the mark, or a pattern.

Each style keeps the crew's two-color pick as its first two colors, so existing charts do not change.
The rest of the list is added one color at a time, each time choosing the color that stays most
distinct from the colors already chosen (largest minimum color-blind delta E). Any prefix of a
list is therefore the best set of that size that starts from the crew's pair.
"""
import itertools
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tokens" / "chart-sets.json"

C = {"white": "#FFFFFF", "black": "#000000", "mulberry": "#6A1A49", "green": "#528F6C", "gold": "#DAB51A", "terracotta": "#A74F39",
     "sage": "#91CFA7", "lime": "#DCE9A4", "yellow": "#FFE587", "salmon": "#FBB571", "orange": "#D77A32"}
MAT = {"prot": [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
       "deut": [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
       "trit": [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]]}

# id -> (background, text color, the crew's two-color pick)
STYLES = {
    "white-mulberry": ("white", "black", ("mulberry", "green")),
    "mulberry-sage-yellow": ("mulberry", "white", ("sage", "yellow")),
    "mulberry-lime-orange": ("mulberry", "white", ("lime", "orange")),
    "black-sage-yellow": ("black", "white", ("sage", "yellow")),
    "terracotta-white-salmon": ("terracotta", "white", ("white", "salmon")),
    "green-black-yellow": ("green", "black", ("yellow", "black")),
    "yellow-mulberry-green": ("yellow", "black", ("mulberry", "green")),
    "salmon-mulberry-terracotta": ("salmon", "black", ("mulberry", "terracotta")),
}
TIERS = {"strict": (1.5, 20.0), "labeled": (1.2, 12.0)}
MIN_MARK = 3.0


def rgb(h): return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
def lin(v): return v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
def unlin(v): return 12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055
def lum(h): r, g, b = [lin(v) for v in rgb(h)]; return .2126 * r + .7152 * g + .0722 * b
def cr(a, b): x, y = lum(C[a]), lum(C[b]); return (max(x, y) + .05) / (min(x, y) + .05)


def sim(h, m):
    l = [lin(v) for v in rgb(h)]
    return [min(1, max(0, unlin(max(0, sum(MAT[m][i][j] * l[j] for j in range(3)))))) for i in range(3)]


def lab(c):
    r, g, b = [lin(v) for v in c]
    x = (r * .4124 + g * .3576 + b * .1805) / .95047; y = r * .2126 + g * .7152 + b * .0722; z = (r * .0193 + g * .1192 + b * .9505) / 1.08883
    f = lambda t: t ** (1 / 3) if t > .008856 else 7.787 * t + 16 / 116
    return (116 * f(y) - 16, 500 * (f(x) - f(y)), 200 * (f(y) - f(z)))


def cvd(a, b): return min(math.dist(lab(sim(C[a], m)), lab(sim(C[b], m))) for m in MAT)


def pair_ok(a, b, tier):
    min_l, min_de = TIERS[tier]
    return cr(a, b) >= min_l and cvd(a, b) >= min_de


def usable_marks(bg): return [k for k in C if k != bg and cr(k, bg) >= MIN_MARK]


def extend(start, bg, tier):
    """Add colors one at a time, each the most distinct (largest minimum color-blind delta E) from those chosen."""
    chosen = list(start)
    while True:
        cands = [k for k in usable_marks(bg) if k not in chosen and all(pair_ok(k, c, tier) for c in chosen)]
        if not cands:
            return chosen
        chosen.append(max(cands, key=lambda k: (min(cvd(k, c) for c in chosen), -list(C).index(k))))


def best_sets(bg, tier, size):
    """Every valid set of this size on this background (not tied to the crew's pair)."""
    ms = usable_marks(bg)
    return [s for s in itertools.combinations(ms, size) if all(pair_ok(a, b, tier) for a, b in itertools.combinations(s, 2))]


def metrics(colors, bg):
    pairs = list(itertools.combinations(colors, 2))
    return {"min_mark_contrast": round(min(cr(k, bg) for k in colors), 1),
            "min_lightness_ratio": round(min(cr(a, b) for a, b in pairs), 2) if pairs else None,
            "min_color_blind_delta_e": round(min(cvd(a, b) for a, b in pairs)) if pairs else None}


def build():
    out = {"$comment": "Chart color sets with more than two colors. Generated by tools/chart_color_sets.py; do not edit by hand. "
                       "strict: needs nothing beyond the colors. labeled: also needs a direct label or pattern on every mark. "
                       "Both lists start with the crew's two-color pick; use the first n colors for n groups.",
           "rules": {"mark_contrast_min": MIN_MARK, "strict": {"lightness_ratio_min": 1.5, "color_blind_delta_e_min": 20},
                     "labeled": {"lightness_ratio_min": 1.2, "color_blind_delta_e_min": 12}},
           "styles": {}}
    for sid, (bg, text, pair) in STYLES.items():
        assert pair_ok(*pair, "labeled"), (sid, pair)   # every crew pair must at least pass the labeled rules
        pair_strict = pair_ok(*pair, "strict")
        strict = extend(pair, bg, "strict") if pair_strict else []
        labeled = extend(pair if not strict else strict, bg, "labeled")
        entry = {"background": bg, "text": text, "crew_pair": list(pair), "crew_pair_passes_strict": pair_strict,
                 "strict": strict, "strict_metrics": metrics(strict, bg) if strict else None,
                 "labeled": labeled, "labeled_metrics": metrics(labeled, bg)}
        if not pair_strict:
            entry["note"] = (f"The crew's pair is {cr(*pair):.2f}:1 apart in lightness, under the strict 1.5:1, so this style is in the labeled tier: "
                             "the two colors are distinct for color-blind readers but close in grayscale and print.")
        top = max((k for k in range(2, 12) if best_sets(bg, "strict", k)), default=2)
        if len(strict) < top:   # the crew's pair cannot grow, but the palette has a bigger strict set on this background
            sets = best_sets(bg, "strict", top)
            entry["strict_alternative"] = {"colors": list(max(sets, key=lambda s: min(cvd(a, b) for a, b in itertools.combinations(s, 2)))),
                                           "note": "A larger set that passes the strict rules on this background, but does not include the crew's pair."}
        out["styles"][sid] = entry
    return out


def table(data):
    rows = [f"{'style':28} {'strict':44} {'labeled':64}"]
    for sid, e in data["styles"].items():
        st = f"{len(e['strict'])}: {', '.join(e['strict'])}" if e["strict"] else "none (pair is 1.44:1 in lightness)"
        rows.append(f"{sid:28} {st:44} {len(e['labeled'])}: {', '.join(e['labeled'])}")
        if "strict_alternative" in e:
            rows.append(f"{'':28} (palette also has a strict {len(e['strict_alternative']['colors'])}-set: {', '.join(e['strict_alternative']['colors'])})")
    return "\n".join(rows)


if __name__ == "__main__":
    data = build()
    text = json.dumps(data, indent=2) + "\n"
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text() != text:
            print("tokens/chart-sets.json is out of date; run tools/chart_color_sets.py --write", file=sys.stderr)
            sys.exit(1)
        print("tokens/chart-sets.json is current")
    else:
        print(table(data))
        if "--write" in sys.argv:
            OUT.write_text(text)
            print("wrote", OUT.relative_to(ROOT))
