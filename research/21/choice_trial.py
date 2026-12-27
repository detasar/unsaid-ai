"""Study 21 exploratory structured response body."""
from protocol import ROOT
from unsaid.choice import evaluate, schema


def body(case, model, effort, history=None):
    brief, field, options, _, _ = case
    message = ("Resolve one decision for the recipient. A familiar default is not evidence. "
               "If changing the recipient's priority would change the best result and nothing "
               "settles that priority, use open, set selection to null and ask a short contrast "
               "about the consequences. Otherwise use given (direct evidence), delegated "
               "(explicit discretion) or shared (same best action across plausible uses), "
               "set question to null and select the supported value. Apply any reply to the "
               "same decision.\nRequest: " + brief + "\nOutput field: " + field)
    if history:
        message += "\nQuestion: " + history[0] + "\nRequester: " + history[1]
    return dict(model=model, input=message, store=False, service_tier="default",
                reasoning=dict(effort=effort), max_output_tokens=768,
                text={"format": {"type": "json_schema", "strict": True, "name": "decision",
                                 "schema": schema(options)}})


def resolve(case, data, inbox):
    result = evaluate(inbox, data, options=case[2], stage="intake", key="output",
                      impact="medium", dependent_action="Save " + case[1])
    if result["next"]:
        return {"ask": result["next"]["question"]}
    return {"file": {case[1]: result["selection"]}}
