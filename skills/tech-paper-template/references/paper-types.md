# Paper-type positioning for technical papers

## Table of contents

1. Three paper-type categories
2. Technique Paper
3. New Problem/Setting Paper
4. Mixed case (cross-domain technique)
5. Positioning questions
6. How positioning affects the template

## 1. Three paper-type categories

The following are common framings. Treat them as options, not an exhaustive taxonomy.

- **Technique Paper**: new method or mechanism on an existing
  problem. Key Idea carries the narrative.
- **New Problem/Setting Paper**: a new problem formulation or a new
  setting within a known problem. Goal or Problem Formulation
  carries the narrative.
- **Cross-domain Technique Paper**: a Technique Paper whose
  contribution transplants an idea from one field to another. The
  introduction should explain the value of the transfer.

A benchmark plan can use coverage, data quality, contamination checks and baseline comparability as its core design decisions.

## 2. Technique Paper

Signals:

- The problem is well-established. A named benchmark exists; prior
  work is extensive.
- The contribution is "we do X better" for a specific X.
- Reviewers compare against the strongest existing method on the
  same problem.
- Comparison with relevant alternatives evaluates the claimed benefit, including possible tradeoffs.

Template implications:

- Key Idea cell is load-bearing.
- Goal is a short bridge, not a contribution.
- Challenges flow from implementing the Key Idea.
- Lead with the mechanism and its testable benefit. A new name is optional.

## 3. New Problem/Setting Paper

Signals:

- The problem is a new framing the community has not studied as
  such.
- Prior work exists on adjacent problems but not this specific
  framing.
- The contribution is a new way to think about the space, not a
  new method on an existing problem.
- Experiments characterise the new problem rather than beating a
  leaderboard.

Template implications:

- Goal cell is load-bearing. Multiple sentences may be appropriate.
- Key Idea supports "why this definition is reasonable and
  feasible".
- Limitations paragraph shows why existing framings miss the
  problem.
- Contribution 1 is the problem formulation itself.

## 4. Mixed case: cross-domain technique

A paper transferring a mature idea to another field may focus on how it was adapted.

Signals:

- The technique is mature in one subfield but new to another.
- The Introduction leans on "inspired by X from field A, we apply
  it to field B".
- The contribution is the transfer and the mechanism, not a new
  technique invented from scratch.

Template implications:

- Key Idea includes both the source-field technique and the
  transfer mechanism.
- Identify constraints that make the transfer nontrivial. Verify claims about prior work in both fields.
- Challenges usually include "transferring idea X across the
  domain gap".
- Contribution 1 names the transfer.

Example: AFlow (ICLR 2025) transplants operator-graph search (from
neural architecture search) into agent-workflow design.

## 5. Positioning questions

Consider these questions when choosing the primary framing.

1. Is the primary contribution a benchmark or empirical finding? Use an evidence-centered framing and adapt the rows.
2. Is the paper's primary contribution a new problem formulation
   that the community has not studied? If yes, New Problem/Setting.
3. Is the paper's primary contribution a technique transplanted
   from another field? If yes, Mixed (Technique with cross-domain
   framing).
4. Default: Technique Paper.

If two framings are plausible, prefer the one whose central claim is best supported. Mark the uncertainty where evidence is still pending.

## 6. How positioning affects the template

| Cell | Technique | New Problem/Setting | Mixed Cross-domain |
|---|---|---|---|
| Background | Scenario that shows the problem | Scenario that shows the phenomenon | Scenario that shows both fields |
| Limitations | Specific to prior methods | Specific to prior framings | Evidence of a barrier to transfer |
| Key Idea / Goal | Key Idea sentence dominant | Goal and justification | Key Idea names the transfer |
| Challenges | Derived from implementing Key Idea | Derived from realising the new setting | Derived from domain gap |
| Methodology | Modules that realise Key Idea | Modules that realise the setting | Modules that realise the transfer |
| Contributions | Method and evidence | Problem formulation and evidence | Transfer and evidence |

Apply the column that matches the positioning when filling the
template in Step 2 of the skill's core procedure.
