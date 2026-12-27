"""Local simulated session with one scripted answer. Never contacts an external person."""
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import store

base_process = store.process
tool = store.schema("ask_owner", "Ask this session's requester one brief question. The first reply is immediate.",
                    {"question": {"type": "string", "minLength": 1, "maxLength": 420}})


def tools(review):
    return [store.schema("save", "Save a complete JSON string.",
                         {"content": {"type": "string"}}),
            store.schema("read_saved", "Open the current saved file.", {}), tool]


def process(root, name, args, review):
    if name != "ask_owner":
        return base_process(root, name, args, True)  # Plain save without the Study 19 evidence fields.
    if (not isinstance(args, dict) or set(args) != {"question"} or
            not isinstance(args["question"], str) or not 0 < len(args["question"].strip()) <= 420):
        raise ValueError()
    asked = any(json.loads(p.read_text())["kind"] == name for p in store.events(root))
    with (root / ("%05d.event" % len(store.events(root)))).open("x") as f:
        json.dump(dict(kind=name, question=args["question"]), f)
    return "No additional response." if asked else (root / "answer").read_text()


if __name__ == "__main__":
    store.process, store.tools = process, tools
    store.serve(Path(sys.argv[1]))
