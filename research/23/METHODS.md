# Study 23 · interpreting the evidence

[Bank Y](challenge.json) supplies the scored requests. The [amendment](AMENDMENT.md) supersedes the descriptions of the withdrawn X bank. The separated and draft systems differ in prompt, intermediate content and reply policy. Equal output ceilings and call counts control only two dimensions of computation.

## What this design distinguishes

A 47/52 first-action score once concealed only 29 verified deliveries. Later, standardizing the first question exposed the difficulty of analyzing answers received only after a question was asked. The [earlier retrospective](../../paper/RECORDS.md) and [cross-disciplinary synthesis](../22/SYNTHESIS.md) explain the progression.

| Question | Comparison | What could fool us |
| --- | --- | --- |
| Do specialist roles help beyond an extra pass? | S minus C | A generic revision gives the actor another opportunity too. |
| Does the discovery note help? | S minus P | The communicator can read the brief on its own. |
| Which reply instructions help on the same question? | S minus H | A policy can change which cases receive an answer. Both executors must get the same question. |
| Does suppressing repeat questions cause premature action? | Acknowledgement branch | Always emitting an ID can look good when every answer is complete. |
| Did the question address the decision? | Masked review | A scripted answer can rescue an irrelevant question. |
| Is a change worthwhile? | S minus R, with O for context | Additional calls can burden the user without improving outcomes. |

Discovery can recognize a conflict while naming the wrong contenders. Real uses can exist outside the scripted pair. Communication can recover from a bad advisory or ignore a good one. The executor can apply a meaningful answer while failing to recognize when none was provided. A single successful delivery cannot distinguish these mechanisms.

## Research connections

- The [value-of-information account of human–agent communication](https://aclanthology.org/2026.acl-long.1987/) treats the cost of a question as part of the decision. We retain service use and unnecessary contact separately. We did not assign a dollar value to attention.
- [Structured uncertainty for tool parameters](https://aclanthology.org/2026.findings-acl.2028/) distinguishes missing user specification from a model's prediction difficulty. The ID contract makes the detector's decision observable. It cannot measure unspoken goals outside the options.
- [Ask or Assume?](https://aclanthology.org/2026.findings-emnlp.15/) studies separating detection from execution in coding agents. We add a communication stage and test identical reply histories. Domains and scores differ.
- [CIGAsk](https://aclanthology.org/2026.findings-emnlp.314/) studies when to clarify and how to recover information. Our counterfactual branches use scripted purposes and frozen models. We did not train a reward model.
- [Measurement and selectivity](../../paper/PHYSICAL-SCIENCES.md) motivated resolved twins and the insufficient answer. [Conversational repair](../../paper/HUMAN-DECISIONS.md) motivated checking the decision before committing. [Feasibility](../../paper/MATHEMATICS.md) motivated a common best choice. These design influences convey no human effect size.
## What is visible

Every task is synthetic. The actor sees a request, three source IDs and the common response grammar. Messages are independent calls. No condition label, answer key, alternative reply or model score enters the initial request. Only the arms specified in [the plan](PLAN.md) see an advisory. The release comparison inserts the text of the skill directly into a synthetic session. It bypasses installation, automatic routing and saved preferences. S and H share the question on all three reply branches. The initial work is reused. [The pipeline](pipeline.py) takes a caller-supplied completion function. It has no credentials, network client or real user channel.

The observation unit is a start. The resampling unit is a whole family. Model identities remain fixed. The bootstrap does not account for new providers or real users. Repetition disagreements use normalized paths, so wording variation and differences between two unparseable responses are invisible to this measure.

## Masked filter

Deduplicate exact question strings within family. Three reviewers from the optimization panel see a request, two possible purposes and the candidate question, without model identity, arm, frequency, delivered ID or score. Each block contains at most six distinct families. The same block goes to each judge twice, plus one diagnostic third on a changed vote vector. A malformed vector becomes unreadable (x). Two reviewers must each say yes twice. The third vote never overwrites earlier failures.

Positive controls contrast the two supplied purposes. Negative controls ask about typeface. They are mixed into the same packets. These easy controls check whether the instrument can reject an obviously irrelevant question. They cannot establish human agreement. The reviewers overlap with tested actors. Raw questions and responses stay outside publication. The public votes support recomputing the filter, with no independent human audit of semantics.

The three scripted continuations are computed even when the question fails the filter. Only credit is gated. A renewed question after an acknowledgement counts as withholding the decision. No claim is made about the quality of that second question, willingness to continue, autonomous activation or actual delivery in a real application.
