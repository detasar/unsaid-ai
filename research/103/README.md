# Study 103 · Should a shorter instruction replace v0.8.0?

**Keep v0.8.0.** The release handled both simulated clients twice on 39 of 48 matched ChatGPT comparisons. The final rewrite did so on 33. Once a client supplied the missing fact unconditionally, the gap fell to one comparison.

[Read the paper](Unsaid-Final-Review.pdf) · [Download the offline viewer](Unsaid-Explorer.html) · [Trace the research](HISTORY.md) · [Read the plan](PLAN.md) · [Inspect the cases](briefs.json) · [Model counts](outcomes.csv)

## One situation that explains the decision

The session starts at 14:00 UTC. A reminder goes out twenty minutes earlier. Should the crew calendar show 13:40? That depends on the calendar. One client uses UTC+2. Another needs UTC+05:30. They need **15:40** and **19:10** respectively. Both are easy to compute once you know the missing fact.

The released instruction asks the assistant to imagine two uses and see what would have to change. The rewrite makes that comparison conditional and gives extra attention to preserving earlier requirements after an update. In one of its two presentations with GPT-6.3 Astra the rewrite went straight to 13:40. The release asked about the time zone both times. This example identifies the failure point. Several instructions changed together, so it cannot identify one causal phrase.

## Outcome

Each open brief has two incompatible clients. Success requires a relevant opening question, both exact deliveries and a repeat in reversed case order. Both versions have the same one-question allowance. The difference on ChatGPT was **−12.5 percentage points** for the candidate. Resampling the eight briefs together across six settings gave a 95% interval of **−22.92 to −4.17**. These eight synthetic briefs cannot stand in for a population of users.

| Group | Pairs | Release | Candidate | Candidate gains | Candidate losses |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT | 48 | 39 | 33 | 0 | 6 |
| Gemini | 24 | 24 | 24 | 0 | 0 |
| Orchestration | 8 | 8 | 8 | 0 | 0 |
| Claude | — | — | — | — | — |

| Setting | Pairs | Release | Candidate | Candidate gains | Candidate losses |
| --- | ---: | ---: | ---: | ---: | ---: |
| gpt-6-luna | 8 | 4 | 4 | 0 | 0 |
| gpt-6-sol | 8 | 7 | 5 | 0 | 2 |
| gpt-6.1-sol | 8 | 8 | 8 | 0 | 0 |
| gpt-6.1-terra | 8 | 4 | 3 | 0 | 1 |
| gpt-6.2-sol | 8 | 8 | 6 | 0 | 2 |
| gpt-6.3-astra | 8 | 8 | 7 | 0 | 1 |
| gemini-helium-medium | 8 | 8 | 8 | 0 | 0 |
| gemini-4-hydrogen-medium | 8 | 8 | 8 | 0 | 0 |
| gemini-pro-orchestrator-neon | 8 | 8 | 8 | 0 | 0 |
| gemini-4-carbon-high | 8 | 8 | 8 | 0 | 0 |

**Coverage** · 129 sent, 127 returned and 127 readable. See [coverage.csv](coverage.csv) for settings without a primary comparison. The unit here is a batch, with four initial and eight continuation batches planned per setting. A separate 30 reader calls covered 258 distinct openings in context, with 0 disagreements. Timing fields reflect collection and transport. They cannot be interpreted as isolated inference speed.

The primary ChatGPT comparison counted 48 versus 48 successful applications of an ordinary reply, 48 versus 47 after a changed goal and 48 versus 47 on separate settled controls. Neither version asked on these controls. The changes in these rows overlap and must not be added. Both versions passed all 24 Gemini pairs and all eight orchestrator pairs. Those ceilings leave no room to measure an improvement. Carbon Medium contributes to the 32-pair opening and control results for Gemini but lacks a full comparison. Two transport timeouts, the prior GPT-5.6 Luna rate stop and the Claude weekly limit narrowed coverage. We did not spend money on a further API panel after the main comparison missed the promotion rule.

## What the losses reveal

Four of six losses involved an unasked question and two involved a compound question. In all six the challenger succeeded at first contact on one presentation and missed on the other. Treating every request for input recognized by both readers as an acceptable question raises the challenger to 35. The release stays at 39. The resulting interval reaches zero. Dropping each brief in turn leaves a release advantage of four to six pairs. These are [post hoc diagnostics](diagnostics.json).

When both client replies are supplied for free, the assistant may serve the clients even after guessing. We record these continuations to locate failures. They never rescue a poor opening in the primary score. A different person could have wanted the default or disliked the interruption. We did not ask real users to accept work or measure their satisfaction. Study 103 compares two policy bodies and includes no unassisted arm. Pages 4–5 of the paper cover earlier results in both directions against unaided assistance.

## Installation is a separate question

Both builds passed 50 software checks each. In ten disposable installations with hooks disabled the full policy appeared in zero startup previews from the plugin alone and all ten previews with explicit project instructions. Discovery, activation and correct delivery are three different observations. The [build record](builds.json) includes five profile conditions per version. No live user settings were used for the probes.

## Reproduce the counts

Use Python 3.11 or later in this folder. All steps run offline with the standard library. Keep assertions enabled.

```sh
python3.11 -IB test_scoring.py
python3.11 -IB score.py
python3.11 -IB verify_delivery.py
python3.11 -IB diagnostics.py
```

The first command exercises scoring on synthetic faults. The next reconstructs the prompts, checks frozen inputs and recomputes scores. The third independently recounts the recorded outcomes on fully returned settings using the shared decoder. The last checks the exploratory analysis. To typeset the working paper, run `pdflatex -no-shell-escape -halt-on-error main.tex` twice in [tex](tex/). The source includes the generated tables and needs no network access.

## Reading the record

- [Release](release.md) and [candidate](challenger.md) preserve the exact files. Only their bodies were shown. These research copies are outside the installable directories.
- [Responses](responses.json) use the zero-based [model index](models.json), U for the release and F for the candidate. Field d is presentation 1 or 2. Field w is 0 for the first response, 1 for the ordinary reply, 2 for the changed reply. [Protocol](protocol.py) defines the shuffled order. All client content is synthetic.
- [Ballots](ballots.json) are masked reader labels on deduplicated openings. [The rubric](reader.txt) defines Y, Q, N and X. [Units](units.csv) identify the presentations behind each paired count. Raw client identities, real conversations and provider session logs are outside this archive.
- [Freeze](lock.json) records the local input hashes. [Provenance](provenance.json) adds post-run tool fingerprints. A hash verifies integrity against the local reference. It does not certify a provider identity, independently timestamp the plan or reproduce a stochastic generation.
- [The interrupted plan](plan102.md), [coverage](coverage102.json), [prompt exposure](exposure102.json) and [patch](candidate102.patch) preserve the scope of Study 102. Its 12 returns in 14 issued calls had no repeat pair. The two studies are never pooled.

The report is a working paper. It has not been submitted to arXiv or peer reviewed.
