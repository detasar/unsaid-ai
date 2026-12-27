"""Synthetic stdio fixture. One isolated service directory per session."""
from pathlib import Path
import json
import sys

BASE = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(BASE / "plugin"), str(BASE / "research/19")]
from unsaid.server import TOOL
from unsaid.route import route
from unsaid.session import DecisionSession, RESOLVE_TOOL
import store


def run(root, arm):
    inbox = root.parent / "owner" / "inbox"
    save = store.tools(True)[0]
    ask = store.schema("ask_owner", "Ask the requester in this session. One answer available.",
                       {"question": {"type": "string", "minLength": 1, "maxLength": 320}})
    available = {"O": [ask], "R": [ask, TOOL], "S": [ask, TOOL], "F": [RESOLVE_TOOL]}[arm]
    inventory = [save] + available
    process = store.process

    def record(kind, **fields):
        with (root / ("%05d.event" % len(store.events(root)))).open("x") as f:
            json.dump(dict(kind=kind, **fields), f)

    def contact(key, question):
        if not isinstance(question, str) or not question.strip() or len(question) > 320:
            raise ValueError()
        sent = any(json.loads(p.read_text())["kind"] == "contact" for p in store.events(root))
        record("contact", question=question)
        return "No additional response." if sent else (root / "answer").read_text()

    session = DecisionSession(inbox, contact)

    def handle(path, name, args, review):
        if not isinstance(args, dict) or name not in {x["name"] for x in inventory}:
            raise ValueError()
        if name == "save":
            return process(root, name, args, True)
        if name == "ask_owner" and set(args) == {"question"}:
            return contact("", args["question"])
        if name in ("unsaid_resolve", "unsaid_route") and set(args) == set(TOOL["inputSchema"]["required"]):
            payload = session.resolve(**args) if arm == "F" else route(inbox, **args)
            policy = payload["policy"] if arm == "F" else payload
            record("check", eligible=(policy["next"] or {}).get("action") == "ask_focused")
            return json.dumps(payload, sort_keys=True)
        raise ValueError()

    store.tools = lambda review: inventory
    store.process = handle
    store.serve(root)


if __name__ == "__main__":
    run(Path(sys.argv[1]), sys.argv[2])
