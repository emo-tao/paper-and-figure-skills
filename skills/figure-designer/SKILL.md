---
name: figure-designer
description: >-
  Designs or audits scientific figures and tables for papers and theses.
  Use for 论文主图设计、方法示意图、实验图表选型、图注与可读性检查,
  motivation examples, fair comparisons, multi-panel layouts and figure tools.
  For direct Matplotlib rendering use scientific-figure-making when available.
license: CC-BY-4.0
---

# Figure Designer

## Start with the reader's question

Identify the requested deliverable, the question the figure should answer,
the evidence available and the actual space in the manuscript. Respect the
user's scope, data, language and editable format. Apply the target journal,
conference or thesis template before any style defaults. State unresolved
conflicts. Work from a section or a single image when that suffices.

- **Design**. State one takeaway the material supports. If the result is
  unknown, frame the comparison as a question. Suggest a concrete layout
  with panel positions, labels, flows or axes, and the caption where useful.
- **Audit**. Inspect the supplied figure and relevant manuscript pages when
  available. Identify the panel, the likely misreading and the smallest useful
  correction. Keep a review-only request read-only.
- **Produce**. If the user requests an actual figure, use the appropriate
  available workflow, deliver the requested files and check the rendered
  result. For Matplotlib plots, use `scientific-figure-making` if available.
  For faithful editable reconstruction, preserve the original content and
  layout. Offer a redesign separately only if requested. If production is
  blocked, distinguish a specification from a rendered and inspected figure.

## Load only the relevant guidance

| What the reader needs to see | Reference |
| --- | --- |
| Why the problem matters, a counterexample or competing goals | [Motivated example](references/motivated-example.md) |
| How the mechanism works or which step changed | [Solution overview](references/solution-overview.md) |
| Which comparison the data support, including tables and uncertainty | [Experimental results](references/experimental-results.md) |
| Caption, typography, axis checks, placement and export | [Design rules](references/design-rules.md) |
| Editable source, tool choice and handoff | [Tool options](references/tools.md) |

These are roles a figure can play. Choose the number and order of figures
from the argument. An apparatus view, specimen image or boundary-condition
diagram may carry the central idea on its own. For a simple numerical rule,
a worked example or a few lines of pseudocode may communicate more clearly.

## Evidence and quality checks

- Trace each claimed result to the supplied data, panel, table or source.
  Keep measurements, simulation outputs, expected behaviour and illustrative
  sketches distinct. Use mock data only for a requested demonstration and
  label them as illustrative on the figure itself. Leave absent quantities
  unknown. Never invent a favourable output, unit, sample count, uncertainty,
  significance or scale bar.
- For a comparison, hold the input, conditions, frame of reference and visual
  scale constant where meaningful. Disclose differing conditions, unpaired
  cases and incompatible metrics. Include failures when they change the
  conclusion. One example can explain a mechanism but cannot establish its
  prevalence.
- Read just the main figure and caption. Can a reader identify what changed,
  the comparator, conditions and the supported finding or remaining question?
  Cross-check terms, panel letters, values and units against the provided text.
- For a finished figure, apply [design rules](references/design-rules.md) at
  the intended size. Separate observed defects from checks that need a source
  file, raw data or compiled manuscript. A screenshot cannot establish the
  export format or printed font size.

## Return only what helps this request

For a sketch, make it drawable. For a tool question, give the best fit and
the relevant trade-off. For an audit, lead with misleading or unsupported
claims, then legibility or template problems, then optional refinements.
If severity labels help, reserve **critical** for evidence or meaning errors,
**major** for barriers to interpretation or submission, and **minor** for
polish. Name any unresolved issue and what would settle it. Never report an
unperformed inspection as passed.

The guidance on claims, visual comparisons and final-size checks
draws on Zhuang Liu Lab's [Writing Guide](https://github.com/zlab-princeton-internal/writing-guide/blob/main/README_CN.md)
and [Figure & Table Guide](https://github.com/zlab-princeton-internal/figure-guide/blob/main/README_CN.md).

## Sources and license

Adapted by emo-tao from [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills/tree/4bd3fef393e5ffc891c74309a5ef6c5ad3ad12c8/skills/figure-designer). Copyright (c) 2026 Yuyu Luo (methodology) and contributors. This adaptation follows the [repository license](https://github.com/HKUSTDial/Supervisor-Skills/blob/4bd3fef393e5ffc891c74309a5ef6c5ad3ad12c8/LICENSE), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The front matter retains the original CC BY 4.0 label, which differs from the upstream repository license.

The two guides by Zhuang Liu are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [sources and changes](https://github.com/emo-tao/paper-and-figure-skills/blob/main/NOTICE.md).
