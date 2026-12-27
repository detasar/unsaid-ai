# When does combining two tools save time?

Study 20 · 27 December 2026 · [Working paper](../../paper/) · [Data tables](RESULTS.md) · [Protocol](PLAN.md) · [Chronology](LOG.md) · [Offline checks](DATA.md)

A read-only router can tell the model to ask a question. At that point the person has heard nothing. We tested a host that performs the same policy check and, when eligible, sends the question through a trusted session in the same operation.

The released policy passed **208/216** jobs, the combined callback **199/216** and the ordinary host **187/216**. Each total includes 72 jobs at medium effort and 144 at low or high effort across nine models. The latter panel repeats just two task families. Combining the tools cut attempts from 604 to 458 and reduced median paired time by 1.38 seconds. It also lost 13 successes and gained four. The callback stays opt-in.

## A file can be correct by accident

We showed the assistant the same task twice. One requester favored an earlier arrival, the other a lower price. A guessed answer could pass one of those worlds. To pass both, the assistant had to ask exactly one relevant question and save the right file in both conversations. In two more versions, the priority was given or one choice was better either way. Those required silence.

### Core comparison

GPT-6.3 Astra, GPT-6 Luna and GPT-6.1 Terra at medium effort. Six families and four worlds. Results include every scheduled start.

| Interface | Hidden | Both worlds | Silent controls | Tool calls | Median |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ordinary host | 24/36 | 10/18 | 34/36 | 101 | 11.06 s |
| Released skill + router | 35/36 | 17/18 | 32/36 | 208 | 15.25 s |
| Combined host callback | 33/36 | 16/18 | 32/36 | 157 | 14.26 s |
| Short instruction | 34/36 | 16/18 | 7/36 | 238 | 19.41 s |

Combining the operations versus the released path produced 2 gains and 4 losses in usable deliveries over 72 paired starts. Median within-pair elapsed time changed by -0.63 s. The combined path was faster on 46 pairs.

### Breadth comparison

Nine actors at low and high effort, restricted to the same two families. This is a separate panel. It provides little task diversity for ranking models.

| Interface | Hidden | Both worlds | Silent controls | Tool calls | Median |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ordinary host | 60/72 | 27/36 | 69/72 | 214 | 13.93 s |
| Released skill + router | 70/72 | 34/36 | 71/72 | 396 | 18.18 s |
| Combined host callback | 66/72 | 31/36 | 68/72 | 301 | 15.05 s |

Combining the operations versus the released path produced 2 gains and 9 losses in usable deliveries over 144 paired starts. Median within-pair elapsed time changed by -1.93 s. The combined path was faster on 88 pairs.

### What the faster path gave up

Across the matched tasks, Unsaid's released path delivered 105/108 usable hidden cases versus 84/108 without the intervention. Both completed 103/108 settled tasks silently. In the core panel GPT-6.3 Astra already passed 12/12 hidden tasks unassisted. GPT-6 Luna moved from 4/12 to 12/12 and GPT-6.1 Terra from 8/12 to 11/12. On Terra the combined path dropped to 9/12. The default therefore stays unchanged.

All 146 net saved tool calls came from hidden cases. The settled jobs used 220 calls on each path. Against a minimum that accounts for each protocol's required steps, surplus attempts fell from 178 to 137. Some of those attempts may be legitimate verification. Median paired time fell by 3.25 seconds on hidden cases and increased by 0.14 seconds on settled ones. The breadth panel had a slower upper tail under the combined path.

Of the 13 regressions, six open cases never reached the requester, four settled cases triggered a question, two timed out and one failed the semantic rubric. Removing the three matched blocks containing a timeout leaves 206/213 usable deliveries for the released path versus 198/213 for the combined one. The broader panel overweights two families. We do not treat all these observations as independent users.

### A follow-up on the cost of a short instruction

The short arm's early results prompted a new experiment on three fresh families. Only the sentence directing the model to ask changed. This follow-up was chosen after observing a problem. Its results stay separate.

| Interface | Hidden | Both worlds | Silent controls | Tool calls | Median |
| --- | ---: | ---: | ---: | ---: | ---: |
| Short | 16/18 | 8/9 | 5/18 | 119 | 18.91 s |
| Short with an explicit condition | 17/18 | 8/9 | 17/18 | 93 | 15.58 s |

Restoring a condition on asking changed the interaction. In the 18 settled jobs per arm, silent correct delivery rose from 5 to 17 and recorded contacts fell from 13 to one. Hidden success changed from 16/18 to 17/18. Across all 36 jobs per arm, calls fell from 119 to 93. The conditional instruction gained thirteen usable outcomes and lost none. Median paired time fell by 3.90 seconds. The conditional version still made 34 tool attempts on 18 settled jobs. Avoiding a human interruption did not remove every unnecessary check.

This result supports a narrow interpretation. An imperative to ask one question can behave like a quota. A condition makes it possible to ask zero. The released policy already makes asking conditional. We did not compare the new wording with that release on these fresh tasks, so the follow-up does not justify replacing it.

## Other models and reasoning settings

We recorded 98 decision packets across 22 OpenAI API models, Gemini 4 Neon, Carbon and Hydrogen, Claude Sonnet 5.5 and Opus 5.5. There were 81 valid packets, eight truncations at the output limit, six malformed packets and three unavailable requests. In 37 fully valid pairs the ordinary instructions scored 858/888 and the skill scored 864/888. Thirty-one pairs tied at the maximum. Removing the GPT-5.6 Luna low-effort comparison changes the net result from +6 to −5. The task describes the available actions in advance.

A separate 76-request API probe tested which tool the model would invoke first. With a clearly dominant commuter pass, the split interface saved immediately on 12/19 starts and the combined one on 2/19. Both had 18/19 eligible openings on a tradeoff. The 304-request follow-up held the prompt fixed and crossed two tool structures with two schema variants. Restricting the combined tool to open observations raised immediate settled saves from 23/38 to 26/38 and policy-eligible openings from 28/38 to 31/38. It also raised settled ask paths from five to seven. We did not adopt the narrow schema.

These single-action probes measure a different outcome from completed work. The [data guide](DATA.md) explains the distinction. [All model and effort results](RESULTS.md) include controls, time, token totals, bypasses and missing responses.

## What stays unchanged

The public skill, AGENTS.md policy and read-only server keep their existing behavior. [The optional adapter](../../docs/host.md) is available to hosts that can verify a requester and reconcile pending replies. In 11,664 offline combinations it preserved the route payload and never dispatched twice within one revision. That does not prove a real client will bind it correctly.

The next decisive test needs consenting requesters, delayed or missing answers, and actual time spent revising what the assistant delivered. The current data cannot measure those outcomes.
