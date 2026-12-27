# Benchmark transfer search record

Run 27 December 2026 UTC. Each of the 16 queries below ran against two indexes, web and arXiv full text, with up to eight results per index. We kept 256 parseable results and grouped them by normalized URL, producing 206 candidate links. Different versions of the same study may still appear separately. We selected 38 for closer inspection based on method, overlap with the decision or a direct challenge to the hypothesis. Three could not be read. The remaining 35 received at least abstract-level review. Focused tracks used additional searches outside this count. We did not infer peer review from indexing or pool estimates. This is a scoped evidence map with purposive screening. No claim of completeness.

## Queries

1. LLM routing predicting performance per query nearest neighbor semantic similarity benchmark matrix routerbench
2. predicting LLM performance unseen tasks from evaluation benchmarks item response theory small domains distribution shift
3. LLM clarification questions value of information expected utility cost human clarification vs uncertainty
4. benchmark contamination semantic similarity transfer generalization chat benchmark distribution real world model rankings
5. calibrating question answering selective prediction out of distribution nearest neighbor language models uncertainty
6. multiturn conversation disambiguation context short queries clarification intent benchmarks ask
7. preference elicitation hidden goals personalization interactive benchmark LLM agents questions
8. effect asking clarifying questions user trust wrong answers human user study cognitive load
9. LLM router benchmark missing context semantic representations nearest neighbor unseen models transfer OOD
10. LLM confidence calibration high accuracy ambiguous inputs unanswerable tasks false certainty hallucination
11. value of computation selecting retrieval vs clarification abstention ask LLM tool questions cost
12. human assistant collaboration requirements ambiguity task completion downstream correctness clarifying question negative effects
13. counterfactual policy evaluation treatment uplift modeling contextual bandit logged feedback doubly robust
14. LLM difficulty predicting routing per query embedding wrong user ambiguity 2026
15. foundation model benchmark predictive validity real world interaction evaluation chatbot arena ranking held out
16. selective prediction risk coverage distribution shift conformal calibration failure out of distribution ML

## Inspected sources

