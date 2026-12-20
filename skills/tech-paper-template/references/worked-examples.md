# Filled thinking templates

## Table of contents

1. How to read these examples
2. Example A: Alpha-SQL, Technique
3. Example B: AFlow, Technique with cross-domain framing
4. Example C: LEAD, New Problem/Setting
5. Cross-example observations

## 1. How to read these examples

Each example below is a retrospective filling of the thinking
template. These inherited sketches illustrate structure only. Recheck any paper details and results in the original before citing them. The case numbers 6.1–6.3 refer to the [upstream examples](https://github.com/HKUSTDial/Supervisor-Skills/blob/4bd3fef393e5ffc891c74309a5ef6c5ad3ad12c8/skills/tech-paper-template/references/worked-examples.md), not to local files.

## 2. Example A: Alpha-SQL, Technique

### Paper-type positioning

Technique Paper. Text-to-SQL is well-established; contribution is a
new inference-time mechanism (MCTS search).

### Filled template

| Stage | Content |
|---|---|
| Research background | Text-to-SQL for enterprise analytics. Production use by analysts who do not know SQL. Recent work: OpenAI Codex, DIN-SQL, DailySQL |
| Limitation 1 | Single-pass prompting fails on complex multi-table JOIN queries |
| Limitation 2 | Fine-tuning on each schema is expensive and does not generalise |
| Key Idea | Use Monte Carlo Tree Search at inference time to explore SQL candidates and score them via execution feedback |
| Challenge 1 | SQL candidate space is combinatorial; naive search is intractable |
| Challenge 2 | No trained critic is available for inference-time reward |
| Methodology topic sentence | Alpha-SQL combines structured MCTS search over SQL parse trees with self-supervised reward from execution feedback |
| Module A (Challenge 1) | MCTS-guided SQL generation with learned expansion priors |
| Module B (Challenge 2) | Self-supervised reward via execution-based validation |
| Contribution 1 | MCTS-based Text-to-SQL inference framework (Section 3) |
| Contribution 2 | Self-supervised reward design (Section 4) |
| Contribution 3 | Experiments on BIRD and Spider with N-point gains (Section 5) |

### Consistency checks

- Check 1 (Limitations -> Key Idea): pass. Both limitations addressed
  by MCTS-at-inference.
- Check 2 (Key Idea -> Challenges): pass. Both challenges arise from
  MCTS.
- Check 3 (Challenges -> Methodology): pass. One-to-one mapping.
- Check 4 has an evidence gap. “N-point gains” needs the actual comparator, metric, values and source location.

## 3. Example B: AFlow, Technique with cross-domain framing

### Paper-type positioning

Technique Paper, Mixed cross-domain. Operator-graph search
transplanted from NAS to agent workflow.

### Filled template

| Stage | Content |
|---|---|
| Research background | LLM agents for code generation; HumanEval and MBPP benchmarks; recent work on agent workflows |
| Limitation 1 | Prompt engineering alone yields brittle workflows |
| Limitation 2 | Single-agent architectures do not capture operator composition |
| Limitation 3 | Hand-designed workflows do not generalise across task families |
| Key Idea | Formulate agent-workflow design as search over operator graphs, borrowing from neural architecture search |
| Challenge 1 | Operator-graph search space is combinatorial |
| Challenge 2 | Reward signal for a workflow is discrete and sparse |
| Methodology topic sentence | AFlow combines operator-graph search guided by execution-based rewards |
| Module A (Challenge 1) | Operator-graph search with learned priors |
| Module B (Challenge 2) | Structured reward via code execution |
| Contribution 1 | Formulate workflow design as operator-graph search (Section 2) |
| Contribution 2 | AFlow search algorithm (Section 3) |
| Contribution 3 | Experiments on HumanEval, MBPP with consistent gains over hand-designed workflows (Section 4) |

### Consistency checks

- The proposed links are plausible. Verify the baseline conditions and measured gains for Contribution 3.
- Cross-domain framing is reflected in Contribution 1.

## 4. Example C: LEAD, New Problem/Setting

### Paper-type positioning

New Problem/Setting Paper. Goal carries the narrative.

### Filled template

| Stage | Content |
|---|---|
| Research background | Instruction tuning of LLMs; data quality beats quantity; recent work on iterative data selection |
| Limitation 1 | Non-iterative selection does not adapt to model evolution |
| Limitation 2 | Iterative methods require expensive full-dataset inference per round |
| Key Idea / Our Goal | (Goal) Iterative data selection without any additional inference overhead. (Key Idea) Use the training loss already computed inside the fine-tuning loop as a zero-overhead utility signal |
| Challenge 1 | Extract a reliable utility signal from noisy training-loss trajectories |
| Challenge 2 | Integrate the selection signal into the training loop without disturbing convergence |
| Methodology topic sentence | LEAD uses Instance-level Dynamic Uncertainty as a utility signal and defers selection to a cadence that preserves convergence |
| Module A (Challenge 1) | Instance-level Dynamic Uncertainty signal with statistical denoising |
| Module B (Challenge 2) | Deferred selection integrated into the fine-tuning loop |
| Contribution 1 | Problem formulation: iterative data selection without additional inference (Section 2) |
| Contribution 2 | Instance-level Dynamic Uncertainty with theoretical analysis (Sections 3, 4) |
| Contribution 3 | LEAD framework design (Section 3) |
| Evaluation pending verification | Section 5 needs a metric, comparator and result under matched conditions. |

### Consistency checks

- Check 4 remains open until the evidence for the overhead claim is established.
- Contribution 1 directly encodes the Goal.

## 5. Cross-example observations

- Counts are incidental. Keep only contributions the evidence can support.
- A new setting may itself be a contribution. For a transfer, name the source idea and explain what makes the transfer useful.
- Add the evidence, limits and proposed figure to each planning pass as shown in [cell guidance](thinking-template.md).
