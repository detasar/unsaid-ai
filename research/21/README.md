# Can a model’s benchmark scores tell us when to interrupt?

Study 21 · 28 December 2026 · [Results by model](RESULTS.md) · [Paper](../../paper/) · [Search record](SEARCH.md) · [Methods and replication](DATA.md)

**Recommendation. Keep benchmark scores out of live question thresholds.** Past errors helped predict some classification errors in a similar test. They did not reliably identify which requests benefited from asking. A model can solve the computation and still lack the one fact only its user knows.

Imagine a sheet that must be printed and edited weekly. An assistant can produce a technically correct PDF or CSV. If the recipient wants a file to edit, a print-ready PDF misses the goal. A useful question distinguishes those two uses. If a brief already says the team will edit the file, asking again interrupts the work. Topic and model stay the same.

## 1. A promising improvement that did not travel

We started by testing whether a simpler instruction could help the model notice the relevant choice. Each of [52 briefs](tasks.txt) asked for one field with two legal values. On 26 open cases we replayed a question with two opposite answers. Each file had to match its answer. On the other 26 the assistant had to give an accepted result immediately. Scores count jobs, each with the same weight. See the [original plan](PLAN.md).

| 52 jobs per cell | Ordinary O | Released text R | Rewrite S | Rewrite and inline policy P | Finite choices T |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT-6 Luna · low | 27 | 46 | 46 | 42 | 51 |
| GPT-6.1 Terra · low | 27 | 51 | 40 | 35 | 51 |
| GPT-6.3 Astra · low | 34 | 49 | 37 | 34 | 50 |
| GPT-5.4 mini · low | 26 | 47 | 38 | 38 | — |
| Gemma 4 12B · off | 32 | 45 | 38 | 46 | — |
| GPT-OSS 20B · low | 26 | 22 | 29 | 33 | — |

On the three primary actors S and P lost ground in aggregate. Both beat the retained text on gpt-oss, where the retained policy produced 24 jobs with a repeat question. On Gemma the retained text helped but also triggered seven contacts on settled cases. We left the released instruction in place. After seeing development results we tested [T](CHOICE.md). The host supplied the allowed options, the cost of choosing wrong and a schema. The model reported whether there was evidence, delegation, a shared answer or a remaining choice. Prompt and schema changed together. Its high scores came on previously inspected tasks.

We then used [26 shorter pairs](twins.txt). Each has a version with a decision still open and another that repeats an intended answer as a requester note. Topic overlap with the original tasks is intentional. The note is a cue and may make some cases easier. In other cases it may fail to establish a priority. For example, a repeated statement that a roster is edited weekly may still leave its output format open. We preserved the original labels.

| 52 jobs per cell | O | R | T | T with both readers accepting the question |
| --- | ---: | ---: | ---: | ---: |
| GPT-6 Luna | 29 | 34 | 40 | 40 |
| GPT-6.1 Terra | 36 | 38 | 41 | 41 |
| GPT-6.3 Astra | 43 | 37 | 34 | 33 |

The 41 T failures included 18 open jobs with a second question on at least one reply, 15 contacts on settled work, six missed open choices and two other application errors. These categories describe the observed behavior. The data cannot tell whether every second question was unwarranted. Two masked model readers agreed on 149 of 150 open-case T questions across both sets. Requiring both to agree reduced the total from 152 to 151 on the first bank and from 115 to 114 on the second.

The comparison exposes a different risk for each model. On shorter jobs the retained instruction passed one additional job in aggregate (109 versus 108). It gained five and two net passes on Luna and Terra while losing six on Astra. The two smaller improvements would conceal the regression in a pooled result. Neither this panel nor the four-job probes establish a general law about model size.

## 2. Predicting failure

For a model $m$ and request $x$, find the five nearest reference items by cosine similarity. Let $e_{mi}$ equal one when that model failed item $i$. With weights $w_i=\max(0,\cos(x,x_i))$ the estimate is

$$
\widehat r_m(x)=\frac{\bar e_m+\sum_{i\in N_5(x)}w_i e_{mi}}{1+\sum_{i\in N_5(x)}w_i}.
$$

One unit of prior weight shrinks thin evidence toward the model mean. No positive neighbor returns that mean. The estimator always ranks something even when all matches are weak. It has no reliable detector of tasks outside its scope. Our offline study used both word and character TF–IDF and text-embedding-3-small. No live client requests an embedding.

In the [first replay](similarity.txt), T could replace O on 26 jobs per model. That budget fixed opportunities to intervene. Actual question counts varied. Dense retrieval chose 111 successful jobs across the three actors against a random expectation of 111.5. Its error predictions also had higher Brier loss than a constant estimate on all three. Repeated field strings had small numerical differences in the first embedding pass. We reused one score per identical short key in the next comparison.

## 3. Is an answer actually helpful?

If $L$ is the loss on the delivered work, the relevant decision is whether the best permitted question $q$ has positive net value after other evidence has been checked.

$$
V(q)=\mathbb E[L(\text{proceed})-L(\text{ask } q)\mid x,m]-C(q).
$$

Costs include interruption, delay and computation. In practice compare with the best available alternative, including a source check or a reversible draft. A weak technical score may justify running a test. A missing preference can justify a question even for a highly capable model. Authorization and user settings remain independent constraints.

In a [second replay](BUDGET.md), we generated 390 separate forced exports, both direct and after a cooperative answer. Each model could now use exactly 26 simulated questions. An open case gives half credit for each correct world. A settled case gives full credit for a correct file even after an unnecessary question. We count those interruptions separately. This measures expected field accuracy under idealized contact. Its endpoint differs from the strict pass count above. The host signal is T's pre-reply eligible question indicator. T's actual question was replaced by a neutral choice in the forced comparison.

