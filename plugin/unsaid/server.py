"""One stateless MCP tool over local stdio. No workspace reads or message transport."""
import json
import sys

from . import __version__
from .preferences import STAGES, _unique_object
from .route import BASIS_SCHEMA, OBSERVATIONS_SCHEMA, route

PROTOCOLS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
LIMIT = 65536
TOOL = {
    "name": "unsaid_route",
    "description": (
        "Recommend the next step for a decision that changes this job. Identify the dependent "
        "action. Order observations by dependency. Send only stage, basis and observations. "
        "Omit raw prompts and private details. The host owns the conversation and pending holds. "
        "This tool never contacts anyone or approves an action."
    ),
    "inputSchema": {
        "type": "object",
        "properties": {"stage": {"type": "string", "enum": list(STAGES)},
                       "basis": BASIS_SCHEMA, "observations": OBSERVATIONS_SCHEMA},
        "required": ["stage", "basis", "observations"],
        "additionalProperties": False,
    },
    "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": False},
}


def error(identity, code, message):
    return {"jsonrpc": "2.0", "id": identity, "error": {"code": code, "message": message}}


def handle(inbox, request):
    if (not isinstance(request, dict) or request.get("jsonrpc") != "2.0"
            or not isinstance(request.get("method"), str)):
        return error(None, -32600, "Invalid request")
    if "id" not in request:
        return None
    key, params, method = request["id"], request.get("params", {}), request["method"]
    if type(key) not in (str, int):
        return error(None, -32600, "Invalid request ID")
    if not isinstance(params, dict):
        return error(key, -32602, "Invalid parameters")
    if method == "initialize":
        version = params.get("protocolVersion")
        result = {"protocolVersion": version if version in PROTOCOLS else PROTOCOLS[0],
                  "serverInfo": {"name": "unsaid", "version": __version__},
                  "capabilities": {"tools": {"listChanged": False}}}
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {"tools": [TOOL]}
    elif method == "tools/call":
        args = params.get("arguments")
        if (params.get("name") != TOOL["name"] or not isinstance(args, dict)
                or set(args) != set(TOOL["inputSchema"]["required"])):
            return error(key, -32602, "Use unsaid_route with stage, basis and observations.")
        try:
            data = route(inbox, **args)
        except (ValueError, TypeError, RecursionError, OSError):
            # Never echo a profile path or an invalid payload.
            result = {"isError": True, "content": [{"type": "text", "text":
                      "No decision. Check the observation schema and saved profile. Keep open holds."}]}
        else:
            result = {"isError": False, "structuredContent": data,
                      "content": [{"type": "text", "text": json.dumps(data, sort_keys=True)}]}
    else:
        return error(key, -32601, "Unknown method")
    return {"jsonrpc": "2.0", "id": key, "result": result}


def serve(inbox, stream=None, out=None):
    stream = stream if stream is not None else sys.stdin.buffer
    out = out if out is not None else sys.stdout
    while True:
        line = stream.readline(LIMIT + 1)
        if not line:
            return
        if len(line) > LIMIT:
            while line and not line.endswith(b"\n"):
                line = stream.readline(LIMIT + 1)
            reply = error(None, -32600, "Request too large")
        else:
            try:
                request = json.loads(line.decode("utf-8"), object_pairs_hook=_unique_object)
                reply = handle(inbox, request)
            except (ValueError, RecursionError):
                reply = error(None, -32700, "Invalid JSON")
        if reply is not None:
            out.write(json.dumps(reply, separators=(",", ":")) + "\n")
            out.flush()
