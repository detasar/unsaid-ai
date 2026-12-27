# Who owns the choice that remains?

**Study 24** · 28 December 2026 · Reversible decisions in English and Turkish

[Results](RESULTS.md) · [Research notebook](NOTEBOOK.md) · [All 100 iterations](ROUNDS.md) · [Interdisciplinary reading](TRANSFER.md) · [Replay](DATA.md) · [Paper](../../paper/Unsaid-Through-Study-24.pdf)

A writing assistant gets a short brief. A guide for new volunteers would explain the whole check-in process. A reminder for experienced volunteers would cover only what changed. The writer knows how to produce both. Does that mean it should pick one?

**Start with what could change the output.** If the organizer has already specified a guide for training new volunteers, use that evidence. If the organizer left the editorial choice to the assistant, choose within that scope. If there is room for only one version and the organizer still owns a consequential trade-off, ask which use matters. In real work a concise hybrid may serve both. A well-designed test must allow that possibility somewhere.

## Main result

The candidate was more accurate than the released instruction on the planned test of reporting the decision state and taking the right next action. The improvement was **5.85 percentage points**, with a paired 95% family interval of **3.53 to 8.05 points**. The interface alone scored higher than the candidate. The interface itself defines the three states. This cannot establish a gain over an ordinary conversation.

| Policy | Correct report and action | User-owned | Delegated | Settled |
|---|---:|---:|---:|---:|
| Interface alone | 2,139 / 2,496 | 598 / 832 | 815 / 832 | 726 / 832 |
| Released text | 1,939 / 2,496 | 614 / 832 | 676 / 832 | 649 / 832 |
| Minimal rule | 2,030 / 2,496 | 687 / 832 | 704 / 832 | 639 / 832 |
| BLITS candidate | 2,085 / 2,496 | 672 / 832 | 688 / 832 | 725 / 832 |

Each policy was tested twice on 12 contexts from 26 task families using four actors. The unit for resampling is the family. Each matched pair contains the same words. The assignment changes, sometimes in the presence of a goal or requirement that leaves only one choice. [How the task works](PANEL.md)

**One formatting choice changed the ranking.** The strict interface rejects a missing space between fields. A later [sensitivity check](SPACING.md) accepted only unambiguous, complete symbol strings. B then scored 2,235/2,496, ahead of both R (2,003) and O (2,141). The crossed comparison also changed sign. The original scores remain above. A new search with the more permissive parser could have selected a different rule.

## Why the candidate did not ship

![In a separate informal exercise unnecessary questions fell from 32 to 4 and premature choices rose from 11 to 27. Each comparison had 48 starts per policy.](outcomes.svg)

On the matched tasks without state labels, the candidate passed **976/1,248** starts against **967/1,248** for the release. The difference was +0.72 percentage points with an interval from −2.56 to +3.93. On user-owned decisions it passed fewer full interactions, 226 versus 239 of 416. Correct handling of explicit replies improved, but the wording of the initial question passed review less often.

The everyday action test used 18 additional authored requests. With no label required, B got 113/144 first actions right versus 100/144 for R. It made 16 additional choices that the reference annotation reserved for the user. The loss of control occurred despite better overall accuracy. The [cost analysis](TRADEOFF.md) shows when the ordering reverses. A shorter rule cannot be selected by counting interruptions alone.

We retained **v0.8.0**. The [adoption criteria](PLAN.md) include the performance floor for each actor and independent evidence of usefulness in a host with real people. Neither is established here. No installation, profile or runtime change follows from the study.

## What the additional tests tell us

* **What survives a reply?** [Unlabelled actions](RESULTS.md#3--act-without-naming-the-state) test whether the model asks about a relevant consequence, uses either possible answer and keeps a decision pending after mere acknowledgement. Reviewers are models. The required menu still limits the available actions.
* **Is it just truncation?** A [fresh randomized diagnostic](PROBE.md) removed all 61 incomplete responses observed at the smaller output allowance. With the larger allowance there were still 109 user/delegation swaps. Supplying a reliable reference to the correct draft improved the two Luna actors in this subset. The effect did not hold for every actor.
* **Is the menu shaping the behavior?** [A separate exercise](CHAT.md) allows a hybrid, conditional answer or recommendation. We classify the replies without claiming to know which a real organizer would accept.
* **How broad is the evidence?** The [model panel](RESULTS.md#6--model-coverage) includes 22 API model labels, four extra effort configurations and three Gemini variants in a separate packet format. The broad API comparison has only two families. The Gemini packets reached ceiling on both arms. They cannot support a model ranking.

## Research record

1. [The prior failure](../23/) and [the new question](SYNTHESIS.md) motivated two separate variables, authority and resolution. Read the [social review](SOCIAL.md), [formal and natural sciences review](SCIENCE.md) or [short map](TRANSFER.md).
2. [Development](ROUNDS.md) used 18 earlier families, then eight for selection. The [selected wording](choice.json) was frozen before the lead opened the new structured bank. The [case audit](AUDIT.md) preserves the design revisions.
3. The [measurement supplement](PANEL.md) defines the primary and secondary outcomes. [Probe](PROBE.md), [unconstrained replies](CHAT.md) and [loss weights](TRADEOFF.md) came later. The [log](NOTEBOOK.md) records the sequence.
4. [Offline checks](DATA.md) reproduce the scores without private user material. No raw model chats are distributed.

**The next question** is whether a model can infer the active decision from a realistic exchange without an evaluator providing the mapping. A useful test would give the same task to people who retain, delegate or have already settled the choice, eliciting those intentions independently before the first reply. Let them accept a hybrid or reject an unwanted commitment. Record both edits and interruptions.
