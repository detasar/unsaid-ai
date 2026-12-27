# A mathematical test of benchmark-guided uncertainty

## Decision being studied

A benchmark score can estimate performance on tasks sampled from that benchmark. Unsaid needs a different quantity. For the current request $x$, model and prompt configuration $m$, available evidence $z$, saved user policy $\pi$, and a candidate question $q$, the relevant target is

$$
\Delta(q\mid x,z,m,\pi)
=\mathbb{E}\!\left[L(Y_0,Y^*)-L(Y_q,Y^*)\mid x,z,m,\pi\right]-C(q).
$$

Here $Y_0$ is the artifact after proceeding without the question, $Y_q$ is the artifact after asking and applying an answer, $Y^*$ denotes what is acceptable for this requester, $L$ is a task-specific loss, and $C$ includes the recipient's interruption, time, answer and system costs. A question is useful only when its expected reduction in loss exceeds its cost and the person's policy permits asking.

A benchmark result $B$ could at most help estimate some components of this expression. Its error rate $P(\text{wrong answer}\mid B,m)$ does not by itself estimate $P(\text{an acceptance-changing private preference was missed}\mid x)$, nor the probability a particular question will resolve it. The two events have different labels and different data-generating processes.

## What a benchmark neighbor can mean

For reference items $b_i$, observed failure indicators $e_{mi}$, and a similarity kernel $K(x,b_i)$, a simple shrunken estimate is

$$
\widehat r_m(x)=
\frac{\alpha\bar e_m+\sum_{i\in N_k(x)}K(x,b_i)e_{mi}}
     {\alpha+\sum_{i\in N_k(x)}K(x,b_i)}.
$$

This can be a reasonable *candidate risk feature* only if all of the following are supported. The deployment model and effort match the reference observations. Reference labels use the same outcome, not a correlated proxy. The target requests have common support with reference tasks. Similarity is predictive out of sample after conditioning on the global prior. The model, tool scaffold, prompt, and scoring protocol are comparable. Reference outcomes are numerous enough to estimate local error and calibration. Any estimated benefit from asking is separately observed.

The expression does not create evidence where $K$ is weak. Shrinkage toward the mean can limit extreme estimates but cannot repair a wrong target, hidden distribution shift, duplicated templates, benchmark contamination, or an unreliable embedding. A nearest neighbor always exists even if it is unrelated. A system needs an abstention rule, such as “no calibrated support,” not merely a larger distance score that is quietly treated as competence.

## Decision theory and value of information

A signal is valuable only insofar as it changes an action in a decision problem. In classical statistical decision theory, a more informative experiment is one whose observations can be transformed into the less informative experiment by a stochastic channel, under a specified state space. Blackwell's comparison theorem then orders experiments by their attainable expected risks for every prior and bounded decision loss. It does not say that lexical or embedding similarity orders benchmarks. Nor does it say that better information must be worth buying after its acquisition cost.

For two equally plausible user intentions $\theta\in\{A,B\}$, suppose acceptable outputs are disjoint and a no-question system sees the same $x,z$ in both worlds. If it chooses $A$ with probability $p$, its success probability is $p/2+(1-p)/2=1/2$. A free, perfectly understood question that reveals $\theta$ raises success to 1. If asking costs $c$ utility units and a wrong output costs one, asking has positive value only when the expected avoided loss exceeds $c$. If one shared artifact is accepted in both worlds, the no-question success can instead be 1 and clarification adds cost without improving acceptance. This elementary bound explains why hidden-world and shared-outcome controls are essential. Model capability cannot reveal information absent from both the prompt and authorized evidence.

The classical expected value of sample information (EVSI) is the expected improvement in the best decision after a sample is observed, relative to the best decision before sampling. To transfer EVSI here, one must specify a credible distribution over user intent, the consequences of each artifact, the reliability and response rate of the question, and costs. In a short scripted task bank these are assigned by the experimenter, not inferred from a real user population. The resulting score is conditional on that simulator.

## Why competence and question value separate

Consider requests to compute overlapping booking minutes and to choose whether a slide deck should work for a live presenter or an absent reader. Arithmetic accuracy may predict the first model operation. It contains no information about a private presentation preference unless the benchmark data and features directly represent that preference and its accepted consequences. Conversely, an arithmetic model can be weak while a user request contains every necessary datum, so asking a person does not solve the technical difficulty.

