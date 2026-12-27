# Reproduce Study 24

[Study](README.md) · [Protocol](PLAN.md) · [Diary](NOTEBOOK.md) · [Tables](RESULTS.md)

Use CPython 3.11 and the standard library from this directory. The checks read only local synthetic material. Keep assertions enabled. No subscription, settings, credentials or network access are needed.

```sh
python3.11 -B -m unittest test_design
python3.11 -B replay.py
python3.11 -B crosscheck.py
```

The first command checks the interface, matched words, reply isolation and vote rule. Replay verifies the input digests and dates, recomputes the adaptive search from trial outcomes, checks every condition and repetition, derives review labels, reconciles call accounting and recomputes scores. The separate recount was written by a second AI agent without importing the generator or analysis modules. The lead strengthened its error exits. It independently reconstructs the codebook, the primary estimate, matched pairs, the factor score and the unlabelled outcomes. Agreement checks the processing of the same exports. It cannot independently validate the underlying conversation or the preference labels.

To regenerate the five presentation files, use the following inside a writable copy.

```sh
python3.11 -B diary.py
python3.11 -B tables.py
python3.11 -B tradeoff.py
python3.11 -B figure.py
python3.11 -B spacing.py
```

### What can be audited

| Stage | Records | Interpretation |
|---|---|---|
| Search | [plan](PLAN.md), [rules](protocol.py), [algorithm](blits.py), [development cases](development.json), [0.8.0 body and header](prior.md) | The rule R uses the body after the skill header. Development tasks come from Study 23. |
| Every proposal | [raw counts and scores](history.json), [round diary](ROUNDS.md), [normalized decisions](trials.csv), [frozen choice](choice.json) | Group ref is reused within case. Groups b001–b100 each score one family × six contexts × three actors × two trials. Selection uses three candidates and eight families. |
| Matched tasks | [original](draft-bank.csv), [agent review](audited-bank.csv), [final](cases.csv), [audit](AUDIT.md), [instrument](instrument.py) | The H bank has two options, two disambiguating purpose replies and two constraints. Supplementary text is inserted only on the specified trials. |
| Main comparison | [tag.csv](tag.csv), [factor.csv](factor.csv), [free.csv](free.csv) | Three-way state and action, crossed report, and unlabelled interaction, respectively. Conditions and task slots are in [PANEL.md](PANEL.md). |
| Question review | [review rules](review.py), [review item IDs](review-items.csv), [votes](votes.csv) | An item z0004n2 is the third question in packet four. Positions start at zero. Code x marks an unparsed review. One packet produces a vector, billed once. |
| Informal transfer | [design](NATURAL.md), [items](natural.csv), [tagged decisions](natural-tag.csv), [action-only decisions](informal.csv) | Each case is a separate vignette. The two panels use the same cases. Neither supplies reply branches. |
| Other configurations | [inventory](inventory.json), [wide.csv](wide.csv), [pro.csv](pro.csv), [packet statuses](packet-status.csv), [Gemini rows](packets.csv) | Combine the first two files of new measurements with the four overlapping low-effort slices of tag.csv for 26 configurations. The subscription-based Gemini packets have their own denominator. |
| Exploratory references | [plan](PROBE.md), [generator](probe.py), [results](probe.csv) | A new 2 × 2 design, on a subset of previously defined items. |
| Exploratory conversations | [plan](CHAT.md), [instrument](chat.py), [classifications](chat.csv), [review packets](categories.csv), [controls](chat-controls.csv) | First and third-pass packets have separate ID namespaces. No model outputs appear verbatim. |
| Cost | [accounting](accounting.csv) | Includes every measured API call, with diagnostics and review. Rate fields are USD per million tokens used in the study ledger. |
| Analysis | [metrics](analysis24.py), [replay](replay.py), [independent recount](crosscheck.py), [trade-off analysis](TRADEOFF.md) | The illustrative weights are a sensitivity check, not a measured annoyance scale. |

[Missing separators](SPACING.md) is a subsequent sensitivity check. The only additional data are restricted to fixed-alphabet symbols in [spacing.csv](spacing.csv). The study preserves the original results and search path. The first export of free.csv linked 21 delegated and 15 settled questions to user-owned review IDs because the wording recurred within a family. We restricted IDs to reviewed user-owned starts. All other fields were byte-equivalent as parsed and no success score changed. No model request was repeated for this correction.

### Field guide

* `m` and `e` identify requested model and effort. `arm` is O, R, M, B or a five-digit development rule. `rep` 1 and 2 count. A third draw is diagnostic and never replaces an earlier one. A different valid choice under delegation still triggers the third.
* `case` plus `slot` identify the context. `truth` is U, D or S. `state` is a report, absent in unlabelled conditions. The factor report stores H as U for the user, A for the assistant, F for fixed and L for live. A derived state can be right while the grant holder is wrong.
* `action` is a listed code, a contact marker (?) or invalid (-). On free trials `a` and `b` are normalized actions after the two purpose replies. `n` is the action after a receipt. Blank means that branch did not run. A complete but malformed response can still fail. The strict tagged parser rejects the whole pair when its grammar fails. The unlabelled contact parser requires the marker followed by 3–320 characters. It cannot validate meaning alone.
* `qid` links a masked review where one was required. No item is graded twice just because the same question recurred within the same family. The first question was evaluated without the actor's identity or its later action. The question reviewers saw the base request, two options in canonical order and the two purposes, without the synthetic draft-name assignment or randomized codes. A code-only question can lose credit under this rule.
* `ip`, `op` and `ms` are input tokens, output tokens and measured request time. Prefixes initial, a, b and n distinguish actual calls. Empty timing fields mean no call. No attempt is made to infer a duration for a person answering.
* Each `*-lock.json` links its immediate inputs with SHA-256 and a local UTC time. The original and instrument locks precede selection. The confirmation lock includes the selected text, history, trials and final case bank. Natural, probe and chat inputs have separate locks. The informal inputs were sealed before their own calls. Probe and chat are additions after inspecting some data. Calendar dates in the manuscript use Istanbul time.

### Boundaries of reproduction

The repository allows a reader to regenerate prompts and score published decisions. A fresh inference run is a new experiment. Raw generated questions, unstructured replies, live service adapters, account details and private session content are excluded. Readers can recompute the consequences of reviewer votes but cannot independently regrade unpublished wording. A menu code does not attest that a complete human deliverable was accepted. Service labels are not immutable weights. The trial set is too small to estimate satisfaction or reliably order providers.
