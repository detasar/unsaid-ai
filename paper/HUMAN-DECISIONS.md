# What can an answer settle?

A research note on conversation, psychology, sensing and interaction design · 28 December 2026

The design problem has three participants in practice. A requester has a use in mind, a model represents part of it, and a host decides what can happen next. A genuine answer can be misunderstood, correctly understood and then forgotten, or applied to the wrong revision. The same visible defect can arise in all three places. The studies below suggest ways of telling them apart.

## 1. Philosophy of questions and the logic of a reply

In [Question Meaning = Resolution Conditions](https://epub.ub.uni-muenchen.de/56437/), Ciardelli characterizes questions by what would settle them. This gives an engineering interpretation of partial answers. Imagine all interpretations still compatible with the brief. For each, list the actions the recipient would accept. A reply is sufficient **for this step** when the surviving sets have at least one feasible action in common. If the sets differ but share an action, the assistant can use that action. If the reply contradicts every live interpretation, reopen the premise. An empty set of surviving interpretations never licenses an action.

This criterion is weaker than fully identifying a person's intended world. It also protects options that were never in the original menu. A person may reply “both” or “neither.” Treating those replies as a vote for option A is a classification error. A small example can be a probe, but the assistant must allow the person to reject its framing.

**Test.** Hold wording constant and vary feasible actions. A handout and a projected slide could require separate layouts or one accessible layout might serve both. The decision rule should change only in the first case. An apparent success on an instrument that enumerates the two actions is insufficient evidence that a model can discover them unaided.

## 2. Conversation and interpersonal repair

[Dingemanse and colleagues](https://pmc.ncbi.nlm.nih.gov/articles/PMC4573759/) examined conversational repair in 12 languages from eight language families. Speakers tended to localize the source of trouble as specifically as they could. This observation motivates contrasting two actual consequences instead of asking someone to rewrite the entire request. It cannot set a universal question frequency for AI.

[Roddy and colleagues](https://pubmed.ncbi.nlm.nih.gov/32551734/) synthesized 58 studies with 40 distinct samples and 2,092 couples. Multiple outcome types and dependent observations matter for interpreting change. In [a randomized comparison of two approaches](https://pubmed.ncbi.nlm.nih.gov/15065953/) both active conditions involved substantial intervention. Neither design isolates one sentence that an assistant should imitate. The useful research implication is to observe whether an exchange repairs understanding and whether the behavior changes later. No claim about gender, clinical treatment or automated therapy follows.

**Test.** Randomize a general request for more information, a neutral contrast and a short reflection with an invitation to correct it. Hold the unknown and available answer fixed. Measure whether the reply distinguishes actual uses, whether the saved work changes accordingly, and whether a correction remains effective on a later step. Counterbalance which option appears first. Record refusals and new alternatives. A warm exchange with unchanged errors counts as failed repair.

## 3. Psychology, psychiatry and preference formation

A [cluster-randomized study of shared decisions](https://pubmed.ncbi.nlm.nih.gov/32539907/) enrolled 322 participants and analyzed 257 for the primary outcome, perceived involvement. Its reported improvement concerned an experience measure in a clinical environment. This cannot estimate adoption of a software feature. It provides a reason to distinguish participation, decision accuracy and later use.

The [construction of preference literature](https://scholarsbank.uoregon.edu/items/8bfbe1ef-a008-470a-a730-625bfc00c192) motivates a competing explanation for an apparently insightful example. The contrast may help the person form a preference, or it may steer them toward the assistant's preferred option. The simulated respondents in this project have fixed hidden answers. They cannot distinguish those effects.

**Test.** Ask some participants to specify an initial intended use privately before seeing alternatives. Leave the others free to explore. Randomize example order and include an open response. Measure later reversals, ability to describe the choice and rejection of both proposals. Evaluate preference discovery separately from preference construction. Include people who cannot initially name an intended use.

## 4. Neuroscience and biological sensing

In a perceptual task, [Kiani, Corthell and Shadlen](https://shadlenlab.zi.columbia.edu/sites/shadlenlab.zi.columbia.edu/files/content/KianiNeuron2014.pdf) report that certainty depends on the evidence and elapsed decision time. A single confidence report can reflect more than accuracy. In a separate study of fluctuating outcomes, [Behrens and colleagues](https://pubmed.ncbi.nlm.nih.gov/17676057/) examined adjustment to changing environments. Both papers concern human participants. The inference here is a testable engineering question about stale evidence. There is no claim that a network's token count measures neural certainty.

[Physical limits to biochemical signaling](https://arxiv.org/abs/physics/0301001) and [optimal resource allocation in cellular sensing](https://pmc.ncbi.nlm.nih.gov/articles/PMC4267345/) describe limits on informative measurement and tradeoffs among resources in specific models. Treat the analogy narrowly. Extra observations may be dependent or use a scarce resource. Repeating a model call without changing its evidence cannot reveal a hidden fact that left no trace in the input. A different representation might nevertheless help the model detect that the information is missing.

**Test.** Compare a repeated reading, a second test focused on contradictory evidence, and a source containing an actual answer. Hold inference opportunities fixed and measure time and tokens separately. Count shared errors and decisions repaired, including situations where the newer source invalidates earlier information. Only the third arm introduces a new fact. A revised question should be linked to the changed evidence.

## 5. Human attention and usable work

[Bailey and Iqbal](https://www.interruptions.net/literature/Bailey-TOCHI08.pdf) observed a transient fall in measured workload at subtask boundaries in controlled activities. [Brumby and colleagues](https://pubmed.ncbi.nlm.nih.gov/23795978/) examined resumption errors after interruptions. A programming study of [proactive assistance](https://arxiv.org/abs/2502.18658) with 18 participants found efficiency gains and disruptions, with interface cues mitigating disruption. An additional [co-design study](https://arxiv.org/abs/2612.35811) elicited intervention preferences from HCI and NLP researchers. Preferences expressed by experts in design sessions are hypotheses about user experience.

In an experiment with 199 participants, [Buçinca and colleagues](https://arxiv.org/abs/2102.09692) found a trade-off between reduction of overreliance and favorable ratings. A [2026 preprint with 180 participants](https://arxiv.org/abs/2611.01087) reports that clarification increased perceived understanding while some erroneous outputs were more readily accepted. These results strengthen the case for studying **incorrect work accepted unchanged** as a separate adverse event.

**Test.** Compare immediate contact with contact at the next safe boundary. Never delay a permission hold beyond the attempted action. Log only consented aggregate outcomes. Measure interruptions, elapsed time to first use, edit time, refusal, satisfaction, error detection and adverse acceptance separately. A decrease in the number of edits is inconclusive when inspection time also falls. A successful local test of resuming after a reply has no direct human-satisfaction interpretation.

## Scope and reproducibility

This targeted extension used twelve searches covering sensing limits, choice certainty, metacognition, cognitive forcing, cross-linguistic repair, interruption boundaries, preference construction, inquisitive semantics, interpersonal interventions, shared decisions in psychiatry, AI errors and proactive assistance. Searches used web indexes and arXiv full-text discovery. We inspected original records or accessible papers for method and endpoint and used reviews as reviews. Some publisher pages could not be inspected. We omitted inaccessible claims, AI summaries, and ungrounded comparisons across participants, clinical interventions and software. This track overlaps the [mechanism review](REVIEW.md). Its sources should not be added to the benchmark search denominator as if they were distinct studies.
