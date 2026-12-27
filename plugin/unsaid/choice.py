"""Typed, opt-in decision boundary for a host with finite accepted values.

The host knows what a wrong choice would change and supplies the permitted
values. The model judges whether evidence selects one. Never use for authority.
"""
from .inline import checkpoint
from .models import IMPACTS, validate_text


def schema(options):
    """Return a provider-neutral JSON Schema for a single proposed decision."""
    if not isinstance(options, (list, tuple)) or not 2 <= len(options) <= 64:
        raise ValueError("expected 2..64 allowed values")
    values = [validate_text(x, "option", 200) for x in options]
    if len(set(values)) != len(values) or list(options) != values:
        raise ValueError("expected distinct, trimmed values")
    return {
        "type": "object", "additionalProperties": False,
        "properties": {
            "basis": {"type": "string", "enum": ["given", "delegated", "shared", "open"],
                      "description": "What selects the result? Evidence, explicit discretion, "
                                     "the same best action for every supported use, or an open choice."},
            "selection": {"type": ["string", "null"], "enum": values + [None]},
            "question": {"type": ["string", "null"]},
        },
        "required": ["basis", "selection", "question"],
    }


def evaluate(inbox, proposal, *, options, stage, key, impact, dependent_action, pending=()):
    """Validate a proposal and return only a selection or a policy action.

    Options, stage, key, impact, pending and dependent_action come from the
    trusted host. No guessed selection is released on an open branch.
    """
    shape = schema(options)
    if not isinstance(proposal, dict) or set(proposal) != set(shape["required"]):
        raise ValueError("invalid decision")
    if impact not in IMPACTS:
        raise ValueError("invalid host impact")
    basis, selected, question = (proposal[k] for k in shape["required"])
    items = []
    if basis == "open":
        if selected is not None:
            raise ValueError("open decision must have no selection")
        items = [dict(key=key, kind="preference", impact=impact, solvable_by="user",
                      question=question, dependent_action=dependent_action)]
    elif selected not in options or question is not None:
        raise ValueError("settled decision must select one permitted value without a question")
    result = checkpoint(inbox, stage=stage, basis=basis, observations=items, pending=pending)
    result["selection"] = None if result["hold_keys"] else selected
    return result
