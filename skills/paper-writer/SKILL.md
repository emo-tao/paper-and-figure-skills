---
name: paper-writer
description: >-
  Draft or revise a paper, abstract, introduction, technical discussion or
  other manuscript section using the author's evidence. Includes targeted
  revision advice on supplied prose. 论文写作、摘要与引言起草、结果讨论、按要求改稿。
  Use for prose across STEM and non-STEM fields. For an outline alone or a
  submission audit, use the corresponding planning or review workflow.
license: CC-BY-NC-SA-4.0
---

# Paper Writer

## Overview

Work at the requested scale. Draft or revise when explicitly requested.
For feedback only, give localized suggestions with reasons and leave the prose
and files intact. When both are requested, keep feedback outside the manuscript.
Preserve the author's interpretation, degree of certainty and voice.

This skill draws on Zhuang Liu Lab's [Writing Guide](https://github.com/zlab-princeton-internal/writing-guide/blob/main/README_CN.md)
and [Figure & Table Guide](https://github.com/zlab-princeton-internal/figure-guide/blob/main/README_CN.md).
Treat the guides as defaults. Follow the user's scope, actual venue or school requirements
and the field's conventions before applying stylistic preferences.

## Hard rules

These hold for every task this skill performs:

1. Every factual claim has one of three origins: the user's materials, this
   session's verified retrieval, or field common knowledge that carries no
   numbers, names, or comparisons. Model memory is never a source.
2. Delivered prose contains zero bracketed placeholder tags of any kind. A
   claim without a source is resolved by searching, rewriting, or deleting,
   never by tagging.
3. Source study details from the author's records. Attribute external
   work explicitly. Do not invent mechanisms, measurements, or procedures.
4. Claim strength never exceeds evidence strength.
5. Real results and planned or expected results are phrased differently and
   never mixed.
6. Internal planning never leaks into the output.

See [Evidence discipline](references/evidence-discipline.md) for the source hierarchy.

## When to use this skill

- "Write this idea into an English introduction paragraph."
- "Draft the Discussion in the style of a specific venue."
- "Write a full first draft of the paper."
- "Turn these notes into a Methods section."
- "Produce an abstract."

## When NOT to use this skill

- For a figure design brief alone, use `figure-designer` if available.
- A logic skeleton alone belongs to `tech-paper-template`. A submission audit
  belongs to `pre-submission-reviewer`. Idea evaluation and pure translation
  are separate tasks. No other skill is required to draft a section.

## Workflow

Use the drafting phases for prose requests. Scale the evidence check and
review to the requested text. For feedback only, identify the exact passage,
its effect on the reader and the smallest useful change. Skip drafting and
file creation. Follow the user's browsing and editing limits throughout.

### Phase 1: Scope

Establish scope from the material supplied.

- Match the requested format. For full drafts use an evidence map and
  blueprint outside the manuscript. Keep a fragment's inventory internal.
- Select conventions by method, e.g., empirical study, theoretical or
  conceptual argument, legal analysis, close reading or synthesis.
  Ask only when a missing detail materially changes the answer.
- Draft mode permits explicitly marked missing table values. Only call a
  manuscript final or submission-ready when material issues are resolved.

### Phase 2: Evidence

Read available records before asking for missing material. For every
substantive claim, identify the supporting passage, table or measurement
using [evidence discipline](references/evidence-discipline.md). Use scholarly
indexes or primary texts for outside evidence when needed and allowed.
If external retrieval is unavailable or excluded, use supplied material to
its actual depth and identify consequential checks left undone.

The author's records determine what the study did. If sources disagree,
flag the conflict and avoid selecting a favorable result. Narrow or omit
unsupported claims and describe material gaps separately.

### Phase 3: Blueprint

| Case | Route |
|---|---|
| STEM sections, including introductions | [Section guidance](references/section-guidance.md). For finer points use [section conventions](references/section-conventions.md), adapting tense to the target publication. |
| Non-STEM | Plan the claim, supporting material, reasoning and purpose of each paragraph. Respect the field's standards for evidence and argument. |
| Benchmark papers | Clarify what is evaluated, where earlier tests fall short, what the new benchmark measures and what checks establish its validity. |

For a full paper, keep a working blueprint with section roles, main claims,
evidence IDs and open gaps. Test the argument in two or
three sentences. What concrete problem, trade-off or conflicting observation
motivates this work? What changed, and what evidence under what conditions
supports that contribution? Do not manufacture a conflict. Give the decisive
test or argument room before side analyses. Keep this check outside the prose.

### Phase 4: Draft

1. **Write from the evidence map.** Before drafting a paragraph identify
   its claim and source. Keep planning notes outside the manuscript.
2. **Evidence level caps claim strength.** L1 supports only what the material
   actually establishes. L2 allows directional summaries, L3 bibliographic
   claims and L4 nothing.
3. **Separate real from planned results.** Use observational language only for
   completed measurements, explicitly qualify real preliminary data, and
   describe unrun tests as plans. A hedge cannot supply missing evidence.
4. **Keep one point per paragraph.** If it takes two independent sentences to
   summarize the point, split it. Define necessary abbreviations on first use,
   keep terminology stable and support claims of consensus with sources.
5. **Repeat with a purpose.** Highlight the contribution early. Each later
   mention should add context, evidence, interpretation or a boundary. Align
   units, values, conditions and uncertainty across sections and captions.
6. **Match the task.** For a full manuscript write the abstract last. For a
   single section deliver only the requested scope.

For doubtful specifics consult the examples in section 5 of the evidence guide.
Never infer a mechanism from a trend, a real-world guarantee
from a simulation, or an experimental protocol from field convention.

### Phase 5: Review

1. Check claims, references, prose and figures against the relevant parts
   of the [verification checklist](references/verification-checklist.md).
   For language edits, use the [tone checks](references/ai-tone-guardrails.md)
   and [phrasebank](references/academic-phrasebank.md) selectively. Prefer
   precise technical terms over cosmetic synonym changes.
2. For drafts with citations, use the [verification ladder](references/verification-ladder.md).
   Resolve or explicitly suspend uncertain entries. Distinguish checking a
   bibliography from verifying the evidence behind a sentence.
3. For submission checks compare source and rendered PDF when available,
   including captions, cross-references and appendix values. Report what
   could not be inspected. Check target AI disclosure rules when relevant.

### Phase 6: Deliver

For a requested draft, follow [prose delivery](references/prose-delivery.md).

- Respect any requested delivery format. By default return a single section
  in chat and a full manuscript as a file. Include supporting references.
  Keep the evidence map and blueprint out of the manuscript.
- State material verification limitations separately, including when required
  independent checks fell back to a less reliable method.

## Proactive literature searching

Search by concept, competing approach and application as needed. Stop when
the essential baselines and relevant sources are covered or remaining gaps
can be stated precisely. Citation counts and search rounds are not quotas.
Use the most directly relevant work. Verify which version supports the claim,
prefer its published version when equivalent, and deduplicate preprints.
Check any statement of prior consensus against the cited text.

## Citations and references

Use the requested or venue style. Otherwise use numeric citation-sequence.
Check the bibliography in both directions. Consult [citation style](references/citation-style.md)
for reference formats, missing fields and alternate styles.

## Output language

Follow an explicit language request first, then the manuscript language
and target publication. Keep a Chinese manuscript in Chinese unless asked
to translate. For a new draft with no language cues, mirror the request.

## Sources and license

Adapted by emo-tao from [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills/tree/4bd3fef393e5ffc891c74309a5ef6c5ad3ad12c8/skills/paper-writer). Copyright (c) 2026 Yuyu Luo (methodology) and contributors. This adaptation follows the [repository license](https://github.com/HKUSTDial/Supervisor-Skills/blob/4bd3fef393e5ffc891c74309a5ef6c5ad3ad12c8/LICENSE), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

The two guides by Zhuang Liu are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [sources and changes](https://github.com/emo-tao/paper-and-figure-skills/blob/main/NOTICE.md).