Formally, two environments can share the same marginal distribution of benchmark item responses $P(e_m\mid b)$ and the same embedding similarities $K(x,b)$, yet differ in the joint distribution $P(\theta,Y^*,\text{reply}\mid x)$. They then have identical $\widehat r_m(x)$ but different $\Delta(q\mid x,m,\pi)$. Therefore no function of benchmark scores and similarity alone identifies the value of clarification without additional assumptions linking benchmark error to the hidden preference and the effect of a response. This is an identifiability issue, not a shortage of clever embeddings.

A useful model may discover likely *technical checks* from task difficulty. The decision to ask the user should instead depend on the host's discovered alternatives, accessible evidence, preference ownership, impact, permission and chosen threshold. For low model capability, extra verification or a narrow task-specific test may be valuable. For high capability, a private preference can still require clarification. One competence score cannot replace both policies.

## Prediction under distribution shift

Classical covariate-shift correction assumes that source and target examples differ in covariates but retain the conditional response law $P(Y\mid X)$, with target support covered by source support. Importance weighting can then estimate target risk using $w(X)=p_{\text{target}}(X)/p_{\text{source}}(X)$, under regularity and finite-variance conditions. These assumptions are strong in agentic work. A model revision changes the response mechanism. A tool or prompt change alters the system. A new audience, language, artifact or hidden preference can change outcome semantics. Such shifts are not repaired by reweighting embeddings.

Conformal risk-control methods provide finite-sample guarantees only under their stated sampling assumptions, commonly exchangeability, and for the specified score or loss. They do not automatically guarantee calibration on a future agentic workflow distribution. Any deployment would need a declared target population, temporal and domain-separated validation, support checks, and a recalibration process after model or tool changes. “High confidence” outside that population is unsupported.

## Why the equal-budget comparison matters

If one method asks more often, its raw success can improve simply by buying more interactions. Hold the contact budget fixed when asking whether a *ranking rule* allocates questions usefully. Compare the resulting policies under a proper outcome that prices both accepted work and interruptions. Then report the operational number of contacts separately.

A fixed budget is a diagnostic, not automatically the product objective. An optimal policy may choose zero or more questions depending on cost and context. The direct comparison in Study 21 therefore holds 26 simulated opportunities constant per model and separately counts contacts on settled tasks. The primary endpoint is correctness of a forced field export. It omits realistic delay, refusal, misunderstood questions, and the human burden.

The dataset is also adaptive. The finite-choice treatment followed earlier scores. Similarities, controls, and benchmark families were explored on related synthetic tasks. Once researchers inspect a held-out result and change the hypothesis or method, that data is no longer a pristine confirmation set for the revised hypothesis. Conditional bootstrap ranges quantify resampling variation over the sampled families while holding estimates, allocation and outcome protocol fixed. They do not cover researcher adaptation, model reruns, reference-bank uncertainty, multiple comparisons, or human variation. A later replication must keep task families entirely held out until method and scoring are frozen.

## Mathematical interpretation of the completed tests

Study 21 found no useful transport from these benchmark priors to the decision to ask:

- Neighbors in the first internal bank selected 111 expected successes of 156 under a fixed allocation. Random selection yielded 111.5. Neighbor risk estimates had higher Brier loss than the constant error rate on all three actor/model cells.
- A 72-question, six-subject MMLU sample produced 67/72, 69/72 and 67/72. Similarity-weighted subject or item priorities had bootstrap intervals covering zero relative to random on the scripted export tasks. Its direct subject-matching signal also did not improve the host's own open-choice signal.
- CLAMBER is more relevant because its target is ambiguity classification. In the first 108-item test split, model-specific nearby errors reduced mean Brier loss by 0.0133 relative to a constant baseline, with a stratified item-level 95% bootstrap range of $[-0.0095,0.0355]$. But the split was selected by shortest question within category and label. Character count alone found 40.5 of 54 required positive labels versus 39.0 for semantic neighbors. On another balanced 108-item sample, chosen without a short-length preference, local errors increased mean Brier loss by 0.0039, with a range of $[-0.0202,0.0122]$. Error prediction still failed to transport into question allocation. These are small, fixed benchmark samples and conditional comparisons.

