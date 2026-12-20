# LaTeX format rules

## Table of contents

1. File organisation
2. Macro definitions
3. Citations
4. Labels and references
5. Figures and tables
6. Equations
7. Quotation marks and dashes
8. Revision conventions

## 1. File organisation

Follow the project convention. A single main.tex makes global search
straightforward. Split projects also work well when dependencies resolve.

Typical structure:

```
sections/
figs/
exps/
algs/
main.tex
commands.tex
bibfile.bib
```

## 2. Macro definitions

Define macros for recurring strings: system names, method names,
commonly misspelled words, or frequently used highlighting.

Example in `commands.tex`:

```latex
\newcommand{\sys}{\texttt{Alpha-SQL}\xspace}
\newcommand{\hi}[1]{\vspace{.25em}\noindent \textbf{#1}}
\newcommand{\lgl}[1]{\textcolor{blue}{LGL: #1}}
\newcommand{\revision}[1]{\textcolor{blue}{#1}}
```

Renaming becomes a one-line change rather than a find-and-replace
across dozens of sections. When a system name changes mid-
revision, the macro is the only edit required.

## 3. Citations

Rule L1. Look for missing space between prose and citation. A
non-breaking space can prevent awkward line breaks when appropriate.

| Bad | Good |
|---|---|
| `ResNet\cite{X}` | `ResNet~\cite{X}` |

Multiple citations go inside one command:

```latex
Artificial Intelligence~\cite{xxxx, yyyy, zzzz}
```

Rule L2. Follow the venue's citation style. With natbib, use
`\citet` if the author is a grammatical part of the sentence
and `\citep` for a parenthetical reference. Check the output after
compilation rather than requiring those commands in other styles.

Rule L3. Verify author, title, year and version against a reliable record.
Prefer the correct published version where applicable. Check duplicates,
retractions if relevant, and whether a cited passage supports the claim.
Record unchecked items. Page ranges, volumes, abbreviated venues and
citation order follow the target style.

## 4. Labels and references

Rule L4. Check duplicate and unresolved labels. Prefixes and separators are project conventions.

- `\label{fig:system_overview}` (good).
- `\label{sec:intro}` (good).
- `\label{system overview}` (bad; contains a space).
- `\label{fig:system-overview}` (valid if matched by the reference).

Rule L5: references also use the non-breaking tilde.

```latex
as shown in Figure~\ref{fig:system_overview}
discussed in Section~\ref{sec:intro}
```

## 5. Figures and tables

Rule L6: every figure and table must have a caption. Captions
describe the finding, not just the setup, especially for
experimental figures.

Rule L7. Inspect the actual PDF. Prefer placing experimental figures
and tables near the first relevant discussion, ideally within half a
page when feasible. An early overview may legitimately precede its
first mention. Check spacing and any empty pages.

Rule L8. Prefer vector export for diagrams and plots. Photographs and
sample images can be raster. Inspect resolution at final scale and
ensure labels remain legible.

Rule L9. Check each figure and table has a matching textual reference.
Follow the venue's caption location, size and placement rules.

## 6. Equations

Rules L10 and L11. Follow the template's numbering scheme. Look for
duplicate numbers or broken references after equations are rearranged.
Use labels instead of manually hard-coding numbers.

## 7. Quotation marks and dashes

Rule L12. Check quotation marks in the compiled PDF. Respect the
language and class conventions, including supported Unicode input.

Rule L13. Distinguish compound words, numeric ranges and sentence
breaks. Preserve quotes and technical notation. Flag distracting or
ambiguous punctuation in context.

## 8. Revision conventions

For revision submissions, check instructions for separate responses,
anonymous and marked copies. The following is one possible project
convention when the venue requests tracked changes.

```
responses/
  meta.tex
  r1.tex
  r2.tex
  r3.tex
```

Mark revised text with `\revision{...}` (defined as a blue color
macro). Mark revision pointers in the margins with `\marginpar`:

```latex
\marginpar[]{\revision{R1.W1}}{\revision{text}}
\marginpar[\revision{R3.W2}]{}{\revision{text}}
```

Each `r<n>.tex` file opens with a summary table of the reviewer's
comments and the sections that respond to them. Make the summary
table the first content in the response file so reviewers can see
at a glance what was done.
