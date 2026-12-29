---
name: cpuf-brand
description: Make on-brand charts, social graphics, report figures and pages for CPUF, the Center for Philadelphia's Urban Future. Use whenever someone asks for a CPUF chart, graphic, slide, page or document, or for anything that should carry the CPUF logo, colors or fonts.
---

# CPUF brand

Everything needed is in this repo. Read the files named below instead of recreating anything from memory. Never redraw, retype or recolor the logo; use the files in `logos/`.

## House rules (these are stricter than the original design guidelines)

1. **Logo color.** The full-color logo is used on **white backgrounds only**. On any colored background use a one-color logo: **white** where white text has more contrast (mulberry, black), **black** where black text does (sage, lime, yellow, salmon, orange). Never put the full-color logo on mulberry, black or a photo.
2. **Spelled out is the default.** Use the horizontal logo, which carries the full name, unless the name already appears on the page. The four-letter logos (stacked CPUF + map, small-use, initials CPUF alone) are for tight or tall spaces and for pages where the full name is already shown. The full-name wordmark has no map; the map alone (logomark) only where the name is visible nearby.
3. **Headings** are Bricolage Grotesque Bold. **Body** is Inter. Unbounded Semibold, from the original brand package, is an approved alternate for headings (optical kerning, tracking 0). Never retype the logo.
4. **Text** on charts and graphics is black or white only. Pick whichever has more contrast with its background. Mulberry backgrounds use white text.
5. **Series marks** (bars, lines, points) need at least 3:1 contrast against their background. Sequential ramps are exempt at the pale low end: label the values. On white, use only mulberry, green, orange and terracotta as series colors; sage, lime, yellow and gold are too light there.

## Logo types

Six types, each in full-color (where it exists), white and black: spelled out + map (`02 Horizontal Logo`), spelled out with no map (`05 Wordmark/01 Full Name`), map alone (`03 Logomark + Extended/01 Logomark`), CPUF + map stacked (`01 Vertical Logo`), CPUF + map for small sizes (`04 Small Use`), and CPUF alone (`05 Wordmark/02 Initials`). The color rule below decides which color file goes on which background. The designer at `make.html` builds a finished graphic from these, and `make.html#all` shows every logo on every color.

## Logo files

| Background | File |
|---|---|
| White | `logos/02 Horizontal Logo/01 Digital/01 Full-Colour/CPUF_Horizontal_Color.svg` |
| Mulberry, black, terracotta, any dark color | `logos/02 Horizontal Logo/01 Digital/02 White/CPUF_Horizontal_WhiteFill.svg` |
| Sage, lime, yellow, salmon, orange, green | `logos/02 Horizontal Logo/01 Digital/03 Black/CPUF_Horizontal_BlackFill.svg` |
| Photo | one-color black or white, whichever has more contrast |

Sizes: the horizontal logo is primary. Under 70px wide use the small-use vertical logo (`logos/04 Small Use`), never below 40px wide. The logomark alone only where the name is already visible nearby (an avatar next to the account name), never below 20px wide. Keep clear space around the logo.

## Colors

Tokens: `tokens/colors.json`, `tokens/brand.css`, `brand.yml`.
White `#FFFFFF`, Black `#000000`, Mulberry `#6A1A49` (core). Green `#528F6C`, Gold `#DAB51A`, Terracotta `#A74F39` (accents; green and terracotta are accessible for headings). Diverging scale: Sage `#91CFA7`, Lime `#DCE9A4`, Yellow `#FFE587`, Salmon `#FBB571`, Orange `#D77A32`.

## Approved pairings

Prefer these color-on-color combinations; they are in `tokens/pairings.json` with contrast ratios. "Strong" (4.5:1 or better) suits headings, lines, marks and larger text; "Large only" (3:1 to 4.5:1) is for large headings, lines and chart marks. Body text stays black or white. Do not combine colors that are not listed without checking they reach 3:1.

