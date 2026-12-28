"""Check the distribution from an unrelated folder without a host or model."""
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build


class Activation(unittest.TestCase):
    def test_packaged_session_start(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp).resolve()
            plugin = home / "current plugin"
            project = home / "client project"
            project.mkdir()
            env = dict(PATH=os.environ["PATH"], HOME=str(home), CLAUDE_PLUGIN_ROOT=str(plugin))
            data = build.archive(ROOT, build.INVENTORY["unsaid-plugin.zip"])
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                z.extractall(plugin)
            manifest = json.loads((plugin / "plugin.json").read_text())
            hook_file = manifest["extensions"]["com.openai"]["hooks"]
            self.assertEqual(hook_file, "./hooks/hooks.json")
            hooks = json.loads((plugin / hook_file).read_text())["hooks"]
            self.assertEqual(set(hooks), {"SessionStart"})
            group, = hooks["SessionStart"]
            self.assertNotIn("matcher", group)
            handler, = group["hooks"]
            self.assertEqual(handler["type"], "command")
            self.assertEqual(handler["command"], 'python3 -I -B "${CLAUDE_PLUGIN_ROOT}/run.py" session-start')
            expected = subprocess.check_output(
                [sys.executable, "-IB", str(ROOT / "plugin/run.py"), "instructions"],
                cwd=project, env=env, text=True).strip()
            body = (ROOT / "plugin" / build.SKILL).read_text().split("---", 2)[2].strip()
            self.assertEqual(expected.count(body), 1)
            self.assertIn("unsaid_route", expected)
            for source in ("startup", "resume", "clear", "compact", "fork"):
                event = json.dumps({"source": source, "hook_event_name": "SessionStart",
                                    "transcript_path": "do-not-read-or-echo"})
                p = subprocess.run(["/bin/sh", "-c", handler["command"]], cwd=project, env=env,
                                   text=True, input=event, capture_output=True, check=True)
                self.assertEqual(p.stderr, "")
                self.assertEqual(json.loads(p.stdout), {"hookSpecificOutput": {
                    "hookEventName": "SessionStart", "additionalContext": expected}})
            self.assertEqual(list(project.iterdir()), [])
            self.assertFalse((home / ".config").exists())
            (plugin / build.SKILL).write_text("partial")
            p = subprocess.run(["/bin/sh", "-c", handler["command"]], cwd=project,
                               env=env, text=True, capture_output=True)
            self.assertNotEqual(p.returncode, 0)
            self.assertEqual(p.stdout, "")
            self.assertNotIn(str(home), p.stderr)
