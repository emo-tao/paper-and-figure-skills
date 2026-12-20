# Common Patterns for Publication Figures

These patterns are used across the repository for consistent, publication-ready figures. Use them as options when a matching repository style is requested. Set figure dimensions from the publication template before styling. Step-by-step flows that use many of these ideas are in [tutorials.md](tutorials.md); for chart types not covered there, use the closing section of that file and [demos.md](demos.md).

---

## Ultra-wide aspect for multi-metric panels

Use a wide row only if it stays readable at the final width. Otherwise split the panels or move secondary comparisons elsewhere.

- **Example:** `figsize=(45, 12)` or `(28, 6)`.
- **Context:** Some upstream comparison bars use a 3-4× aspect ratio. Check effective font sizes after scaling.
- **Why:** Lets the reader scan left-to-right without squinting; keeps y-axis and legend readable.

---

## Dedicated legend panel

When multiple curves or groups make the legend large, put it in its own subplot so it doesn't cover data.

- **Steps:**
  1. Create one extra subplot (e.g. last in the grid).
  2. Call `ax.set_axis_off()` on that axis.
  3. Build the legend on that axis (e.g. gather handles/labels from other axes and call `ax.legend(handles, labels)` there), or use a single legend that you place in the extra axis.
- **Result:** Data panels stay clean; legend is fully visible.

---

## Categorical bars without x-tick labels

When the x-axis is "method" or "condition" and the legend already identifies them, hide x ticks and rely on the legend/title.

- **Code:** `ax.set_xticks([])` or set tick labels to empty.
- **Use when:** Many methods across multiple metrics; names are in the legend or panel title.

---

## Dynamic y-axis scaling

Use a visible zero baseline for magnitude bars. For small differences, consider a point plot with an explicit range. For signed differences, identify the reference and include zero.

- **Lines and scatter:** Cover the full observed range and any defined error bounds, then choose readable tick intervals.
- **Comparisons:** Use matched scales across directly comparable panels or clearly label exceptions.

---

## Bar edge and hatch for print-safe separation

Bars that differ only by fill can blur in grayscale. Use edges and optional hatching.

- **Edges:** `edgecolor='black'`, `linewidth=1.5`-`3` for clear separation.
- **Hatch:** Same color with different hatch (e.g. `'/'`, `'\\'`, `'.'`) for ablation or subgroups so they remain distinct in print.

---

## Semantic color mapping

For a requested house style use the roles below consistently. Also distinguish series by line style, marker or hatch. Avoid red/green as the only encoding.

- **Blues:** Proposed method / key result.
- **Greens:** Improvements / positive variants.
- **Reds:** Baselines / contrasts / alternatives.
- **Neutral:** Reference or background categories.
- **Highlight:** Single callout only.

See [design-theory.md](design-theory.md) for the full palette and [api.md](api.md) for `PALETTE` and `DEFAULT_COLORS`.

## Related files

- [SKILL.md](../SKILL.md) — When to load this skill
- [api.md](api.md) — `PALETTE`, helpers, validation
- [demos.md](demos.md) — Real scripts mirroring these patterns
- [design-theory.md](design-theory.md) — Visual and color theory
- [tutorials.md](tutorials.md) — Walkthroughs that apply these patterns
