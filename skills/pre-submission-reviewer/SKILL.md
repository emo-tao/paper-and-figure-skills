---
name: pre-submission-reviewer
description: >-
  Reviews draft papers and pre-submission proofs for evidence, structure,
  writing, grammar, citations, typesetting and figure quality. Delivers
  prioritized findings and proposed fixes. Use for a review, an audit
  before submission, or focused proofreading of a manuscript.
  论文审阅、投稿前自查、图表与证据核对、论文校对。
license: CC-BY-4.0
---

# Pre-Submission Reviewer

## Overview

Review the supplied material within the requested scope. Report
prioritized findings and concrete suggestions. Leave the manuscript,
bibliography and figures untouched unless the author explicitly asks
for edits. Preserve their intended meaning, uncertainty and voice.
For a narrow request, use only the relevant dimensions and avoid a
whole-paper verdict.

## When to use this skill

- Reviewing a full manuscript, excerpt, revision, submission or camera-ready proof.
- Checking a figure, citation, argument or specific writing concern in a draft.

## When NOT to use this skill

- Planning before a draft exists (`tech-paper-template`) or writing new prose (`paper-writer`).

## Core procedure

### Step 0: paradigm and venue fit

Adapt the review to the research method and venue.

- **STEM / technical** (CS, engineering, materials, chemistry): weight
  the Introduction chain, contribution-to-section mapping, baseline
  coverage, controls supporting attribution and figure quality. Benchmark
  papers additionally get coverage, reproducibility, and
  contamination checks. Chemistry and materials get characterization
  completeness, purity, controls, replicates.
- **Humanities** (literature, history, philosophy, discourse
  analysis): weight whether the thesis is explicit and defensible,
  core concepts pinned down and stable across sections, the
  literature genuinely engaged, and the material (texts, archives,
  cases) able to carry the claims. Do **not** demand baselines or
  ablations here. Check whether sub-arguments build on each other
  and whether conclusions outrun the material.
- **Empirical social science**: weight operationalized research
  questions, sampling and data-source justification, statistics
  matched to data types, conclusions bounded by the sample. For
  theory papers, evaluate proofs and stated assumptions.
- **Finance / economics**: weight identification credibility,
  endogeneity handling, robustness checks (their absence is a
  first-round flag), and economic versus merely statistical
  significance.
- **Law**: weight the accuracy of statutes, case numbers, and
  holdings (an invented or wrong citation is rejection-level), the
  clarity of the interpretive approach, and whether comparative
  arguments state their scope.

Use the user's brief and the applicable venue or thesis rules. Distinguish
mandatory requirements from lab preferences and recommendations below.
Verify the current instructions for the target venue and track when making
compliance claims, including anonymity and AI disclosure where relevant.
If the rules, PDF or full text are unavailable, state what remains
unverified. Ask only for missing context that materially changes the review.

Flag a demonstrable mismatch with the venue's scope. Suggest alternatives
when useful and supported by their actual calls.

### Step 1: Dimension 1 Macro logic review

Use [logic and structure](references/logic-and-structure.md). Identify
the motivating tension and summarize the central contribution in two
or three sentences as a reading test. If the reader must guess, locate
the missing connection.

- Trace each major claim from abstract and introduction to method,
  result or proof, then to the conclusion. Record exact locations.
- For comparisons, check group definitions, metric, units, operating
  conditions, sample and uncertainty. Recompute headline changes where
  possible. Separate relative changes from percentage points and
  simulations from measurements. Treat unmatched comparisons cautiously.
- For causal attribution seek a control, ablation or equivalent design
  ruling out alternatives. Scope claims to available evidence. Look for
  meaningful failures, limitations and negative results. Assess whether
  the conclusion explains implications beyond the abstract.
- Check names, numbers, conditions and cross-references in the body,
  figures, tables and appendix against each other.

**Citation and novelty checks**. In a full review check references for
existence and identity (title, authors, year, version and identifier where
available), duplicates and actual support for the attributed claim. Use
original papers or reliable scholarly records. Metadata alone cannot
verify a reported result. Track how many entries were checked, for what
purpose, and which are unresolved. Do not turn a failed lookup into a
claim of fabrication.

When novelty or coverage is in scope, compare close prior work by task,
setting, method and result. Preserve confidentiality. Use nonsensitive
public terms for search. Never upload drafts or confidential text.
Document any limits of retrieval. Missing prior work matters in
proportion to its effect on interpretation or credit.

