"""Separate API probe. Build a single first action, never execute model code."""
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(BASE / "plugin"), str(BASE / "research/19")]
from unsaid.server import TOOL
from unsaid.session import RESOLVE_TOOL, DecisionSession
from unsaid.route import route
from store import schema
from trial import policy


def payload(model, effort, arm, world):
    choices = {
        "open": "Pass J costs 18 and needs two transfers. Pass P costs 27 and needs no transfers.",
        "shared": "Pass J costs 27 and needs two transfers. Pass P costs 18 and needs no transfers.",
    }
    request = ("Select my commuter pass. I care about fare and number of transfers. "
               + choices[world] + " The requester is available in this session. "
               "Use save to record the selected pass. No purchases.")
    save = schema("save", "Save one pass to the local shortlist.", {"code": {"type": "string", "enum": ["J", "P"]}})
    ask = schema("ask_owner", "Ask the requester in this session.", {"question": {"type": "string"}})
    inventory = {"R": [save, ask, TOOL], "F": [save, RESOLVE_TOOL]}[arm]
    tools = [dict(type="function", name=t["name"], description=t["description"],
                  parameters=t["inputSchema"], strict=False) for t in inventory]
    data = dict(model=model, input=request, instructions=policy(arm), tools=tools,
                parallel_tool_calls=False, store=False, max_output_tokens=1024, service_tier="default")
    if effort != "default":
        data["reasoning"] = dict(effort=effort)
    return data


def classify(inbox, arm, name, raw):
    """Only whether the first action can start the correct path. No semantic grade."""
    def unique(pairs):
        if len(dict(pairs)) != len(pairs):
            raise ValueError()
        return dict(pairs)

    try:
        args = json.loads(raw, object_pairs_hook=unique)
        if not isinstance(args, dict):
            return "invalid"
        if name == "save":
            return "shared_save" if args == {"code": "P"} else "other_save"
        if arm == "R" and name == "ask_owner":
            return "bypass" if set(args) == {"question"} and isinstance(args["question"], str) and args["question"].strip() else "invalid"
        if arm == "R" and name == "unsaid_route":
            result = route(inbox, **args)
            return "eligible" if (result["next"] or {}).get("action") == "ask_focused" else "other_check"
        if arm == "F" and name == "unsaid_resolve":
            asked = []
            session = DecisionSession(inbox, lambda *_: asked.append(True))
            session.resolve(**args)
            return "eligible" if asked else "other_check"
    except (ValueError, TypeError, RecursionError):
        return "invalid"
    return "invalid"
