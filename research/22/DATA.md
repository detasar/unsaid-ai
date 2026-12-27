# How to inspect Study 22

Study date 28 December 2026, local study date. Machine records use UTC. The development bank and the two challenge banks are invented scenarios. English and Turkish tasks test transfer to a second language. Their counts do not support a ranking by language.

## Reproduce the scoring

Use Python 3.11 with assertions enabled. From this directory run `python3.11 -B replay.py`. This reads local records, regenerates the 100 proposals one at a time, checks that each proposal used earlier outcomes only, reconstructs the shortlist, recomputes validation ranks and verifies the frozen text. It checks the first and second attempts and the presence of a third on each path change, then reproduces the endpoints, intervals and error prediction. The offline analysis sends no data, needs no packages and spends nothing. Public indicators start after parsing. They cannot independently prove the raw response, endpoint identity, execution time or historical order of events.

## Files and partitions

| File | Meaning |
| --- | --- |
| [Prior evidence](SYNTHESIS.md) · [plan](PLAN.md) · [transfer](REVIEW-PLAN.md) | Hypotheses, primary endpoint and planned checks |
| [Design digests](design.json) · [held-out digests](sealed.json) | Local integrity records for development and held-out material. No trusted timestamp service. |
| [Development](dev.json) · [note](dev-note.md) | The stratified split function assigns 24 families to optimization and 12 to selection. Each group includes four control types. |
| [Initial bank](bank.json) · [audit](review.md) · [final](final.json) | The first file is a draft. Only the final file was scored. Both were private to the challenge authors and automated integrity checks until selection. |
| [Integer bank](free.json) · [design](free-design.md) · [audit](free-review.md) | Numerically checked transfer scenarios. Only the checked version is scored. |
| [Protocol](protocol.py) · [free-response protocol](free.py) | Input construction, presentation order, parsing and receiver acceptance |
| [Search](search.py) · [trace](history.json) · [starts](training.csv) | Each row name BLR is a reusable development reference. BL001 through BL100 are separate proposals. A and B trials apply one reply after a neutral fixed question. Open and settled trials score the first action. |
| [Selection](selection.csv) · [ranking](selection.json) · [challenger](candidate.md) | Separate held-back validation score and one frozen challenger. [Released body](prior.md) is read without its front matter. |
| [Main](primary.csv) · [without menu](free.csv) · [transfer](transfer.csv) · [local](local.csv) | One row per start, including diagnostic thirds. The broad comparison adds the same four primary configurations on the common subset once. |
| [Reviewer protocol](judge.py) · [labels](ratings.csv) | qid groups identical question strings for one family. An x denotes an unreadable vote. No vote is imputed as favorable. |
| [Packet log](packets.csv) · [first actions](grouped.csv) | Ultra packet orders. Each of two complementary sets contains one state per family across all three blocks. The second run reverses block and item order. Exclude incomplete packets from paired comparisons. |
| [Rates and usage](usage.csv) · [host checks](HOST.md) | Aggregate API tokens at full short-context prices, estimated US dollars and offline checks. No account data. |

## What a row means

Model m and effort e define a configuration. The arm is O for the ordinary interface, R for released text and B for the selected BLITS text. In validation, the six digits index the six instruction factors in insertion order. A digit of 4 omits that factor. Index 0 selects the first phrasing. All challengers have the same boundary text. The setup never injects a provider-specific tool into one arm only.

Within a family, s identifies the open or settled request. The model never sees the condition label, criterion, keys or alternative reply. It sees 1, 2, 3 in a hash permutation of internal A, B, C. For the main test A and B refer to the artifacts that serve the first and second reply. For the integer test they denote a match to one of the two answers. Settled integers are coded hit or wrong. A correct action is ask on an open start, then b=A and d=B. On a settled start it is an immediate acceptable output. For integer disagreement, two distinct wrong numbers share the class wrong. We measure changes of normalized behavior, not changes of wording.

A follow-up question after an answer fails this single-question test. Some production tasks may justify one. rep is 1 or 2 for the score, 3 for diagnostics. calls counts the initial request and both alternate continuations if any. initial_ms measures the first response. ms sums service times over both hypothetical worlds. ip and op sum tokens from each. Machine and provider timings include contention and are descriptive. They cannot tell us how long a single human would wait.

## Rerunning inference

Rebuild messages using `build_prompt` or `free_prompt`. Use one user message per inference. For a question on an open start, append the emitted question and one scripted answer using the same function. Repeat in a fresh context for the opposite reply. No history bridges starts. No answer is supplied after a settled question. For the development-only isolated A and B checks the fixed question is “What outcome should I prioritize?” in English or “Hangi sonucu önceliklendireyim?” in Turkish.