### Step 2: Dimension 2 Writing details review

Can each paragraph be summarized in one sentence? Flag overloaded
paragraphs or unexplained jumps. Check that the introduction establishes
the problem without premature implementation details, and that abstract
claims state interpretable results under appropriate conditions. Paragraph
length and section order are prompts for judgment.

### Step 3: Dimension 3 English grammar review

For English text, use [grammar checks](references/grammar-rules.md).
Separate grammar errors from preferences in tense, voice or dialect.
For other languages, review clarity in that language. Include captions.

### Step 4: Dimension 4 Typesetting and format

Use [LaTeX checks](references/latex-rules.md) when source is supplied.
Inspect both source and final PDF when available. For Word manuscripts,
review the editable document and rendered pages if accessible. Check unresolved labels,
numbering, citation rendering, stray comments, appendix references, spacing,
orphaned lines, page limits and required submission metadata. State which
artifacts were actually inspected. Never infer source compliance from a
screenshot or PDF layout from extracted text.

### Step 5: Dimension 5 Figure quality review

Use [visual checks](references/forbidden-patterns.md). First read the
key figures and tables independently, then their captions. What finding
and scope would a reader infer? Compare this with the text. Inspect
rendered pages at final size for legibility. Report inaccessible images
or unrendered pages as unchecked.

### Step 6: Language and punctuation scan

Consult [context checks](references/forbidden-patterns.md). Inspect
promotional wording, stock phrases and distracting punctuation in
context. Word counts alone cannot establish AI authorship, misconduct
or severity. Honor a supplied project style sheet.

### Step 7: Section-by-section review

Use [section guidance](references/section-guides.md) for the applicable
sections. Match by function even if headings or order differ. Consolidate
repeated symptoms of the same problem.

### Step 8: Integrity gate

Apply the checks below before returning the requested review.

## Severity taxonomy

- **CRITICAL**. A demonstrated submission blocker or central invalidity,
  such as confirmed failure of a binding page limit, a reversed main
  result, or a material integrity problem supported by evidence.
- **MAJOR**. A flaw that changes how a result can be interpreted or
  reproduced, such as an unaddressed confound, an unsupported key claim,
  or an unreadable axis that hides the comparison.
- **MINOR**. A local correction improving clarity or presentation.

Assess the effect on readers. Keep preferences separate. Missing
materials are review limits unless there is evidence of an omission
in the manuscript itself.

## Integrity gate

Check silently before replying.

1. Ground findings in exact locations and short quotations or observable
   details. For an omission, identify the passage that depends on it and
   what was checked. Do not invent text, requirements, sources or numbers.
2. Give a specific consequence and minimum viable fix. Preserve qualifiers.
   For English grammar findings, identify the applicable rule.
3. State coverage honestly, including unreviewed sections, unreadable
   materials and unresolved citations. Avoid a blanket assurance from a sample.
4. Match severity totals to unique findings. Any unresolved CRITICAL
   precludes recommending submission. Avoid predicting acceptance.

## Output format

For a full review, start with the main conclusion, scope and up to three
priorities. Give severity counts and group findings by dimension where
useful. For focused work, answer the actual question directly.

| Location and evidence | Severity | Consequence | Suggested fix |
|---|---|---|---|
| Page, section, figure or line and observable issue | CRITICAL / MAJOR / MINOR | What changes for the reader | Specific revision or verification |

Close with outstanding checks and, when warranted by coverage, a submission
recommendation. Give a 1–10 score only when requested and explain its
basis. If no findings are supported, say so and state the limits.

Additional guidance from Zhuang Liu Lab's [Writing Guide](https://github.com/zlab-princeton-internal/writing-guide/blob/main/README_CN.md) and [Figure & Table Guide](https://github.com/zlab-princeton-internal/figure-guide/blob/main/README_CN.md).

## Sources and license

Adapted by emo-tao from [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills/tree/4bd3fef393e5ffc891c74309a5ef6c5ad3ad12c8/skills/pre-submission-reviewer). Copyright (c) 2026 Yuyu Luo (methodology) and contributors. This adaptation follows the [repository license](https://github.com/HKUSTDial/Supervisor-Skills/blob/4bd3fef393e5ffc891c74309a5ef6c5ad3ad12c8/LICENSE), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The front matter retains the original CC BY 4.0 label, which differs from the upstream repository license.

The two guides by Zhuang Liu are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [sources and changes](https://github.com/emo-tao/paper-and-figure-skills/blob/main/NOTICE.md).
