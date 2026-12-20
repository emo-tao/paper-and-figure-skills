# Thinking template: cell-by-cell content contract

## Table of contents

1. How to read this reference
2. Cell: Research background
3. Cell: Limitations
4. Cell: Key Idea or Our Goal
5. Cell: Challenges
6. Cell: Methodology topic sentence and modules
7. Cell: Contributions
8. Methodology-outline derivation

## 1. How to read this reference

Each cell in the thinking template has a content contract: what
belongs in the cell, what a strong filling looks like, what a weak
filling looks like, and how to detect trouble.

The template is a thinking tool, not a drafting tool. Each cell
should be fillable in one to four sentences. If a cell fights to
expand beyond that, either the paper has too much ambition for one
paper or the writer does not yet have clarity on that cell.

## 2. Cell: Research background

### Content contract

One paragraph equivalent. Names the research scenario, explains why
it matters, and identifies the closest verified prior work. Use a
verification gap where the source has not been checked.

### Strong filling

- Specific scenario (not "AI is important").
- Real-world stakes named (a user, a deployed system, a decision
  that changes).
- A concrete tension, with support for the claim about prior work.

### Weak filling

- Generic motivation.
- "Deep learning has revolutionised ..." as the opening line.
- No named prior works.

### Detection rule

If the filling does not name at least one specific prior work or
one concrete real-world stakes element, the cell is weak.

## 3. Cell: Limitations

### Content contract

Group related limitations. Identify the condition where the prior approach falls short and the material supporting this assessment.

### Strong filling

- Each limitation names a specific capability.
- Each limitation corresponds to a challenge or design decision
  later in the template.
- One well-supported limitation can be sufficient.

### Weak filling

- "Existing work is insufficient".
- Limitations with no connection to any challenge.

### Detection rule

Distinguish a motivating gap the work addresses from a remaining
limitation that should appear in the discussion.

## 4. Cell: Key Idea or Our Goal

### Content contract

Aim for a short description of the central mechanism or research goal. Add a qualification when needed to preserve scope.

### Strong filling

- A sentence a reviewer could quote.
- Specific enough that the reader could re-derive the method
  sketch.
- Free of marketing language ("revolutionary", "breakthrough").

### Weak filling

- Vague phrases ("we propose a new method").
- Multiple sentences trying to compress the whole paper.
- Restating the research question without an answer.

### Detection rule

If the framing is unclear, identify the main contribution and distinguish supporting steps.

## 5. Cell: Challenges

### Content contract

Each challenge is a specific obstacle
that blocks a naive extension of prior work from solving the
problem.

### Strong filling

- Each challenge is grounded in implementing the Key Idea or
  realising the Goal.
- Each challenge cites the specific mechanism-level difficulty.
- Each challenge links to a response, an explicit limit or a planned check.

### Weak filling

- "The problem is hard".
- Challenges pre-announcing their solutions.

### Detection rule

If the challenge is stated without explanation of why a naive
approach fails, the challenge is probably invented to justify a
module. Re-derive from the Key Idea.

## 6. Cell: Methodology topic sentence and modules

### Content contract

One topic sentence naming the framework or system plus one
sub-cell per significant step, including controls where applicable.

### Strong filling

- The topic sentence introduces the overall mechanism in plain terms.
- Each major step has a descriptive label or short summary. Avoid unnecessary acronyms.
- The role of each step in testing the idea is clear.

### Weak filling

- Topic sentence is a cliche ("we propose a novel framework").
- Modules without names ("a module").
- Steps included solely to reach a module count.

### Detection rule

Can the reader see why each major step is needed? Combine routine steps or move them into implementation details.

## 7. Cell: Contributions

### Content contract

Each claim identifies its supporting section and evidence. A single contribution can suffice.

### Strong filling

- Each contribution is specific and citable.
- Each contribution is mapped to a section or set of sections.
- Contributions cover the main mechanism, the main result, and
  either the problem framing (New Problem) or the system design
  (Technique).

### Weak filling

- "Extensive experiments".
- "Comprehensive analysis".
- Contributions without section mapping.

### Detection rule

Could the result also follow from a changed operating condition,
metric definition or baseline? If so, narrow the claim or propose
a matched comparison. Identify what evidence would overturn it.
A section number locates support but does not establish it.

### Example of planning evidence

Hypothetical study of a redesigned rib. A simulation predicts deflection
falling from 2.0 to 1.6 mm under the same 100 N load and constraints.
This supports a 20% reduction in simulated deflection for that setup.
It cannot establish a longer fatigue life or field performance.
Plan a matched mesh check and a physical test. Label both as pending.
Show the two deflections with a common scale and label load, units and
simulation status. If reporting an effect across loads, include the load
where the benefit disappears, if observed. Do not invent that case.

## 8. Methodology-outline derivation

Start with the key mechanism or comparison. Name the major steps in
reader order, connecting each one to a question. Note necessary
controls, what will be measured and where the evidence will appear.
Clarify what the conclusion could explain if the test succeeds, and
what would still remain uncertain.
