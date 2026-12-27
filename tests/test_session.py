"""Offline tests for the explicitly host-bound decision session."""

import json
from pathlib import Path
import sys
import tempfile
from threading import Event, Lock, Thread
import unittest

PLUGIN = Path(__file__).resolve().parents[1] / "plugin"
sys.path.insert(0, str(PLUGIN))

from unsaid.preferences import ProfileStore, default_profile
from unsaid.server import handle
from unsaid.session import DecisionSession


class DecisionSessionTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.inbox = Path(self.temporary.name) / "inbox"

    def tearDown(self):
        self.temporary.cleanup()

    def save_profile(self, channel="session", **stage_updates):
        profile = default_profile()
        profile["channel"] = channel
        profile["stages"]["execution"].update(stage_updates)
        with ProfileStore(self.inbox, create=True) as store:
            store.save(profile, store.read())

    @staticmethod
    def fact(key="source", solvable_by="user"):
        return {"key": key, "kind": "fact", "impact": "high", "solvable_by": solvable_by,
                "question": "Which source applies?", "dependent_action": "Finish the report"}

    @staticmethod
    def preference(key="layout"):
        return {"key": key, "kind": "preference", "impact": "low", "solvable_by": "user",
                "question": "Which layout?", "dependent_action": "Prepare a layout"}

    @staticmethod
    def permission(key="send"):
        return {"key": key, "kind": "permission", "impact": "high", "solvable_by": "user",
                "question": "May I send this?", "dependent_action": "Send the report"}

    def resolve(self, session, observations=None, basis="open"):
        return session.resolve(stage="execution", basis=basis,
                               observations=[self.fact()] if observations is None else observations)

    def test_session_channel_returns_current_key_and_reply_without_authority(self):
        self.save_profile()
        calls = []
        session = DecisionSession(self.inbox, lambda key, question: calls.append((key, question)) or "Use source A")

        result = self.resolve(session)

        self.assertEqual(calls, [("source", "Which source applies?")])
        self.assertEqual(result["status"], "reply")
        self.assertEqual((result["key"], result["reply"]), ("source", "Use source A"))
        self.assertEqual(result["policy"]["holds"][0]["action"], "ask_focused")
        self.assertFalse(result["policy"]["authority_granted"])

    def test_saved_channel_and_stage_settings_control_automatic_contact(self):
        for channel in ("local_watch", "telegram"):
            with self.subTest(channel=channel):
                self.save_profile(channel=channel)
                calls = []
                result = self.resolve(DecisionSession(self.inbox, lambda *args: calls.append(args)))
                self.assertEqual(result["status"], "routed")
                self.assertEqual(calls, [])

        self.save_profile(channel="session", ownership={"low": "agent", "medium": "agent", "high": "agent"})
        calls = []
        result = self.resolve(DecisionSession(self.inbox, lambda *args: calls.append(args)),
                             [self.preference()])
        self.assertEqual(result["policy"]["next"], None)
        self.assertEqual(result["policy"]["decisions"][0]["action"], "reversible_sample")
        self.assertEqual(result["status"], "routed")
        self.assertEqual(calls, [])

    def test_permissions_and_upstream_evidence_checks_do_not_send_question(self):
        self.save_profile()
        calls = []
        session = DecisionSession(self.inbox, lambda *args: calls.append(args))

        permission = self.resolve(session, [self.permission()])
        upstream = self.resolve(session, [self.fact("local-source", "local"), self.fact("later")])

        self.assertEqual(permission["policy"]["next"]["action"], "gate_action")
        self.assertEqual(permission["status"], "routed")
        self.assertEqual(upstream["policy"]["decisions"][0]["action"], "check_evidence")
        self.assertIsNone(upstream["policy"]["next"])
        self.assertEqual(upstream["status"], "routed")
        self.assertEqual(calls, [])

    def test_empty_and_invalid_inputs_never_contact(self):
        self.save_profile()
        calls = []
        session = DecisionSession(self.inbox, lambda *args: calls.append(args))
        empty = self.resolve(session, [], basis="shared")
        self.assertEqual(empty["status"], "routed")
        with self.assertRaises(ValueError):
            self.resolve(session, [dict(self.fact(), extra="reject")])
        self.assertEqual(calls, [])

    def test_pending_empty_and_callback_failure_are_one_shot(self):
        self.save_profile()
        for callback in (lambda *args: None, lambda *args: " \n ", lambda *args: (_ for _ in ()).throw(OSError("private detail"))):
            with self.subTest(callback=callback):
                calls = []

                def once(*args):
                    calls.append(args)
                    return callback(*args)

                session = DecisionSession(self.inbox, once)
                first = self.resolve(session)
                second = self.resolve(session)
                self.assertEqual(first["status"], "pending")
                self.assertEqual(second["status"], "pending")
                self.assertEqual(len(calls), 1)
                self.assertNotIn("private detail", json.dumps(first))

    def test_concurrent_resolves_claim_callback_once(self):
        self.save_profile()
        entered = Event()
        release = Event()
        calls = []
        calls_lock = Lock()

        def callback(key, question):
            with calls_lock:
                calls.append((key, question))
            entered.set()
            release.wait(2)
            return "Current answer"

        session = DecisionSession(self.inbox, callback)
        results = []
        threads = [Thread(target=lambda: results.append(self.resolve(session))) for _ in range(8)]
        threads[0].start()
        self.assertTrue(entered.wait(2))
        for thread in threads[1:]:
            thread.start()
        for thread in threads:
            if thread is not threads[0]:
                thread.join(2)
        release.set()
        threads[0].join(2)

        self.assertTrue(all(not thread.is_alive() for thread in threads))
        self.assertEqual(calls, [("source", "Which source applies?")])
        self.assertEqual(sum(item["status"] == "reply" for item in results), 1)
        self.assertEqual(sum(item["status"] == "pending" for item in results), 7)

    def test_stdio_tool_surface_never_lists_or_invokes_session_callback(self):
        called = []
        listing = handle(self.inbox, {"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
        names = [tool["name"] for tool in listing["result"]["tools"]]
        self.assertEqual(names, ["unsaid_route"])
        self.assertNotIn("unsaid_resolve", names)

        response = handle(self.inbox, {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {
            "name": "unsaid_resolve", "arguments": {"stage": "execution", "basis": "open",
                "observations": [self.fact()]}}})
        self.assertEqual(response["error"]["code"], -32602)
        self.assertEqual(called, [])


if __name__ == "__main__":
    unittest.main()
