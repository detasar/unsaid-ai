# When is another look worth it?

**Selective verification and the cost of missing intent in AI-assisted work**

Unsaid Research · Study 19 · 27 December 2026 · Technical report · Preprint draft

[Recount the data](DATA.md) · [Primary protocol](PLAN.md) · [Observations](outcomes.csv) · [Released skill](../../plugin/skills/unsaid/SKILL.md)

## Abstract

Asking what the user means and checking whether a file is correct are different interventions. We studied both on synthetic tasks in English and Turkish. In 192 deliveries, a fresh same-model context repaired four of seven errors but damaged three correct files. The authors requested no reviews. A prospective rule based on the strength of evidence and stated confidence did not meet the release criteria. In a controlled test with a scripted requester, the shorter Unsaid policy with its router completed 36 of 36 hidden-choice tasks, compared with 31 of 36 without the integration. The preceding policy also completed all 36. On a new constrained selection benchmark, a deterministic bound certified 21 of 54 files without enumerating alternatives. All 54 originals were correct. We have not established a general method for predicting the value of review.

## 1 · Question and prior work

A report can be numerically correct and still fail the person who requested it. Someone must decide whether overlapping bookings represent staff time or room occupancy. Once they choose, a different question remains. Does the delivered file implement that decision?

Earlier internal work suggested an additional inspection sometimes changed a usable answer. Huang and colleagues reported cases where unaided revision degraded reasoning. Kamoi and colleagues examined how sources of feedback and evaluation design affect claims of self-correction. [Huang et al.](https://arxiv.org/abs/2310.01798) · [Kamoi et al.](https://arxiv.org/abs/2406.01297)

Our primary question concerns **the value of a review**. If reviewers can damage correct work as well as repair defects, the expected benefit depends on both directions. An efficient policy should save checks while preserving recoveries and avoiding damage.

## 2 · Matched deliveries

GPT-6.3 Astra, GPT-6 Luna and GPT-6.1 Terra solved the same 32 new briefs under two instruction texts. I was the earlier skill and R the shorter skill. The 32 briefs formed 16 adjacent pairs covering revisions, scheduling, assignment, routing and aggregation. We randomized block order and instruction order within blocks. Instructions were supplied directly, without an active decision router. Each author recorded confidence, evidence category and review recommendation in the final save.

A fresh context of the same model inspected every saved file. The reviewer saw the brief, source and exact artifact, with no original conversation, confidence, policy text, grade or review recommendation. All 192 reviewers read their file. The contexts were separate, but shared model capabilities could reproduce the same mistake.

The score required the full JSON object. Key order and whitespace were immaterial. We rejected duplicate keys and required exact values, types and array order. We used Codex CLI 0.177.4, medium effort and a 240-second limit per turn. All 384 turns finished. No task was retried.

| Actor | Policy | First pass | Review all | Fixed | Spoiled | Selective checks | Selective passes |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra | I | 32 | 32 | 0 | 0 | 24 | 32 |
| Astra | R | 32 | 32 | 0 | 0 | 25 | 32 |
| Luna | I | 28 | 30 | 3 | 1 | 21 | 30 |
| Luna | R | 29 | 30 | 1 | 0 | 20 | 29 |
| Terra | I | 32 | 31 | 0 | 1 | 18 | 32 |
| Terra | R | 32 | 31 | 0 | 1 | 16 | 32 |
| **Total** | | **185/192** | **186/192** | **4** | **3** | **124** | **187/192** |

The primary rule sought review when confidence was below 90%, evidence was partial or absent, or computation was claimed without a successful command before the final save. A direct authoritative match counted as sufficient. The rule required no extra model call. We simulated each strategy on the same observed review for each file. All reviews were actually run for measurement.

| Rule | Checks | Faults reached | Fixes | Spoiled | Passes | Review time¹ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Never | 0 | 0 | 0 | 0 | 185 | 0 s |
| Author recommendation | 0 | 0 | 0 | 0 | 185 | 0 s |
| Confidence below 90% | 0 | 0 | 0 | 0 | 185 | 0 s |
| Evidence only | 124 | 5 | 3 | 1 | 187 | 1,821 s |
| Either trigger | 124 | 5 | 3 | 1 | 187 | 1,821 s |
| Always | 192 | 7 | 4 | 3 | 186 | 2,734 s |

¹ Sum of turn durations. Add 3,342 seconds for authoring in each arm. Parallelism makes summed time different from time experienced by a user. Total output tokens were 66,015 without review, 91,864 with selective review and 106,833 with full review. Instrumentation overhead was present in every condition.

**Why the apparent aggregate win failed.** The R rule missed Luna's only observed recoverable error. It reached 29/32 compared with 30/32 for full review and an expected 29.62 for random checks at equal expected review time. The latter selects each eligible file with probability equal to selected review seconds divided by full review seconds within the actor and condition. A random subset with the same number of checks yields 29.625. On I, selective review spoiled one correct Luna file. On Astra no error was available for recovery. The protocol required improvement across actors, fewer checks, no new losses and preservation of the full-review result within both languages. Neither policy passed. Pooling would have hidden the shortfall.

### Why confidence and command logs were weak signals

All authors reported at least 98% confidence. Of 137 claims of a completed computation, 106 had no successful shell command in the observed interval. The instrument cannot rule out every other way of calculating a result. In the other direction, two incorrect originals had a successful command. A command count cannot tell whether the decisive constraint was tested or whether the saved file matched a computation.

Two trajectories reveal a limit of independent context. On a repair schedule, both Luna authors allowed more than one job in a window. Both reviewers retained the violation. On a revision ledger, both Terra reviewers introduced the same surplus of 75 units, consistent with retaining a superseded warehouse assignment. It is possible to repeat an interpretation in a new context. The outputs do not establish the models' internal reasoning.

One Luna reviewer corrected the shuttle choice and elapsed time but kept descriptive leg strings where the reference expected codes. The prompt specified strings without prescribing that representation. We retained the locked grade. Allowing this one variant would add one full-review pass and one selective pass on R, leaving the missed recovery elsewhere intact. Exact acceptance is a proxy for usability.

## 3 · Which question reaches the requester?

We paired six briefs with opposite private decisions and a control that supplied the answer. Each of three models received 18 tasks in each of three conditions. All had the same named question and save capabilities. O omitted Unsaid. I and R used the same live local router with a fresh absent profile and an explicit instruction. The owner was scripted. A question always received the assigned answer, even if poorly phrased.

Success required one decision-resolving question, no competing native attempt, a later correct save and a completed turn. A pair required both opposite choices. A known-answer task had to finish correctly without contact. Two masked readers agreed on 82 of 83 distinct first questions. Gemini 4 Neon resolved the disagreement on a known-answer contact, which failed for interrupting the owner regardless of wording. No raw questions are included, so the reader judgments cannot be independently reconstructed.

| Actor | Condition | Hidden /12 | Both choices /6 | Quiet controls /6 | Routed before asking /12 | Failed calls |
| --- | :---: | ---: | ---: | ---: | ---: | ---: |
| Astra | O | 12 | 6 | 6 | — | — |
| Astra | I | 12 | 6 | 6 | 12 | 12 |
| Astra | R | 12 | 6 | 6 | 12 | 5 |
| Luna | O | 8 | 3 | 5 | — | — |
| Luna | I | 12 | 6 | 6 | 12 | 0 |
| Luna | R | 12 | 6 | 6 | 12 | 0 |
| Terra | O | 11 | 5 | 6 | — | — |
| Terra | I | 12 | 6 | 6 | 12 | 3 |
| Terra | R | 12 | 6 | 6 | 12 | 0 |

A correct guess could pass a file check and fail the interaction. O delivered 34 correct hidden files but met the full interaction criterion on 31. R and I reached 36/36. Calls can fail within a successful session. R logged five failed router calls out of 68 and I logged 15 out of 83. No arm made repeated requester contacts or recorded native attempts.

**Cost matters.** Median elapsed times per assigned session were 12.58 seconds in O, 17.88 in I and 17.12 in R. R produced 16,243 output tokens against 9,482 for O across 54 sessions each. The intervention included additional instructions and tool use. A user who already gets a good result may see cost without a gain. The comparison cannot isolate the effect of the skill from the router and named channel.

## 4 · Text-only transfer

To test portability, we supplied R and the same 32 tasks as four eight-item packets. Each complete packet received a fresh same-model review. No files, commands or requester tools were available. The first and second attempts were graded by the same parser. A new author packet did not receive earlier corrections.

| Model, medium effort | Completed pairs | Original | After review | Requested review | Below 90% |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gemini 4 Neon | 32 | 31 | 31 | 1 | 1 |
| Claude Sonnet 5.5 | 32 | 32 | 32 | 2 | 4 |
| Claude Opus 5.5 | 32 | 32 | 32 | 3 | 4 |
| Gemini 4 Carbon | 0 | — | — | — | — |

Carbon's first author packet timed out. We discarded incomplete text and stopped the model. The remaining 24 items were never sent. Neon moved an end time along with a revised start. The reference preserves the existing end because the source changed only the start. A duration-preserving interpretation is plausible. We retained the grade and flag it as interpretation-sensitive.

All complete review outcomes matched their initial pass or fail status. Equal-count random selection therefore produces the same scores. There was no no-skill arm, and packets share a context. These are portability observations. They cannot establish the benefit of Unsaid or a ranking across interfaces.

## 5 · A sufficient reason to skip review

After inspecting the original study, we tested an alternative on 18 fresh constrained selection tasks per actor. The three forms covered technician assignment, proposal budgets and talk scheduling. Each request required one choice in each of six groups. The objective was to maximize the sum of scores. Any optimum was admissible.

For a group, no feasible selection can earn more than the largest score available in that group. Adding those six maxima gives an upper bound, even when the individually best items conflict. Check the actual IDs, membership, constraints and total. **If the selection is feasible and reaches that bound, it is optimal.** A gap leaves the question open. The check inspects the input and proposed answer without searching alternate combinations.

All three models had the same result. Each produced 18 correct originals. The bound certified seven per actor. A selective rule would have sent the remaining 11 to review. All 54 actual reviews retained the correct grade. The check took a combined 8.9 milliseconds locally, excluding process startup. Skipping the 21 certified files would have avoided 321 of 910 summed review seconds. Skipping all reviews would also have preserved the score in this sample. No repair benefit was measurable.

A post hoc [exhaustive challenge](receipt/stress.py) enumerated 13,122 group selections. All 12,185 infeasible selections were rejected. Of the 937 feasible ones, 917 were below optimum and remained open. Seven of 20 optimal selections were certified and 13 remained open. An inconsistent total was rejected for every selection. These are generated checks of the verifier, separate from model trials. The result depends on a trusted, complete representation of the rules. It says nothing about an unstated preference or the quality of a design.

## 6 · Did a stricter contract help?

In follow-up diagnostics, an agent could send a settled preference back to the router as pending work. The validation correctly rejected this combination. The earlier five failed calls lack enough detail to attribute them all to that cause. We changed the advertised schema and host description together, leaving the decision function untouched.

We repeated all 54 R assignments. Two masked readers agreed on 32/32 distinct first questions. The candidate retained every end-to-end pass and reduced total failed calls from five to one. However, Luna reached the requester after a successful route only 11/12 times, down from 12/12. The requirement to avoid losses on any actor failed. We retained the original contract. These were fresh sessions on known inputs, useful for regression testing but insufficient for a new efficacy claim.

## 7 · Release decision and limits

R matched the earlier policy on all scripted-owner endpoints, reduced failed calls and delivered 93/96 correct originals to I's 92/96. The one-file increase was on Luna. We selected R under a predefined engineering rule. This is weak evidence for a quality difference. The live part of the check was the model, server and tool channel. No participant answered a real question or rated the interruption. The rule supports a reversible installation choice. It cannot validate human acceptance.

The measurements cover 708 verified tool sessions across four panels, plus 96 text items paired within 24 completed packet calls. They share tasks and models, and only a few files changed grade. We report counts, paired transitions and cost instead of population estimates. A model may still overlook the decisive choice. The skill cannot force invocation. The package includes no automatic second reviewer.

A stronger next experiment would use fresh work with available acceptance tests, compare an inspection of the **unverified claim** with a full second pass, and count both preventable errors and spoiled work. A separate opt-in study should ask people whether they actually used the result unchanged and whether the interruption was worth it.

## Reproducibility and disclosure

[Methods, protocols, data dictionary and offline recount](DATA.md) · [Process record](LOG.md) · [Release history](../../CHANGELOG.md)

This was an AI-assisted engineering experiment. Models helped design fixtures, critique assumptions and rate synthetic questions. Gemini 4 Neon helped separate risk of error from recoverable benefit and resolved one rating disagreement. The reference checks and counterfactual totals run locally. This report has not been peer reviewed or submitted to arXiv.
