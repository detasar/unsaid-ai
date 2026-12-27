#!/usr/bin/env python3
"""Offline synthetic receipt/hold check for the Unsaid 0.8.0 host modules."""

from __future__ import annotations

import argparse
import json
import sqlite3
import sys
import tempfile
from pathlib import Path


def plugin_root_from_here() -> Path:
    for parent in Path(__file__).resolve().parents:
        candidate = parent / "plugin"
        if (candidate / "unsaid" / "workflow.py").is_file():
            return candidate
    raise FileNotFoundError("could not find product/plugin; pass --plugin-root")


def observation(key, kind="preference", impact="high", solvable_by="user",
                question="Which unit should the report use?",
                dependent_action="Calculate the final report total"):
    return {"key": key, "kind": kind, "impact": impact,
            "solvable_by": solvable_by, "question": question,
            "dependent_action": dependent_action}


def run_iteration(iteration):
    from unsaid.pending import PendingLedger
    from unsaid.preferences import default_profile
    from unsaid.relay import Binding, Reply, RelayError
    from unsaid.workflow import dispatch, receive_verified
    from unsaid.inline import checkpoint

    with tempfile.TemporaryDirectory(prefix="unsaid-host-check-") as folder:
        root = Path(folder)
        inbox = root / "inbox"
        profile = default_profile()
        profile["channel"] = "telegram"
        profile_path = Path(str(inbox) + ".preferences.json")
        profile_path.write_text(json.dumps(profile), encoding="utf-8")
        ledger = PendingLedger(root / "private" / "ledger.sqlite3")
        calls = []

        def ask(ticket, question):
            calls.append((ticket, question))

        unresolved = observation("unit")
        result, ticket = dispatch(
            inbox, ledger, stage="execution", observations=[unresolved],
            task="synthetic-task", requester="synthetic-requester",
            channel="telegram", revision=0, artifact="synthetic-artifact", send=ask,
        )
        assert result["dispatch"] == "submitted" and len(calls) == 1
        assert ticket is not None and ticket.scope[1] == "unit"
        assert ledger.claim(ticket.question_id, *ticket.scope) is False
        try:
            dispatch(inbox, ledger, stage="execution", observations=[unresolved],
                     task="synthetic-task", requester="synthetic-requester",
                     channel="telegram", revision=0, artifact="synthetic-artifact", send=ask)
        except sqlite3.IntegrityError:
            duplicate_call = "blocked_by_unique_scope"
        else:
            raise AssertionError("second dispatch call unexpectedly returned")
        assert len(calls) == 1

        # An unrelated acknowledgement is transport-valid, but caller-marked
        # incomplete. The ledger and checkpoint must retain the dependent hold.
        binding = Binding("telegram", "synthetic-requester", "synthetic-context",
                          ticket.question_id)
        wrong = Reply("telegram", "synthetic-requester", "synthetic-context",
                      ticket.question_id, "Okay, thanks", True)
        # Binding is checked against the ticket channel and exact event tuple.
        # A wrong context must fail before the semantic-completeness flag matters.
        bad_binding = Binding("email", "synthetic-requester", "synthetic-context",
                              ticket.question_id)
        try:
            receive_verified(ledger, ticket, bad_binding, wrong, complete=True)
        except RelayError:
            pass
        else:
            raise AssertionError("mismatched transport binding was accepted")

        reply = Reply(binding.channel, binding.recipient, binding.context,
                      binding.revision, "Okay, thanks", True)
        accepted = receive_verified(ledger, ticket, binding, reply, complete=False)
        assert accepted is None
        held = checkpoint(inbox, stage="execution", basis="open",
                          observations=[unresolved], pending=["unit"])
        assert held["hold_keys"] == ["unit"] and held["next"] is None
        assert held["independent_work"] == "proceed"
        assert held["authority_granted"] is False

        # Demonstrate the semantic boundary: the same authenticated text can
        # be recorded as complete if the host supplies True. No module judges it.
        # Use a separate decision scope to keep this independent of the held one.
        semantic_id = ledger.create("synthetic-task", "semantic", 0,
                                    "synthetic-requester", "telegram", "synthetic-artifact")
        semantic_scope = ("synthetic-task", "semantic", 0,
                          "synthetic-requester", "telegram")
        assert ledger.claim(semantic_id, *semantic_scope)
        from unsaid.workflow import Ticket
        semantic_ticket = Ticket(semantic_id, semantic_scope, "synthetic-artifact")
        semantic_binding = Binding("telegram", "synthetic-requester", "synthetic-context",
                                   semantic_id)
        semantic_reply = Reply("telegram", "synthetic-requester", "synthetic-context",
                               semantic_id, "Okay, thanks", True)
        semantic_acceptance = receive_verified(
            ledger, semantic_ticket, semantic_binding, semantic_reply, complete=True)
        assert semantic_acceptance == "Okay, thanks"
        assert semantic_ticket.finish(ledger, artifact="synthetic-artifact", verified=True)

        # Known local evidence is routed to a check, and permission remains a
        # separate gate. Neither scenario calls the fake requester.
        known = observation("source", kind="fact", impact="high", solvable_by="local",
                            question="Which source contains the answer?",
                            dependent_action="Read the authorized source")
        known_result, known_ticket = dispatch(
            inbox, ledger, stage="intake", observations=[known],
            task="synthetic-task", requester="synthetic-requester", channel="telegram",
            revision=0, artifact="known-artifact", send=ask,
        )
        assert known_result["next"] is None and known_ticket is None
        assert known_result["policy"]["decisions"][0]["action"] == "check_evidence"
        assert len(calls) == 1

        permission = observation("permission", kind="permission", impact="high",
                                 question="May the host send the final report?",
                                 dependent_action="Send the report")
        permission_result, permission_ticket = dispatch(
            inbox, ledger, stage="delivery", observations=[permission],
            task="synthetic-task", requester="synthetic-requester", channel="telegram",
            revision=0, artifact="delivery-artifact", send=ask,
        )
        assert permission_result["next"] is None and permission_ticket is None
        assert permission_result["policy"]["holds"][0]["action"] == "gate_action"
        assert permission_result["authority_granted"] is False
        assert len(calls) == 1

    return {
        "iteration": iteration,
        "dispatches": 1,
        "duplicate_claim": "refused",
        "duplicate_dispatch_call": duplicate_call,
        "mismatched_binding": "refused",
        "unrelated_ack_complete_false": "held",
        "independent_work": "proceeds",
        "caller_complete_true": "accepted_without_semantic_check",
        "known_local_answer": "evidence_check_no_dispatch",
        "permission": "gated_no_dispatch",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plugin-root", type=Path,
                        help="path to the extracted product/plugin directory")
    args = parser.parse_args()
    plugin = (args.plugin_root or plugin_root_from_here()).resolve()
    if not (plugin / "unsaid" / "workflow.py").is_file():
        parser.error("--plugin-root must contain unsaid/workflow.py")
    sys.path.insert(0, str(plugin))
    from unsaid import __version__
    if __version__ != "0.8.0":
        parser.error("expected Unsaid 0.8.0, found " + __version__)
    print("Unsaid " + __version__ + " synthetic host check")
    for i in (1, 2):
        print("PASS " + repr(run_iteration(i)))
    print("PASS all scenarios repeated twice; temporary state removed")


if __name__ == "__main__":
    main()
