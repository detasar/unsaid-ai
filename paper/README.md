# Working papers

[Home](../) · [Research guide](../research/) · [Study register](../research/103/HISTORY.md) · [Offline checks](../CONTRIBUTING.md#check-a-research-result)

## The missing decision

**[Read the review through Study 103 (PDF)](../research/103/Unsaid-Final-Review.pdf)** · [Comparison and model results](../research/103/) · [Downloadable viewer](../research/103/Unsaid-Explorer.html) · [LaTeX source](../research/103/tex/)

How can an assistant carry out a correction perfectly and still fail the person who asked for help? The review follows the decision from a first guess through a question, two possible replies and the work each reply requires. The comparison explains why the v0.8.0 wording stayed in the v0.9.0 release.

Later reports cover [installation in Codex](../research/104/) and [the skill versus plain assistance](../research/105/). They are separate from the PDF.

## Earlier manuscript through Study 24

**When Is a Clarifying Question Worth Asking?** The earlier manuscript covers the prototypes, the cost of interrupting someone and the experiments on who owns a decision. Use the [evidence index](RECORDS.md) for the scope and limitations of the early records.

| Snapshot | What it adds |
| --- | --- |
| [Through Study 24 (PDF)](Unsaid-Through-Study-24.pdf) | [User choice, delegation and settled decisions](../research/24/) in English and Turkish |
| [Through Study 23 (PDF)](Unsaid-Through-Study-23.pdf) | [Discovery, communication and execution](../research/23/) and the [withdrawn test cases](../research/23/AMENDMENT.md) |
| [Through Study 22 (PDF)](Unsaid-Through-Study-22.pdf) | [Instruction search and validation](../research/22/) on new task families |

## Reading guide

[Verification](../research/19/) · [Latency and tool calls](../research/20/) · [Benchmark similarity](../research/21/) · [Literature review](REVIEW.md) · [Study 24 notebook](../research/24/NOTEBOOK.md)

## Scientific supplements

- [Mathematics and statistical decisions](MATHEMATICS.md) derives limits on predicting the value of a question, including a three-use counterexample to checking only pairs.
- [Physics, measurement and analytical chemistry](PHYSICAL-SCIENCES.md) connects measurement error, correlated observations and selectivity to a test of repeated checks.
- [Human decisions and biological sensing](HUMAN-DECISIONS.md) separates conversational repair, preference construction, attention, perceived participation and actual use.
- [Source selection](../research/21/SEARCH.md) covers the additional benchmark-routing search. The source sets overlap. No grand count of independent studies is implied.

## Build the source

For **Study 103**, follow the [typesetting instructions](../research/103/#reproduce-the-counts) in its own source directory.

For the **Study 24** manuscript, start from [main.tex](main.tex) in this directory. It uses seven UTF-8 LaTeX files (keep `main.tex`, `chapter21.tex`, `results21.tex`, `chapter22.tex`, `chapter23.tex`, `chapter24.tex` and `measurement.tex` together) with embedded references, standard TeX Live packages and no external figures, downloaded fonts, shell escapes or bibliography step. Use a full TeX Live installation with pdfLaTeX. From this directory run the following until page references settle.

```sh
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
```

These are working papers. Neither manuscript has been submitted to arXiv or peer reviewed. A human author must verify the claims, supply authorship details and review the disclosure before any submission. Later experiments should receive new dated records without overwriting this one.
