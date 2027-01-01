# What makes a question worth asking?

[Home](../) · [Model comparisons](105/) · [Full historical register](103/HISTORY.md) · [Working papers](../paper/) · [Reproduce a result](../CONTRIBUTING.md#check-a-research-result)

An assistant can get the arithmetic right and still order the wrong number of badges. It can also ask a sensible question and get credit for information that the test supplied anyway. The research follows the work from the first hint of uncertainty to the file somebody has to use.

## Three questions about the current release

| Question | What the evidence supports |
| --- | --- |
| [Does the assistant receive the rule?](104/) | In a local Codex capture, both v0.9.0 installation paths delivered the full rule on 10/10 first requests each. The earlier marketplace plugin alone delivered it on 0/10. |
| [Why keep the v0.8.0 wording?](103/) | A proposed rewrite lost six comparisons and gained none across 48 matched ChatGPT cases. Both versions passed all 24 complete Gemini comparisons. The test compared two versions of Unsaid. |
| [Does adding the skill help?](105/) | Against plain assistance, results varied by setting. Across the same 48 follow-up cases, plain assistance passed 14, a single sentence passed 23 and Unsaid passed 25. Both gains over the sentence came from one model setting. |

**Version numbers describe the software. Study numbers identify records.** Version 0.9.0 changed how Codex receives the rule. It retained the decision policy tested in 0.8.0. The studies use different tasks, scoring rules and units. Adding up all their scores would be misleading.

## How the investigation changed course

### From a good opening to useful work

In an early 52-case check, 47 openings were right and only 29 deliveries could be verified. That gap put the final artifact into the test. The earliest records survive as [aggregate reconstructions](../paper/RECORDS.md). The [register](103/HISTORY.md) covers the prototype period and Studies 7–103, including interrupted runs, scoring corrections and software checks. Some source names in the register identify historical records available here only as summaries.

Studies 7–18 explored examples, follow-up replies and verification. In Study 14, changing the simulated user's reply rule reversed the apparent winner. In Study 17, changing how the test recognized a question changed the score. Both are reasons to inspect the measurement before rewriting the skill.

### When an improvement hurts

| Public study | Finding and decision |
| --- | --- |
| [19 · Second opinions](19/) | A fresh review fixed four errors and spoiled three correct files in 192 deliveries. There is no default second reviewer. |
| [20 · Fewer tool calls](20/) | Combining a check and a question cut attempts from 604 to 458. Successful jobs fell from 208 to 199 out of 216. The callback remains optional. |
| [21 · Benchmark similarity](21/) | Predicting a model's error did not reliably predict when asking would help. A benchmark score cannot override a saved preference. |
| [22 · Searching for a better rule](22/) | A candidate selected from 100 proposals lost its validation lead on new tasks. [Inspect the selection procedure](22/PLAN.md). |
| [23 · Interpreting a reply](23/) | “I saw your question” leaves the decision open. Separating detection, communication and execution still fell short of the released skill. [Why the first test was withdrawn](23/AMENDMENT.md). |
| [24 · Who decides?](24/) | A rewrite got more first actions right in an exploratory test, yet made 16 more choices reserved for the user. [See the cost of the trade-off](24/TRADEOFF.md). |

![Study 24 exploratory test. Unnecessary questions fell from 32 to 4, while premature choices rose from 11 to 27. Each comparison used 48 starts per policy.](24/outcomes.svg)

### What a conversation can lose

The [middle studies](103/HISTORY.md) tested what happens after the first exchange. The numbers below refer to entries in that register.

- **25–36 · Discovering a preference.** Trying a draft and reviewing it produced similar results with simulated requesters. A reply outside the assistant's proposed choices could require a different solution altogether.
- **37–61 · Following a decision into a file.** In Study 57, plain assistance passed 792 of 819 file checks and the released skill passed 787. A correct file could still conceal a missed question. Study 61 found that an obsolete question could also block a ready file.
- **62–85 · Carrying information across handoffs.** In Study 85, passing only the final part of a reply lost ten date corrections. The controlled host kept them when it applied every verified update. [How the optional host workflow works](../docs/workflow.md).
- **86–102 · Revising work without reopening settled choices.** In Study 94, one model produced usable drafts but asked again on every repetition of a promised reply, under all three policies. Later tests separated skill discovery from the actual instructions visible at startup.

### What is available to check

- **Studies 19–24 and 103** have dedicated reports, public records and [offline checks](../CONTRIBUTING.md#check-a-research-result). The available inputs vary by study. [Study 103](103/) includes cases, anonymized synthetic responses, reader labels and paired scores.
- **Study 104** includes [first-request records](104/session-matrix.json), a [separate behavior check](104/behavior.json) and an [isolated installation test](104/#reproduce-a-smaller-end-to-end-check). In the behavior check, the assistant asked about the missing recipient in 11 of 12 trials and answered directly in all 12 trials with a named recipient. Nine of the eleven conversations with a question included duplicate question messages. The logs cannot say how many prompts a person saw.
- **Study 105 and follow-ups** have an [aggregate report](105/) on transfer, short instructions, revised tasks and the limits of scripted answers. The underlying sessions are outside this repository.

## The open question

What did the assistant's question actually help someone say? A useful next test follows the answer the person gives, allows them to reject every offered choice, and checks what they can use unchanged. It also counts unnecessary interruptions. [Contribute a fictional counterexample](../CONTRIBUTING.md) or [compare your own outcomes locally](../docs/field.md).
