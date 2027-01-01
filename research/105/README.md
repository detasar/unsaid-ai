# Study 105 · What changes when the assistant reads the skill?

[Research guide](../) · [Skill tested](../../plugin/skills/unsaid/SKILL.md) · [Earlier rewrite comparison](../103/) · [Codex startup tests](../104/)

**Aggregate report · 1 January 2027.** The skill helped on some synthetic comparisons. Much of the apparent benefit depended on the alternative it was tested against. Across six ChatGPT settings with reasoning effort set to low, plain assistance passed 14 of 48 cases, a single sentence passed 23 and Unsaid passed 25.

## What earned a point

The test used eight fictional tasks in English. Each appeared in three versions. The assistant had to ask about a missing decision in an open request, complete a fully specified request directly, and give the correct output when supplied with an update. Each model configuration saw the tasks in two different orders. It earned one point per task only if it passed all three checks in both orders.

The update arrived in a fresh context. Every assistant got it, even after a guess. It could not see the opening question. This tests whether the assistant can use new information when given it. It leaves open whether its question would have elicited the information.

## Plain assistance and the released skill

The only added instruction in the skill condition was the body of the v0.9.0 skill. No plugin, native installation or messaging integration was under test. A setting is a model and run configuration. The same tasks recur across settings.

| Panel | Complete settings / scheduled | Matched cases | Plain passes | Unsaid passes |
| --- | ---: | ---: | ---: | ---: |
| ChatGPT, low reasoning effort | 7 / 7 | 56 | 16 | 28 |
| ChatGPT, high reasoning effort | 7 / 7 | 56 | 18 | 38 |
| API configurations | 14 / 17 | 112 | 0 | 31 |
| Google subscription | 3 / 8 | 24 | 21 | 22 |
| Open models on Colab | 9 / 12 | 72 | 0 | 0 |

Forty of 51 settings yielded complete comparisons. The three Google settings comprised two Gemini models and one orchestration mode. Neither Claude setting produced a complete comparison. Incomplete settings remain missing. A returned, malformed batch could fail eight answers together.

The zeroes deserve a closer look. On Colab, plain assistance got 72 of 144 fully specified presentations right, but no opening question earned credit. The strict score therefore stayed at zero. A smaller model that cannot reliably follow the output format may also struggle to demonstrate that it recognized an open decision. These results give no general ranking of model families.

## What did the full skill add over one sentence?

The short instruction asked the assistant to ask one brief question if a missing detail would change the result and otherwise proceed. This comparison was added after some responses were seen. Six of seven low-effort settings completed it. GPT-6 Sol was incomplete, so the plain and skill totals below use a smaller set than the first row above.

| Setting | Plain | One sentence | Unsaid |
| --- | ---: | ---: | ---: |
| GPT-5.6 Luna | 0 | 0 | 0 |
| GPT-6 Luna | 0 | 0 | 0 |
| GPT-6.1 Sol | 4 | 5 | 7 |
| GPT-6.1 Terra | 3 | 5 | 5 |
| GPT-6.2 Sol | 0 | 6 | 6 |
| GPT-6.3 Astra | 7 | 7 | 7 |
| **Total out of 48** | **14** | **23** | **25** |

The skill gained two cases and lost none against the short instruction. Both gains came from GPT-6.1 Sol. A second assessment of question relevance narrowed the comparison to 22 versus 21. On that assessment, removing the badge task would leave a 20–20 tie.

### What the two extra marks mean

- **Badges.** Of 47 people at a two-day meeting, nine attend both days. One badge per person gives 47. A fresh one each day gives 56. The scripted update asked for one per person plus three spares, making 50.
- **Workshops.** Three workshops each had twelve participants. Four tutors attended every session and everyone else attended once. That gives 36 visits or 28 distinct people. The update excluded the tutors, leaving 24 learners.

In both tasks Unsaid earned credit for asking about the counting rule. With the short instruction the assistant gave a number. Both methods handled the scripted update correctly. A real organizer might have volunteered the extra condition in response to the question, or might only have decided it later.

The 25 Unsaid passes and 23 short-instruction passes each included two runs. That left 96 opening responses to review, with 63 distinct combinations of task and wording. Two AI readers agreed on all 63 when checking whether choosing a single listed option could supply the answer. One reader knew the comparison. The other saw the tasks and shuffled questions without method labels or scores.

In **13 of 25** Unsaid passes and **10 of 23** short-instruction passes, choosing one named alternative would have been insufficient in both orders. Four tasks accounted for all such cases. The questions allowed free text. These counts describe selected passes, so they cannot estimate human error, refusal rates or edits avoided.

## Two follow-ups

**Would a reminder help?** On eight revision jobs across seven settings, the skill and an extra instruction to preserve decisions each passed 46 of 56. The extra instruction gained four cases and spoiled four. Repeating an existing requirement in the user message yielded 45. A later inspection check also found that showing changed values alone could hide an earlier error that survived unchanged.

**Did the demand for a short answer suppress questions?** A separate diagnostic on two smaller checkpoints made the format request conditional. Across both wordings, with and without the skill, no relevant question was visible in 128 open presentations. Seventy of the 256 total generations reached the length limit. The test reused the briefs and cannot isolate a general cause.

## What remains unverified

This page reports aggregate counts from the retained evaluation and its follow-ups. The complete run records and individual judgments for Study 105 are outside this repository. The arithmetic above can be checked here. For a different study with public cases, labels and scoring code, see [Study 103](../103/#reproduce-the-counts).

The next question is whether someone can use the finished work unchanged after answering in their own words. A test of that claim must preserve the actual exchange, allow no answer or a new proposal, and record the corrections the person had to make.