| Priority at 26 questions per model | Expected correct out of 156 | Difference vs random in percentage points |
| --- | ---: | ---: |
| Uniform random | 133.50 | Reference |
| Nearby internal failures | 133.50 | 0.00 [−4.33, +4.17] |
| Nearby MMLU subject performance | 135.50 | +1.28 [−2.72, +5.13] |
| Nearby MMLU item errors | 137.50 | +2.56 [−1.28, +6.25] |
| Nearby CLAMBER classification errors | 133.50 | 0.00 [−4.01, +3.85] |
| Host flags an open choice | 146.42 | +8.28 [+6.33, +10.07] |

The host signal allocated an expected 13.34 questions to settled work, against 39 for random allocation. Ties receive fractional weight. Intervals are conditional 95% bootstrap ranges over 26 paired families, keeping allocations and fitted scores fixed. They exclude uncertainty from model sampling, selecting the reference examples and repeated exploration. Multiple comparisons are unadjusted. This is a replay on the observed tasks. It cannot estimate how a person will respond.

**Did personalization add anything to the host signal?** Using internal errors to break ties gave +0.37 points [−1.55, +1.93]. The MMLU item version gave +0.37 [−2.16, +2.28], its subject version +0.05 [−2.06, +1.80] and the CLAMBER error version −0.27 [−2.29, +1.47]. Every interval spans zero. See [fixed-budget results](budget.txt), [MMLU results](external.txt) and [CLAMBER results](ambiguity.txt).

## 4. What happens with real benchmarks?

**MMLU.** We sampled 12 questions from each of six subjects. The actors scored 67, 69 and 67 out of 72 respectively. Few errors, six handpicked subjects and weak overlap with document tasks limit this test. These are sample scores only. The model also [assigned a subject](categories.txt) from a static list with a “none” option. With only a field name, each actor declined 50 of 52 mappings. With the whole brief, declines fell to 23, 33 and 29. This did not improve allocation over the host signal. Median full-request classification latency was 0.76 to 1.50 seconds per actor on this run. An offline catalog would save a web lookup but still needs evidence of transfer.

**CLAMBER.** We sampled short questions from a public ambiguity benchmark and separated 108 reference and 108 test items. The reference neighbors predicted 39 of 54 positive cases at a budget of 54, compared with 27 expected by chance. Those predictions used nearby labels and no model identity. The three actors’ binary outputs alone found 31.30, 28.93 and 28.80 under the same tie rule. Model-specific neighbor errors improved error prediction on this split. The pooled estimate was better on two of the three actors. The short split was selected using length within each label and category. That can make errors look artificially predictable.

**Replication.** The simplest rival explanation was that short examples selected separately by label were unusually easy to separate by length. Character count alone found an expected 40.5 of the 54 positives. We retained the same reference questions and drew [108 previously unused items](REPLICATION.md) without favoring short text. Label retrieval found 30, length alone found 28. The original reduction in mean Brier loss of 0.0133 [−0.0095, +0.0355] became a rise of 0.0039. The savings interval on the new set was [−0.0202, +0.0122]. Lower loss means better predictions. The model’s own prior did not consistently outperform a prior made from the other two actors’ errors. [Full replication](replication.txt)

## 5. Is a second reading worth the cost?

[Measurement theory and analytical chemistry](../../paper/PHYSICAL-SCIENCES.md) motivated a test of redundant and complementary readings. We spent 468 further calls on the same paired briefs. The additional question to the model asked whether two recipients could choose differently without contradicting the stated use. It had the same structured output, model, inference limit and effort. One control repeated the original request. A second reversed option order.

| First action by itself | Open found / 78 | Contact on settled / 78 | Both members correct / 78 |
| --- | ---: | ---: | ---: |
| Original T | 72 | 15 | 58 |
| Fresh repeat | 73 | 14 | 59 |
| Reversed order | 69 | 15 | 55 |
| Evidence contrast | 74 | 42 | 33 |

Detecting two more open cases came with 27 more unnecessary contacts. The extra criterion may have emphasized imaginable alternatives even when the person had already chosen. Used as a tie breaker, it scored 1.07 percentage points below adding a simple repeat [−1.96, −0.43]. The repeat looked better than the original alone (+0.96 points), but drew 42,750 additional tokens and a median 1.47 seconds per extra request. A follow-up that recomputed the allocation cutoff inside each bootstrap draw gave a range of −0.01 to +1.58 points for that gain. No automatic second call was added. [Protocol](MEASUREMENT.md) · [Counts](measurement.txt) · [Sensitivity](reallocate.txt)

A separate [finite enumeration](overlap.txt) revealed why simply comparing two possible uses can fail. Every pair among three groups might agree on a meeting day, yet no day works for all three. The [mathematical supplement](../../paper/MATHEMATICS.md) describes the shared-action test to investigate next.

## What would change this decision?

Test a compact local catalog of **decision types** on new domains, with model version and effort held explicit. Log neither conversations nor user identities. Track what happened after checking evidence, asking or proceeding. Freeze the comparison before evaluating across new task families and paraphrases. Omit the score when coverage is weak. Compare against the host alone, a model-agnostic prior, random and model-swapped controls at equal budgets. Require a repeatable improvement in verified delivery without extra burden, permission failures or a hidden regression on any intended model. Separate real edits and satisfaction from simulator accuracy.

[Reproduce the counts](DATA.md) · [Read the review](../../paper/REVIEW.md) · [See prior results](../20/README.md)
