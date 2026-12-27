# Research review for Study 21

**Prepared 27 December 2026.** This is a focused mechanism review assembled from three research tracks. It is neither a systematic review nor an efficacy assessment of Unsaid. The scope excludes raw user conversations and does not treat simulated-user scores as observed user satisfaction.

**Extended notes** · [Mathematical decision theory](MATHEMATICS.md) · [Measurement, physics and chemistry](PHYSICAL-SCIENCES.md) · [Human decisions and biological sensing](HUMAN-DECISIONS.md) · [Additional controlled test](../research/21/README.md#5-is-a-second-reading-worth-the-cost)

## Search scope and limits

The review considered ambiguity detection and clarification policy, agentic retrieval, conversational grounding and repair, preference construction, couple and psychiatric shared-decision interventions, interruptions, expected value of information, scientific comparison of experiments, sensing constraints, philosophy of questions and current agent workflow tools. Sources were sought from original papers, conference proceedings, primary repositories and official product documentation. Searches used the connected web and Firecrawl research tools, with targeted checks in ACL Anthology, arXiv, PubMed, Stanford Encyclopedia of Philosophy, project repositories and developer documentation. Exa's free search limit was reached during this review. Searches did not establish a complete result set or denominator, and there was no duplicate independent screening or pooled analysis.

The most recent sources identified here are works posted in 2026. Some are new preprints and should be treated as provisional pending peer review and independent replication. The survey does not cover every subfield of uncertainty quantification, all languages, or the complete clinical literature.

## Findings and what they permit us to test

### Detection, questions and complete task performance differ

- **CLAMBER** provides 12,000 curated ambiguity examples and tests identification and question generation. The authors report limited practical detection, marginal benefit from chain-of-thought and few-shot prompting, and overconfidence risk. It does not measure multi-step file work or real acceptance. [ACL Anthology paper](https://aclanthology.org/2024.acl-long.578/)
- **QuestBench** isolates one missing variable and asks which question resolves it. The paper reports 40–50% accuracy on logic and planning tasks while math variants are easier. Because the task is narrowly annotated and multiple-choice, it cannot settle unspoken design or workflow preferences. [Paper](https://arxiv.org/abs/2503.22674) · [DeepMind repository](https://github.com/google-deepmind/questbench)
- **InfoQuest** studies gradual information gathering in simulated conversations with hidden context and persona variation. Its authors report difficulty finding critical information, generic answers and frequent multi-turn interaction. Checklist-driven simulator outcomes do not show real user comfort or evolving intent. [Paper](https://arxiv.org/abs/2502.12257)
- **ClarQ-LLM** uses 31 task types, ten dialogue scenarios per task and English/Chinese simulation. Its reported maximum task success is 60.05% for Llama 3.1 405B. This supports measuring question count and task progress; the provider is simulated. [Paper](https://arxiv.org/abs/2409.06097)
- **ClarifyMT-Bench** studies multi-turn questions and simulated personas across 6,120 dialogues. The authors note premature answers, performance loss with dialogue depth and simulator drift, and restrict the evaluated interactions to two or three turns. [Preprint](https://arxiv.org/abs/2512.21120)
- **Clarify When Necessary** evaluates when to ask under a fixed interaction budget and gives an intent-simulation method for ranking useful clarification examples. This is a strong design precedent for equal question budgets. Its QA, translation and NLI tasks do not evaluate deliverables in live workflows. [NAACL Findings paper](https://aclanthology.org/2025.findings-naacl.306/)
- **Future-turn preference training** evaluates answers under multiple interpretation-conditioned continuations. The reported gains include +5 F1 and +3 percentage points in ask-versus-answer accuracy. This motivates outcome-sensitive grading, but remains QA-centered. [Paper](https://arxiv.org/abs/2410.13788)
- **DISCOBench v3** contributes 211 examples and 463 ambiguity instances for clarification checkpoints during multi-step factual search. The annotated target and progressive disclosure distinguish finding facts from recognizing an intermediate ambiguity. Its predefined task decomposition narrows transfer to free-form work. [Paper, revised 22 December 2026](https://arxiv.org/abs/2606.27669v3)
- **Structured uncertainty-guided clarification** introduces ClarifyBench and reports When2Call improvements after reward-guided training, from 36.5% to 65.2% for a 3B model and 36.7% to 62.9% for a 7B model. This supports representing dimensions of uncertainty and action costs explicitly. Trained reward models do not establish the effect of an installable policy instruction. [ACL 2026 Findings](https://aclanthology.org/2026.findings-acl.2028/)
- **A 2026 experiment with 180 people** compared interactions with and without clarifying questions across everyday scenarios. Participants reported greater perceived understanding and satisfaction, but reviewed responses less and accepted more unchanged, including flawed answers. This is a direct warning to distinguish use without edits from correctness and to independently verify constraints near the question. [Preprint](https://arxiv.org/abs/2611.01087)

The practical implication is a staged error analysis. First ask whether the host proposed a consequential alternative. Then test its consequence, evidence source and question choice. Finally test reply incorporation and delivery. A single “uncertainty” score obscures where a fix should apply.

### Human communication and preference construction

Clark and Brennan describe grounding as joint evidence that an utterance was understood sufficiently for the purpose at hand. The communication medium changes the cost and available forms of repair. This suggests evaluating task-appropriate shared understanding rather than confidence or whether any question was emitted. [Grounding in Communication, 1991](https://www.cs.cmu.edu/~illah/CLASSDOCS/Clark91.pdf)

Dingemanse and colleagues' cross-linguistic work treats repair initiation as patterned but variable across languages. English-as-a-lingua-franca work likewise identifies rephrasing, repetition and added context as interactional resources. The result motivates native-language evaluation and non-blaming paraphrases. It does not validate a universal question template. [Dingemanse et al., 2014](https://doi.org/10.1075/sl.38.1.01din) · [Kaur, 2022](https://doi.org/10.1017/9781108884303.008)

Research on preference construction finds that a person can calculate or revise a preference in context. A contrast or small preview may help someone articulate what they want. It can also anchor or lead them. A fair test should balance alternatives, allow “neither,” randomize presentation where appropriate and measure later preference change. [Warren, McGraw and Van Boven, 2011](https://doi.org/10.1002/wcs.98) · [Simon, Krawczyk and Holyoak](https://doi.org/10.1017/CBO9780511618031.013)

### Clinical and cognitive analogies have strict limits

A meta-analysis of 58 couple-therapy studies, 40 samples and 2,092 couples reports improvement across relationship satisfaction, communication and partner-behavior measures, with stated limitations in sample diversity and statistical dependence. A randomized comparison studied traditional and integrative behavioral couple therapy among 134 seriously distressed couples. SDM-PLUS, a cluster-randomized study in acute psychiatric wards, reports higher perceived participation and related secondary outcomes. These studies motivate testing neutral reflection, bounded repair, correction without blame, and distinction between felt understanding and actual agreement. They do not prove that such behaviors work in AI assistance, and they do not license clinical claims. [Roddy et al., 2020](https://pubmed.ncbi.nlm.nih.gov/32551734/) · [Christensen et al., 2004](https://pubmed.ncbi.nlm.nih.gov/15065953/) · [SDM-PLUS trial](https://pubmed.ncbi.nlm.nih.gov/32539907/)

Two laboratory experiments on routine sequential work found fewer resumption errors after a short lockout following demanding interruptions. The setting does not establish that delaying users improves agentic work. It establishes a reason to measure interruption and resumption cost as well as accuracy. [Brumby et al., 2013](https://pubmed.ncbi.nlm.nih.gov/23795978/)

A neuroimaging study found that people adjust the weight of outcomes with reward salience and environmental volatility. This motivates testing which changed evidence should reopen a decision. It is not evidence that a model has a comparable neural-style control mechanism. [Behrens et al., 2007](https://pubmed.ncbi.nlm.nih.gov/17676057/)

### Decision theory, mathematics and scientific analogies

Howard's information-value framework asks whether information can improve the selected action after cost. A useful qualitative test is whether plausible answers lead to materially different outputs and whether a permitted source or concise question could resolve the distinction. No calibrated probability of user answers, loss function or question burden is available for Unsaid, so precise expected-value optimization is a hypothesis rather than an implemented capability. [Howard, 1966](https://ui.adsabs.harvard.edu/abs/1966ITSSC...2...22H/abstract)

The question-under-discussion literature and accounts of common ground motivate testing alternatives against what the current exchange actually supports, rather than inventing hypothetical users. Aristotle's account of dialectic provides a philosophical analogy for examining a claim under a counterexample. Neither concept itself produces a validated plugin algorithm. [QUD survey](https://arxiv.org/abs/2502.15573) · [Common ground](https://plato.stanford.edu/entries/common-ground-pragmatics/) · [Aristotle on dialectic](https://plato.stanford.edu/entries/aristotle/#Dial)

Blackwell's comparison of experiments formalizes whether one information signal can be obtained from another by post-processing. This suggests a negative control in which a redundant check should not improve the final choice. It also exposes a counterexample: a paraphrase may help a person construct a previously unavailable preference. [Fritz et al., 2020](https://arxiv.org/abs/2010.07416)

Higher topos theory does not supply a task utility function or question policy here. No runtime use is proposed. Berg and Purcell analyze physical sensing limits; a modern treatment makes timing precision an explicit resource in information capacity. The transferable question is whether a new check adds evidence, not whether an AI model obeys a biological sensing law. [Lurie, 2003](https://arxiv.org/abs/math/0306109) · [Berg and Purcell, 1977](https://pubmed.ncbi.nlm.nih.gov/911982/) · [Timing-limited sensing preprint](https://arxiv.org/abs/2607.21249)

Eurachem's guidance separates measurement uncertainty from a decision rule and its risk of false acceptance. This supports keeping evidence, sensitivity threshold and cost of a false choice distinct. A chemistry compliance rule is not an AI acceptance metric. [Eurachem / CITAC guide](https://www.eurachem.org/images/stories/Guides/pdf/MUC2021_P1_EN.pdf)

### Existing agent tools and systems

GitHub Spec Kit's clarification command scans underspecified categories, ranks at most five questions and writes resolved answers back into the specification. The repository demonstrates a workflow design, not independent evidence of user benefit. [Spec Kit template](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md)

Superpowers' brainstorming skill sequences alternative exploration and asks one question at a time. Its instructions are a relevant design comparison, but do not constitute a controlled evaluation. [Brainstorming skill](https://github.com/obra/superpowers-skills/blob/main/skills/collaboration/brainstorming/SKILL.md)

The Model Context Protocol elicitation specification defines how a server requests user information through a capable client. Capability is client-dependent. An elicitation API does not guarantee that an assistant detects a missing decision, resumes an interrupted task, or carries the answer into the right file. [MCP Elicitation](https://modelcontextprotocol.io/specification/2025-11-25/client/elicitation)

Current Unsaid v0.7 behavior is model-mediated detection followed by deterministic routing. The router cannot see an unreported observation. The new optional Python modules provide host-facing primitives, but package-level support must be distinguished from an integrated and verified host workflow. No benchmark claim should imply that a channel is connected merely because normalization helpers exist.

## Proposed tests and measurements

Test the same held-out task across ordinary host, existing skill, skill plus router and redesigned candidate with equal question budgets. Randomize condition order. Keep the task author's acceptance rubric hidden during execution and scoring. Use two counterfactual preference worlds for unresolved tasks while holding the brief and evidence fixed. Include no-question controls where all necessary preferences are specified, evidence is available, or one reversible outcome serves all plausible uses.

Separate candidate recall, false alarms, source-check precision, question relevance, reply recovery and final artifact correctness. Add user burden, waiting time, tool/model cost, edits and accepted-without-edits delivery as independent human outcomes. Test late, partial, contradictory and revised replies. Blind artifact graders to condition. Cluster uncertainty by task and participant rather than treating repeated model calls as independent users. Preserve failure and timeout denominators.

A human evaluation requires voluntary informed consent and a privacy plan. It should ask users whether the question felt understandable and useful, whether they could correct the interpretation, whether they continued work while the decision was open, and whether they accepted the final artifact without edits. Synthetic responders cannot answer those questions. Publish only appropriately consented aggregates and synthetic fixtures.

## Recommendation

Do not infer product efficacy from a detection score, a good question, a model family ranking, or a scripted unchanged-use result alone. First establish that the system surfaces a concealed, acceptance-changing distinction. Then test evidence lookup, interruption policy, response association, resumption and artifact verification as separate stages. Treat saved user settings and authorization as hard boundaries. Keep the default stable until both controlled evidence and real-user outcomes support changing it.

## Addendum on transferring benchmark scores

The [separate search log](../research/21/SEARCH.md) records the follow-up on performance prediction, calibration and user interaction. Its counts apply to that search only. We also examined the original materials behind [MMLU](https://arxiv.org/abs/2009.03300) and [CLAMBER](https://github.com/zt991211/CLAMBER) when constructing subsequent tests.

| Evidence | Design implication | Test in this study |
| --- | --- | --- |
| [IRT-Router](https://arxiv.org/abs/2506.01048) treats task difficulty and model ability as different variables across models and benchmarks. | An item-level model can be more informative than a single model ranking. | Test each actor’s own error history, pooled rates and actor swaps. |
| [Embedding Geometry Shapes LLM Routing](https://arxiv.org/abs/2610.19198) investigates failure when the representation used for routing generalizes poorly. | A related topic may require a different operation. | Compare lexical, semantic and model-assigned groupings, with and without context. |
| [Contextual multidimensional IRT](https://arxiv.org/abs/2608.22295) separates predictions in familiar settings from performance on unseen scenarios. | Demonstrate transfer before adapting settings in a different task family. | Keep a second CLAMBER sample and report transfer into an adjacent export task. |
| [Value of Information](https://aclanthology.org/2026.acl-long.1987/) and [preference elicitation in transactional agents](https://aclanthology.org/2026.aacl-long.174/) address the usefulness of obtaining particular information. | Rank by the change an answer could make. | Measure delivery after a forced answer and without it. Keep question budgets identical. |
| [Human study of clarification and review](https://arxiv.org/abs/2611.01087) raises a concern about acceptance of erroneous work. | A more reassuring exchange can still leave an incorrect result. | Separate objective checks and user-reported edits in the [field protocol](../docs/field.md). No real-user efficacy estimate is available. |

The simple decision rule is to inspect the least costly reliable source that can settle the difference. Ask the person when there is a remaining consequential difference they can resolve under their saved settings. A technical risk can motivate a calculation or a test, even when no question would help. The studied estimator remains an offline diagnostic.
