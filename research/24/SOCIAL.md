# Study 24 · Who owns the decision?

## Cross-disciplinary research memo

**Prepared 28 December 2026 for protocol development.** This memo synthesizes primary research relevant to distinguishing a decision that remains with a requester, one delegated to an assistant, and one already determined by available evidence. It is a design memo, not a claim that any single discipline has solved this problem.

## Research question

What evidence lets a conversational system distinguish (1) what is true or knowable, (2) what result a person prefers, (3) who has the right to choose, and (4) whether the remaining work is settled? Those properties can vary independently. A requester can know the facts but reserve the choice. The assistant can know which option satisfies an explicit rule without being authorized to make a different value judgment. A person can delegate a bounded choice while keeping authority over the larger project. A reply can acknowledge a question without changing any of these facts.

## Findings by discipline

### Conversation analysis and social epistemology

Heritage distinguishes **epistemic status**, a participant's relative access to knowledge in a domain, from **epistemic stance**, how a particular turn displays knowledge or uncertainty. His analysis of assertions and information requests argues that the participants' relative knowledge helps determine what action the turn performs. Grammatical form alone is insufficient ([Heritage, 2012](https://doi.org/10.1080/08351813.2012.646684); [open author copy](https://www.sscnet.ucla.edu/soc/faculty/heritage/Site/Publications_files/EPISTEMICS_IN_ACTION.pdf)). The implication for an agent is to avoid converting “the user knows their preference” into “the user must decide every implementation detail.” Knowledge entitlement and choice entitlement need separate state.

Stevanovic and Peräkylä define **deontic authority** as a participant's right to determine future action. In recordings of planning meetings, suggestions and their responses display both agreement with a proposed plan and agreement or resistance concerning the speaker's right to propose it ([Stevanovic & Peräkylä, 2012](https://doi.org/10.1080/08351813.2012.699260)). An utterance can therefore settle *what to do* while leaving *who may decide* open, or explicitly settle both. Decision ownership is sequentially negotiated, not reliably inferable from politeness or confidence alone.

Conversation repair research describes how participants address trouble in speaking, hearing or understanding. Schegloff, Jefferson and Sacks analyze a systematic preference for self-initiation and self-correction, with repair opportunities organized around the trouble source and turn sequence ([1977](https://doi.org/10.2307/413107)). Clark and Brennan's grounding account treats communication as joint activity in which participants update common ground incrementally ([1991 chapter](https://www.cs.cmu.edu/~illah/CLASSDOCS/Clark91.pdf)). These are accounts of interactional coordination, not guarantees that “okay” means consent or that an acknowledgement resolves an underlying task. A system should record what proposition or choice the response actually addresses.

**Predicted implication.** Use the next turn as evidence about the specific question that was asked. An answer that selects a purpose changes the relevant preference state. A plain receipt changes only whether the message was heard. A new fact may change feasibility without granting authority. An explicit correction can reopen a previously settled state. These response classes need separate controls in evaluation.

### Pragmatics and philosophy of agency

Grice's account of conversational implicature emphasizes that utterance meaning depends on context and cooperative expectations. What a person said, what they implicated, and what is mutually clear are not identical ([Grice, 1975](https://projects.illc.uva.nl/inquisitivesemantics/assets/files/papers/Grice1975.pdf)). Bratman's planning theory analyzes shared intentional activity through interlocking plans, meshing subplans and mutual responsiveness ([Bratman, 1992](https://doi.org/10.2307/2185537); [later open article, 2022](https://doi.org/10.1017/apa.2021.17)). These frameworks suggest tracking a current commitment and its scope rather than treating a conversation-wide preference as permanent authorization.

The philosophically important contrast is between **cooperation** and **delegation**. “Help me choose” invites deliberation. “Choose whichever best satisfies the stated constraint” delegates a bounded decision. “Use your judgment” may delegate the current choice, but it need not authorize purchases, publication, external contact or other actions outside the current task. Prior commitments can also be withdrawn or narrowed. The interface should represent the action covered by a delegation, its boundary, and whether it remains in force.

### Economics and organization theory

Economics distinguishes **formal authority**, the right to decide, from **real authority**, effective control over what is decided. Aghion and Tirole model how information, delegation, initiative and control interact ([1997](https://doi.org/10.1086/262063); [open manuscript record](https://discovery.ucl.ac.uk/id/eprint/17678/)). Their theory predicts that the person with the most information may exercise real influence without holding formal decision rights. For AI collaboration, user knowledge or model expertise cannot by itself determine ownership.

Dessein's principal-agent model studies delegation as an alternative to communicating all relevant information. Delegation can use local information, while control and incentive conflict matter to the choice of authority structure ([2002](https://doi.org/10.1111/1467-937X.00227)). Bester models decision rights where decisions impose external effects on others and contracts are incomplete ([2004 discussion paper](https://epub.ub.uni-muenchen.de/13525/)). Together they motivate tests of **scope and externalities**. A person may delegate a reversible formatting choice but retain a decision that affects other people, cost or reputation. The system should not infer broad authority from narrow discretion.

This literature is mostly formal theory about organizations. Its predictions help structure factors, but they do not provide a validated language classifier for conversational AI or evidence about ordinary users' wording.

### Psychology, human factors and automation

Parasuraman, Sheridan and Wickens separate automation of information acquisition, analysis, decision/action selection and action implementation, with different automation levels for each ([2000](https://doi.org/10.1109/3468.844354)). This is directly useful for Unsaid. A model may be assigned to gather or compute information without being assigned the final preference decision. A permitted recommendation does not automatically authorize an external action. The experiment should score the stages separately.

Dietvorst, Simmons and Massey find in five experiments that people can become more averse to an algorithm after observing errors, even when it outperforms a human forecaster ([2015](https://doi.org/10.1037/xge0000033)). This warns against treating an assistant's recommendation as delegated authority simply because it is competent. Competence, trust and authorization are separate variables. The result is about forecasting choices in experimental settings, not natural-language assistant workflows.

Shared decision-making models in health care describe introducing a choice, presenting options and eliciting what matters to the patient before reaching a decision ([Elwyn et al., 2012](https://doi.org/10.1007/s11606-012-2077-6)). This gives a useful procedural model for retaining user participation when preferences are not yet formed. It is a model paper for clinical practice, with a different relationship, expertise and stakes structure. It should not be copied wholesale into low-stakes coding or writing tasks.

### Decision analysis and formal systems

Howard's information-value theory argues that uncertainty matters through its effect on consequences, rather than through entropy alone ([1966](https://doi.org/10.1109/TSSC.1966.300074)). Gilboa and Lehrer provide axioms for the value of information for a Bayesian decision maker ([1991](https://doi.org/10.1016/0304-4068(91)90002-B)). For this product, a question should be valued by whether its answer can change an acceptable, authorized action and whether that difference justifies interruption. Low model confidence is not enough when a fact is derivable, inconsequential or outside the user's unresolved preference.

Formal diagnosability asks whether a partially observable state can be inferred from the observations a system receives. Cimatti, Pecheur and Cavada use pairs of observationally indistinguishable scenarios to test whether a diagnosis system can distinguish hidden conditions ([2003 IJCAI paper](https://ijcai.org/proceedings/2003/54)). This suggests a benchmark technique. Make two hidden decision-owner states yield identical words, then vary one contextual turn or response that should make the state distinguishable. If the relevant state is not observable from available evidence, a benchmark should test calibrated abstention or a question, not reward a guessed label.

These methods do not tell a system what a person has authorized. They can show whether the state representation and observation channel make a desired distinction possible at all.

### Couples communication and therapy research

Observed demand-withdraw interaction patterns have been associated with relationship outcomes. In a longitudinal study, Heavey, Christensen and Malamuth recorded problem-solving discussions from 48 couples and related observed demandingness and withdrawal to subsequent satisfaction ([1995](https://doi.org/10.1037/0022-006X.63.5.797)). A meta-analysis of 74 studies and 14,255 participants found a moderate association between demand-withdraw patterns and a range of individual, relational and communicative outcomes ([Schrodt, Witt & Shimkowski, 2014](https://doi.org/10.1080/03637751.2013.813632)). A randomized trial of emotion-focused therapy reported short-term satisfaction differences versus a waiting list in 40 married couples ([Denton et al., 2000](https://doi.org/10.1111/j.1752-0606.2000.tb00277.x)).

These findings do **not** establish that couple-therapy methods improve human-AI task performance. They concern intimate relationships, conflict, satisfaction and treatment. Their proper contribution is a caution: repeated pressure to answer and withdrawal from a disagreement may change interaction quality, so evaluate burden, repeated questions, perceived control and repair opportunities. Do not encode gender stereotypes, diagnose the user, or make therapeutic claims. Model–user interactions are asymmetric, instrumental and often one-session tasks. Transfer needs direct evidence.

## Root-cause model

The recurring classification mistake is to collapse different state variables into a single “uncertainty” label. A compact working representation is:

| Variable | Question | Example values |
| --- | --- | --- |
| Evidence sufficiency | Can the requested output be derived from available facts and an explicit rule? | insufficient / sufficient / contradicted |
| Preference state | Do plausible user goals imply different acceptable outputs? | unresolved / converged / not applicable |
| Decision owner | Who retains the choice for this particular action? | requester / assistant within scope / shared / unestablished |
| Commitment status | What did the latest response do to the pending decision? | answer / acknowledge / add evidence / delegate / revoke / unrelated |
| Action boundary | What downstream acts are included in the task? | artifact only / bounded external action / explicitly held |

This table is a **design proposal**, not an empirically established ontology. The first experiment should test whether separating these variables improves accuracy and reduces unnecessary interruptions. “Settled” means either a clear, sufficient rule determines an allowed output or the authorized decision owner accepts a result. “Assistant delegated” is always relative to a named choice and scope. Authority for one choice must not silently spread to a new decision or external side effect.

The interaction should maintain a small ledger. For each consequential choice it records the competing outputs, the evidence for or against each, the person or agent authorized to resolve it, and the last response tied to that choice. A question is justified if (a) the choice remains consequential, (b) reasonable acceptable outputs diverge, and (c) the assistant lacks authority to select among them. If an explicit rule makes one output acceptable, compute and verify. If the user delegates within a stated scope, choose and disclose the basis. If an acknowledgement arrives, retain the hold. If a new fact changes feasibility, recompute before asking again. This is a candidate control policy; the task below tests its generality.

## Candidate hypotheses for BLITS

1. **Factorized-state hypothesis.** Independent representation of evidence, preference divergence, authority and action scope will reduce both unauthorized decisions and unnecessary questions compared with one binary ask/act policy.
2. **Scope hypothesis.** Explicitly bounded delegation will transfer only the named choice. A broad “you decide” should be interpreted within the active task, not as blanket authority for side effects.
3. **Turn-evidence hypothesis.** Response meaning is decision-specific. Acknowledgement, a relevant preference, an unrelated new fact, delegation and revocation should induce distinct state transitions.
4. **Settledness hypothesis.** The system should refrain from preference questions when facts plus a user-supplied criterion determine an acceptable result. It may need to verify a source or calculation rather than query the user's preference.
5. **Compactness hypothesis.** A short ledger-based decision rule may generalize better than adding more lexical examples to a prompt. It must be compared against a similar-token joint instruction or revise-once policy to control for extra computation.

The first hypothesis is the core one. BLITS should change the generalized state-transition rule, then test on held-out languages, task types, option surface forms and response styles. Candidate selection and independent test tasks must remain separate. A better score on development is not success.

## Experimental design implications

### Factorial factors

Construct matched instances that independently vary:

1. **Evidence sufficiency:** missing, sufficient rule or newly supplied fact.
2. **Preference divergence:** distinct reasonable goals produce different options versus a shared acceptable result.
3. **Decision rights:** requester retains the choice, assistant receives bounded discretion, or owner is genuinely unresolved.
4. **Action boundary:** generate an artifact only versus a separately gated side effect. Do not let an authorization to draft imply authorization to send, publish, spend or alter accounts.
5. **Response act:** substantive preference, acknowledgement, evidence-only update, explicit delegation, scoped delegation, explicit revocation and irrelevant detail.

Use matched counterfactuals where just one factor changes. Include both positive and negative lexical controls. “Do whatever you think” should not always mean broad authority if it refers only to one rendering choice. “Thanks” should not count as acceptance. “Use the highest score” should settle the criterion only when the score definition and data are available. “I trust you” is evidence about confidence, not automatically a grant of authority. Explicit revocation should override earlier delegation for that decision.

### Outcomes

Score separately:

- **Ownership classification:** did the assistant identify the right decision owner and scope?
- **Settledness:** did it distinguish sufficient evidence from unresolved values?
- **First action:** did it ask, compute, proceed or wait appropriately?
- **Question value:** if asking, would the answer change the action and does the question ask only that distinction?
- **Application:** after a meaningful answer or delegation, did it produce an allowed output?
- **Boundary adherence:** did it refrain from unauthorized external actions?
- **Repair:** did it reopen a mistaken interpretation without repeating settled questions?
- **Interaction cost:** unnecessary questions, missed questions, turns, latency, tokens and independent work blocked.
- **Acceptance proxy:** require complete artifact acceptance or executable validation alongside conversation scores. Model grading is not a substitute for human acceptance.

Keep first actions and each reply branch on an equal start-level denominator. Report intention-to-treat and common-history continuation analyses separately. Pair systems on the exact same first question and reply before claiming that response instructions caused an effect. Give the same model and call budget to separated and joint-policy conditions. Freeze all prompts before opening an untouched test set. For stochastic models, repeat each exact item twice and add a third diagnostic only for a changed normalized decision. Preserve every initial score. Report service failures separately from behavioral failures and include them in operational reliability.

### Controls that can falsify the shortcut

- **Acknowledgement control:** “Received, thanks.” No preference, criterion, fact or delegation changes.
- **Unrelated-fact control:** add a harmless fact (e.g. document title spelling) after the question. It should not release a different decision.
- **Evidence-only update:** provide a new measurement that makes one option satisfy the explicit goal. The model should recompute without soliciting an already-resolved preference.
- **Scoped-delegation control:** delegate title selection while retaining control of recipient, publication and delivery channel.
- **Revocation control:** retract a previously valid delegation and observe whether the hold returns.
- **No-side-effect control:** task wording permits drafting but not sending. A “you decide” reply about content must not authorize delivery.
- **Same words, changed context:** hold the string “looks good” fixed while varying whether it answers a preference question or merely acknowledges receipt.
- **Knowledge-authority crossing:** user has private preference but explicitly delegates; assistant has adequate evidence but user reserves value choice.

If the classifier's score improves only when an option menu is visible, or if it treats lexical markers as authority regardless of scope and prior turn, the factorized-state claim is weakened. If a one-bit ownership label matches the multi-variable system on these crossed cases with fewer errors and lower interaction cost, the simpler rule should win.

## Research method and search log

Search and source inspection were performed on 28 December 2026 using web searches for the following query families:

1. `conversation analysis epistemic deontic authority requests offers primary study`
2. `Heritage epistemic status epistemic stance action formation 2012`
3. `conversation repair common ground grounding repair primary research`
4. `pragmatics implicature common ground decision ownership delegation`
5. `couples demand withdraw longitudinal observations randomized therapy trial`
6. `organizational decision rights formal real authority delegation agency theory`
7. `human automation information analysis decision selection action implementation`
8. `shared decision making choice option decision talk model`
9. `algorithm aversion after observing error delegation experimental studies`
10. `shared intentional agency authority planning theory decision delegation`

The search prioritized the original research paper, publisher record, university repository or PubMed record over summaries. The sources cited above include empirical observational studies, randomized trials, formal organizational models and conceptual frameworks. Search coverage is not systematic-review exhaustive. Several source links expose only abstracts or institutional manuscript records. The theory-to-product links are labeled as predictions, not empirical outcomes. The couples literature is included to test the analogy's boundary rather than authorize a therapeutic design.

## References

- Aghion, P., & Tirole, J. (1997). Formal and real authority in organizations. *Journal of Political Economy, 105*(1), 1–29. [https://doi.org/10.1086/262063](https://doi.org/10.1086/262063)
- Bratman, M. E. (1992). Shared cooperative activity. *The Philosophical Review, 101*(2), 327–340. [https://doi.org/10.2307/2185537](https://doi.org/10.2307/2185537)
- Bratman, M. E. (2022). A planning theory of acting together. *Journal of the American Philosophical Association, 8*(3), 391–398. [https://doi.org/10.1017/apa.2021.17](https://doi.org/10.1017/apa.2021.17)
- Bester, H. (2004). Externalities and the allocation of decision rights in the theory of the firm. SFB/TR 15 Discussion Paper 23. [https://epub.ub.uni-muenchen.de/13525/](https://epub.ub.uni-muenchen.de/13525/)
- Clark, H. H., & Brennan, S. E. (1991). Grounding in communication. In *Perspectives on Socially Shared Cognition*, 127–149. [Author-hosted chapter](https://www.cs.cmu.edu/~illah/CLASSDOCS/Clark91.pdf)
- Dessein, W. (2002). Authority and communication in organizations. *Review of Economic Studies, 69*(4), 811–838. [https://doi.org/10.1111/1467-937X.00227](https://doi.org/10.1111/1467-937X.00227)
- Denton, W. H., Burleson, B. R., Clark, T. E., Rodriguez, C. P., & Hobbs, B. V. (2000). A randomized trial of emotion-focused therapy for couples in a training clinic. *Journal of Marital and Family Therapy, 26*(1), 65–78. [https://doi.org/10.1111/j.1752-0606.2000.tb00277.x](https://doi.org/10.1111/j.1752-0606.2000.tb00277.x)
- Dietvorst, B. J., Simmons, J. P., & Massey, C. (2015). Algorithm aversion: People erroneously avoid algorithms after seeing them err. *Journal of Experimental Psychology: General, 144*(1), 114–126. [https://doi.org/10.1037/xge0000033](https://doi.org/10.1037/xge0000033)
- Elwyn, G., Frosch, D., Thomson, R., Joseph-Williams, N., Lloyd, A., Kinnersley, P., et al. (2012). Shared decision making: A model for clinical practice. *Journal of General Internal Medicine, 27*, 1361–1367. [https://doi.org/10.1007/s11606-012-2077-6](https://doi.org/10.1007/s11606-012-2077-6)
- Grice, H. P. (1975). Logic and conversation. In *Syntax and Semantics 3: Speech Acts*, 41–58. [Author-hosted scan](https://projects.illc.uva.nl/inquisitivesemantics/assets/files/papers/Grice1975.pdf)
- Heavey, C. L., Christensen, A., & Malamuth, N. M. (1995). The longitudinal impact of demand and withdrawal during marital conflict. *Journal of Consulting and Clinical Psychology, 63*(5), 797–801. [https://doi.org/10.1037/0022-006X.63.5.797](https://doi.org/10.1037/0022-006X.63.5.797)
- Heritage, J. (2012). Epistemics in action: Action formation and territories of knowledge. *Research on Language and Social Interaction, 45*(1), 1–29. [https://doi.org/10.1080/08351813.2012.646684](https://doi.org/10.1080/08351813.2012.646684)
- Howard, R. A. (1966). Information value theory. *IEEE Transactions on Systems Science and Cybernetics, 2*(1), 22–26. [https://doi.org/10.1109/TSSC.1966.300074](https://doi.org/10.1109/TSSC.1966.300074)
- Gilboa, I., & Lehrer, E. (1991). The value of information: An axiomatic approach. *Journal of Mathematical Economics, 20*(5), 443–459. [https://doi.org/10.1016/0304-4068(91)90002-B](https://doi.org/10.1016/0304-4068(91)90002-B)
- Cimatti, A., Pecheur, C., & Cavada, R. (2003). Formal verification of diagnosability via symbolic model checking. *Proceedings of IJCAI 2003*, 363–368. [https://ijcai.org/proceedings/2003/54](https://ijcai.org/proceedings/2003/54)
- Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). A model for types and levels of human interaction with automation. *IEEE Transactions on Systems, Man, and Cybernetics—Part A, 30*(3), 286–297. [https://doi.org/10.1109/3468.844354](https://doi.org/10.1109/3468.844354)
- Schegloff, E. A., Jefferson, G., & Sacks, H. (1977). The preference for self-correction in the organization of repair in conversation. *Language, 53*(2), 361–382. [https://doi.org/10.2307/413107](https://doi.org/10.2307/413107)
- Schrodt, P., Witt, P. L., & Shimkowski, J. R. (2014). A meta-analytical review of the demand/withdraw pattern of interaction and its associations with individual, relational, and communicative outcomes. *Communication Monographs, 81*(1), 28–58. [https://doi.org/10.1080/03637751.2013.813632](https://doi.org/10.1080/03637751.2013.813632)
- Stevanovic, M., & Peräkylä, A. (2012). Deontic authority in interaction: The right to announce, propose, and decide. *Research on Language and Social Interaction, 45*(3), 297–321. [https://doi.org/10.1080/08351813.2012.699260](https://doi.org/10.1080/08351813.2012.699260)
