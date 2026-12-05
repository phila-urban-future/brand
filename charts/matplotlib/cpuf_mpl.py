"""CPUF chart helpers for matplotlib.

    import cpuf_mpl
    cpuf_mpl.use("mulberry-sage-yellow")          # or "mulberry-lime-orange", "black-sage-yellow", "white", "terracotta-white-salmon", ...
    fig, ax = plt.subplots()
    ...
    cpuf_mpl.headline(fig, "Title", "Subtitle", "Source: ...")
    plt.imshow(data, cmap=cpuf_mpl.cmap("brand")) # or "mulberry-tint", on a white style

Text is black or white only. Headings are Bricolage Grotesque Bold, body Inter. Install both fonts
(https://fonts.google.com) or matplotlib falls back to DejaVu Sans.
House rule for logos: full-color on white only; white one-color on mulberry or black; black one-color on light colors.
"""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

HERE = Path(__file__).parent
HEADING = ["Bricolage Grotesque", "Inter", "DejaVu Sans"]
PALETTE = dict(white="#FFFFFF", black="#000000", mulberry="#6A1A49", green="#528F6C", gold="#DAB51A", terracotta="#A74F39",
               sage="#91CFA7", lime="#DCE9A4", yellow="#FFE587", salmon="#FBB571", orange="#D77A32")
RAMPS = {  # name: (stops low to high, color for a value of zero)
    "brand": (["#91CFA7", "#DCE9A4", "#FFE587", "#FBB571", "#D77A32"], "#F1F5E1"),
    "mulberry-tint": (["#F6EAF1", "#C98BB0", "#6A1A49"], "#FAF4F8"),
}
TEXT = {"mulberry-sage-yellow": "#FFFFFF", "mulberry-lime-orange": "#FFFFFF", "black-sage-yellow": "#FFFFFF", "white": "#000000",
        "terracotta-white-salmon": "#FFFFFF", "green-black-yellow": "#000000", "yellow-mulberry-green": "#000000", "salmon-mulberry-terracotta": "#000000"}


def use(style="white"):
    """Apply a CPUF style by name."""
    plt.style.use(str(HERE / f"cpuf-{style}.mplstyle"))
    return TEXT[style]


def cmap(name="brand", include_zero=True):
    """Sequential colormap for counts on a white background."""
    stops, zero = RAMPS[name]
    return LinearSegmentedColormap.from_list(f"cpuf-{name}", ([zero] if include_zero else []) + stops)


def headline(fig, title, subtitle=None, source=None, color=None):
    """Title and subtitle top left, source bottom left, all in the figure text color."""
    color = color or plt.rcParams["text.color"]
    fig.text(0.04, 0.97, title, fontfamily=HEADING, fontweight="bold", fontsize=18, va="top", color=color)
    if subtitle:
        fig.text(0.04, 0.91, subtitle, fontsize=11, va="top", color=color)
    if source:
        fig.text(0.04, 0.02, source, fontsize=8, va="bottom", color=color)
