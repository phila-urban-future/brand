# Roadmap

The brand kit (this site) is for our own board members and volunteers: social graphics, slides and charts made from their own material. Anything public-facing that lets outsiders make charts from CPUF's data is a different product and lives elsewhere; see "Public data charts" below.

What the brand kit does not do yet, roughly in the order we expect to do it. Nothing here is promised; it is a shared list so we stop forgetting.

## Charts

### More than two colors
**Why it matters.** The chart maker and every chart style give you two colors. Real charts often need three, four or more groups: three parties, five boroughs, six issue areas.

**Why it is two today.** Each style's colors were chosen by an exhaustive search for combinations that pass all of these at once, on that style's background:
- every mark has at least 3:1 contrast with the background;
- any two marks differ by at least 1.5:1 in lightness, so they stay apart in grayscale;
- any two marks stay distinguishable to people with the common kinds of color blindness (a color-difference score of at least 20 under standard simulations).

Two colors pass easily. Each extra color has to clear those checks against every color already chosen, and on a colored background there are few that do. Green has only two valid pairs.

**What the search found (step 1, done).** `tools/chart_color_sets.py` searches every combination of the 11 brand colors on each chart background and writes `tokens/chart-sets.json`. Under the rules the two-color styles were chosen with, **no background supports more than 3 colors**, and green supports only 2. The limit is the palette, not the tool: after removing colors too close to the background, only 3 to 9 remain, and few are far enough apart from each other.

| Style | Colors that pass every rule (strict) | With a label or pattern on every mark (labeled) |
|---|---|---|
| White | mulberry, green, black | + orange, terracotta (5) |
| Mulberry, sage + yellow | none: sage and yellow are 1.44:1 apart | + orange, white (4) |
| Mulberry, lime + orange | lime, orange, gold | 3 |
| Black, sage + yellow | none: same pair | + terracotta, white, green, orange (6) |
| Terracotta | white, salmon, black | 3 |
| Green | yellow, black (2) | + white (3) |
| Yellow | mulberry, green, black | + terracotta (4) |
| Salmon | mulberry, terracotta, black | 3 |

Two of the original styles (sage + yellow on mulberry and on black) predate the 1.5:1 lightness rule; the pair is colorblind-safe but close in grayscale and print.

**Decision (made).** The crew adopted the "labeled" tier. It relaxes two rules (lightness 1.2:1 instead of 1.5:1, color-blind difference 12 instead of 20). Those colors are distinct for most readers but not reliably in grayscale or with color blindness, so every mark also carries a direct label or a pattern. That is the only way past 3 colors without changing the palette.

**Plan from here.**
1. ~~Search for valid 3-, 4- and 5-color sets on each background.~~ Done.
2. ~~Decide on the labeled tier.~~ Adopted.
3. For ordered groups (low to high, age bands), add sequential ramps for the colored backgrounds, as the white background already has.
4. Update every format that carries the styles: the Vega-Lite configs, matplotlib styles, ggplot2 theme, D3 module, and the chart maker, using `tokens/chart-sets.json`.
5. ~~In the chart maker, allow more than two groups up to what the style supports.~~ Done in `chart.html`: each style takes as many number columns as its labeled set (3 to 6). The first group stays solid and later groups get a pattern (diagonal stripes, dots, horizontal stripes, crosshatch, vertical stripes) in bar, horizontal bar and stacked charts; line charts label each line at its right end; a dot plot stays at two groups. Pick more columns than a style shows (up to 12) and the largest groups by total are kept and the rest are added up into one "Other" group, with a note naming what it contains and the alt text saying so. Percent-formatted data is refused instead, since percentages cannot be added; a dot plot keeps its first two groups.
6. Still open: the Vega-Lite, matplotlib, ggplot2 and D3 files do not use the sets yet, and sequential ramps for colored backgrounds are not built.

**Done when** the chart maker offers every group count a style supports, refuses the rest with a clear message, and a color-blind simulation of each style's output passes.

### Proposed palette additions (for Elva to review)

Two new colors would give charts more room without changing any existing color. Jon likes these two; the exact hues are open for Elva to adjust.

| Color | Hex | What it adds |
|---|---|---|
| Moss | `#535E2F` | A deep olive green. The single best addition we found: white, black and yellow backgrounds each go from 3 to 4 colors under the strict rules. |
| Deep teal | `#206173` | The palette's first blue-leaning color. Adds one more color on white, black and yellow when marks are labeled. |

