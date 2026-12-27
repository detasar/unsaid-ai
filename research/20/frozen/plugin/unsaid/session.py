"""Opt-in bridge to a trusted in-session callback. Never exposed by the stdio server."""
from threading import Lock

from .route import route
from .server import TOOL


RESOLVE_TOOL = {
    "name": "unsaid_resolve",
    "description": "Check the current policy. For the first eligible question this also asks the "
                   "requester in this session. Only a reply resolves a question. Never grants permission.",
    "inputSchema": TOOL["inputSchema"],
    "annotations": {"readOnlyHint": False, "destructiveHint": False, "openWorldHint": False},
}


class DecisionSession:
    """Host creates one instance per decision revision and supplies a verified session channel.

    The callback receives (key, question) and returns text or None for pending.
    Keep the instance across attempts. The host reconciles replies and outstanding
    holds, including uncertain delivery. There is no persistent deduplication.
    """

    def __init__(self, inbox, ask_once):
        if not callable(ask_once):
            raise TypeError("A verified question callback is required.")
        self._inbox = inbox
        self._ask = ask_once
        self._lock = Lock()

    def resolve(self, *, stage, basis, observations):
        policy = route(self._inbox, stage, basis, observations)
        result = {"policy": policy, "status": "routed"}
        first = policy["next"]
        if (not first or first["action"] != "ask_focused"
                or policy["effective"]["preferred_channel"] != "session"):
            return result

        # Claim before delivery. A failed callback may already have sent the question.
        with self._lock:
            ask, self._ask = self._ask, None
        result["status"] = "pending"
        if ask is not None:
            try:
                reply = ask(first["key"], first["question"])
            except Exception:
                return result
            if isinstance(reply, str) and reply.strip():
                result.update(status="reply", key=first["key"], reply=reply)
        return result
