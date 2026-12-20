# Motivated Example (Figure 1) design

## Table of contents

1. Why Figure 1 matters
2. Paradigm A: Running Example plus Failure Case
3. Paradigm B: Existing vs Ours
4. Paradigm C: Performance Teaser
5. Design principles
6. Tool recommendations

## 1. Why Figure 1 matters

An early figure can establish the question that motivates the paper.
Choose a documented failure, a tension between competing goals or a
case where the evidence challenges an assumption. Place it near the
motivation where practical. The figure number and page depend on the
paper. A reader skimming the figure should see why the problem matters.

## 2. Paradigm A: Running Example plus Failure Case

Show a specific scenario and what goes wrong under the current method.

### Layout

In a side-by-side layout, the first panel shows the input. This may
be a query, photograph or sensor trace. Use the remaining space for
the comparison.

- Panel 2 (middle or centre) shows the baseline output. Mark the exact
  discrepancy with a callout or symbol and label the reference criterion.
- Panel 3 (optional) shows an observed alternative on the same input.
  If only the target is known, label it as a requirement or reference
  and separate it from results. Pair any colour with a label or symbol.

### When to use

- The problem is concrete and the failure is easy to show.
- Text-to-SQL, code generation, visualisation, agent workflows.
- Any case where a side-by-side output comparison exists.

### Canonical example

For a query counting publications per professor, compare an aggregate
over all authors to a count grouped by author. Label it illustrative
if the query and outputs are invented for explanation.

## 3. Paradigm B: Existing vs Ours

Use matched panels for the existing and proposed mechanisms. Keep common
components aligned and identify what changes. Include a shared numerical
input and a short calculation when those help explain the difference.

### Layout

Each column can show the method name, a schematic and an annotation
of the changed step and its consequence, if known.

### When to use

- The contribution is a structural change to the method's internal
  architecture, visible without a specific failure case.
- Visualisation is possible at the mechanism level (operator graph,
  data flow, component layout).

### Canonical example

For two fixture layouts, use the same workpiece, load direction and
viewpoint. Label changed constraints. Show measured deflection or
simulation only when available and identify which it is.

## 4. Paradigm C: Performance Teaser

A carefully designed performance figure placed inside the
Introduction as a preview of results.

### Layout

A compact chart showing a documented comparison with the scope,
comparator and metric named in a short annotation. Show reversals or
trade-offs that change interpretation, even in the preview.

### When to use

- A measured trend, threshold or trade-off is the main contribution.
- A fair comparison can fit into the introductory figure.

### When to avoid

- The selected metric hides a trade-off or the estimates are too
  uncertain to support the intended claim.
- An example or a mechanism diagram would better convey the contribution.

## 5. Design principles

- Sketch the arrangement before investing in detailed artwork.
- Use the same examples, terms, limits and conditions as the supplied
  introduction. If this is the first point where the example appears,
  define it here. Reuse it later when it helps the reader.
- A useful test is whether an unfamiliar reader can identify the
  problem and the role of each panel at a glance.

## 6. Tool recommendations

Choose an editable tool such as PowerPoint or Figma for mixed content,
or SVG for a repeatable layout. Preserve credits for external assets.
Inspect final output at its intended size.

### Code snippets

Prefer selectable, typeset code or pseudocode when a few lines explain
the mechanism. Use screenshots only if the interface itself is evidence.