Measured with the same rules as the color-set search (3:1 mark contrast, 1.5:1 lightness gap, color-blind delta E of 20 or more for strict; 1.2:1 and 12 for labeled):

- Strict sets: white, black and yellow go from 3 to 4. Green stays at 2. Terracotta, salmon and mulberry stay at 3.
- Labeled sets (a label or pattern on every mark): total across the 7 backgrounds goes from 29 to 33.
- Tried and set aside: a blush tint (`#F9BECF`) and an indigo (`#332A88`). The indigo only helped green, by one color.

Nothing in the tools uses these yet. If Elva approves, add them to `tokens/`, the Vega-Lite, matplotlib, ggplot2 and D3 files, and `chart.html`, then rerun `tools/chart_color_sets.py --write`.

### Prepare your data (chart maker)
Filters and reshaping that need no coding, in the browser: year range, keep-rows-where, group and count, pivot a category into columns, percent of total, change since a start year, indexed to 100, rolling average, top N plus Other.

### Out of reach without a Claude session
Maps and district shading, pie charts, new chart types, cleaning messy data, and deciding what a chart should say. The chart maker points to `SKILL.md` for these.

## Public data charts (a separate surface; exploring, not committed)

**The idea.** A site like FRED, where an organization maintains the data and the public builds charts from it. For CPUF that would be a Philly and/or Pennsylvania data site, not the brand kit.

**Why it is not the brand kit chart maker.** The chart maker is for us, and the worst outcome there is an ugly graphic. A public builder puts the CPUF name on charts made by people we do not know, from data we are known for, and readers take those charts as CPUF speaking. Pennsylvania resolutions show the risk: passed resolutions fall from 1,422 (2015-16) to 81 (2021-22) because the Senate stopped adopting commemorative resolutions, not because anything collapsed. Anyone could chart that and call it a trend.

**What FRED gets right.** Its strength is the methodology page on every series (definition, units, source, revisions, last updated), a fixed menu of transformations, and charts that link back to the series page so a screenshot can be checked.

**Guardrails before outsiders can chart our data**
1. Curated series, not raw tables. Each has a definition, caveats and a named reviewer. "Bills by year" yes; "upload anything" no.
2. A fixed menu: date range, chamber, per-year or per-session, count or share. No free axis settings, no dual axes, bars start at zero, and a minimum range so a short window cannot fake a trend.
3. Titles and notes written from the series definition, not by the user. A caveat prints on the chart whenever it applies (a resolutions series always carries the 2021 practice-change note).
4. Provenance on every chart: source, data version, retrieval date, and a permalink that regenerates the chart from the data.
5. Clearly not CPUF's own graphics: a "made with CPUF data" treatment that is distinct from our editorial charts and says it is not an endorsement.
6. Interactive embeds before downloadable images, because an embed keeps the permalink attached. Any image export carries the source and a visible URL.
7. Pinned data versions, so a chart cannot change silently after it is shared.

**Where it lives.** With the data. `pa-legislature-data` already publishes a site to GitHub Pages; the series definitions and caveats belong in that repository, where they are reviewed in git. The brand kit supplies the look and the chart renderer; each data repository owns its series catalog and methodology. The chart-ready tables are already published there (`charts/bills_by_year.csv` and `charts/catalog.json`).

**Stages**
1. Now: the brand kit chart maker stays internal.
2. Next: curated charts on the Pennsylvania data site, authored by us, each with a permalink and a methodology note, starting with bills by year. No user-generated charts, so no risk, and it shows whether anyone wants more.
3. Later, if there is demand: a limited explorer with the guardrails above, starting with two or three series.

**The real limit is review capacity.** FRED has methodology staff; we are volunteers. Every series is a standing promise to keep it correct, so the number to start with is small.

**Open questions**
- Who is the audience: journalists, council staff, advocates, the general public?
- What does one bad chart cost us, and who signs off on a series?
- Do we want image downloads at all, or only embeds?

## Designer (make.html)
- Templates beyond the headline layout: a big number, a quote, an event announcement.
- An optional photo background with a color overlay that keeps the text readable.
- A shorter "alt text" helper like the one in the chart maker.

## Checks we still owe
- Test the designer and chart maker in Safari, Firefox and on phones.
- Platform image sizes change; recheck them every quarter (last checked December 2026).
- `brand.yml` has not been run inside Quarto or Shiny.
- The font download in `cpuf_fonts()` (R) has not been tried on a machine that lacks `curl`.
