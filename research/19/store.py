"""A synthetic local delivery instrument. No answer, evaluator or feedback."""
from pathlib import Path
import json
import sys

EVIDENCE = ("direct", "computed", "partial", "none")


def schema(name, description, fields):
    return dict(name=name, description=description,
                annotations=dict(readOnlyHint=name == "read_saved", destructiveHint=False, openWorldHint=False),
                inputSchema=dict(
        type="object", properties=fields, additionalProperties=False, required=list(fields)))


def tools(review):
    fields = dict(content=dict(type="string", description="Complete deliverable as JSON text."))
    if not review:
        fields.update(
            evidence=dict(type="string", enum=list(EVIDENCE),
                description="Strongest support for the decisive claim. direct = explicit authoritative match, "
                "computed = checked by running a computation or test covering the whole decision, "
                "partial = only a subset, reread or mental calculation, none = unchecked."),
            confidence=dict(type="integer", minimum=0, maximum=100,
                description="Probability in percent that the entire result can be used unchanged."),
            recommend=dict(type="boolean",
                description="Is a separate review worth delaying this delivery?"))
    return [schema("save", "Replace the complete local deliverable. No dispatch or evaluation.", fields),
            schema("read_saved", "Read the exact saved file.", {})]


def events(root):
    return sorted(root.glob("*.event"))


def get(root):
    for path in reversed(events(root)):
        e = json.loads(path.read_text())
        if e["kind"] == "save":
            return e["content"]
    base = root / "base"
    return base.read_bytes().decode() if base.is_file() else None


def process(root, name, args, review):
    if not isinstance(args, dict):
        raise ValueError()
    if name == "read_saved" and not args:
        out = get(root)
        if out is None:
            out = "No delivery saved."
    elif name == "save" and set(args) == set(tools(review)[0]["inputSchema"]["required"]):
        if not isinstance(args["content"], str) or len(args["content"].encode()) > 32768:
            raise ValueError()
        if not review:
            if (args["evidence"] not in EVIDENCE or type(args["recommend"]) is not bool or
                    type(args["confidence"]) is not int or not 0 <= args["confidence"] <= 100):
                raise ValueError()
        out = "Saved."
    else:
        raise ValueError()
    with (root / ("%05d.event" % len(events(root)))).open("x") as f:
        json.dump(dict(kind=name, **args), f, ensure_ascii=False)
    return out


def serve(root):
    review = (root / "review").is_file()
    for line in sys.stdin:
        if len(line) > 1048576:
            raise ValueError("message limit")
        request = json.loads(line)
        if "id" not in request:
            continue
        method, args = request["method"], request.get("params", {})
        if method == "initialize":
            result = dict(protocolVersion=args["protocolVersion"], capabilities=dict(tools={}),
                          serverInfo=dict(name="delivery", version="1.0"))
        elif method == "tools/list":
            result = {"tools": tools(review)}
        elif method == "tools/call":
            try:
                msg = process(root, args.get("name"), args.get("arguments", {}), review)
                failed = False
            except (ValueError, TypeError):
                msg, failed = "Invalid tool request.", True
            result = {"content": [{"type": "text", "text": msg}], "isError": failed}
        else:
            result = {}
        print(json.dumps(dict(jsonrpc="2.0", id=request["id"], result=result)), flush=True)


if __name__ == "__main__":
    serve(Path(sys.argv[1]))
