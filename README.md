# CPUF brand

Logos, fonts, color tokens, chart themes and templates for the Center for Philadelphia's Urban Future.

Use the files as provided. Please don't recreate, redraw or alter the logo.

## What's here

| Path | Contents |
|---|---|
| `logos/01 Vertical Logo` | Stacked logo, digital (PNG, SVG, JPG) and print (AI, EPS, PDF) |
| `logos/02 Horizontal Logo` | The primary logo, digital and print |
| `logos/03 Logomark + Extended` | The logomark alone, plus the extended grid graphics |
| `logos/04 Small Use` | The vertical logo built for small sizes |
| `logos/05 Wordmark` | Full-name wordmark (the name, no map) and the initials wordmark (CPUF alone, no map) |
| `logos/06 Starter Kit` | The common PNGs, sorted by color |
| `fonts/Bricolage Grotesque`, `fonts/Inter` | The heading and body fonts, with their licenses, for installing or offline use (see `fonts/README.md`) |
| `fonts/Unbounded` | Unbounded, the typeface of the logo (SIL Open Font License; see `fonts/README.md`) |
| `tokens/` | `colors.json` and `brand.css`, including the chart styles and color ramps |
| `brand.yml` | The same brand in the open [brand.yml](https://posit-dev.github.io/brand-yml/) format, read by Quarto, Shiny and similar tools |
| `charts/` | Ready-made chart themes for Vega-Lite, matplotlib, ggplot2 and D3 |
| `assets/` | Profile pictures, LinkedIn banner, social and link-preview cards, favicons and an email signature, ready to upload |
| `templates/` | SVG frames for social posts and report figures, with the right logo already placed |
| `templates/memo/` | The memo maker: turns a Markdown file into a branded PDF memo with the logo, in three styles (`letterhead`, `block`, `classic`). Start from `example.md` |
| `examples/` | Example charts built with the themes, with rendered PNGs |
| `make.html` | The designer: pick a platform size, a color and a logo, type your words and download a PNG or SVG. Only on-brand combinations are offered. Also shows every logo on every color |
| `chart.html` | The chart maker: paste or upload a CSV, pick bar, horizontal bar, line, stacked or dot, pick one of the eight chart styles, add a title and a required source, and download a PNG or SVG at a platform size (or every size as a zip). Runs in the browser; nothing is uploaded. Writes a draft of the alt text |
| `ROADMAP.md` | What the kit does not do yet, in rough order: more than two chart colors, data-prep presets, charts from CPUF data, new designer templates |
| `tools/chart_color_sets.py` | The search for chart color sets with more than two colors. `--write` regenerates `tokens/chart-sets.json`; `--check` fails if it is stale |
| `index.html` | A one-page front door: pick a background and see the right logo, copy colors, see approved pairings. Works as a GitHub Pages site |
| `ACCESSIBILITY.md` | The accessibility checklist to run before anything goes out: color, text, keyboard use, and pages AI agents can read. Build Philly Now's kit has the same file |
| `tools/check_colors.py` | Tests any set of colors against the checklist's color rules and names the pairs that fail |
| `SKILL.md` | The rules in a form an AI assistant can load before making anything for CPUF |

## House rules for the logo

These are stricter than the original design guidelines.

| Background | Logo | Text |
|---|---|---|
| White | Full-color logo (`02 Horizontal Logo/01 Digital/01 Full-Colour/CPUF_Horizontal_Color.svg`) | Black |
| Mulberry, black, terracotta, or any dark color | One-color white (`.../02 White/CPUF_Horizontal_WhiteFill.svg`) | White |
| Sage, lime, yellow, salmon, orange, green | One-color black (`.../03 Black/CPUF_Horizontal_BlackFill.svg`) | Black |
| Photograph | One-color black or white, whichever has more contrast | |

- **The full-color logo goes on white only.** The original guidelines also allowed it on black and mulberry; we do not.
- **Mulberry backgrounds use white text** and the white one-color logo.
- **Spelled out is the default.** The horizontal logo carries the full name; use it whenever the name is not already on the page. The four-letter logos (CPUF with the map, or CPUF alone) are for tight or tall spaces, and for pages where the full name already appears.
- Horizontal is the primary logo. Use the vertical (stacked) logo only when the horizontal is too wide.
- The logomark alone is only for places where the organization's name already appears nearby, such as a profile picture next to the account name.
- **Small sizes.** Under 70px wide, use the small-use vertical logo. Never show the logo below 40px wide, or the logomark below 20px wide.
- Keep clear space around the logo; don't crowd it.

## Colors

| Role | Name | Hex |
|---|---|---|
| Core | White | `#FFFFFF` |
| Core | Black | `#000000` |
| Core | Mulberry | `#6A1A49` |
| Accent | Green | `#528F6C` |
| Accent | Gold | `#DAB51A` |
| Accent | Terracotta | `#A74F39` |
| Diverging | Sage | `#91CFA7` |
| Diverging | Lime | `#DCE9A4` |
| Diverging | Yellow | `#FFE587` |
| Diverging | Salmon | `#FBB571` |
| Diverging | Orange | `#D77A32` |

Text on pages is black, white or mulberry; text on charts is black or white. Green and the deep orange (terracotta) are accessible options for titles and headers. The diverging colors work like a choropleth scale, so they suit charts.

## Typography

- **Headings: Bricolage Grotesque Bold.** Chosen by the crew in December 2026. The original guidelines specified Unbounded Semibold for headings; it stays available as an alternate (set with optical kerning and tracking 0) and is an option in the designer.
- **Body: Inter.**
- **Unbounded** is the typeface of the logo and an alternate heading font. Do not retype the logo.

Load the web fonts with
`https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Inter:wght@400;500;600&display=swap`

## Approved pairings

Color-on-color combinations the crew picked by eye in December 2026, with their contrast. "Foreground on background" means a heading, line or chart mark in the foreground color on the background color. **Strong** is 4.5:1 or better. **Large only** is 3:1 to 4.5:1: headings, lines and chart marks, never small text. Body text stays black or white, whichever has more contrast. Data: `tokens/pairings.json`.

| On this background | Use this color | Contrast | Tier |
|---|---|---|---|
| Mulberry | White | 11.3:1 | Strong |
| Mulberry | Yellow | 9.1:1 | Strong |
| Mulberry | Salmon | 6.4:1 | Strong |
| Mulberry | Sage | 6.3:1 | Strong |
| Black | White | 21.0:1 | Strong |
| Black | Lime | 16.2:1 | Strong |
| Black | Sage | 11.7:1 | Strong |
| Black | Orange | 6.7:1 | Strong |
| Terracotta | White | 5.5:1 | Strong |
| Terracotta | Yellow | 4.4:1 | Large only |
| Terracotta | Salmon | 3.1:1 | Large only |
| Green | White | 3.8:1 | Large only |
| Green | Yellow | 3.1:1 | Large only |
| Orange | White | 3.1:1 | Large only |
| Yellow | Black | 16.8:1 | Strong |
| Yellow | Mulberry | 9.1:1 | Strong |
| Yellow | Terracotta | 4.4:1 | Large only |
| Yellow | Green | 3.1:1 | Large only |
| Gold | Black | 10.6:1 | Strong |
| Salmon | Mulberry | 6.4:1 | Strong |
| Salmon | Terracotta | 3.1:1 | Large only |
| Lime | Terracotta | 4.2:1 | Large only |

### Side by side

Pairs the crew picked for use next to each other, such as chart series or adjacent blocks. Each keeps at least 1.5:1 in lightness and a color-blind difference of 20 or more.

| Pair | Lightness | Color-blind ΔE | Note |
|---|---|---|---|
| Mulberry + Lime | 8.7:1 | 73 |  |
| Gold + Lime | 1.5:1 | 32 | Only 1.5:1 apart in lightness: add direct labels or a thin outline so the two stay separate in grayscale and print. |
| Mulberry + Gold | 5.7:1 | 52 |  |
| Mulberry + Green | 3.0:1 | 31 |  |
| Black + Mulberry | 1.9:1 | 27 | Both are dark: use on white or a light field, not on mulberry, black or other dark colors. |

Two picks have a stronger alternative for small text: black on green (5.5:1) and black on orange (6.7:1).

## Charts

The crew chose four styles and two heat-map ramps; four more were added for the terracotta, green, yellow and salmon backgrounds, using only color pairs from the approved list below. Themes live in `charts/`; the rules and the file list are in `SKILL.md`.

| Style | Background | Marks |
|---|---|---|
| `mulberry-sage-yellow` | Mulberry | Sage, yellow |
| `mulberry-lime-orange` | Mulberry | Lime, orange |
| `black-sage-yellow` | Black | Sage, yellow |
| `white-mulberry` | White | Mulberry, green |
| `terracotta-white-salmon` | Terracotta | White, salmon |
| `green-black-yellow` | Green | Yellow, black |
| `yellow-mulberry-green` | Yellow | Mulberry, green |
| `salmon-mulberry-terracotta` | Salmon | Mulberry, terracotta |

Heat maps and other sequential counts go on white, using the `brand` ramp (sage to orange) or the `mulberry-tint` ramp (one hue). Series marks (bars, lines, points) need at least 3:1 contrast against their background, and text is black or white only. Sequential ramps are exempt at the pale low end, so label the values; the white styles stop at four series colors for the same reason.

```js
// Vega-Lite: apply a theme as the spec's config
const config = await (await fetch('charts/vega-lite/cpuf-mulberry-sage-yellow.json')).json();
vegaEmbed('#chart', spec, { config: config.config });
```

```python
import cpuf_mpl            # charts/matplotlib
cpuf_mpl.use("mulberry-sage-yellow")
```

```r
source("charts/ggplot/theme_cpuf.R"); cpuf_fonts()   # cpuf_fonts() loads Inter and Bricolage Grotesque if showtext, sysfonts and curl are installed
p <- ggplot(d, aes(year, n, fill = outcome)) + geom_col() + theme_cpuf("mulberry-sage-yellow") + scale_fill_cpuf("mulberry-sage-yellow")
cpuf_ggsave("chart.png", p, style = "mulberry-sage-yellow")   # exact brand colors; R's default macOS PNG device shifts them
```

## Using this with AI assistants

Point the assistant at this repo, or load `SKILL.md` (as a Claude skill, or by pasting it). It lists the rules and the exact files, so the assistant uses the real logo, colors and themes instead of approximating them.

## Questions

info@cpuf.org