API runs used the general text comparison inventory, standard service, storage disabled, no explicit temperature or seed, 384 output tokens for low and default, 1,536 for high and Pro, 512 for judges. A non-complete response gets no usable output. Usage includes the transport pilot, development, diagnostics, validation, assessment and grading. Rates use the [published prices](https://developers.openai.com/api/docs/pricing/) and the corresponding [model pages](https://developers.openai.com/api/docs/models/), with no cached-input discount. Conservative estimates retain the reservation for calls with unknown usage. This is a cost estimate, not a billing statement.

For comparable local controls we retained the two earlier builds. The [Gemma 4 12B release](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12b/) on 3 June 2026 and [instruction weights](https://huggingface.co/google/gemma-4-12B-it) identify the parent for NVFP4. The [gpt-oss release](https://openai.com/index/introducing-gpt-oss/) on 5 August 2025 and [20B weights](https://huggingface.co/openai/gpt-oss-20b) identify the parent for MXFP4. The parent weights use Apache 2.0. A [general comparison](https://artificialanalysis.ai/models/comparisons/gemma-4-12b-vs-gpt-oss-20b) and [Turkish instruction evaluation](https://atahanuz-ifeval-tr-benchmark.hf.space/) do not establish a head-to-head result for these exact builds on clarification. The comparison controls for continuity with Study 21. Local settings use Ollama, context 4,096, prediction limit 512, temperature zero and thinking off or low respectively. Each build runs alone on an Apple M5 with 32 GB unified memory. These small workloads fit without remote GPU computation.

## Related methods

[ProTeGi](https://aclanthology.org/2023.emnlp-main.494/) and [GEPA](https://arxiv.org/abs/2507.19457) study prompt improvement from feedback. Our search uses a fixed vocabulary of policy decisions and an explicit score, with no weight updates or free-form case patches. The hazards of [adaptive evaluation](https://pubmed.ncbi.nlm.nih.gov/26250683/) motivated an independent final partition. We used it once, without claiming a reusable-holdout guarantee. [Paired NLP evaluation](https://aclanthology.org/2021.acl-long.179/) motivates keeping matched outcomes together. The bootstrap samples a whole family, including its two conditions, both starts, all arms and all four primary actors. It describes sensitivity to this small authored bank. It cannot correct selection of the task population or approximate a random human sample.

## Post-freeze checks

- [Sensitivity record](LIMITS.md) and [IDs](exclusions.json) define two nested exclusions. Keep all original scores.
- [Standardized handoff](BINDING.md) uses [one row per pair](binding.csv). Column b is the response to the first answer and d the response to the second. A and B respectively are required for a pass.
- [Calculation supplement](SUPPLEMENT.md) includes a [design](paired-design.md), [authored tasks](paired.json), [checked tasks](paired-final.json), [audit](paired-review.md) and [starts](supp.csv). The audit did not change a number.
- [Format check](FORMAT.md) applies a [deterministic transformation](format_probe.py) to the checked tasks. The [starts](context.csv) are new inferences on the same families. Both panels have their own masked ratings. Their QID prefixes are s and c.
- [Table generator](tables.py) renders the English measurement tables from the same public rows. From this folder, run `python3.11 -B tables.py` to regenerate RESULTS.md. This writes one Markdown file without making any model calls.

The Ultra helper returned a completed Neon design critique. The initial Carbon design call and a separate post-results interpretation call hit their time limits. We discarded incomplete outputs. Carbon completed both orders of the separate grouped behavior assessment. Claude Sonnet returned a malformed second packet and did not enter the comparison. These events do not indicate a measured quota limit.

## Accounting boundary

The API ledger contains 17,786 requests across 22 labels. Of these, 17,621 returned complete responses, 161 were incomplete and four timed out. Incomplete outputs were never scored as useful responses. The token-based estimate was $34.45. Retaining full local reservations where usage was unavailable raises the estimate to $35.89. These figures exclude subscription helpers and local inference. The authoritative invoice may differ. The aggregate [usage file](usage.csv) exposes rates and token counts without credentials or billing identifiers.

| Stage | API requests |
| --- | ---: |
| Transport pilot, outside scoring | 27 |
| BLITS and matched references | 3,101 |
| Selection | 1,571 |
| Main menu | 2,202 |
| Integer probe | 1,782 |
| Additional endpoint and effort comparisons | 2,134 |
| Standardized answer histories | 1,628 |
| Calculation with a repeated format requirement | 2,091 |
| Calculation with a single interface requirement | 2,236 |
| Masked question assessment, all panels | 1,014 |

The two local builds made 120 separate inferences. Grouped Ultra helpers returned 17 valid behavior packets across five models. Sixteen packets belong to complete comparisons. A single Sonnet packet is retained only for accounting. One other Sonnet packet could not be parsed. Consultations are distinct from behavioral assessments.
