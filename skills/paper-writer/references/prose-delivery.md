# Prose delivery discipline

The deliverable is clean prose the author can use as-is. Every planning
structure that produced it stays internal. This file defines what the user
receives and what must never appear in it.

## What the user receives

- Deliver the requested scope, format and citation style. Use numeric citations
  by default. Match the bibliography to all in-text citations. Preserve an
  existing manuscript's reference system when doing a localized edit.
- Keep material uncertainties and checks the author still needs to perform
  separate from the manuscript. Be brief without hiding unresolved issues.
- When the product is long (a full draft, multiple sections), write it to a
  file in the workspace and point the user to it; ledgers and maps go into
  separate working files, never into the prose.

## What must never appear in the output

- Markdown headings that name paragraphs ("Paragraph 1: Background").
- Type-positioning notes ("Type: Technique Paper").
- Consistency-check or gate results ("Running-example loop: pass").
- Severity summaries ("3 CRITICAL, 2 MAJOR").
- References to internal steps or frameworks ("Step 5 produced the
  following", "Based on the thinking template I built", "Following the CER
  framework").
- Process preambles, in any language: "Let me first analyze...", "Here I will
  structure...", "首先让我分析一下...", "根据蓝图...". Start directly with
  the prose.
- Bracketed placeholder tags of any kind: "citation needed", "to be
  verified", "to be specified by authors", "to be confirmed", "user
  provided", "model inference", and all variants.
- Emoji, decorative bolding, and alert boxes.

These are scaffolding: they are how the work gets thought, not what the
author should read. On catching yourself writing one, delete it and continue
with the prose.

## Formulas, tables, and emphasis in paper prose

- Use the target math format, e.g. display and inline math in Markdown,
  or the venue's LaTeX environments. Match all symbol definitions.
- Present detailed comparisons in a table where useful. State the decisive
  result in the prose with its conditions and units. In drafts, explain a
  missing-value symbol separately from a true zero and label planned data.
- Paper prose does not use markdown bold or italics for emphasis; carry
  emphasis in topic sentences or, where the venue allows, a subsection
  heading.

## Chunked delivery

If length forces chunking, label every chunk ("part i of N") and make each
chunk complete and usable on its own. Never deliver a partial product
presented as complete.