The Study 21 evidence therefore rejects automatic benchmark-weighted sensitivity as a default for Unsaid. It does not prove that benchmark information can never be useful. A future attempt should predict *incremental delivered utility from the actual question* on held-out task families, compare with a global prior and the unmodified host, include abstention under weak support, and show stable gains on real users without more unnecessary interruption. Until then the model's task-risk estimate may guide independent tests while the user's saved sensitivity settings govern questions.

## Blackwell's framework and category theory

Blackwell (1951) compares statistical experiments by their ability to support decisions under a specified loss. Markov kernels formalize random post-processing of an observation. Later work expresses statistical experiments in categorical language, including Markov categories. This offers a disciplined representation of evidence processing, dependence, and information loss. It may help formalize a host pipeline in which observations pass through model interpretation, policy routing, and artifact construction.

No categorical construction changes an unobserved preference into an observed fact. A commutative diagram can establish that two implemented transformations agree on represented inputs. It cannot establish that the input set included the user's real acceptance criterion. Study 21 uses ordinary probabilities, paired outcomes, Brier loss, and bootstrap resampling. Category theory is a conceptual formalism for describing composed channels, not an empirical result or a needed implementation dependency.

## When two alternatives are too few

A mathematical issue appears even if every candidate interpretation is correct. Let $A_i$ denote the actions a recipient would accept in plausible use $i$. A safe common output requires a nonempty intersection of **all** supported sets. Pairwise intersections can be misleading. Suppose three groups at an event can attend Monday or Tuesday, Tuesday or Wednesday, and Monday or Wednesday respectively. Every two groups can meet. No single day serves all three. With two possible days this counterexample is impossible because an empty global intersection would require incompatible singletons.

The [offline enumeration](../research/21/overlap.py) uses ordered triples of nonempty subsets of an action set and no empirical weights. It finds six false assurances among 175 pairwise-compatible triples out of 343 triples for three actions. For five actions it finds 1,830 among 17,791 pairwise-compatible triples out of 29,791. [Counts](../research/21/overlap.txt) describe the finite space. They are not rates of observed model failure.

This suggests using **one feasible witness**. Before deciding several uses are covered, identify one concrete action that works for every already supported use. If none exists, identify the smallest difference worth resolving. A host can compute intersection exactly for an enumerated finite contract. Free text leaves the completeness of the action set uncertain. A model may also overlook one of the intended uses. The currently released two-interpretation prompt is a heuristic. This extension has not been validated as a replacement.

