"""An isolated extra evaluation of the brief. Only public synthetic text."""
from choice_trial import body
from forced import task


def build(m, i, variant):
    brief, k, a, b, *_ = task(i)
    options = [b,a] if variant == "reverse" else [a,b]
    case = (brief, k, options, None, None)
    payload = body(case, m, "low")
    assert variant in ("repeat", "reverse", "test")
    if variant == "test":
        payload["input"] = (
            "Test the evidence for one decision. Could two reasonable recipients choose "
            "different values without contradicting the stated intended use? If so, and the "
            "choice is not delegated, use open, set selection to null and ask one short "
            "contrast about the consequence. Otherwise choose given (the brief rules out "
            "the alternative), delegated (explicit discretion) or shared (same best action "
            "for both), set question to null and select the supported value.\nRequest: "
            + brief + "\nOutput field: " + k)
    return case, payload

