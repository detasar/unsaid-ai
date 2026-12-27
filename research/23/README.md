# Study 23 · When does a reply settle the decision?

[Results by model](RESULTS.md) · [Replay](DATA.md) · [Protocol](PLAN.md) · [Amendment](AMENDMENT.md) · [Working paper](../../paper/)

An editor has an eight-minute induction film that covers 19 processes and a fifteen-minute cut that shows 45. Which should the team watch? If workers need to get back to the floor, the shorter one makes sense. If they are about to work alone, the extra coverage may matter more. A third cut takes longer and covers fewer processes than the second.

An assistant can spot the trade-off, ask exactly the right question and still get the next step wrong. Imagine the manager replies, *I saw your question.* The message arrived. The choice remains open. Now try *Either works for me. You decide.* Another interruption could waste time.

**We kept Unsaid 0.8.0.** Separating discovery, communication and execution produced one more full pass than an equally long sequence of draft and revision calls, and eleven fewer than the released skill. The experiment found a clearer difference in how the assistant treated replies.

![Full passes on listed options and JSON tasks for ordinary, released, draft and separated policies.](outcomes.svg)

## What did the extra step buy?

In [Study 22](../22/), reducing repeat questions came with missed opportunities to ask in the first place. Here we let a detector report a conflict or recommend proceeding. A communicator read the original request and decided whether to ask. An executor received the request, actual question and reply. It never saw the detector note.

```mermaid
flowchart LR
  A[Read the request] --> B[Discover a trade-off]
  B --> C[Use the evidence and decide]
  A --> C
  C -->|Already settled| D[Deliver now]
  C -->|Still open| E[Ask one question]
  E --> F[Read the reply]
  F -->|Purpose or discretion| G[Produce the result]
  F -->|No resolution| H[Keep the choice open]
```

The primary comparison used two initial calls on each side. One policy split the roles. The other drafted a response and reconsidered it. Their prompts and intermediate messages differ. The estimate concerns those complete policies. It cannot identify a universal effect of adding a stage.

| Policy | Open / 208 | Settled / 208 | Full passes / 416 |
| --- | ---: | ---: | ---: |
| Ordinary interface (O) | 134 | 202 | 336 |
| Released skill text (R) | 193 | 194 | **387** |
| All selected instructions together (J) | **201** | 172 | 373 |
| Draft and revise (C) | 199 | 176 | 375 |
| Hide the detector's note (P) | 193 | 181 | 374 |
| Separate stages (S) | 192 | 184 | 376 |
| S question, joint reply policy (H) | 195 | 184 | 379 |

Each of 26 synthetic families supplied an open and a settled request. Four models attempted each twice. An open pass required a question that masked reviewers found useful, correct output for **both** possible purpose replies, and renewed clarification after an acknowledgement. A settled pass required an immediately usable choice. [The methods](METHODS.md) explain which comparisons isolate particular stages.

- **S versus C** yielded +0.24 percentage points (paired 95% interval −2.40 to +2.64). S won 22 starts, lost 21 and tied 373. On the same tasks, ignoring question relevance would show an eight-pass advantage. Requiring relevance shrank it to one.
- **S versus R** yielded −2.64 points (−8.17 to +2.88). Across the four models S scored 91, 91, 92 and 102 out of 104. Only GPT-6.3 Astra cleared the required 94. Median time to the first action was 2.76 seconds for S and 1.24 for R under concurrent test load.
- **S versus P** isolated the information passed to the communicator. The difference was +0.48 points (−2.88 to +4.09). On 44 settled starts the detector nevertheless reported a conflict. The communicator proceeded correctly on 24 of those. A detector flag alone makes a poor reason to interrupt.
- **The largest loss was on discretion.** S passed 34 of 56 already delegated decisions, R passed 55. S also did better when two aims converged, 46/48 versus 37/48. The policy has to recognize both ways a choice can be settled. This breakdown is exploratory.

## When the user supplies a purpose

We removed the list of outputs in a [separate import test](FIELDS.md). One request gave two overlapping sessions on a machine. Physical usage counts overlap once. Account billing counts it twice. The assistant had to produce an importable integer in a JSON object. Different topics and wording also changed, so we cannot attribute the difference to the menu alone.

