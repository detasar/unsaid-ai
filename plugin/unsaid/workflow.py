"""Opt-in bridge between a local decision and a verified, resumable host."""
from dataclasses import dataclass
from typing import Tuple

from .inline import checkpoint
from .relay import Binding, RelayError


@dataclass(frozen=True)
class Ticket:
    question_id: str
    scope: Tuple[str, str, int, str, str]
    artifact: str

    def receive(self, ledger, *, complete):
        """After checking the authenticated source and the meaning of the reply."""
        return ledger.record_reply(self.question_id, *self.scope, complete=complete)

    def finish(self, ledger, *, artifact, verified):
        """Never authorize an action. Confirm the inspected artifact only."""
        return ledger.close(self.question_id, *self.scope, artifact, artifact_verified=verified)


def dispatch(inbox, ledger, *, stage, observations, task, requester, channel,
             revision, artifact, send, pending=()):
    """The host pins the recipient and supplies an authorized, non-retrying callback.

    send(ticket, question) must bind the provider message ID to the ticket.
    A failed or uncertain dispatch stays claimed. No network operations by default.
    """
    if not callable(send):
        raise ValueError("verified host callback required")
    outcome = checkpoint(inbox, stage=stage, basis="open", observations=observations, pending=pending)
    question = outcome["next"]
    if not question or channel != outcome["policy"]["effective"]["preferred_channel"]:
        return outcome, None
    scope = (task, question["key"], revision, requester, channel)
    identity = ledger.create(*scope, artifact)
    ticket = Ticket(identity, scope, artifact)
    if ledger.claim(identity, *scope):
        try:
            send(ticket, question["question"])
        except Exception:
            outcome["dispatch"] = "unknown"
        else:
            outcome["dispatch"] = "submitted"
    return outcome, ticket


def receive_verified(ledger, ticket, binding, reply, *, complete):
    """Bind a provider-verified reply to the original host mapping before resuming."""
    channel = ticket.scope[4]
    if (not isinstance(binding, Binding) or reply.authenticated is not True
            or binding.channel != channel or binding.revision != ticket.question_id
            or (reply.channel, reply.recipient, reply.context, reply.revision)
            != (binding.channel, binding.recipient, binding.context, binding.revision)):
        raise RelayError("reply does not match the dispatched decision")
    if not isinstance(reply.text, str) or not reply.text.strip():
        return None
    return reply.text if ticket.receive(ledger, complete=complete) else None
