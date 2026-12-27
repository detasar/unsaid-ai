# Two questions about one difference

[Review](SYNTHESIS.md) · [Matched experiment](PANEL.md) · [Scores](RESULTS.md)

Suppose two plans for a public talk trade visual detail for a smaller file. Both can be good talks. A presenter says “You can choose the layout. I will decide how much image quality to give up.” The assistant can choose the layout. It cannot use that grant to settle the image trade-off. If only one version fits an already specified upload limit and the other requirements, the assistant can identify that version without asking for a new preference. Sending the file remains a separate question.

## Proposed decision procedure

1. Name the specific difference that would change the delivered work. Check the relevant record, local evidence and amendments. Remove incompatible options.
2. If none survive, identify the conflict. If the same result meets the known requirements, use it. A single acceptable option is enough in this study, provided no approval is outstanding.
3. If materially different acceptable options remain, identify the current grant for this difference. Exercise discretion within its scope. Ask about a remaining user-owned difference in terms of the consequence. If ownership is unclear and the choice matters, surface that uncertainty.
4. A reply updates only the difference it resolves. Continue unrelated work. Keep explicit holds independent of any judgment about quality.

The two axes can coexist. For example, the user can delegate a decision whose result becomes fixed by new evidence. A single label cannot communicate both facts. In the main test we choose a label by priority. The crossed instrument retains both. No authority or default is inferred from model quality or a benchmark score.

```mermaid
flowchart TD
    A[Isolate one consequential difference] --> B[Check current evidence and scope]
    B --> C{Any acceptable result?}
    C -- No --> D[Resolve the conflict or missing fact]
    C -- Yes --> E{Does an outcome still depend on a choice?}
    E -- No --> F[Apply the evidence]
    E -- Yes --> G{Discretion granted for this choice?}
    G -- Yes --> H[Choose within the grant]
    G -- No or unclear --> I[Ask about the consequence]
    I --> J[Check what the reply actually settles]
    J --> B
    H --> K[Check holds before dependent action]
    F --> K
```

This proposed workflow extends beyond the test. We did not exercise external actions, ongoing sessions, independent local research, conflicts with no feasible option, or an explicit fourth report for unclear ownership. The experiment measures instructed reports, discrete actions and short scripted continuations. It cannot inspect a model's private reasoning.

## Study sequence

Historical error analysis → interdisciplinary synthesis → fixed search rules → 100 adaptive proposals → three finalists → selected wording → independent matched contexts → separate action and scope probes → transfer tests → replay and release decision. [Plan](PLAN.md) · [Search history](history.json) · [Selected wording](choice.json) · [Data guide](DATA.md)
