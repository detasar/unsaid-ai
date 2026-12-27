# When a better score fails to travel

**Study 22 · 28 December 2026 · Keep Unsaid 0.8.0.** We tried 100 combinations of general instructions. Our selected challenger beat the release on the validation set, then lost its lead on an independently written set. No new instruction was installed.

[Model tables](RESULTS.md) · [Working paper](../../paper/Unsaid-Through-Study-22.pdf) · [Data and replication](DATA.md) · [Scientific synthesis](SYNTHESIS.md) · [Decision rules](PLAN.md)

![On 512 starts per arm the released text passed 259, the challenger 246 and ordinary instructions 221. After question review the totals were 228, 231 and 212.](outcomes.svg)

## Why a correct answer was not enough

A workshop expects 97 people. Each table seats six. Name cards come in packs of ten. Someone asks for a planning count. Facilities may need **17 tables**. The print desk may need **10 packs**. A question about who needs the count can change the work. If the request already says the count goes to facilities for seating, another question wastes time.

A test can accidentally reward a poor question. If the assistant asks “Can you clarify?” and the simulated user supplies exactly the missing purpose, the assistant may deliver the correct number without identifying the decision. We kept the score for execution and added a separate test of whether the question could distinguish the uses.

## What the 100 rounds did

We turned previous failures into six decisions about purpose, evidence, common outcomes, when to ask, how to ask and how to use the reply. The search could change or omit each component. It could not add rules about a particular task. Model weights stayed fixed. The [trace](history.json) identifies the parent, changed factors, preceding problem, matched reference and model scores in every round.

```mermaid
flowchart LR
  A[Prior studies and science] --> B[24 development families]
  B --> C[Try one new combination]
  C --> D[Three actors, two runs]
  D --> E[Measure errors and instability]
  E -->|Update until round 100| C
  E --> F[Five challengers on 12 other families]
  F --> G[Freeze one text]
  G --> H[32 new families and four actors]
  H --> I[Question review and transfer]
  I --> J[Keep 0.8.0]
```

Every development iteration tested one family on three actors with four separate tasks, each run twice. The released reference used the same schedule of tests once for each development family. Across this phase, the first two actions differed in 125 of 1,488 pairs. We recorded a third in every such case. A diagnostic never replaces a failed attempt.

The most recent error profile guided the next mutation. In 72 rounds the largest deficit was missed contact. In 23 it was applying an answer. These counts describe the optimizer's choices. They are not population rates. Only 21 challengers beat their matched references, 18 tied and 61 trailed. Two of the four biggest gains came from the same family. A large gain on one family is a poor certificate of generalization.

The fifth challenger combined component estimates across past rounds. It won validation with 96 passes in 144 starts against 82 for each control. We froze [its 918-character instruction](candidate.md) before opening the independent bank. The [released instruction](prior.md) had 1,866 characters after removing the header. A shorter instruction had an obvious appeal. It also removed guidance about maintaining earlier decisions and resolving partial answers.

## What the independent test found

On 32 paired families each of four models saw 64 requests twice, for 512 starts per arm. An open start needed a question and two correct outcomes under opposing replies. A settled request needed the right choice with no question. Three relevant comparisons emerged.

| What changed | Ordinary | Released | Challenger |
| --- | ---: | ---: | ---: |
| Open starts with a question, out of 256 | 23 | 127 | 85 |
| Open starts passing both replies, out of 256 | 15 | 70 | 66 |
| Unnecessary contacts on 256 settled starts | 24 | 44 | 40 |
| Correct silent deliveries, out of 256 | 206 | 189 | 180 |
| Passes under the delivery rule, out of 512 | 221 | 259 | 246 |
| Passes with question review, out of 512 | 212 | 228 | 231 |

**Discovery helped and interruption cost something.** Relative to ordinary instructions, the release gained 55 open successes and lost 17 settled successes. The net difference was 7.42 percentage points, with a paired family interval of +1.37 to +13.28. This secondary comparison applies to the balanced synthetic mix. The value for a person whose requests are mostly settled may be lower.

**The challenger did not clear the gate.** Its primary difference from the release was −2.54 points, with a 95% interval of −7.42 to +2.15. It regressed on three actors. None reached the descriptive target of 116/128 starts. Adding a blinded model check for question relevance gave +0.59 points, with an interval of −3.71 to +4.69. Requiring a credible question reversed the order without establishing a winner.

**Choosing when to ask changes which answers are observed.** A further question followed at least one answer on 38 released starts and eight challenger starts. The two policies asked about different jobs. When we [fixed the preceding question](BINDING.md) across all 256 pairs, the challenger passed 198, the release 190 and ordinary instructions 203. This leaves the mechanism uncertain. A promising next experiment would separate discovering a choice from applying a resolved choice. An executor could receive the binding decision and its scope, then check only the work that depends on it.

## What survived scrutiny

- A reviewer found [problems with the keys](LIMITS.md). Removing nine flagged families from all arms left the release ahead, 189 versus 183 on 368 starts. The original result stays visible.
- A second test removed the menu. It favored the challenger, 115 versus 39 out of 256. Several scripted replies gave the requested count directly. Those results motivated a [purpose-only test](SUPPLEMENT.md) and a [format check](FORMAT.md).
- We compared 22 GPT labels and two local builds in 41 configurations on four common families. The challenger led in 12, tied in 13 and trailed in 16. Two families had format or language concerns. In separate grouped first-action checks, Carbon, Neon, Hydrogen and Opus returned equal total scores for the two texts. Sonnet did not complete both orders. [Every panel has its own denominator.](RESULTS.md)
- The model-specific neighboring-request estimate produced a Brier score of 0.23480 against 0.23396 for the historical model mean. Lower is better. The difference was small and uncertain. The [external benchmark study](../21/) and this local check give no reliable basis for lowering a user's question threshold because a model did poorly on a similar task.
- [Ten installed-launcher checks](HOST.md) passed in isolated temporary profiles. These tests cover routing and control boundaries. They cannot show whether an assistant will notice a missing preference unaided, or whether a real person accepts the work without changes.

The results concern short synthetic requests, scripted replies, a fixed question budget and model-based reviewers. The menu exposed possible outputs and every interface offered a question. No real conversations were collected. A prospective study with voluntary users would need to measure unchanged acceptance, time, avoidable contact and actual revisions separately.

## A result worth following up

When a reply gave only the purpose and the model had to calculate the answer, the challenger passed 291 of 416 starts against 284 for the release. With the integer contract left only in the common interface it passed 302 against 281. Within the challenger, removing the duplicate instruction changed passes by +2.64 percentage points with an interval from −2.16 to +7.69. That leaves the effect of the change uncertain. All tasks in this follow-up concerned counts. With masked question review, the corresponding challenger and release totals were 271 and 272 for the original briefs, 274 and 257 after the change. These are exploratory comparisons.

A request for a clean final file can coexist with a preference to clarify one indispensable decision while working. A user can also explicitly ask for no questions. Those are distinct settings a host could represent separately. The next useful test would vary them independently on previously unseen tasks and measure whether people actually use the delivered work as is.
