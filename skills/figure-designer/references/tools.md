# Figure tool matrix

Choose by the user's requested format, the type of evidence and how the
figure will change. Preserve any required software and venue constraints.

| Task | Suitable options | Watch for |
| --- | --- | --- |
| Mixed text, images, icons and arrows | PowerPoint, Keynote, Figma or SVG | Keep labels editable, retain credits and check embedded photos at print size. |
| Mechanism, architecture, feedback loop | draw.io, SVG, TikZ or PowerPoint | Align components and trace every arrow after layout changes. Keep the native source. |
| Reproducible diagram variants | SVG with HTML/CSS or programmatically generated PDF | Compare alternative arrangements with identical content. Use vector print or direct export. Check the PDF for rasterised layers. |
| Quantitative plots | Matplotlib, Seaborn or PGFPlots | Preserve data, transformations and plotting code. For an existing spreadsheet use a linked editable chart if requested. |
| Equations, short algorithms and tables | LaTeX, TikZ or editable document objects | Typeset symbols and align units. Keep formulas and code readable at final size. |
| CAD, simulation and measurement views | Native engineering export plus vector annotation | Preserve physical dimensions, views, coordinate systems, colour scale and processing history. |
| Interactive supplement | Plotly or another requested interactive tool | For print, include a static view that does not require hovering to read the values. |

## Handoff

- When producing files, retain the editable source and any inputs needed to
  regenerate the figure. A source from an existing workflow may be enough.
  Avoid manual data edits in a drawing tool after plotting.
- Keep private material local unless its external use is authorised. For
  photographs, UI evidence, specimens and generated model outputs, preserve the
  supplied content. Never fabricate or reconstruct missing evidence from a
  description.
- For a conceptual image, distinguish illustration from research data.
  Use direct geometry for precise symbols, labels, dimensions and arrows.
- Check the actual exported file in context with [design rules](design-rules.md).
  Report which outputs were produced and which could not be verified.
