# Context, integrity and figure checks

## 1. Punctuation

Check the target style first. Flag sentence breaks only when they obscure
the logic or conflict with an explicit requirement. For AI-assisted draft
prose, prefer straightforward sentences to gratuitous dashes. Distinguish
ranges, minus signs, technical compounds, source code and direct quotations.

## 2. Language cues

The following words warrant context checks only. Suppress false positives
such as "rigid body" in mechanics, "yielding" in materials science, and
"yet" as a genuine contrast. No single phrase or occurrence count
establishes AI authorship. Look for a testable claim lost behind hype or
filler.

### Innovation hyperbole

innovative, pioneering, revolutionary paradigm, transformative
framework

### Performance hyperbole

superior, surpass, excel, remarkable, unprecedented, achieves
SOTA, breakthrough performance

### Contribution-summary markers

general-purpose, is capable of

### Logical connective markers

notably, yet, yielding, at its essence

### Overused verbs

encompass, differentiate, reveal, underscore, surpass, exhibit
superior capability, exceed, pave the way for, highlight the
potential of

### Overused phrases

profound challenges, stems from, delve into

### Overused adjectives and verbs

rigid, impede

Suggest the most specific supported verb. Preserve necessary terminology.

## 3. Figures and tables

- Read the central graphic on its own, then with its caption. Identify
  the comparison, what changes, units, conditions and takeaway. Check
  whether the figure actually supports that takeaway. For a method
  diagram, trace the key mechanism. Move secondary steps into a later
  figure or appendix if they crowd out the main relationship.
- Look for concrete outputs and informative failures when results are
  visual. In a side-by-side comparison, check matching inputs, scales,
  crops, legends and panel order. In engineering contour plots, check
  common units, color limits, boundary conditions and deformation scale.
- Inspect the final compiled PDF at 100% when available. Compare tick
  labels, legends, symbols and annotations with caption size. Check that
  captions and panels align, key results have enough room, symbols are
  legible, labels do not overlap, and the text references each figure
  and table close to the relevant discussion.
- Zoom in to check plotted lines and lettering. Prefer genuine vector
  plots and diagrams. Inspect raster photos, simulations or generated
  examples for effective resolution. A PDF wrapper alone proves nothing.
- Check readable ticks, labeled scales, stated log transformations and
  suitable baselines. Look for clipped error bars or an undefined spread
  measure. Prefer high contrast and symbols or line styles alongside
  color. Avoid red/green-only contrasts and ornamental 3D, shadows or
  heavy grids that distort values.
- For tables, compare column units and precision. Prefer aligned numeric
  columns, few horizontal rules and no vertical lines where the template
  permits. Emphasize only justified best values with correct metric
  direction. A highlighted row should not imply superiority across
  metrics where the proposed method loses.
- Treat visual conventions as recommendations. A misleading plot may
  invalidate a central inference. A different typeface alone rarely does.

## 4. Overclaim patterns

Overclaims common in draft papers:

- "Our method is state-of-the-art" without qualification. State
  state-of-the-art on which benchmark, under which conditions.
- "Comprehensive experiments" as a contribution. Experiments are
  expected; what was specifically shown?
- "Extensive analysis". Name what the analysis found, not that
  analysis exists.
- "We solve the problem of X". Solving is a strong claim; usually
  the paper improves on X rather than solves.
- "We are the first to". Verify carefully; if the claim is wrong,
  reviewers will find and quote it.

Assess how much the unsupported language changes the central claim.
A broad unsupported generalization warrants narrowing the scope. An
empty adjective may simply need deletion.

## 5. Plagiarism red lines

Never copy sentences from other papers, including the author's
own prior papers without explicit reuse acknowledgement. This
applies to:

- Related Work summaries of prior methods.
- Introduction references to prior work.
- Method descriptions that resemble baseline papers' own
  descriptions.

Document verifiable overlaps and attribution gaps with both source
locations when available. Similarity alone is not evidence of intent.
Suggest appropriate quotation, attribution or author revision. Do
not silently rewrite copied prose or submit text to external detectors.

## 6. Detection heuristics

Use whole words and inspect neighboring text, including negation.
Separate prose from titles, references, literal code and attributed quotes.
If an exhaustive scan is requested, state the material covered and any
unreadable pages. Group repeated issues. Distinguish potential issues
from confirmed violations of an actual rule.
