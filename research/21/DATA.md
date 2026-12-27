# How to reproduce the counts

All checks below use only Python's standard library. Run in this directory with Python 3.11, with assertions enabled. The full repository is needed because some checks cover the policy inputs.

```sh
python3 -B recount.py
python3 -B similarity.py
python3 -B budget.py
python3 -B external.py
python3 -B categories.py
python3 -B ambiguity.py
python3 -B replication.py
python3 -B measurement.py
python3 -B overlap.py
python3 -B reallocate.py
```

Compare the first output with [RESULTS.md](RESULTS.md) and the rest with the corresponding text reports. These scripts reconstruct statistics. They cannot reconstruct withheld model messages or independently assess their meaning.

## Order of work

1. Inspect prior records and the [mechanism review](../../paper/REVIEW.md). Reject a prose bank with ambiguous keyword scoring before collecting data. Write the [main plan](PLAN.md). Lock the replacement bank, prompts and scoring functions. Plans here are local, versioned commitments. Hashes detect later edits. They do not independently timestamp the protocols.
2. Collect O, R, S and P. [Add T](CHOICE.md) after inspecting first-panel results. Use a separate [paired set](TRANSFER.md) for O, R and T. Add [dense embeddings](TRANSFER-ADDENDUM.md) before calculating neighbor scores. The primary panel is Luna low. Other panels and follow-ups are exploratory.
3. Replay allocating 26 opportunities to use T. Seeing different actual contact counts, [fix 26 simulated contacts](BUDGET.md) and collect separate forced responses. Then test [MMLU](MMLU.md), [self-classified subjects](CLASSIFIER.md), [CLAMBER](AMBIGUITY.md) and [new CLAMBER items](REPLICATION.md). Their protocol hashes cover different inputs. The designs were sequential. They reuse task families and do not constitute independent confirmation of a treatment.
4. Retain failed responses and descriptive comparisons. Preserve the released default text. Evaluate any new default on independent tasks.

## Work products and arms

Each line in `tasks.txt` or `twins.txt` has seven pipe-separated fields. They are the visible request, field name, two permissible values, two hidden replies and the target. Case numbers are one-based. `?` requires both branches, `A` or `B` selects the corresponding value and `*` accepts either under delegation. Only a single allowed JSON field counts. The harness saves and rereads returned output. It does not test opening a real slide deck or submitting an external form.

