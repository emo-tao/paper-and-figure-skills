# Figure checks for the final manuscript

Use the requested format and venue rules. Treat the examples below as
starting points. For an unrendered plan, give targets and pending checks.

## Format and export

- Keep plots, vectors, labels and line art editable. Prefer a vector PDF
  when accepted. Use native SVG or EPS when requested and supported.
  Export HTML/SVG via vector printing, preserving text where possible.
  Wrapping a screenshot in a PDF leaves its pixels unchanged.
- For photographs, microscope images, scans or genuine raster model outputs,
  keep the original pixels. Use a compatible raster format or embed the
  image with vector annotations. Preserve scale, aspect ratio and provenance.
  Check effective image resolution using the pixel width divided by placed
  width in inches. Compare to the actual venue requirement.
- Inspect the exported file for clipped labels, glyph substitutions and
  lost transparency. For a PDF, inspect text, fonts and drawing/image objects
  if available. A bitmap object may be the intended photograph. Outlined
  letters can be vector even when text selection fails. State what was checked.

## Typography at reading size

- Start at final column or page width. Estimate final type as source points
  times placed width divided by exported width, using the same width units
  and accounting for cropping. A 12 pt label in a 170 mm figure shrunk to
  85 mm becomes 6 pt. Reflow into fewer panels or resize text before export.
- Compare ticks, annotations, axis units and legends to the actual caption
  at 100% in the compiled manuscript. Aim near caption size unless the venue
  specifies otherwise. Adjust for the smallest text and check again.
- A clean sans serif such as Arial or Helvetica often works well. For Chinese
  labels choose an installed CJK face with compatible weight and check glyphs,
  minus signs, Greek symbols and subscripts. Keep manuscript symbols consistent.
  Use bold only where it changes what readers notice.

## Colour and decoration

- Use colour to encode meaning consistently across panels. Pair it with
  direct labels, marker shapes, line patterns or symbols. Check contrast in
  greyscale. Avoid red/green-only contrasts.
- Prefer distinct hues for categories and a perceptually ordered scale for
  magnitudes. Reserve a diverging palette for a meaningful reference value.
- Keep text and thin arrows high contrast. Avoid decorative shadows, gradients
  and pseudo-3D effects. Preserve spatial views when geometry is the evidence.
  Faint dashed grid lines help when values must be read off a curve.

## Caption and placement

- For results, lead with the supported observation and its scope. Identify
  comparison, panels, conditions, symbols, units and the meaning of any error
  bars or shading. Include sample counts where known and relevant. Define
  unfamiliar abbreviations. For a schematic, state the mechanism or reading
  direction and distinguish assumptions from outcomes.
- Give the central message enough space. Keep aligned panels in the same row
  when they answer one question. Balance optical centres including axes and
  headings. Align panel label positions and caption baselines. Avoid unrelated
  plots squeezed beside a key result.
- Check that every figure and table is cited. Aim to place results within
  roughly half a page of first mention when layout permits. Early motivation
  figures can precede the text. Caption location, size and spacing follow the
  target template. Check the compiled pages for gaps and cramped captions.

## Example of a bounded caption

Illustrative only. “At a simulated load of 2 kN, peak displacement was
0.20 mm for fixture A and 0.16 mm for B. Panels (a) and (b) share the
same displacement scale.” Only use such wording when the underlying model,
conditions and figure establish each detail. One load case does not support
a claim about all loads or a measured improvement.

## Data integrity

Check axis units, numerical precision, transformations, legends and missing
values against the source. Use [experimental results](experimental-results.md)
for baseline, uncertainty, table and comparative scale decisions.
