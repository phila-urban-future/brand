# Accessibility checklist

Run this before anything goes out: a chart, graphic, page, deck or PDF. Skip lines that don't apply, such as keyboard use for a printed chart. If something fails and can't be fixed, say so when you hand the work over.

The CPUF and Build Philly Now brand kits share this file and `tools/check_colors.py`. Change both copies together.

## Color

- [ ] Small text has 4.5:1 contrast or better. Large text, chart marks, icons and controls have 3:1.
- [ ] Colors that appear together pass one of the two tiers below, in normal, protan, deutan and tritan vision.
- [ ] Meaning never depends on color alone. Add a label, a pattern, grouping or position.
- [ ] It still reads in grayscale.

| Tier | Contrast with background | Lightness between any two marks | Color distance between any two marks | Also needed |
|---|---|---|---|---|
| Strict | 3:1 | 1.5:1 | 20 | Nothing |
| Labeled | 3:1 | 1.2:1 | 12 | A direct label or pattern on every mark |

Test colors with the script. It names each pair that fails:

```bash
python3 tools/check_colors.py --on "#FFFFFF" "#1A1A1A" "#8A8A8A"
```

Colors that miss both tiers can still work when every group carries its own name right on it or beside it, so nobody has to match a color to a key. Note the exception where the colors are set.

## Text and images

- [ ] Readable at 200% zoom, and on a phone without scrolling sideways.
- [ ] Alt text gives the finding, not "chart of".
- [ ] Every chart has its numbers nearby as text or a table.
- [ ] Text inside a share image also appears in the post.

## Use

- [ ] Everything works by keyboard, in a sensible order, with a visible focus outline.
- [ ] Touch targets are at least 24 by 24 pixels.
- [ ] Motion respects the reduced-motion setting.
- [ ] Form fields have labels, and error messages say how to fix the problem.

## AI agents and other software

- [ ] The main facts are in the page's HTML, not only in a canvas, an image or a script.
- [ ] One h1, headings in order, and real tables with header cells.
- [ ] Data has a stable link, a date, a source and column definitions.
- [ ] PDFs have real text and tags.

## Before publishing a page

- [ ] Run an automated check, then go through it by keyboard, then once with a screen reader.
