"""Offline tests for human preference setup, editing, and profile safety."""

import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

PLUGIN = Path(__file__).resolve().parents[1] / "plugin"
sys.path.insert(0, str(PLUGIN))

from unsaid import cli
from unsaid.preferences import MAX_PROFILE, ProfileStore, default_profile


class TerminalInput(io.StringIO):
    def isatty(self):
        return True


class TerminalOutput(io.StringIO):
    def isatty(self):
        return True


class PreferencesTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.home = Path(self.temporary.name) / "home"
        self.home.mkdir()
        self.inbox = self.home / ".config" / "unsaid" / "inbox"

    def tearDown(self):
        self.temporary.cleanup()

    def run_cli(self, args, answers="", terminal=True):
        stdin = TerminalInput(answers) if terminal else io.StringIO(answers)
        stderr = TerminalOutput() if terminal else io.StringIO()
        stdout = io.StringIO()
        argv = ["unsaid", "--inbox", str(self.inbox), *args]
        with patch.object(sys, "argv", argv), patch.object(sys, "stdin", stdin), \
                patch.object(sys, "stderr", stderr), patch.object(sys, "stdout", stdout):
            try:
                code = cli.main()
            except SystemExit as error:
                code = error.code
        return code, stdout.getvalue(), stderr.getvalue()

    def read_saved(self):
        with ProfileStore(self.inbox) as store:
            return store.read()

    def test_show_missing_profile_is_read_only(self):
        code, output, _ = self.run_cli(["preferences", "show"], terminal=False)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(output), {
            "available": False,
            "profile": None,
            "delivery": "Use the session. Other channels require a separately verified host relay.",
        })
        self.assertFalse(self.inbox.parent.exists())

    def test_setup_requires_terminal_and_explicit_yes_then_writes_private_profile(self):
        code, _, _ = self.run_cli(["preferences", "setup"], terminal=False)
        self.assertEqual(code, 1)
        self.assertFalse(self.inbox.parent.exists())

        code, output, _ = self.run_cli(["preferences", "setup"], "defaults\nyes\n")
        self.assertEqual(code, 0)
        expected = default_profile()
        self.assertEqual(json.loads(output)["profile"], expected)
        self.assertEqual(self.read_saved(), expected)
        self.assertEqual(os.stat(str(self.inbox) + ".preferences.json").st_mode & 0o777, 0o600)

    def test_setup_later_and_existing_profile_preserve_saved_data(self):
        code, _, _ = self.run_cli(["preferences", "setup"], "later\n")
        self.assertEqual(code, 0)
        self.assertIsNone(self.read_saved())

        profile = default_profile()
        profile["channel"] = "local_watch"
        with ProfileStore(self.inbox, create=True) as store:
            store.save(profile, None)
        before = Path(str(self.inbox) + ".preferences.json").read_bytes()
        code, _, _ = self.run_cli(["preferences", "setup"])
        self.assertEqual(code, 0)
        self.assertEqual(Path(str(self.inbox) + ".preferences.json").read_bytes(), before)

    def test_edit_enter_keeps_existing_choices_and_explicit_change_is_saved(self):
        original = default_profile()
        original["channel"] = "local_watch"
        original["stages"]["delivery"].update(sensitivity="high", strategy="research")
        original["stages"]["delivery"]["ownership"].update(low="user", medium="user")
        with ProfileStore(self.inbox, create=True) as store:
            store.save(original, None)

        answers = "\n".join((
            "customize", "keep", "keep", "customize", "medium", "", "", "", "", "", "yes", ""))
        code, output, _ = self.run_cli(["preferences", "edit"], answers)
        self.assertEqual(code, 0)
        expected = json.loads(json.dumps(original))
        expected["stages"]["delivery"]["sensitivity"] = "medium"
        self.assertEqual(json.loads(output)["profile"], expected)
        self.assertEqual(self.read_saved(), expected)

    def test_edit_cancel_and_edit_without_profile_do_not_write(self):
        code, _, _ = self.run_cli(["preferences", "edit"])
        self.assertEqual(code, 1)
        self.assertFalse(Path(str(self.inbox) + ".preferences.json").exists())
        code, _, _ = self.run_cli(["preferences", "setup"], "later\n")
        self.assertEqual(code, 0)
        self.assertIsNone(self.read_saved())

        profile = default_profile()
        with ProfileStore(self.inbox, create=True) as store:
            store.save(profile, None)
        path = Path(str(self.inbox) + ".preferences.json")
        before = path.read_bytes()
        code, _, _ = self.run_cli(["preferences", "edit"], "later\n")
        self.assertEqual(code, 0)
        self.assertEqual(path.read_bytes(), before)

    def test_set_requires_confirmation_and_accepts_complete_profile(self):
        source_file = self.home / "fixture.json"
        expected = default_profile()
        expected["channel"] = "telegram"
        source_file.write_text(json.dumps(expected), encoding="utf-8")

        code, _, _ = self.run_cli(["preferences", "set", "--file", str(source_file)], terminal=False)
        self.assertEqual(code, 1)
        self.assertIsNone(self.read_saved())
        code, output, _ = self.run_cli([
            "preferences", "set", "--file", str(source_file), "--confirm"], terminal=False)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(output)["profile"], expected)
        self.assertEqual(self.read_saved(), expected)

    def test_compare_and_save_refuses_concurrent_change_without_overwrite(self):
        first = default_profile()
        second = default_profile()
        second["channel"] = "telegram"
        with ProfileStore(self.inbox, create=True) as store:
            store.save(first, None)
            with self.assertRaisesRegex(ValueError, "profile changed"):
                store.save(second, None)
            self.assertEqual(store.read(), first)

    def test_rejects_duplicate_oversized_and_symlinked_profile_files(self):
        path = Path(str(self.inbox) + ".preferences.json")
        path.parent.mkdir(parents=True, mode=0o700)
        path.write_text('{"version":1,"version":1}', encoding="utf-8")
        with ProfileStore(self.inbox) as store:
            with self.assertRaises(ValueError):
                store.read()
            path.write_bytes(b" " * (MAX_PROFILE + 1))
            with self.assertRaises(ValueError):
                store.read()

        path.unlink()
        outside = self.home / "outside.json"
        outside.write_text(json.dumps(default_profile()), encoding="utf-8")
        path.symlink_to(outside)
        with ProfileStore(self.inbox) as store:
            with self.assertRaises(OSError):
                store.read()

    def test_rejects_parent_symlinks_and_dotdot_paths(self):
        real_parent = self.home / "real"
        real_parent.mkdir()
        link_parent = self.home / "linked"
        link_parent.symlink_to(real_parent, target_is_directory=True)
        with self.assertRaises(OSError):
            ProfileStore(link_parent / "inbox")
        with self.assertRaises(ValueError):
            ProfileStore(self.home / "real" / ".." / "inbox")


if __name__ == "__main__":
    unittest.main()
