# Roadmap

What the brand kit does not do yet, roughly in the order we expect to do it. Nothing here is promised; it is a shared list so we stop forgetting.

## Charts

### More than two colors
**Why it matters.** The chart maker and every chart style give you two colors. Real charts often need three, four or more groups: three parties, five boroughs, six issue areas.

**Why it is two today.** Each style's colors were chosen by an exhaustive search for combinations that pass all of these at once, on that style's background:
- every mark has at least 3:1 contrast with the background;
- any two marks differ by at least 1.5:1 in lightness, so they stay apart in grayscale;
- any two marks stay distinguishable to people with the common kinds of color blindness (a color-difference score of at least 20 under standard simulations).

Two colors pass easily. Each extra color has to clear those checks against every color already chosen, and on a colored background there are few that do. Green has only two valid pairs.

**Plan.**
1. Re-run the search for sets of 3, 4 and 5 colors on each of the eight backgrounds. Keep the sets that pass; publish the number of colors each style supports. Expect 3 on most backgrounds and fewer on green; 5 or more probably only on white.
2. For ordered groups (low to high, age bands), add sequential ramps for the colored backgrounds, as the white background already has.
3. Where a style cannot reach the number of groups, the chart maker says so and offers the fallbacks: direct labels on the marks instead of a legend, shape or pattern in addition to color, or "top N plus Other".
4. Update every format that carries the styles: the Vega-Lite configs, matplotlib styles, ggplot2 theme, D3 module, `tokens/`, and the chart maker. Add the new combinations to `tokens/pairings.json` with their checked numbers.
5. Lift the two-column limit in the chart maker once a style has enough colors.

**Done when** the chart maker offers every group count a style supports, refuses the rest with a clear message, and a color-blind simulation of each style's output passes.

### Prepare your data (chart maker)
Filters and reshaping that need no coding, in the browser: year range, keep-rows-where, group and count, pivot a category into columns, percent of total, change since a start year, indexed to 100, rolling average, top N plus Other.

### Start from CPUF data (chart maker)
A menu of chart-ready tables read from the data repositories, with filters built from each table's `catalog.json` and the source line filled in automatically.
- First table: Pennsylvania bills by year (`pa-legislature-data`, `charts/bills_by_year.csv`).
- Next: Pennsylvania bills by subject area; Philadelphia City Council bills by year and by area.
- Each table is built and reviewed in its own data repository. The chart maker never defines a metric.

### Out of reach without a Claude session
Maps and district shading, pie charts, new chart types, cleaning messy data, and deciding what a chart should say. The chart maker points to `SKILL.md` for these.

## Designer (make.html)
- Templates beyond the headline layout: a big number, a quote, an event announcement.
- An optional photo background with a color overlay that keeps the text readable.
- A shorter "alt text" helper like the one in the chart maker.

## Checks we still owe
- Test the designer and chart maker in Safari, Firefox and on phones.
- Platform image sizes change; recheck them every quarter (last checked December 2026).
- `brand.yml` has not been run inside Quarto or Shiny.
- The font download in `cpuf_fonts()` (R) has not been tried on a machine that lacks `curl`.
