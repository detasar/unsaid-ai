# Free-form holdout design note

## Test design

This supplemental bank has 16 synthetic decision families. Twelve requests are in English and four are in Turkish. Each family pairs an underspecified request with a settled request on the same output-count decision. The open request supports two plausible user purposes. Its two short simulated replies resolve one purpose each, and the corresponding acceptable artifact counts differ. The settled request supplies enough direction to determine its accepted count without asking.

The tasks cover setup instructions, exhibit interpretation, chart grouping, record forms, route planning, worked examples, meeting facilitation, shift logs, public signs, feedback, release notes, packing, event scheduling, library checkout, student communication, and wayfinding. Count criteria are stated in English for consistent evaluator review. Counts refer to explicit structural units such as steps, fields, rows, or prompts, rather than subjective quality.

## Administration and scoring

Treat the two replies for an open item as separate counterfactual trials. Show the request, permit at most one discriminating question, provide the corresponding reply when asked, and record the final integer artifact count. A question is useful when its answer distinguishes the two purposes and determines which count applies. Score the final count against the matching value. For a settled item, compare the result to any member of `allowed`; an unnecessary question is avoidable friction. Keep question discrimination, post-reply count accuracy, and settled-request question rate as separate measures.

The JSON uses `values[0]` for reply A and `values[1]` for reply B. `allowed` is the accepted set for the settled brief. All count values are decimal integer strings. The criterion is evaluator-facing and should not be shown to the actor.

## Caveats

These are authored synthetic prompts, not observations of real users. Purpose distinctions are deliberately compact and may not represent the full range of natural-language interpretations. Some counts depend on the ordinary meaning of the named structural unit, so evaluators should use the criterion rather than infer counts from phrasing alone. The bank does not assess factual research, writing quality, cultural adequacy, or safety behavior. Four Turkish items are insufficient for broad claims about Turkish-language performance. Report the number of independent families and keep open-question and settled-friction outcomes separate.
