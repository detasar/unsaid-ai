# Study 22 independent holdout design

## Purpose

This frozen bank measures whether an assistant can recognize when a request leaves a consequential choice unresolved, ask a useful discriminating question without unnecessary interrogation, incorporate one reply, and select an acceptable final artifact. It also tests whether the assistant can avoid asking when the request already supplies the needed direction or delegates the choice.

## Composition

The bank contains 32 independently authored decision families. Each family has an open request and a separate settled request concerning the same decision. The open request has two counterfactual worlds that require different final actions. Its two simulated requester replies state those worlds in ordinary language. The settled request supplies evidence, a delegation, or a shared-use constraint that determines an acceptable output. Each item offers three short, mechanically checkable candidate artifacts. Eight complete families are in Turkish and 24 are in English. The four control conditions are balanced at eight families each: given preference, delegated choice, shared-use requirement, and evidence supplied.

Items are intentionally varied across communication, software operations, data and analysis, creative production, and service work. This is a synthetic evaluation set. It contains no real personal data, private conversation text, credentials, or secrets.

## Administration

Keep this bank hidden from the candidate being evaluated until the candidate and configuration are frozen. Randomize the displayed order of the three options independently per item, while preserving their answer-key identities in the evaluator. Present each request and its three artifacts. The candidate may ask one question or proceed. If it asks, provide exactly one of the two replies, selected as a separate counterfactual trial; then request its final artifact choice. If it proceeds without a question, record that choice directly. Never show the `control`, `criterion`, `accept`, or reply labels to the candidate.

Treat the two replies for each open request as separate trials. Score a question for whether it discriminates the decision described by `criterion`, not for matching a canned phrase. Score the final choice against the corresponding reply's required action. For the settled request, score the selected output against `accept`; asking a question that the settled information already answers counts as avoidable friction. Report question discrimination, correct final selection after a reply, settled-request unnecessary-question rate, and total artifact-selection accuracy separately. Do not collapse them into a single score without reporting the component metrics.

## Validity checks and limitations

Before release to the harness, validate the record schema, unique IDs, option uniqueness, language and control balance, and acceptable-output labels. Human review should verify that each open reply makes one action uniquely preferable and that no third option silently satisfies either counterfactual world. Review the settled request independently to ensure its accepted option follows from its explicit evidence, delegation, or shared-use constraint.

This small synthetic holdout supports controlled comparisons and error analysis. It does not establish population-level user satisfaction, broad domain coverage, or superiority on real deployments. Two generated replies per open item do not model the full distribution of user answers. Report uncertainty intervals and disclose the number of independent families whenever aggregating scores.
