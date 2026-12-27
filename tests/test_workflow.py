"""Executable workflow checks with isolated profiles and fake channels."""
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "plugin"))

from unsaid import cli
from unsaid.choice import evaluate
from unsaid.inline import checkpoint
from unsaid.pending import PendingLedger
from unsaid.preferences import ProfileStore, default_profile
from unsaid.relay import Binding, OneShotRelay, telegram_reply
from unsaid.workflow import Ticket, dispatch, receive_verified


OBSERVATION = dict(key="format", kind="preference", impact="high",
                   solvable_by="user", question="PDF or CSV?",
                   dependent_action="Save the export")


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.inbox = self.root / "settings" / "inbox"
        self.ledger = PendingLedger(self.root / "state" / "pending.sqlite3")

    def tearDown(self):
        self.temp.cleanup()

    def test_settled_checkpoint_does_not_read_settings_and_keeps_prior_hold(self):
        with patch("unsaid.inline.route", side_effect=AssertionError("should not read")):
            result = checkpoint(self.inbox, stage="execution", basis="given",
                                observations=[], pending=["old-choice"])
        self.assertEqual(result["hold_keys"], ["old-choice"])
        self.assertIsNone(result["policy"])
        self.assertEqual(result["independent_work"], "proceed")

    def test_permission_gate_never_dispatches_question(self):
        permission = dict(OBSERVATION, key="publish", kind="permission", impact="high",
                          question="May I publish?", dependent_action="Publish the release")
        sent = []
        result, ticket = dispatch(self.inbox, self.ledger, stage="execution",
                                  observations=[permission], task="t1", requester="u1",
                                  channel="session", revision=0, artifact="release",
                                  send=lambda *args: sent.append(args))
        self.assertIsNone(ticket)
        self.assertEqual(sent, [])
        self.assertFalse(result["authority_granted"])
        self.assertEqual(result["policy"]["decisions"][0]["action"], "gate_action")

    def test_typed_choice_open_hold_and_invalid_combinations(self):
        common = dict(options=["pdf", "csv"], stage="intake", key="format",
                      impact="medium", dependent_action="Save export")
        opened = evaluate(self.inbox, dict(basis="open", selection=None,
                         question="PDF for print or CSV for editing?"), **common)
        self.assertIsNotNone(opened["next"])
        self.assertIsNone(opened["selection"])
        self.assertTrue(opened["hold_keys"])
        with self.assertRaises(ValueError):
            evaluate(self.inbox, dict(basis="open", selection="pdf", question="Which?"), **common)
        with self.assertRaises(ValueError):
            evaluate(self.inbox, dict(basis="given", selection="docx", question=None), **common)
        held = evaluate(self.inbox, dict(basis="given", selection="pdf", question=None),
                        pending=["other"], **common)
        self.assertIsNone(held["selection"])

    def test_dispatch_verified_partial_stale_restart_and_artifact_close(self):
        profile = default_profile()
        profile["channel"] = "telegram"
        with ProfileStore(self.inbox, create=True) as store:
            store.save(profile, store.read())
        sent = []
        outcome, ticket = dispatch(self.inbox, self.ledger, stage="intake",
            observations=[OBSERVATION], task="task-a", requester="42", channel="telegram",
            revision=0, artifact="export-a", send=lambda t, q: sent.append((t, q)))
        self.assertEqual(outcome["dispatch"], "submitted")
        self.assertEqual(len(sent), 1)
        binding = Binding("telegram", "42", "7", ticket.question_id)
        reply = telegram_reply({"message": {"from": {"id": 42}, "chat": {"id": 42},
            "reply_to_message": {"message_id": 7}, "text": "CSV"}}, recipient="42",
            context="7", revision=ticket.question_id, authenticated=True)
        with self.assertRaises(ValueError):
            receive_verified(PendingLedger(self.root / "state" / "pending.sqlite3"), ticket,
                             Binding("telegram", "43", "7", ticket.question_id), reply,
                             complete=True)
        # Two outstanding decisions can share the very same numeric revision.
        scope_b = ("task-a", "audience", 0, "42", "telegram")
        other_id = self.ledger.create(*scope_b, "export-a")
        self.assertTrue(self.ledger.claim(other_id, *scope_b))
        with self.assertRaises(ValueError):
            receive_verified(self.ledger, Ticket(other_id, scope_b, "export-a"),
                             binding, reply, complete=True)
        reopened = PendingLedger(self.root / "state" / "pending.sqlite3")
        self.assertIsNone(receive_verified(reopened, ticket, binding, reply, complete=False))
        self.assertEqual(receive_verified(reopened, ticket, binding, reply, complete=True), "CSV")
        self.assertIsNone(receive_verified(PendingLedger(self.root / "state" / "pending.sqlite3"),
                         ticket, binding, reply, complete=True))
        self.assertFalse(ticket.finish(reopened, artifact="export-a", verified=False))
        self.assertTrue(ticket.finish(reopened, artifact="export-a", verified=True))

    def test_first_use_balanced_is_explicit_and_never_overwrites(self):
        args = ["unsaid", "--inbox", str(self.inbox), "preferences", "first-use", "balanced", "--confirm"]
        out = io.StringIO()
        with patch.object(sys, "argv", args), patch.object(sys, "stdout", out):
            self.assertEqual(cli.main(), 0)
        profile_path = Path(str(self.inbox) + ".preferences.json")
        profile = json.loads(profile_path.read_text())
        self.assertEqual(profile["stages"]["intake"]["sensitivity"], "medium")
        self.assertEqual(profile["stages"]["delivery"]["strategy"], "practical")
        self.assertEqual(profile["stages"]["execution"]["sensitivity"], "high")
        before = profile_path.read_bytes()
        with patch.object(sys, "argv", args), patch.object(sys, "stdout", io.StringIO()):
            self.assertEqual(cli.main(), 0)
        self.assertEqual(profile_path.read_bytes(), before)
        from unsaid.route import route
        result = route(self.inbox, "execution", "open", [OBSERVATION])
        self.assertEqual(result["next"]["action"], "ask_focused")
        self.assertEqual(result["effective"]["settings"]["strategy"], "detailed")

    def test_late_reply_after_revision_is_ignored(self):
        scope = ("task-b", "format", 0, "42", "telegram")
        identity = self.ledger.create(*scope, "export-b")
        self.assertTrue(self.ledger.claim(identity, *scope))
        ticket = Ticket(identity, scope, "export-b")
        reply = telegram_reply({"message": {"from": {"id": 42}, "chat": {"id": 42},
            "reply_to_message": {"message_id": 9}, "text": "PDF"}}, recipient="42",
            context="9", revision=identity, authenticated=True)
        binding = Binding("telegram", "42", "9", identity)
        self.ledger.revise(identity, *scope, new_revision=1, artifact_id="export-c")
        self.assertIsNone(receive_verified(self.ledger, ticket, binding, reply, complete=True))


if __name__ == "__main__":
    unittest.main()