| Background | Foreground colors the crew chose |
|---|---|
| Mulberry | White, Yellow, Salmon, Sage |
| Black | White, Lime, Sage, Orange |
| Terracotta | White, Yellow (large only), Salmon (large only) |
| Green | White (large only), Yellow (large only) |
| Orange | White (large only) |
| Yellow | Black, Mulberry, Terracotta (large only), Green (large only) |
| Gold | Black |
| Salmon | Mulberry, Terracotta (large only) |
| Lime | Terracotta (large only) |

Pairs the crew picked for use side by side (chart series, adjacent blocks): Mulberry + Lime; Gold + Lime (Only 1.5:1 apart in lightness: add direct labels or a thin outline so the two stay separate in grayscale and print.); Mulberry + Gold; Mulberry + Green; Black + Mulberry (Both are dark: use on white or a light field, not on mulberry, black or other dark colors.). Other pairs need at least 1.5:1 lightness difference and to stay distinct in color-blindness simulation.

## Chart styles the crew chose

| Style | Background | Series | Logo |
|---|---|---|---|
| `mulberry-sage-yellow` | mulberry | sage, yellow | white one-color |
| `mulberry-lime-orange` | mulberry | lime, orange | white one-color |
| `black-sage-yellow` | black | sage, yellow | white one-color |
| `white-mulberry` | white | mulberry, green | full-color |
| `terracotta-white-salmon` | terracotta | white, salmon | white one-color |
| `green-black-yellow` | green | yellow, black | black one-color |
| `yellow-mulberry-green` | yellow | mulberry, green | black one-color |
| `salmon-mulberry-terracotta` | salmon | mulberry, terracotta | black one-color |

For counts on a white background (heat maps), use a sequential ramp: `brand` (sage, lime, yellow, salmon, orange, with a pale zero) or `mulberry-tint` (one hue). On dark backgrounds, do not use the ramps.

Ready-made themes:
- Vega-Lite: `charts/vega-lite/cpuf-<style>.json` (use as `config`). Files: `mulberry-sage-yellow`, `mulberry-lime-orange`, `black-sage-yellow`, `terracotta-white-salmon`, `green-black-yellow`, `yellow-mulberry-green`, `salmon-mulberry-terracotta`, `white-brand-ramp`, `white-mulberry-tint`.
- matplotlib: `charts/matplotlib/cpuf_mpl.py` and the `.mplstyle` files.
- ggplot2: `charts/ggplot/theme_cpuf.R`.
- D3 or hand-built SVG: `charts/js/cpuf-charts.js`.
- Working examples: `examples/vega-lite/` with rendered PNGs in `examples/png/`.

## Accessibility

Run the checklist in `ACCESSIBILITY.md` before delivering anything, and say which lines fail or were not checked. For any set of colors not already in `tokens/pairings.json` or `tokens/chart-sets.json`, run `python3 tools/check_colors.py --on <background> <colors>` first.

## Making a chart

1. Pick the style by where it will appear: mulberry or black field for social posts and slides, white for reports and the website.
2. Apply the theme file for the tool. Do not hand-pick colors.
3. Put the headline first, in plain words that state the finding. Subtitle says what is counted and over what years. Source line at the bottom.
4. Label values directly where possible. Never rely on color alone.
5. Put the chart in a frame from `templates/` (`social-square-1080-mulberry.svg`, `social-landscape-1600x900-black.svg`, `report-figure-1600x900-white.svg`). The frames already carry the correct logo for their background.
6. Check the logo against the rule above before delivering.

## Making a memo

1. Copy `templates/memo/example.md`. Fill in `title`, `to`, `from` and `date` at the top, then write the memo below in Markdown: `##` headings, paragraphs, single-level lists, tables, bold, italics and links.
2. Run `python3 templates/memo/memo.py my-memo.md --style letterhead`. It needs Google Chrome and writes a PDF next to the Markdown file.
3. Pick a style. `letterhead` (the default) has the logo on white, a thin mulberry line, then the title. `block` puts a white logo and title on a mulberry block. `classic` has a large "Memo" label with the logo at right.
4. Open the PDF and read every page before sending it. This repo is public, so keep real memos out of it.

## Do not

- Use the full-color logo on anything but white.
- Invent new brand colors or tints beyond the two ramps.
- Put text in a color other than black or white on a chart.
- Stretch, recolor, outline or add effects to the logo.
