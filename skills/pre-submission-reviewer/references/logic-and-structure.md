# Logic and structure rules

## Table of contents

1. Logic First rule
2. Self-contained rule
3. Leading Text rule
4. Running Example rule
5. Paragraph discipline
6. Section-level consistency
7. Failure patterns

## 1. Logic First rule

Every sentence has a purpose. Every two consecutive sentences have
a connection. Every claim carries evidence. Every critique cites
a ground.

When reviewing a paragraph, ask for each sentence: what is this
sentence trying to do? If the answer is vague, the sentence is a
candidate for cutting or rewriting. When reviewing two consecutive
sentences, ask: how does sentence 2 advance the point made by
sentence 1? If the link is not apparent, a transitional phrase or
a restructure is needed.

Logic First is the highest-priority writing rule. A paper can
recover from many writing weaknesses if its logic is airtight;
strong prose cannot compensate for broken logic.

## 2. Self-contained rule

The paper should be readable without referencing external material
for basic understanding. A reader without access to prior work
should be able to follow the paper's contribution; external
citations are for context and credit, not for load-bearing
content.

Self-containment checks:

- Every abbreviation defined on first use.
- Every symbol defined on first use.
- Explain any cited mechanism needed to interpret the claim.
- Figure captions readable without the body text.

## 3. Leading Text rule

Use an orienting sentence where a reader needs help understanding a
section or a transition. Avoid mechanical previews of obvious material.

Leading text does three things:

- States the goal of the upcoming content.
- Previews the structure (if the section or paragraph has
  internal structure).
- Connects to what came before.

## 4. Running Example rule

If a running example clarifies the paper, consider revisiting it at these points.

- In the Methodology as a walkthrough of how the method handles
  it.
- In the Experiments as a case study or example in an analysis
  figure.
- In the Conclusion optionally, as a closing reference.

Check that inputs, units and conditions stay consistent when an
example is reused. An example is optional. Do not infer a population
claim from a single selected case.

## 5. Paragraph discipline

Can the reader state the point of each paragraph in one sentence?
Look for conflicting topics, buried takeaways and unsupported jumps.
Length depends on column width and content. Split where ideas diverge
or merge fragments when the connection is unclear.

## 6. Section-level consistency

Trace the main claims across abstract, introduction, analysis, figures,
appendix and conclusion. Use stable terminology without insisting on
identical headings. Look for changes to baseline, units, sign, time
window, sample size, numerical precision or the population studied.
Names and values should agree across source, final PDF and supplementary
material when provided.

## 7. Failure patterns

| Pattern | How to check | Potential consequence |
|---|---|---|
| Disconnected motivation | Locate the obstacle and how the proposed method addresses it | Readers cannot see why the change matters |
| Causal overreach | Determine what else changed in the comparison | An effect may come from the setup |
| Selective reporting | Compare tested conditions, exclusions and failures against the claim | A narrow benefit may be stated as universal |
| Conflicting evidence | Recalculate from the original results, checking units and denominator | The headline direction or magnitude may change |
| Citation mismatch | Locate the cited passage and compare its scope with the assertion | An assumption may lack support |

Example with hypothetical values. A simulation gives deflections of 2.0 mm
at 100 N and 1.6 mm at 80 N. Their numerical difference is 20% of the
first result. The change in load prevents attributing that difference to
a redesigned component alone. Request a matched-load comparison and
distinguish prediction from physical validation.