| ID | Primary record | Reason for inspection | Status |
|---|---|---|---|
| 0 | [LLMRouterBench: A Massive Benchmark and Unified Framework for LLM Routing](https://arxiv.org/abs/2601.07206) | Relative ranking and routing overhead | Screened |
| 1 | [RouterBench: A Benchmark for Multi-LLM Routing System](https://arxiv.org/abs/2403.12031) | Router outcome matrix | Screened |
| 2 | [SeLMRoute: Probabilistic Semantic Evidence for Large Language Model Routing](https://arxiv.org/abs/2609.34736) | Semantic feature extraction costs | Screened |
| 5 | [Embedding Geometry Shapes LLM Routing: Tracing Failure Modes and Improving Generalization](https://arxiv.org/abs/2610.19198) | Failure of off-the-shelf embeddings | Screened |
| 6 | [Route by Think, Not Just Semantics: LLM Routing via Cognitive Embeddings](https://arxiv.org/abs/2612.38295) | Reasoning versus topic similarity | Screened |
| 11 | [Can We Trust Item Response Theory for AI Evaluation?](https://arxiv.org/abs/2607.15190) | Model sample and latent-trait assumptions | Screened |
| 12 | [LLM Evaluation on Unseen Questions: Contextual Multidimensional IRT Model](https://arxiv.org/abs/2608.22295) | Item-level cross-scenario shift | Screened |
| 13 | [Agent psychometrics: Task-level performance prediction in agentic coding benchmarks](https://arxiv.org/abs/2604.00594) | Model and scaffold confounding | Screened |
| 18 | [Beyond Scores: Diagnostic LLM Evaluation via Fine-Grained Abilities](https://arxiv.org/abs/2604.12191) | Fine-grained ability profile | Screened |
| 22 | [Uncertainty-Aware Clarification in LLM Agents with Information Gain](https://proceedings.mlr.press/v306/deng26l.html) | Reducible uncertainty | Screened |
| 23 | [Structured Uncertainty guided Clarification for LLM Agents](https://aclanthology.org/2026.findings-acl.2028/) | Structured clarification cost | Screened |
| 26 | [Value of Information: A Framework for Human–Agent Communication](https://aclanthology.org/2026.acl-long.1987.pdf) | Utility under user burden | Screened |
| 45 | [Selective Question Answering under Domain Shift](https://www-nlp.stanford.edu/pubs/kamath2020selective.pdf) | Source unavailable | Excluded |
| 58 | [ClarifyMT-Bench: Benchmarking and Improving Multi-Turn](https://arxiv.org/abs/2512.21120) | Multi-turn controls | Screened |
| 65 | [Ask Precisely, Assume Wisely: Interactive Evaluation of Ambiguity Resolution in Large Language Models](https://arxiv.org/abs/2611.18905) | Dissatisfaction and coverage | Screened |
| 67 | [CollabLLM: From Passive Responders to Active Collaborators](https://arxiv.org/abs/2502.00640) | User time and downstream reward | Screened |
| 68 | [Intent Mismatch Causes LLMs to Get Lost in Multi-Turn Conversation](https://arxiv.org/abs/2602.07338) | Conversation drift | Screened |
| 70 | [Clarify, Abstain or Answer? Strategising in Conversation with Belief-Augmented Generation](https://arxiv.org/abs/2605.25831) | Ambiguous versus unknown | Screened |
| 72 | [Do LLMs Recognize Your Latent Preferences? A Benchmark for Latent Information Discovery in Personalized Interaction](https://arxiv.org/abs/2510.17132) | Latent preference discovery | Screened |
| 76 | [What’s Worth Asking? Evaluating Preference Elicitation in Transactional Agents](https://aclanthology.org/2026.aacl-long.174/) | Intervention and execution errors | Screened |
| 77 | [REGENUI-BENCH: Evaluating Elicitation and Revision in Generative Interfaces](https://arxiv.org/abs/2612.18589) | Revision and interaction | Screened |
| 79 | [PrefDisco: Evaluating Proactive Personalization through Interactive Preference Discovery](https://openreview.net/pdf?id=TpIywUYWWw) | Browser challenge | Excluded |
| 83 | [Ask Now, Use Later: Benchmarking the Proactivity Gap in Long-Lived LLM Agents](https://arxiv.org/abs/2605.28108) | Acquisition versus recall | Screened |
| 84 | [ADAPT: Actively Discovering and Adapting to Preferences for any Task](https://arxiv.org/abs/2504.04040) | Changing preferences | Screened |
| 88 | [Is That Clear? The Impacts of Clarifying Questions on Human-LLM Interaction](https://arxiv.org/abs/2611.01087) | Overreliance after a question | Screened |
| 94 | [The Price of Asking Again: Optimal Clarification by AI Assistants When Unneeded Questions Accumulate Annoyance](https://arxiv.org/abs/2612.26901) | Dynamic versus static thresholds | Screened |
| 98 | [Do You Even Know What I Want? Improving LLMs Ability to Detect Hidden User Intent](https://arxiv.org/abs/2611.29028) | Planning with missing goals | Screened |
| 104 | [Why LLM Routing Is Hard](https://arxiv.org/abs/2612.26120) | Information limits of routing | Screened |
| 107 | [IRT-Router: Effective and Interpretable Multi-LLM Routing via Item Response Theory](https://arxiv.org/abs/2506.01048) | Item response routing | Screened |
| 108 | [Beyond Query Memorization: Large Language Model Routing with Query Decomposition and Historical Matching](https://arxiv.org/abs/2605.25558) | Out-of-distribution routing | Screened |
| 125 | [Act or Clarify? Modeling Sensitivity to Uncertainty and Cost in Communication](https://escholarship.org/uc/item/5kb446j5) | Source unavailable | Excluded |
| 131 | [AgentAbstain: Do LLM Agents Know When Not to Act?](https://arxiv.org/abs/2607.10059) | Abstain before action | Screened |
| 150 | [Doubly Robust Policy Evaluation and Learning](https://icml.cc/2011/papers/554_icmlpaper.pdf) | Off-policy identification | Screened |
| 157 | [Offline Policy Evaluation as a decision‑support tool for designing Adaptive Experiments](https://arxiv.org/abs/2609.30273) | Adaptive evaluation | Screened |
| 165 | [Dynamic LLM Routers are Often Misguided](https://arxiv.org/abs/2610.02762) | Spurious routing gains | Screened |
| 180 | [The Leaderboard Illusion](https://papers.neurips.cc/paper_files/paper/2025/file/70a93f260a51123b3c0e33ecd1b4de97-Paper-Datasets_and_Benchmarks_Track.pdf) | Selection effects | Screened |
| 186 | [Aligning Language Model Benchmarks with Pairwise Preferences](https://arxiv.org/abs/2602.02898) | Domain alignment and prediction | Screened |
| 194 | [Conformal Prediction Adaptive to Unknown Subpopulation Shifts](https://arxiv.org/abs/2506.05583) | Distribution shift | Screened |

## Screening limits

The [machine-readable inventory](screening.json) lists candidate titles. The table lists the selection for closer inspection. Index overlap, indirect application, mirrors, sources lacking a primary record and lower relevance to either query competence or user clarification were grounds to deprioritize a link. Unselected records received no detailed quality assessment. Scores for single-model QA, model selection, asking a question and acceptance by a user are separate endpoints.
