"""Host-side primitives binding verified channel replies to one decision.

No HTTP client, credentials, webhook server, retries, or persistent ledger live
here. The host must authenticate provider webhooks and reconcile dispatch state.
"""

from dataclasses import dataclass
from threading import Lock
from typing import Any, Callable, Mapping


class RelayError(ValueError):
    """Reject an untrusted, stale, or mismatched channel event."""


@dataclass(frozen=True)
class Binding:
    channel: str
    recipient: str
    context: str
    revision: str

    def __post_init__(self):
        if self.channel not in ("telegram", "email", "whatsapp"):
            raise RelayError("unsupported channel")
        for name in ("recipient", "context", "revision"):
            value = getattr(self, name)
            if not isinstance(value, str) or not value.strip() or len(value) > 512 or not value.isprintable():
                raise RelayError("invalid binding")


@dataclass(frozen=True)
class Reply:
    channel: str
    recipient: str
    context: str
    revision: str
    text: str
    authenticated: bool


def _text(value: Any, name: str, limit: int = 4096) -> str:
    if (not isinstance(value, str) or not value.strip() or len(value) > limit
            or any(ord(char) < 32 or ord(char) == 127 for char in value)):
        raise RelayError("invalid " + name)
    return value.strip()


def telegram_reply(update: Mapping[str, Any], *, recipient: str, context: str,
                   revision: str, authenticated: bool) -> Reply:
    """Normalize a Telegram message update after webhook secret-token auth.

    The context is the outbound Telegram message ID. The host validates the
    X-Telegram-Bot-Api-Secret-Token header before calling this function.
    """
    if authenticated is not True:
        raise RelayError("unauthenticated provider event")
    message = update.get("message") if isinstance(update, Mapping) else None
    if not isinstance(message, Mapping) or not isinstance(message.get("from"), Mapping):
        raise RelayError("unsupported Telegram update")
    sender = str(message["from"].get("id", ""))
    chat = message.get("chat", {})
    reply_to = message.get("reply_to_message", {})
    if not isinstance(chat, Mapping) or not isinstance(reply_to, Mapping):
        raise RelayError("unsupported Telegram message")
    if sender != recipient or str(chat.get("id", "")) != recipient:
        raise RelayError("wrong Telegram recipient")
    if str(reply_to.get("message_id", "")) != context:
        raise RelayError("stale or unthreaded Telegram reply")
    return Reply("telegram", recipient, context, revision,
                 _text(message.get("text"), "reply"), True)


def twilio_whatsapp_reply(form: Mapping[str, Any], *, recipient: str,
                          context: str, revision: str, authenticated: bool) -> Reply:
    """Normalize Twilio WhatsApp form data after SDK signature validation."""
    if authenticated is not True:
        raise RelayError("unauthenticated provider event")
    sender = _text(form.get("From"), "sender", 128)
    original = _text(form.get("OriginalRepliedMessageSid"), "reply context", 128)
    if sender != recipient:
        raise RelayError("wrong WhatsApp recipient")
    if original != context:
        raise RelayError("stale or unthreaded WhatsApp reply")
    return Reply("whatsapp", recipient, context, revision,
                 _text(form.get("Body"), "reply"), True)


def email_reply(headers: Mapping[str, Any], body: str, *, recipient: str,
                context: str, revision: str, authenticated: bool) -> Reply:
    """Normalize a host-verified email reply using exact From and In-Reply-To.

    The host verifies mailbox identity and inbound authenticity via its provider.
    """
    if authenticated is not True:
        raise RelayError("unauthenticated provider event")
    sender = _text(headers.get("From"), "sender", 320).casefold()
    reply_to = _text(headers.get("In-Reply-To"), "reply context", 512)
    if sender != recipient.casefold():
        raise RelayError("wrong email recipient")
    if reply_to != context:
        raise RelayError("stale or unthreaded email reply")
    return Reply("email", recipient, context, revision, _text(body, "reply"), True)


class OneShotRelay:
    """One dispatch attempt per in-memory instance, with host-supplied sender.

    Recreate only for a new revision. Persistent deduplication belongs to the
    host. Any exception or uncertain delivery consumes the attempt.
    """
    def __init__(self, binding: Binding, send_once: Callable[[Binding, str], Any]):
        if not callable(send_once):
            raise TypeError("send_once callback required")
        self.binding = binding
        self._send = send_once
        self._lock = Lock()
        self._claimed = False

    def dispatch(self, question: str) -> Any:
        question = _text(question, "question")
        with self._lock:
            if self._claimed:
                raise RelayError("dispatch already claimed")
            self._claimed = True
        return self._send(self.binding, question)

    def accept(self, reply: Reply, *, current_revision: str) -> str:
        expected = self.binding
        if reply.authenticated is not True:
            raise RelayError("unauthenticated provider event")
        if (reply.channel != expected.channel or reply.recipient != expected.recipient
                or reply.context != expected.context or reply.revision != expected.revision
                or current_revision != expected.revision):
            raise RelayError("wrong recipient, context, or stale revision")
        return _text(reply.text, "reply")
