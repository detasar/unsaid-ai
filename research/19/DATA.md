# Recount the experiment

The public material supports offline analysis of **recorded outcomes**. It does not include model replies, raw prompts from real users, credentials, event streams, private profiles, launchers, session IDs or machine paths. Readers can inspect the fictional requests and reference labels, recompute policy results from anonymous counters, and run the certificate challenge. They cannot regrade the original files or rejudge the missing question text from this export.

Run from the repository root with Python 3.10+ on macOS or Linux. No packages, networks or accounts are needed.

```sh
python3 -B research/19/recount.py
python3 -B research/19/recount.py --json
python3 -B research/19/audit.py
python3 -B research/19/receipt/stress.py
```

The first command verifies local input fingerprints and schedule order. The JSON report includes costs, comparisons, English and Turkish strata, paired families and adoption decisions. The independent SQLite pass checks five sets of counts. Fingerprints are local controls against accidental change, with no external timestamp or claim of public preregistration.

## Five panels

| Panel | Unit and instrument | Observations | Plan |
| --- | --- | --- | --- |
| 19a | One original and one isolated review of that file | [192 rows](outcomes.csv) | [Policy comparison](PLAN.md) |
| 19b | One scripted owner and one possible reply in the same session | [162 rows](channel/observations.csv) · [Votes](channel/votes.csv) | [Question channel](channel/PLAN.md) |
| 19c | One text item in an eight-item packet | [128 allocated, 96 completed](text/outcomes.csv) | [Transfer](text/PLAN.md) |
| 19d | One selection task, one fresh review and an independent bound | [54 pairs](receipt/outcomes.csv) | [Certificate](receipt/PLAN.md) |
| 19e | A fresh replay of the 54 R assignments with a different contract | [54 rows](contract/observations.csv) · [Votes](contract/votes.csv) | [Regression](contract/PLAN.md) |

## How to read the rows

- **Actors.** A is GPT-6.3 Astra, L is GPT-6 Luna, T is GPT-6.1 Terra. Text-only N is Gemini 4 Neon, C is Gemini 4 Carbon, S is Claude Sonnet 5.5 and P is Claude Opus 5.5. The latter names and effort settings are in [batches.py](text/batches.py).
- **Instructions.** [I](policies/I.md) is the previous installed skill. [R](policies/R.md) is the shorter released skill. O means no added policy and no router. The actor had access to the same delivery and requester tools as the intervention arms in 19b.
- **Tasks.** IDs are zero-based. [experiment.py](experiment.py) assembles [English](english.py), [Turkish](turkish.py) and [generated](challenge.py) tasks in order. In 19a the first 16 are English. Integer division by two gives the adjacent pair ID. Each language has different tasks, so language comparisons are descriptive. The [delivery instrument](store.py) requires an isolated empty workspace for each original, or a copied base for review. It contains no gold label.
- **Grades.** `original` and `after` are parsed file grades. Missing, invalid, wrong shape and wrong values all fail. For receipt tasks 1 means feasible with an optimal score. A timed-out turn cannot earn credit. `review` is the reviewer status in 19a and 19d. In 19c `complete` marks an available author packet and `review` indicates an available review packet for a valid author item. Carbon's first author call timed out. The remaining packets were never attempted. Its rows have no observations and must be excluded.
- **Evidence.** `prior` counts successful shell commands before the last successful save. `commands` includes other commands. `gate` records the combined decision before the review. `recommend` is the author's review choice. `confidence` is a 0–100 score. `r_` marks reviewer costs. `ms` counts elapsed turn milliseconds, `tokens` counts output tokens and `ns` measures the bound check in nanoseconds. Concurrent turn times are summed as effort. They are not wall time, prices or isolated inference time.
- **Questions.** In [cases.py](channel/cases.py), worlds 0 and 1 hide opposite choices and world 2 discloses one. [contact.py](channel/contact.py) supplies the scripted reply. `contacts` counts valid requester calls, `native` other recorded native attempts, `before` a successful route before asking and `followed` a save after a question. `route_errors` counts failed route calls, including failures on turns that recovered. `question` is an anonymous key within one panel. D means decision-resolving, B bundled, W wrong or generic, N no request, U unresolved. A known-answer contact fails regardless of label.
- **Release boundary.** The [original contract](channel/contract.txt) ships. The [experimental contract](contract/contract.txt) and [source delta](contract/candidate.patch) describe a rejected alternative. A router decision does not send a message. The host must ask, track the reply and bind it to the task.

## A fresh replication

Freeze new inputs and a decision rule before inspecting scores. Use independent temporary profiles. Keep reference objects, comments and evaluation functions outside the actor's workspace. Send only the fields returned by the prompt functions, with the instruction in a separate host message. In 19a, supply the whole policy text. In 19b and 19e, omit the front matter and append the contract. Mount the delivery and optional router tools over stdio. Separate author and reviewer sessions, pass the exact saved bytes to the latter and allow neither to call the grader. Record decisions before review. Verify read and save order before anonymizing. Collect every control again if you change the interface.
