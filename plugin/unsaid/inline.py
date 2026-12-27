"""In-process checkpoints for hosts that already collect a structured action."""
from .route import route, validate_observations, BASIS_SCHEMA
from .preferences import STAGES


def checkpoint(inbox, *, stage, basis, observations, pending=()):
    """No I/O on settled work. Carry trusted job holds even across a closed comparison.

    A host calls this before committing a dependent action. It supplies current
    pending decision keys itself, never from model output. A clear result says
    nothing about authorization. The caller must still verify the artifact.
    """
    if stage not in STAGES or basis not in BASIS_SCHEMA["enum"]:
        raise ValueError("unknown stage or decision basis")
    items = validate_observations(observations)
    if not isinstance(pending, (list, tuple)) or any(
            not isinstance(k, str) or not k.strip() for k in pending):
        raise ValueError("expected pending decision keys")
    holds = list(dict.fromkeys(pending))
    policy = route(inbox, stage, basis, items) if items or basis == "open" else None
    question = None
    if policy:
        candidate = policy["next"]
        if candidate and candidate["action"] == "ask_focused" and not holds:
            question = candidate
        for item in policy["holds"]:
            if item["key"] not in holds:
                holds.append(item["key"])
    return {"policy": policy, "next": question, "hold_keys": holds,
            "independent_work": "proceed", "authority_granted": False}
