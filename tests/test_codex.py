"""Offline installer tests. The optional host check uses the actual CLI."""
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plugin"))
from unsaid import codex
from unsaid.cli import instructions


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve()
        self.agents = self.home / "AGENTS.md"
        self.configured = []
        self.calls = []
        self.preview = None
        for stub in [patch("builtins.print"), patch.dict(os.environ, CODEX_HOME=str(self.home)),
                     patch.object(codex, "_codex", self.host)]:
            stub.start()
            self.addCleanup(stub.stop)

    def host(self, *args):
        self.calls.append(args[:2])
        if args[:2] == ("mcp", "list"):
            return json.dumps(self.configured)
        if args[:2] == ("mcp", "get"):
            return json.dumps(self.configured[0])
        if args[:2] == ("mcp", "add"):
            self.assertFalse(self.configured)
            self.assertEqual(args[2:4], ("unsaid", "--"))
            self.configured.append({"name": "unsaid", "enabled": True, "transport": {
                "type": "stdio", "command": args[4], "args": list(args[5:])}})
            return ""
        if args[:2] == ("mcp", "remove"):
            self.assertEqual(args[2], "unsaid")
            self.configured.clear()
            return ""
        if args[:2] == ("debug", "prompt-input"):
            text = self.agents.read_text() if self.preview is None else self.preview
            return json.dumps([{"content": [{"text": text}]}])
        self.fail("Unexpected host command")

    def change(self, op):
        codex._change(self.home, op, instructions())

    def test_roundtrip_and_user_edits(self):
        old = "Önceki kural\r\nKeep this".encode()
        self.agents.write_bytes(old)
        self.agents.chmod(0o640)
        self.change("install")
        once = self.agents.read_bytes()
        self.assertEqual(once.count(instructions().encode()), 1)
        self.assertTrue(once.startswith(old))
        self.change("install")
        self.assertEqual(self.calls.count(("mcp", "add")), 1)
        self.assertEqual(self.agents.read_bytes(), once)
        self.agents.write_bytes(b"before\n" + once + b"\nafter")
        self.change("remove")
        self.change("remove")
        self.assertEqual(self.agents.read_bytes(), b"before\n"+old+b"\nafter")
        self.assertEqual(self.agents.stat().st_mode & 0o777, 0o640)
        self.assertFalse(self.configured)

    def test_absent_and_empty_are_distinct(self):
        self.change("install")
        self.change("remove")
        self.assertFalse(self.agents.exists())
        self.agents.touch()
        self.change("install")
        self.change("remove")
        self.assertEqual(self.agents.read_bytes(), b"")

    def test_reject_override_symlink_and_modified_blocks(self):
        override = self.home / "AGENTS.override.md"
        override.write_bytes(b"custom")
        with self.assertRaises(codex.Conflict):
            self.change("install")
        override.unlink()
        self.agents.symlink_to(self.home / "target")
        with self.assertRaises(OSError):
            self.change("install")
        self.agents.unlink()
        self.change("install")
        edited = self.agents.read_bytes().replace(b"Before", b"After")
        self.agents.write_bytes(edited)
        for op in ("install", "remove"):
            with self.assertRaises(codex.Conflict):
                self.change(op)
            self.assertEqual(self.agents.read_bytes(), edited)
        self.assertTrue(self.configured)

    def test_foreign_server_is_never_replaced(self):
        self.configured.append({"name": "unsaid", "enabled": True})
        with self.assertRaises(codex.Conflict):
            self.change("install")
        self.assertFalse(self.agents.exists())
        self.assertNotIn(("mcp", "add"), self.calls)

    def test_bad_verification_rolls_back_own_edits_only(self):
        self.agents.write_bytes(b"existing")
        for self.preview in ("ignored", instructions()*2, instructions()[:400]):
            with self.assertRaises(codex.Conflict):
                self.change("install")
            self.assertEqual(self.agents.read_bytes(), b"existing")
            self.assertFalse(self.configured)

    def test_compare_again_before_writing(self):
        self.agents.write_bytes(b"concurrent edit")
        with self.assertRaises(codex.Conflict):
            codex._replace(self.agents, b"stale", b"replacement")
        self.assertEqual(self.agents.read_bytes(), b"concurrent edit")


    def test_doctor_rejects_local_shadow_and_wrong_server(self):
        self.preview = instructions()
        with self.assertRaises(codex.Conflict):
            codex._check(self.home, instructions())
        self.change("install")
        self.configured[0]["transport"]["command"] = "a-different-server"
        for op in ("check", "remove"):
            with self.assertRaises(codex.Conflict):
                if op == "check":
                    codex._check(self.home, instructions())
                else:
                    self.change(op)
        self.assertNotIn(("mcp", "remove"), self.calls)
