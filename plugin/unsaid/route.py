"""Model-neutral routing of bounded host observations under the human phase policy."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, List

from .models import IMPACTS, SOLVABLE_SOURCES, STRATEGIES, validate_text
from .preferences import STAGES, resolve_policy

BASIS_SCHEMA = {
    "type": "string", "enum": ["given", "delegated", "shared", "open"],
    "description": "Given requires evidence selecting this outcome. Delegated requires explicit discretion. "
                   "Shared means one result works unchanged. Open includes plausible differences even below "
                   "the user's question threshold. A default alone is not evidence.",
}

OBSERVATION_PROPERTIES = {
    "key": {"type": "string", "minLength": 1, "maxLength": 128,
            "pattern": r"^[a-zA-Z0-9][a-zA-Z0-9._:/-]{0,127}$"},
    "kind": {"type": "string", "enum": ["fact", "preference", "permission"]},
    "impact": {"type": "string", "enum": list(IMPACTS),
               "description": "Change to the deliverable. Low minor edits, medium substantive rework or changed meaning, high unusable or costly to reverse."},
    "solvable_by": {"type": "string", "enum": list(SOLVABLE_SOURCES),
                    "description": "For facts, local means an identified, authorized task source. "
                                   "Use user when it is unavailable or inconclusive."},
    "question": {"type": "string", "minLength": 1, "maxLength": 320, "pattern": r"\S"},
    "dependent_action": {"type": "string", "minLength": 1, "maxLength": 200, "pattern": r"\S"},
}
OBSERVATIONS_SCHEMA = {
    "type": "array", "maxItems": 3,
    "items": {"type": "object", "properties": OBSERVATION_PROPERTIES,
              "required": list(OBSERVATION_PROPERTIES), "additionalProperties": False},
}


def signature() -> str:
    """Give hosts with limited tool discovery the current call contract."""
    fields = []
    for name, rule in OBSERVATION_PROPERTIES.items():
        example = "short-id" if name == "key" else "text"
        fields.append(name + ": " + "|".join(rule.get("enum", [example])))
    return ("When routing, call unsaid_route before dependent work. Use exactly {stage: " +
            "|".join(STAGES) + ", basis: " + "|".join(BASIS_SCHEMA["enum"]) +
            ", observations: [{" + ", ".join(fields) + "}]}. Use 0 to 3 items, [] only to check "
            "settings on explicit request. Omit job. The host keeps pending decisions and handles replies.")


def validate_observations(value: Any) -> List[Dict[str, str]]:
    """Reject the whole malformed batch; an explicit empty array is valid."""
    if not isinstance(value, list) or len(value) > 3:
        raise ValueError("observations must be an array of 0..3 objects")
    observations = []
    keys = set()
    for item in value:
        if not isinstance(item, dict) or set(item) != set(OBSERVATION_PROPERTIES):
            raise ValueError("observation requires exactly " + ", ".join(OBSERVATION_PROPERTIES))
        cleaned = {}
        for name, schema in OBSERVATION_PROPERTIES.items():
            field = item[name]
            if name == "key":
                if not isinstance(field, str) or not re.fullmatch(schema["pattern"], field):
                    raise ValueError("invalid key")
            elif "enum" in schema:
                if not isinstance(field, str) or field not in schema["enum"]:
                    raise ValueError("invalid " + name)
            else:
                field = validate_text(field, name, schema["maxLength"])
            cleaned[name] = field
        if cleaned["key"] in keys:
            raise ValueError("duplicate observation key")
        keys.add(cleaned["key"])
        observations.append(cleaned)
    return observations


def route(inbox: Path, stage: str, basis: str, observations: Any) -> Dict[str, Any]:
    """Return advisory actions for a single stage. The host owns session state."""
    items = validate_observations(observations)
    if not isinstance(basis, str) or basis not in BASIS_SCHEMA["enum"]:
        raise ValueError("invalid basis")
    if basis == "open" and not items:
        raise ValueError("open requires an observation")
    if basis != "open" and any(item["kind"] == "preference" for item in items):
        raise ValueError("closed comparison cannot contain unresolved preferences")
    settings, effective = resolve_policy(inbox, stage)
    decisions = []
    holds = []
    next_question = None
    # A source check or upstream owner decision can make later questions unnecessary.
    blocked = False
    for item in items:
        kind, impact = item["kind"], item["impact"]
        if kind == "permission":
            action = "gate_action"
        elif ((item["solvable_by"] in STRATEGIES[settings.strategy]
               and not (kind == "preference" and item["solvable_by"] == "research"))
              or (kind == "fact" and item["solvable_by"] == "local")):
            action = "check_evidence"
        elif (kind == "fact"
              or settings.ownership[impact] == "user"
              or IMPACTS.index(impact) >= IMPACTS.index(settings.sensitivity)):
            action = "ask_focused"
        else:
            action = "reversible_sample"
        decision = {"key": item["key"], "kind": kind, "impact": impact, "action": action,
                    "dependent_action": item["dependent_action"]}
        if action == "check_evidence":
            decision["source"] = item["solvable_by"]
        decisions.append(decision)
        if action != "reversible_sample":
            holds.append(dict(decision))
            if not blocked and action in ("ask_focused", "gate_action"):
                next_question = dict(decision, question=item["question"])
            blocked = True
    return {"basis": basis, "next": next_question, "decisions": decisions, "holds": holds,
            "effective": effective, "independent_work": "proceed",
            "authority_granted": False,
            "guidance": "Verify facts in authorized task materials first. Reroute unresolved facts to the user. "
                        "Use explicit preferences. Research cannot infer private tastes. "
                        "Keep samples reversible. Hold costly final choices. "
                        "The host must send any question and obtain permission. "
                        "Use replies only for their current job, decision and revision."}
