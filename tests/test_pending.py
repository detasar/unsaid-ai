"""Offline lifecycle checks for the opt-in pending decision ledger."""
from pathlib import Path
import os
import sys
import tempfile
from threading import Barrier, Thread
import unittest

PLUGIN = Path(__file__).resolve().parents[1] / "plugin"
sys.path.insert(0, str(PLUGIN))

from unsaid.pending import PendingLedger


class PendingLedgerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name) / "private" / "pending.sqlite3"
        self.ledger = PendingLedger(self.path)
        self.scope = ("task-a", "decision-a", 0, "requester-a", "session-a")

    def tearDown(self):
        self.temp.cleanup()

    def create(self):
        return self.ledger.create(*self.scope, "artifact-a")

    def test_restart_duplicate_claim_and_artifact_gate(self):
        question = self.create()
        restarted = PendingLedger(self.path)
        self.assertTrue(restarted.claim(question, *self.scope))
        self.assertFalse(self.ledger.claim(question, *self.scope))
        self.assertFalse(self.ledger.record_reply(question, *self.scope, complete=False))
        self.assertTrue(self.ledger.record_reply(question, *self.scope, complete=True))
        self.assertFalse(self.ledger.close(question, *self.scope, "artifact-a", artifact_verified=False))
        self.assertFalse(self.ledger.close(question, *self.scope, "wrong-artifact", artifact_verified=True))
        self.assertTrue(self.ledger.close(question, *self.scope, "artifact-a", artifact_verified=True))
        self.assertFalse(self.ledger.close(question, *self.scope, "artifact-a", artifact_verified=True))

    def test_concurrent_dispatch_has_one_winner(self):
        question = self.create()
        barrier = Barrier(8)
        results = []

        def worker():
            barrier.wait()
            results.append(PendingLedger(self.path).claim(question, *self.scope))

        threads = [Thread(target=worker) for _ in range(8)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        self.assertEqual(results.count(True), 1)

    def test_scope_mismatch_cannot_claim_or_record(self):
        question = self.create()
        other = (*self.scope[:4], "other-channel")
        self.assertFalse(self.ledger.claim(question, *other))
        self.assertFalse(self.ledger.record_reply(question, *other, complete=True))
        self.assertTrue(self.ledger.claim(question, *self.scope))

    def test_new_revision_invalidates_old_reply_and_claim(self):
        question = self.create()
        self.assertTrue(self.ledger.claim(question, *self.scope))
        next_question = self.ledger.revise(
            question, *self.scope, new_revision=1, artifact_id="artifact-b")
        self.assertFalse(self.ledger.record_reply(question, *self.scope, complete=True))
        self.assertFalse(self.ledger.claim(question, *self.scope))
        new_scope = ("task-a", "decision-a", 1, "requester-a", "session-a")
        self.assertTrue(self.ledger.claim(next_question, *new_scope))
        self.assertFalse(self.ledger.close(next_question, *new_scope, "artifact-b", artifact_verified=True))

    def test_existing_shared_directory_is_rejected_without_chmod(self):
        parent = Path(self.temp.name) / "shared"
        parent.mkdir(mode=0o755)
        os.chmod(str(parent), 0o755)
        with self.assertRaises(PermissionError):
            PendingLedger(parent / "pending.sqlite3")
        self.assertEqual(parent.stat().st_mode & 0o777, 0o755)
        self.assertFalse((parent / "pending.sqlite3").exists())
        nested = parent / "new-private" / "pending.sqlite3"
        with self.assertRaises(PermissionError):
            PendingLedger(nested)
        self.assertFalse(nested.parent.exists())

    def test_symlink_parent_and_database_are_rejected(self):
        real = Path(self.temp.name) / "real"
        real.mkdir(mode=0o700)
        alias = Path(self.temp.name) / "alias"
        alias.symlink_to(real, target_is_directory=True)
        with self.assertRaises(PermissionError):
            PendingLedger(alias / "pending.sqlite3")
        target = real / "target.sqlite3"
        target.touch(mode=0o600)
        link = real / "link.sqlite3"
        link.symlink_to(target)
        with self.assertRaises(PermissionError):
            PendingLedger(link)

    def test_revision_must_increase_and_ids_are_required(self):
        question = self.create()
        with self.assertRaises(ValueError):
            self.ledger.revise(question, *self.scope, new_revision=0, artifact_id="artifact-b")
        with self.assertRaises(ValueError):
            self.ledger.create("", "decision-a", 0, "requester-a", "session-a", "artifact-a")


if __name__ == "__main__":
    unittest.main()
