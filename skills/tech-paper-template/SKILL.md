---
name: tech-paper-template
description: >-
  Plans a technical paper before drafting. Builds a thinking template
  linking research question, challenges, approach, claims, evidence
  and figures, with four consistency checks. Use for paper skeletons,
  logic chains, brainstorming and preparing advisor meetings.
  论文构思、论文逻辑框架、贡献与证据梳理、论文图表规划。
license: CC-BY-4.0
---

# Tech Paper Template

## Overview

Help the author decide what the paper can credibly claim and what
readers need to see to judge that claim.

The default output is a thinking template and a consistency report.
For a focused planning request, return only the relevant part. Keep
planning distinct from drafting (`paper-writer`) and review of an
existing manuscript (`pre-submission-reviewer`). No other skill or
prior approval of the research idea is needed to sketch a plan.

## When to use this skill

- Brainstorming a technical paper, preparing an advisor meeting or planning before drafting.
- Auditing an argument, positioning the paper, or planning which evidence and figures support its claims.

## When NOT to use this skill

- Dedicated benchmark protocol design, figure production, drafting or submission review.

## Core procedure

Apply the author's brief and target venue or thesis requirements first.
The examples and counts below are adaptable planning aids. Distinguish
author-supplied facts, verified sources, planned tests and unresolved gaps.
Never invent prior-work defects, data, citations, figures or outcomes.

### Step 1: Paper-type positioning

See [positioning criteria](references/paper-types.md).

Decide Technique versus New Problem/Setting. In Technique, the Key
Idea carries the narrative and Our Goal is a short bridge. In New
Problem/Setting, Our Goal is the contribution and the Key Idea
justifies feasibility.

For mixed contributions, choose a primary framing and explain the
secondary one. For benchmark or empirical work, adapt the cells to the
question, design, controls and validation instead of forcing a new method.

### Step 2: Fill the thinking template

Read [cell guidance](references/thinking-template.md) when filling the table.
Use [examples](references/worked-examples.md) only for structure.

1. Establish a concrete situation and a genuine tension. What fails under which conditions, which goals compete, or which observation challenges a belief? If still speculative, state it as a question.
2. Name the relevant prior approaches and the particular gap. Flag unsupported claims of consensus or novelty for verification.
3. State the key idea or research goal plainly. Give the reader a two- or three-sentence account of the main contribution and how to assess it. Keep implementation details in the methods outline.
4. Derive real challenges and the design choices that address them. Shared solutions are fine when their roles are clear.
5. For each substantive claim, plan the comparison, evidence and limits in the same template. Include a failure condition or disconfirming test where useful. Keep projections separate from observed results.
6. Plan the key figure or table around the comparison a reader should understand at a glance. Specify what the caption must explain. Defer peripheral details. If a proof or text suffices, use that.

### Step 3: Run four self-consistency checks

See [checks and examples](references/consistency-checks.md).

Run each check:

1. **Limitations to Key Idea**. Does the Key Idea or Goal address
   the stated Limitations? Mark residual limits explicitly.
2. **Key Idea to Challenges**. Do the Challenges arise naturally
   from implementing the Key Idea? If not, the challenges are
   potentially invented. Trace them to a real obstacle.
3. **Challenges to Methodology**. Trace each material obstacle to a response. Explain shared steps and any unresolved obstacle.
4. **Methodology to Contributions**. Trace each claim to a method, result or proof and its location. Check whether the comparison actually tests the claim and the conclusion stays within the tested scope.

Use **pass**, **gap** (missing or planned evidence), or **fail** (contradiction), with a reason. A planned test is normal in a proposal. It becomes a defect if presented as proof.

### Step 4: Generate methodology outline

Use the methodology outline in [cell guidance](references/thinking-template.md).

Outline the central method or analysis in the order needed to
understand the evidence. Reserve space for essential setup, comparator,
uncertainty and checks. Plan a conclusion that adds an interpretation,
limit or implication beyond the abstract.

### Step 5: Integrity gate

Check the plan against the supplied material. Can a reader identify the
problem and contribution, follow the four links and tell which claims
still need testing? Treat a contradiction invalidating the central idea
as CRITICAL, missing support for a claimed finding as MAJOR and local clarity
issues as MINOR. A missing detail outside the requested scope or an
unusual paragraph count is not a defect.

### Step 6: Output

Use the following shape where appropriate. Repeat rows by need. When
information is missing, give the most useful next test or question.

## Output format

### 1. Paper-type positioning

Give a one-line rationale and the concise contribution summary. For a proposal, state what is being tested without predicting success.

### 2. Thinking template

| Stage | Your content |
|---|---|
| Research background | Scenario, stakes and tension |
| Limitation | Prior approach, condition, source or verification gap |
| Key Idea / Our Goal | One central mechanism or question |
| Challenge | Why the obvious alternative may fail |
| Methodology | Topic sentence and linked steps or controls |
| Contribution | Claim, section, matched comparator or proof, metric and units if relevant |
| Evidence for that claim | Observed or planned, locator, uncertainty, failure condition and scope |
| Figure or table plan | One takeaway, encoding, comparison conditions and caption essentials |
| Conclusion | Interpretation and limits beyond the abstract |

### 3. Self-consistency checks
For each of the four links above, record the status, reason and applicable evidence.

### 4. Severity summary

Prioritize material gaps and contradictions. Give up to three concrete fixes, without padding.

### 5. Next step

Identify the most informative missing test, or the section ready to outline. Respect requests for planning only.

Additional guidance from Zhuang Liu Lab's [Writing Guide](https://github.com/zlab-princeton-internal/writing-guide/blob/main/README_CN.md) and [Figure & Table Guide](https://github.com/zlab-princeton-internal/figure-guide/blob/main/README_CN.md).

## Sources and license

Adapted by emo-tao from [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills/tree/4bd3fef393e5ffc891c74309a5ef6c5ad3ad12c8/skills/tech-paper-template). Copyright (c) 2026 Yuyu Luo (methodology) and contributors. This adaptation follows the [repository license](https://github.com/HKUSTDial/Supervisor-Skills/blob/4bd3fef393e5ffc891c74309a5ef6c5ad3ad12c8/LICENSE), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). The front matter retains the original CC BY 4.0 label, which differs from the upstream repository license.

The two guides by Zhuang Liu are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [sources and changes](https://github.com/emo-tao/paper-and-figure-skills/blob/main/NOTICE.md).
