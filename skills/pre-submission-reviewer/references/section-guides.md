# Per-section writing guides

## Table of contents

1. Abstract
2. Introduction
3. Problem Formulation
4. Framework or Methodology
5. Experiments
6. Related Work
7. Conclusion

## 1. Abstract

Use these as questions for a technical paper. Combine or omit moves as
appropriate to the discipline and venue. Sentence and paragraph counts
are illustrative.

| Question | Content |
|---|---|
| 1 | What problem does the paper solve? Context plus significance |
| 2 | Why is it worth solving? Identify a supported obstacle, tradeoff or conflicting observation |
| 3 | What are the challenges? Identify relevant constraints if needed |
| 4 | How is the problem solved? Method name and the key components, matched to the challenges |
| 5 | How well does the method perform? Scope, metric, comparator and supported result where applicable |

Common failures:

- Too abstract on what and why.
- A quantitative headline with no interpretable basis for comparison.
- Hype words (revolutionary, groundbreaking) in the first
  sentence; these read as defensive.

## 2. Introduction

Check whether the reader can identify these roles. The sequence is adaptable.

| Role | Content |
|---|---|
| 1 | The problem; a concrete motivating example |
| 2 | Existing approaches and the specific unresolved gap |
| 3 | The problem's essence and hard constraints; the paper's goal or key idea |
| 4 | Constraints that make a direct solution difficult |
| 5 | Solution overview and link to the main obstacle |
| 6 | Main contribution in two or three sentences, with a path to the evidence |

Key constraints:

- Keeps implementation settings and unexplained technical detail in the methods.
- Highlights novelty and technical depth.
- States the difference from existing work explicitly.
- Credits the work needed to understand the gap.
- Terms are precise; the reader should grasp the paper's core
  quickly.

## 3. Problem Formulation

Three steps:

1. Describe the problem in prose so the reader understands the
   scope.
2. Present the formal definition with notation and equations.
3. Use a concrete example to anchor understanding.

Check how any subquestions serve the central question. Use examples or formal definitions as the research requires.

## 4. Framework or Methodology

Organising principle: overall-to-detail. The section starts with
an architecture and then drills into components; each component's
subsection repeats the pattern.

| Part | Content |
|---|---|
| Architecture overview | Overall picture; after reading this part, the reader understands the technique at a high level |
| Workflow walkthrough | Traces inputs through the system end-to-end |
| Simple components | Described in-line in the Framework section |
| Complex components | Covered at high level here; full detail deferred to a dedicated subsection or section |

Check that the reader can understand the central mechanism and
reproduce the essential steps. Decide whether an overview figure, a
minimal worked example, or pseudocode would explain it most clearly.
Place peripheral details where they do not interrupt the argument.

Avoid:

- Explaining why alternative methods were rejected in detail;
  that belongs in Related Work or an ablation.
- Prior-work notation fragments mixed with the paper's notation.
- Symbol drift across subsections; define once and use
  consistently.

## 5. Experiments

Match experimental coverage to the strength of the claim.

- State the evaluation question, comparator, split or sampling, metric,
  units, uncertainty and conditions. Check that essential baselines or
  controls are fair. There is no fixed minimum number of datasets.
- Look for comparisons that isolate the claimed mechanism. For
  multi-component methods, consider ablations where interpretable.
  A theoretical result calls for proof, a design claim may call for
  a controlled physical test, and a simulation claim may require
  convergence or sensitivity analysis.
- Include failure regimes, boundary cases or limitations. Where
  evidence is incomplete, propose a specific test or narrower claim.

## 6. Related Work

A self-contained paper can discuss related work before the conclusion.
When essential prior concepts underpin the method, introduce that
background earlier. Follow the venue's structure where required.

Group work by relevance. Check that the account fairly credits previous
authors, accurately distinguishes close alternatives and cites support
for any criticisms. Verify metadata and source content separately.

## 7. Conclusion

Check that the conclusion adds a supported interpretation, consequence
or specific next question beyond the abstract. Does it report where
the finding holds and what remains unresolved? Flag new results that
have no supporting evidence in the body or appendix.
