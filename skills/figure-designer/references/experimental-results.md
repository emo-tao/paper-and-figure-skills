# Experimental results and tables

## Choose the comparison

Identify the variable, unit, comparator, operating conditions, sample unit
and question. Separate observed values from extrapolations. Keep missing
observations visible or disclose omissions. Do not replace missing data with
zero, turn one run into a distribution or combine incompatible protocols.

| Reader task | Useful display | What to check |
| --- | --- | --- |
| Compare magnitudes across groups | Aligned dots or grouped bars | Preserve method order. Give bars a common zero baseline and rectangular ends. Use dots or intervals for small differences near a high baseline. |
| Follow change over time, load or scale | Line with markers | Use meaningful x spacing. Explain log or categorical spacing, show sampling gaps and avoid spurious interpolation. |
| Compare two varying quantities | Scatter | State which direction is better for each axis. Label key points. Let the data determine the favourable region. |
| Read a field, correlation or matrix | Heatmap or contour map | Name the quantity and units on the colour bar. Specify the midpoint if relevant. Annotate selected cells when space permits. |
| Compare variability | Raw points, box plot or interval plot | Show small samples directly. Define grouping, whiskers and interval type. |
| Look up exact values for several metrics | Table | Keep units, precision, denominators and best direction clear. |
| Compare visual outputs | Matched examples | Show a common input, reference when available, outputs and failures. Use consistent crops and disclose any different processing. |

For many metrics with incompatible scales, prefer aligned small multiples or
a table. Use a radar chart only when the shared scale, axis ordering and
normalisation are interpretable. Distinguish axes by labels and units.

## Honest axes and uncertainty

- For lines, dots and scatter, choose limits that show the differences in
  context. Label nonzero ranges clearly and preserve comparable limits across
  panels. A difference plot with a zero reference can show small changes.
  Avoid clipping extrema or hiding overlap. Mark logarithmic scales and
  account for values outside the scale's domain.
- For simulation fields, keep camera, physical units, legend limits, load
  step and deformation magnification consistent across comparisons or explain
  differences. A red region in two separately normalised stress maps does
  not establish equal stress. If independent scaling helps reveal structure,
  label both scales and limit the comparison accordingly.
- Identify independent replicates versus repeated readings. Base intervals on
  actual observations and the stated method. Distinguish spread (SD), precision
  (SE) and confidence intervals. Include the sample size and what each point
  represents. If only means are supplied, show means and disclose the gap.
- Show mixed results honestly. Use the same prominence and order for like
  methods. A label can identify the proposed method without implying it wins.

## Tables and handoff

Align headers with values and give comparable numeric columns consistent
space. Use decimal alignment where useful. Match precision to the measurement
and uncertainty. Do not round away a material difference. Prefer a few
horizontal rules, clear row spacing and no vertical rules if the template
permits. Highlight justified per-column optima sparingly, respecting ties,
uncertainty and the direction of each metric. Avoid bolding an entire row.

For plots, state the source columns, filters, aggregation, scales, visual
encoding and intended width. Retain the data and generating code or editable
chart. For multiple figures, reuse the same terms, colours and type sizes.
Verify the caption and final size with [design rules](design-rules.md).