On 192 starts, C passed 136, R passed 127 and S passed 115. S asked on 62 of 96 open starts and correctly applied both meaningful answers on all 62. In **16 of those same histories**, it also delivered a number after receiving only an acknowledgement. On settled tasks it asked 24 times. A policy that produces an output whenever a message arrives can look excellent if every scripted reply settles the issue.

## Holding the conversation fixed

The search had omitted both optional execution clauses. Was that omission costly? We replayed every S contact and changed only the response instructions. Each replay block tested two meaningful replies, an acknowledgement, an unrelated deadline and explicit discretion. A complete block required three appropriate outputs and two appropriate waits.

| History | Output contract only | Joint instructions | Update the pending decision |
| --- | ---: | ---: | ---: |
| Actual S questions, 124 blocks | 85 | **110** | 109 |
| Common question, 96 blocks | 21 | **62** | 40 |

The first row conditions on the 62 starts where S actually asked. The second row covers every family and model. Comparing policies **within** a row keeps history constant. Comparing the two rows confounds which requests were asked about with how the question was worded. The [post hoc design](FORKS.md) did not select a new default.

### Did that improvement travel?

We then used [24 new histories](REPLICATION.md). Each already contained a purpose-specific question. The response policy with a decision update passed **173/192** complete five-reply blocks, compared with **172/192** for the output contract alone. The paired difference was +0.52 points (−4.17 to +5.21). The joint text passed 156 and the released wording 181. The small new rule did better at carrying explicit delegation through to a decision than the joint text, but its advantage over the bare contract largely disappeared.

The working hypothesis is that some failures come from losing track of **who still owns an unresolved decision**. An assistant may keep asking when the user has already delegated, or act after a message that grants no discretion. The results support testing these two errors separately. They do not establish that adding a general instruction fixes both.

## Across models

On four common families we checked 22 GPT labels in 26 configurations. The separated policy beat the released one in 6, tied in 6 and trailed in 14 configurations. Each had 16 starts per arm. This smaller transfer score omitted the masked question filter. Service issues affected 28/48 scored starts for gpt-5.4-pro. Treat that row as a service observation. [The full table](RESULTS.md) shows effort and service issues for each configuration.

In separate grouped first-action tests, Gemini 4 Neon, Carbon, Hydrogen and Claude Opus 5.5 each reached 16/16 under both S and R. Claude Sonnet 5.5 returned an unparseable first packet. We excluded it. The small packets measure first actions only. They do not support ranking providers or claiming success on final delivery.

## How we got here

We completed 100 adaptive BLITS rounds over three actor configurations. Seven isolated probes tested discovery, communication and response handling twice per model. Compared with a fixed development reference, 53 candidate scores rose, 17 tied and 30 fell. The validation winner scored 84/96 mechanically, one ahead of the next candidate. Its combined score led by less than 0.004. [Replay the proposals](blits.py) or [inspect the selected wording](choice.json).

Two instrument errors matter for interpreting this study.

1. A scheduling error attached 104 diagnostic third draws to the wrong cells. We corrected the association, ran the missing draws and verified every original scored decision, proposal and shortlist. Extra calls remain in the [accounting](DATA.md).
2. A second audit found that the original challenge messages lost the facts connecting identifiers to alternatives. We stopped the API run and withdrew that bank in full before comparing outcomes. The [replacement](AMENDMENT.md) derives both messages from one record. We checked the rendered input and [reviewed every key](VALIDITY.md). It is a narrower, amended study.

The [offline integration check](HOST.md) found the same distinction at the host boundary. A verified message can release a hold if the caller asserts semantic completeness, even for an acknowledgement. The ledger also rejects duplicate dispatch before contacting anyone, with a database exception on that path. Both observations are documented without changing the runtime.

No test here measured unsolicited activation, willingness to answer, satisfaction, or whether a human used a real deliverable without changes. The sample tasks, messages and alternative replies are synthetic. The released skill comparison measures the text in a controlled interface. All exploration is separate from the installed plugin and saved preferences.
