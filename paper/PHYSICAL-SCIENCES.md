# Physical sciences and measurement theory: useful structure, limited transfer

Prepared for the Unsaid research review, 28 December 2026. This is a targeted interdisciplinary note, not a systematic review or a claim that physical laws apply directly to conversation. The sources below were checked against publisher, standards-body, or primary-paper pages. The note uses no user conversation or unpublished data. It recommends falsifiable engineering tests, not importing physical quantities such as thermodynamic entropy as a product metric.

## Main conclusion

Physics, metrology, information theory and analytical chemistry share a useful discipline. Name the quantity or decision, state the measurement model, enumerate important sources of uncertainty, account for dependence, and declare the costs of wrong decisions before setting a threshold. The most transferable lesson is not “more uncertainty means ask more.” It is “measure the uncertainty in the target outcome and the value of the proposed observation, under explicit assumptions.”

In Unsaid, the target is not an answer to a familiar benchmark item. It is the user's acceptance-relevant decision and the effect of an action on the work. Benchmark accuracy might inform one part of a forecast about technical correctness. It cannot by itself identify a private preference, prove that a question resolves it, or establish that its answer will be applied.

## 1. Metrology: specify the measurand and the decision rule

The [Joint Committee for Guides in Metrology (JCGM), GUM-1:2023](https://www.bipm.org/documents/20126/2071204/JCGM_GUM-1.pdf) describes uncertainty evaluation through a measurement model connecting input quantities to a defined output quantity. It also describes statistical evidence and other evidence as possible inputs. The [International Vocabulary of Metrology, 2.31](https://jcgm.bipm.org/vim/en/2.31.html), explicitly requires covariance terms when correlated input quantities contribute to combined uncertainty. For three readings with equal variance and positive error correlations, the average has higher variance than under independence. A shared systematic error can persist in the average.

For threshold decisions, the [JCGM 106 guide](https://www.bipm.org/documents/20126/2071204/JCGM_106_2012_E.pdf) explains guard bands and false acceptance or rejection. In its treatment, the probability of an erroneous decision depends on both the measurement system and the population being measured. Risk increases near the specification boundary. The [NIST report by Phillips and Krystek](https://www.nist.gov/publications/assessment-conformity-decision-rules-and-risk-analysis) makes the corresponding policy point: measurement uncertainty can be technically evaluated, but the rule for accepting or rejecting is a decision involving asymmetric economic costs.

**Transferable hypothesis.** Keep distinct estimates for (a) uncertainty about whether the model can execute the technical task, (b) uncertainty about what the requester values, and (c) whether an answer would alter the artifact. Combine signals only after specifying how they affect a common outcome. A profile threshold is a decision rule, not an estimate of the probability of user dissatisfaction.

**Limit and counterexample.** A confidently computed result can still be unusable because it targets the wrong audience. Conversely, a weak model can complete a task safely when the specification pins down all relevant choices and the output has an independent check. The metrology analogy cannot turn hidden preferences into measurable quantities without valid labels and an explicit operational definition.

**Test.** On held-out pairs, keep wording and available evidence fixed while changing one hidden recipient goal. Score discovery, question relevance, answer incorporation and delivery acceptance separately. Add matched controls where the goal is stated or where the same artifact serves both goals. Bootstrap by task family. Report the user's chosen impact threshold separately from observed outcomes. Check calibration of each predicted event on held-out families, including interval coverage and reliability, before using it to change a threshold.

## 2. Decision theory and the value of information

The classical [Blackwell comparison of experiments](https://doi.org/10.1214/aoms/1177729032) gives a condition for one statistical experiment to be at least as useful as another for every decision problem. A more informative signal can be transformed into a less informative one by a stochastic channel. The conclusion presumes a defined state, observation model and action/payoff problem. [Howard's original value-of-information treatment](https://ui.adsabs.harvard.edu/abs/1966ITSSC...2...22H/abstract) asks whether information changes a decision enough to repay its cost.

Applied here, let $s$ be a hidden, acceptance-relevant state, $q$ an eligible question and $a$ a deliverable action. The useful score is a decision value such as

$$
\operatorname{VOI}(q \mid x,m)=\mathbb{E}[U(a_q,s)-U(a_0,s)\mid x,m]-C_{\mathrm{ask}}(q),
$$

with permission constraints handled outside the utility optimization. A “nearest MMLU item” is not itself an observation of $s$. The question can have zero or negative value even when model error risk is high. A user question can have positive value even when the model's arithmetic accuracy is high.

Modern optimal-experiment papers show why experimental design should maximize a declared objective. [Tsilifis, Ghanem and Hajali](https://doi.org/10.1137/15M1043303) study an expected information gain lower bound as a computationally cheaper design criterion. Yet information gain about parameters need not be gain in the final decision. [Overstall](https://doi.org/10.1016/j.jspi.2021.10.006) identifies that maximizing Fisher-information gain can produce parameter redundancy and non-identifiability in Bayesian experiment design. An informative signal is not automatically a useful action.

**Transferable hypothesis.** Select a question by expected reduction in consequential delivery loss, net of interruption, answer effort, delay and computation, and compare it with source lookup and a reversible draft. Equalizing the question budget is a valuable comparison, but the winning outcome must still be measured at the artifact.

**Limit and counterexample.** The state probabilities and utilities needed for a calibrated VOI are not available from a benchmark error matrix alone. An apparently precise estimate can be wrong when users have several acceptable outputs, do not answer, revise an answer, or incur unequal interruption costs. “Ask where uncertainty is high” ignores whether the answer can improve the work.

**Test.** Pre-register the target loss and the cost of one question with participants. At equal budgets, compare random, benchmark risk, model-agnostic risk, the host's open-choice signal and a proposed VOI score. Include “lookup first,” “reversible draft” and unanswered or partial-answer paths. Use randomized assignment across independent task families. Accept the added score only if held-out delivery improves without a meaningful increase in burden or permission mistakes.

## 3. Physics and information: observations have limits, and information has costs

A Bayesian analysis of [near-field interferometric experiments](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.110.012214) uses expected information gain to compare experiment designs and discusses the fall-off in gain per additional observation for specified models and priors. The paper's results are conditional on its physical system, likelihood and prior. The [quantum “informational power” paper](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.83.062304) defines the maximum classical information a measurement can extract over ensembles and gives a numerical optimization procedure. It makes clear that not every measurement can distinguish every state.

A measured information gain can also carry physical costs. [Bérut et al. experimentally tested Landauer's principle](https://www.nature.com/articles/nature10872) using a driven colloidal bit. In the long-cycle limit, average heat dissipation during logical erasure approached $k_B T\ln 2$. This is a narrowly defined thermodynamic result. Its units and mechanism do not transfer to the cognitive cost of user questions. It does support the ordinary engineering practice of counting acquisition, processing and delay costs rather than treating added observations as free.

**Transferable hypothesis.** The next observation has value only to the extent that it distinguishes plausible result-changing states. When available evidence cannot distinguish two supported states, a higher model confidence score cannot supply the missing information. Information-gain metrics can help rank experiments, but should be evaluated against the product decision.

**Limit and counterexample.** A Bayesian posterior can be very concentrated because its prior or likelihood omitted a real state. A technically high-information question may ask about a detail irrelevant to acceptance. Some outputs are equally good in both states, which means the state may remain uncertain without warranting an interruption.

**Test.** Construct four matched cells: state is distinguishable from current context, distinguishable from an authorized source, answerable only by the user, and irrelevant because both states accept the same artifact. Ask models to identify which possible reply changes the output before writing the question. Measure calibration on held-out state pairs and count questions with zero expected artifact effect. Compare the model's predicted information gain with realized changes in independent artifact grades.

## 4. Chemistry and analytical measurement: interference, selectivity and independent checks

Chemical measurement offers a close warning about hidden context. An instrument responds to a sample matrix, interferents, calibration and analyte. The [IUPAC technical report by Thompson et al.](https://publications.iupac.org/pac/2002/pdf/7405x0835.pdf) recommends examining plausible interferences and describes a selectivity index based on the ratio between analyte and interferent response slopes. Its simple estimate assumes mutual matrix effects are absent. This explicit assumption matters; the source signal alone does not validate a reading in every mixture.

[Dorkó, Verbić and Horvai](https://doi.org/10.1016/j.talanta.2014.10.018) compare two definitions of selectivity in univariate analysis. One is a yes/no measurement-error criterion with compositional assumptions. The other measures response-surface behavior under (pseudo)linear conditions. The authors note that the definitions can disagree. Thus a seemingly sensible scalar can miss a different failure mechanism.

The [ICH Q2(R2) analytical-procedure guideline](https://www.ema.europa.eu/en/documents/scientific-guideline/ich-q2r2-guideline-validation-analytical-procedures-step-5-revision-2_en.pdf) says selectivity can be supported by absence-of-interference tests, comparison with a well-characterized procedure using a different measurement principle, or technical justification. It recommends a combination of procedures when one does not discriminate enough. The point is not that “two agents” automatically improve an answer. Shared data, shared prompts and shared assumptions can create correlated failure. Independence must be demonstrated.

**Transferable hypothesis.** The apparent task can be “interfered with” by user purpose, supplied examples, unavailable tools, outdated instructions or a hidden delivery context. Test plausible sources of interference one at a time and use independent checks with different failure modes. Track correlation between model readers and artifact graders.

**Limit and counterexample.** Samples and chemical analytes are not people and preferences are not chemical species. A checklist of likely interferents cannot enumerate every user goal. A second model may merely repeat the first model's blind spot. Human confirmation may itself be leading if the question frames only two options.

**Test.** Use held-out contrast sets that vary one factor at a time: audience, medium, reuse context, time horizon, style reference, permission, local evidence and channel. Include counterfactual pairs and negative controls. Compare one model, another family, a deterministic source check and a human grader blind to the output arm. Report cases where reviewers share the same wrong assumption. Do not call an additional review “orthogonal” without showing distinct errors or independent evidence.

## 5. Translation into a product experiment

| Scientific idea | Unsaid prediction that could fail | Minimal distinguishing test |
|---|---|---|
| Measurement model | Uncertainty about execution predicts user disagreement. | Score technical correctness and preference alignment independently on held-out pairs. |
| Covariance | Multiple agreeing models provide independent evidence. | Measure error correlation on the same hidden choices and across task families. |
| Guard band | A single severity cutoff minimizes harm for everyone. | Pre-register asymmetric costs and compare low, medium and high settings without overriding saved preferences. |
| Value of information | Benchmark error predicts whether a question helps. | Equal-budget randomized trial, including answer omission, cost and “both answers acceptable” cases. |
| Selectivity/interference | Similar topic implies similar acceptance conditions. | One-factor counterfactuals for task form, actual use and relevant context. |
| Orthogonal check | Another model catches an overlooked user preference. | Blind independent rubric, error-dependence test and actual artifact inspection. |
| Information gain | Most informative question yields the best deliverable. | Compare expected answer separation with realized acceptance improvement net of burden. |

The project’s current experiments provide an initial negative result for benchmark-based question selection. MMLU item and subject scores did not reliably improve fixed-budget prioritization. CLAMBER error similarity modestly improved one selected short test but not a separate sample; a simple length cue beat semantic nearest neighbors on the first split. None proves that a larger, calibrated, task-specific bank could not help. It does rule out treating the proposal as an established universal threshold today.

## Search and selection record

Targeted searches on 28 December 2026 used these query families: (1) metrology uncertainty, decision rules and guard bands; (2) measurement models and covariance; (3) Bayesian experimental design and expected information gain in physics; (4) Landauer principle and experimental verification; (5) analytical chemistry selectivity, interference and matrix effects; and (6) independent or orthogonal analytical procedures. Sources were restricted to standards bodies, original research, scholarly publisher pages and institutional publications. The cited references are illustrative mechanism sources, not an exhaustive count of search hits.

Included fourteen primary or normative sources that contain an original result, formal standard, or first-party technical recommendation. Excluded search-page summaries, secondary commentary, tutorials, non-primary AI summaries, works whose full claim could not be verified, and unrelated energy-system applications of “value of information.” No pooled effect size or quality ranking was attempted. A close result by title alone was not treated as evidence.