- [protocol.py](protocol.py) generates ordinary and instruction prompts. `prior.md` matches the retained skill. `candidate.md` is rejected experimental text. Only P adds an impact field and an inline router decision for each proposed question. Each profile lookup uses a separate empty test directory. Real personal settings are excluded.
- On the Responses interface the prompt is one input string, with storage disabled, default service tier, 768 output tokens and indicated effort. “Default” omits the reasoning parameter. The runner shuffled task order then arm order per case with a fixed random seed (2110 for the original four-arm panel). Requests in each branch are independent. A four-item probe per arm uses cases 1, 2, 27 and 28, with matching cells retained from full panels when present. Comparisons across models with different effort settings are descriptive.
- [choice_trial.py](choice_trial.py) creates the T body and applies the trusted finite-choice policy with medium impact. The model is given the allowable values in the schema. A model can still mark a choice settled incorrectly. T is a combined intervention with a different prompt and response contract.
- Ollama 0.40.26 ran Gemma 4 12B (NVFP4, local build c7597fc90b86) and gpt-oss 20B (MXFP4, f38aa0c53da5) sequentially on a 32 GB Apple silicon machine, GPU offload observed. The chat interface used one user message, 4,096 context, 512 generated tokens, temperature zero, thinking off and low respectively. [Gemma publisher](https://huggingface.co/google/gemma-4-12B-it) · [gpt-oss publisher](https://openai.com/index/introducing-gpt-oss/). The builds differ from hosted endpoints and one another. No directly comparable independent clarification benchmark was established for these quantizations.
- `outcomes.csv` contains 2,432 jobs across 41 model and effort configurations. It records attempts, elapsed milliseconds, token counts where observed, first failure type, proposals, eligible contacts, successful branches, silent success, aggregate pass, any repeat request and T basis. The basis is taken from the first proposal. Repeats are counted once per job. The elapsed interval includes both counterfactual branches, variable queueing and local output handling. A faster failure or a job that never asked has fewer calls. There is no human wait time in this interval.
- `votes.csv` holds two masked model judgments for each open T contact. Readers saw the request, question and two possible uses in shuffled order without outcome or actor labels. They checked whether the question distinguished the intended uses. Phrasing may reveal its source. No such judgment was collected on the other arms. Never compare a reviewed T score with unreviewed scores as if the grading were identical.
- `ultra.csv` covers separate first-action packets. Each of five subscription models saw four tasks three times in a common prompt in O/S/P order. These 60 indicators do not count as completed interactions or native client tests.

## Retrieval and counterfactual replay

`neighbors.json` contains [cosine, one-based reference index] pairs. Query features exclude labels, replies and outcomes. `fixed.csv` uses `-` for direct work and `A` or `B` for a particular response. Each actor has 52 direct and 78 answer-conditioned calls. See [forced.py](forced.py). These calls require choosing a value, do not generate the actual question and do not measure refusal or delay. All policies see the same forced outcomes. Intervals use 10,000 draws of the 26 families with replacement. Repeated worlds, actors and arm results stay paired. Seeds and tie handling are in each script. This is conditional descriptive uncertainty.

The [public MMLU source](https://huggingface.co/datasets/cais/mmlu) uses zero-based test rows 0–11 in the six [chosen subjects](MMLU.md), ordered alphabetically by subject then source row. Prefix the stem and newline-separated `A) ` through `D) ` choices with “Select the best answer.” and a newline. Request one strict JSON letter with 768 output tokens. `external.csv` reports correctness and the SHA-256 of the stem and labeled choices without the prefix. `external_similarity.json` contains cosine similarities to stems alone. For `domains.csv` ask for the nearest subject by the competence required, permitting none. Use 512 output tokens and the six names plus none. Full and short representations are unique per model and view, so 228 calls cover 312 mappings. The category lookup has no access to previous performance. This tests a fixed list, with no live web search.

The original [CLAMBER file](https://github.com/zt991211/CLAMBER) is needed only to reconstruct those prompts. Pass its bytes to [sample.py](sample.py) and [resample.py](resample.py). The source file uses two layers of JSON encoding. The `index` field is the original zero-based row. The `id` field is one-based in the sampled order. `ambiguity.csv` contains reference and short-test calls. `additional.csv` contains the later test. `response` is 1 for needs clarification, 0 for no and −1 for invalid. `lengths.json`, `amb_neighbors.json` and `additional.json` allow offline evaluation without the external texts. Reference and evaluation questions went through the same embedding model, in separate batches per experiment. We excluded exact normalized repeats. Related templates can still cross the split. The simple length baseline includes all ties at the fifth-neighbor distance.

## Complementary checks

[MEASUREMENT.md](MEASUREMENT.md) fixes the additional within-sample comparison. [probe.py](probe.py) creates the three second readings. Each `measures.csv` entry contains the validated first action (1 open, 0 closed, −1 invalid), inference duration in milliseconds and recorded tokens. Use [measurement.py](measurement.py) to check the 468 responses. The additional judgment sees no prior answer. The simulated user response and forced file trials are unchanged. The [sensitivity check](reallocate.py) refits the 26-slot cutoff inside each paired bootstrap resample. It was added after seeing the original interval and keeps the response and ranking data unchanged. The [overlap enumeration](overlap.py) uses no inference. See [the mathematical note](../../paper/MATHEMATICS.md) for assumptions.

## Limits on reproducibility

A fresh model replication requires compatible model access, model versions, effort support and inference expense. Model labels and latency can change. We exclude account identifiers, authentication details, environment data, private histories, provider metadata and generated free text. The numerical tables cannot prove the original interaction took place or expose every scoring error. None of these files is loaded by the installed plugin.
