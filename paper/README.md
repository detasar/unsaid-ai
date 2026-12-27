# When Is a Clarifying Question Worth Asking?

*Missing intent, interruption costs and the work AI assistants deliver*

Unsaid Research · Working paper · 27 December 2026

[Read the PDF](https://github.com/detasar/unsaid-ai/releases/download/v0.7.0/Unsaid-Through-Study-20.pdf) · [Download LaTeX](https://github.com/detasar/unsaid-ai/releases/download/v0.7.0/Unsaid-TeX.zip) · [Inspect the source](main.tex) · [Evidence index](RECORDS.md)

Two overlapping bookings can mean 150 minutes of team time or 120 minutes of room use. The right answer depends on the intended decision. If there is no overlap, asking the same question may waste time. We started with the problem of noticing that difference and ended up having to measure the work, the conversation and the host separately.

## Reading guide

- **The research history** follows the early prototype, the move to owner-specific decisions, misleading scores, failed candidates and corrections through [Study 19](../research/19/).
- **The interdisciplinary review** connects conversational repair, shared decision making, information value, statistical comparison, formal composition and tool design. It distinguishes useful engineering predictions from analogies that do not establish a result.
- **[Study 20](../research/20/)** tests whether a host can merge the policy check and the first eligible question without compromising the final artifact. The appendices include every tested text endpoint and effort configuration.
- **The next study** describes the human evidence still needed. This research has used synthetic requesters and model readers. Passing a defined receiver does not establish satisfaction or adoption.

## Build the source

The manuscript uses a single UTF-8 LaTeX source with embedded references, standard TeX Live packages and no external figures, downloaded fonts, shell escapes or bibliography step. Use a full TeX Live installation with pdfLaTeX. From this directory run the following until page references settle.

```sh
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
```

The dated release is a working manuscript. It is not an arXiv submission, an acceptance or a peer review. A human author must verify the claims, supply authorship details and review the disclosure before any submission. Later experiments should receive new dated records without overwriting this one.