The problem connects to [decision region determination](https://proceedings.mlr.press/v33/javdani14.pdf), where one suitable decision may work for multiple hypotheses. [Adaptive submodularity](https://arxiv.org/abs/1003.3967) provides conditions under which greedy information acquisition has guarantees. Those conditions do not automatically apply. If two independent bits determine the action through their parity, learning either bit alone leaves the optimal success probability at one half. After learning one, the second raises it to one. The second question has increasing marginal value. This violates diminishing returns for that objective. [Noisy observation models](https://arxiv.org/abs/1010.3091) further illustrate how the observation assumptions affect the policy. Corrections, uncertain replies and preferences formed during interaction remain material challenges.

## Search and selection note

This mathematical synthesis checks the primary records on Blackwell comparison of experiments, classical sample information, proper scoring, covariate shift, conformal risk control, off-policy evaluation, contextual bandit lower bounds, selective prediction, data reuse, and evidence-grounded clarification. Sources were chosen for the assumptions and estimands relevant to this product, rather than breadth by citation count. The benchmark analyses above rely on the methods and public records specified in [Study 21](../research/21/DATA.md). Search coverage is selective and not systematic.

## Primary references

1. David Blackwell (1951), [Comparison of Experiments](https://www.degruyterbrill.com/document/doi/10.1525/9780520411586-009/html), *Proceedings of the Second Berkeley Symposium on Mathematical Statistics and Probability*, 93–102. Defines informativeness through attainable risk sets.
2. Ronald A. Howard (1966), [Information Value Theory](https://ieeexplore.ieee.org/abstract/document/4082064/authors), *IEEE Transactions on Systems Science and Cybernetics* 2(1), 22–26. Relates probabilities and consequences to value of information.
3. Glenn W. Brier (1950), [Verification of Forecasts Expressed in Terms of Probability](https://journals.ametsoc.org/view/journals/mwre/78/1/1520-0493_1950_078_0001_vofeit_2_0_co_2.xml), *Monthly Weather Review* 78(1), 1–3. Introduces the quadratic score for probabilistic forecasts.
4. Tilmann Gneiting and Adrian E. Raftery (2007), [Strictly Proper Scoring Rules, Prediction, and Estimation](https://doi.org/10.1198/016214506000001437), *Journal of the American Statistical Association* 102(477), 359–378. Formalizes proper probabilistic scoring.
5. Masashi Sugiyama, Matthias Krauledat, and Klaus-Robert Müller (2007), [Covariate Shift Adaptation by Importance Weighted Cross Validation](https://www.jmlr.org/papers/v8/sugiyama07a.html), *Journal of Machine Learning Research* 8(35), 985–1005. Shows unbiased validation under the specified covariate-shift assumption.
6. Glenn Shafer and Vladimir Vovk (2008), [A Tutorial on Conformal Prediction](https://www.jmlr.org/papers/v9/shafer08a.html), *Journal of Machine Learning Research* 9(12), 371–421. Gives validity under stated sampling assumptions.
7. Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, and Tal Schuster (2024), [Conformal Risk Control](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html), *International Conference on Learning Representations 2024*. Extends conformal methods to expected monotone loss under assumptions stated by the authors.
8. Miroslav Dudík, John Langford, and Lihong Li (2011), [Doubly Robust Policy Evaluation and Learning](https://www.microsoft.com/en-us/research/publication/doubly-robust-policy-evaluation-and-learning-2/), *International Conference on Machine Learning 2011*. Develops off-policy evaluation under contextual-bandit assumptions.
9. Yu-Xiang Wang, Alekh Agarwal, and Miroslav Dudík (2017), [Optimal and Adaptive Off-policy Evaluation in Contextual Bandits](https://proceedings.mlr.press/v70/wang17a.html), *Proceedings of Machine Learning Research* 70, 3589–3597. Establishes a minimax MSE lower bound in an agnostic contextual setting and studies a bias–variance trade-off.
10. Cynthia Dwork, Vitaly Feldman, Moritz Hardt, Toniann Pitassi, Omer Reingold, and Aaron Roth (2015), [Generalization in Adaptive Data Analysis and Holdout Reuse](https://arxiv.org/abs/1506.02629). Gives methods to protect statistical validity under adaptive holdout reuse.
11. Vitaly Feldman, Roy Frostig, and Moritz Hardt (2019), [The Advantages of Multiple Classes for Reducing Overfitting from Test Set Reuse](https://proceedings.mlr.press/v97/feldman19a.html), *International Conference on Machine Learning*, PMLR 97, 1892–1900. Analyzes worst-case bias from repeated adaptive test queries.
12. Peter L. Bartlett and Michael H. Wegkamp (2008), [Classification with a Reject Option Using a Hinge Loss](https://jmlr.org/papers/v9/bartlett08a.html), *Journal of Machine Learning Research* 9, 1823–1840. Studies abstention when a classifier can decline to decide at a specified cost.
13. Rafael Izbicki and Ann B. Lee (2017), [Converting High-Dimensional Regression to High-Dimensional Conditional Density Estimation](https://doi.org/10.1214/17-EJS1302), *Electronic Journal of Statistics* 11(2), 2800–2831. Estimates conditional response distributions beyond a single conditional mean.
14. Tobias Fritz, Tomáš Gonda, Paolo Perrone, and Eigil Fjeldgren Rischel (2023), [Representable Markov Categories and Comparison of Statistical Experiments in Categorical Probability](https://doi.org/10.1016/j.tcs.2023.113896), *Theoretical Computer Science* 961, 113896. Formulates a categorical version of comparison of statistical experiments.
15. Tobias Fritz (2020), [A Synthetic Approach to Markov Kernels, Conditional Independence and Theorems on Sufficient Statistics](https://doi.org/10.1016/j.aim.2020.107239), *Advances in Mathematics* 370, 107239. Develops statistical structures in Markov categories.
