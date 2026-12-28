# The missing decision

[Read the final review](../research/103/Unsaid-Final-Review.pdf) · [Inspect the final comparison](../research/103/) · [Research register](../research/103/HISTORY.md) · [LaTeX](../research/103/tex/)

The review follows an AI assistant from a plausible guess to a question, a reply and a finished field. It explains why success before the answer can diverge from success afterward. The final comparison keeps v0.8.0. Its synthetic tasks cannot establish that a person would prefer the finished work.

The records below preserve the earlier manuscript and its original build instructions.

## Earlier manuscript through Study 24

**When Is a Clarifying Question Worth Asking?**

*Missing intent, interruption costs and the work AI assistants deliver*

Unsaid Research · Working paper · 28 December 2026

[Read the PDF](Unsaid-Through-Study-24.pdf) · [Study 24 data](../research/24/DATA.md) · [Inspect the source](main.tex) · [Evidence index](RECORDS.md)

Two overlapping bookings can mean 150 minutes of team time or 120 minutes of room use. The right answer depends on the intended decision. If there is no overlap, asking the same question may waste time. We started with the problem of noticing that difference and ended up having to measure the work, the conversation and the host separately.

## Reading guide

- **[Study 24](../research/24/)** asks who holds the remaining choice. See [the research notebook](../research/24/NOTEBOOK.md), [all proposals](../research/24/ROUNDS.md) and the [previous manuscript](Unsaid-Through-Study-23.pdf).

- **[Study 23](../research/23/)** distinguishes discovery, first contact and execution. A separate JSON task exposed early commitments after a non-answer. The [amendment](../research/23/AMENDMENT.md) documents why we withdrew the first bank. The [earlier PDF](Unsaid-Through-Study-22.pdf) remains available.

- **[Study 22](../research/22/)** follows 100 adaptive policy proposals through validation, transfer to 32 new families and follow-up controls. [Tables](../research/22/RESULTS.md) separate delivery, question review and use of a standardized answer.

- **The research history** follows the early prototype, the move to owner-specific decisions, misleading scores, failed candidates and corrections through [Study 19](../research/19/).
- **The interdisciplinary review** connects conversational repair, shared decision making, information value, statistical comparison, formal composition and tool design. It distinguishes useful engineering predictions from analogies that do not establish a result.
- **[Study 20](../research/20/)** tests whether a host can merge the policy check and the first eligible question without compromising the final artifact. The appendices include every tested text endpoint and effort configuration.
- **[Study 21](../research/21/)** tests decision discovery, response to two different answers, and benchmark similarity under equal simulated question budgets. The [review](REVIEW.md) and [search log](../research/21/SEARCH.md) separate research precedents from our findings.
- **The human evaluation plan** describes the human evidence still needed. This research has used synthetic requesters and model readers. Passing a defined receiver does not establish satisfaction or adoption.

## Scientific supplements

- [Mathematics and statistical decisions](MATHEMATICS.md) derives limits on predicting the value of a question, including a three-use counterexample to checking only pairs.
- [Physics, measurement and analytical chemistry](PHYSICAL-SCIENCES.md) connects measurement error, correlated observations and selectivity to a test of repeated checks.
- [Human decisions and biological sensing](HUMAN-DECISIONS.md) separates conversational repair, preference construction, attention, perceived participation and actual use.
- [Source selection](../research/21/SEARCH.md) covers the additional benchmark-routing search. The source sets overlap. No grand count of independent studies is implied.

## Build the source

The manuscript uses seven UTF-8 LaTeX files (keep `main.tex`, `chapter21.tex`, `results21.tex`, `chapter22.tex`, `chapter23.tex`, `chapter24.tex` and `measurement.tex` together) with embedded references, standard TeX Live packages and no external figures, downloaded fonts, shell escapes or bibliography step. Use a full TeX Live installation with pdfLaTeX. From this directory run the following until page references settle.

```sh
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
```

The dated release is a working manuscript. It is not an arXiv submission, an acceptance or a peer review. A human author must verify the claims, supply authorship details and review the disclosure before any submission. Later experiments should receive new dated records without overwriting this one.
