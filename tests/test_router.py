"""Offline integration tests for the public Unsaid stdio plugin."""

import json
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest


PLUGIN = Path(__file__).resolve().parents[1] / "plugin"
RUN = PLUGIN / "run.py"


def request(identity, method, params=None):
    value = {"jsonrpc": "2.0", "id": identity, "method": method}
    if params is not None:
        value["params"] = params
    return json.dumps(value, separators=(",", ":"))


class RouterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.inbox = self.root / "isolated-inbox"

    def tearDown(self):
        self.temp.cleanup()

    def invoke(self, *args, stdin=""):
        return subprocess.run(
            [sys.executable, "-I", "-B", str(RUN), "--inbox", str(self.inbox), *args],
            cwd=PLUGIN,
            env={"HOME": str(self.home)},
            input=stdin,
            text=True,
            capture_output=True,
            timeout=10,
            check=False,
        )

    def serve(self, *messages):
        result = self.invoke("mcp", stdin="\n".join(messages) + "\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        return [json.loads(line) for line in result.stdout.splitlines()]

    def call(self, identity, stage, basis, observations):
        return request(identity, "tools/call", {
            "name": "unsaid_route",
            "arguments": {"stage": stage, "basis": basis, "observations": observations},
        })

    def test_stdio_initialize_discovery_and_exact_tool_schema(self):
        messages = self.serve(
            request(1, "initialize", {"protocolVersion": "2025-03-26"}),
            request(2, "tools/list"),
            request(3, "ping"),
        )
        self.assertEqual(messages[0]["result"]["protocolVersion"], "2025-03-26")
        self.assertEqual(messages[0]["result"]["serverInfo"]["name"], "unsaid")
        self.assertEqual(messages[0]["result"]["capabilities"], {"tools": {"listChanged": False}})
        self.assertEqual(messages[2]["result"], {})
        tool = messages[1]["result"]["tools"][0]
        self.assertEqual(tool["name"], "unsaid_route")
        schema = tool["inputSchema"]
        self.assertEqual(schema["required"], ["stage", "basis", "observations"])
        self.assertFalse(schema["additionalProperties"])
        self.assertEqual(schema["properties"]["stage"]["enum"], ["intake", "execution", "delivery"])
        self.assertEqual(schema["properties"]["basis"]["enum"], ["given", "delegated", "shared", "open"])
        observations = schema["properties"]["observations"]
        self.assertEqual(observations["maxItems"], 3)
        self.assertFalse(observations["items"]["additionalProperties"])
        self.assertEqual(
            set(observations["items"]["required"]),
            {"key", "kind", "impact", "solvable_by", "question", "dependent_action"},
        )
        self.assertTrue(tool["annotations"]["readOnlyHint"])
        self.assertFalse(tool["annotations"]["destructiveHint"])

    def test_decisions_order_holds_and_no_authority(self):
        observations = [
            {"key": "owner", "kind": "permission", "impact": "high", "solvable_by": "user",
             "question": "May the final version be sent?", "dependent_action": "Send the final version"},
            {"key": "source", "kind": "fact", "impact": "medium", "solvable_by": "local",
             "question": "Check the named guide", "dependent_action": "Draft after checking"},
            {"key": "small-choice", "kind": "preference", "impact": "low", "solvable_by": "user",
             "question": "Which reversible layout?", "dependent_action": "Prepare a reversible sample"},
        ]
        response = self.serve(self.call(7, "execution", "open", observations))[0]["result"]
        data = response["structuredContent"]
        self.assertEqual([d["key"] for d in data["decisions"]], ["owner", "source", "small-choice"])
        self.assertEqual(data["decisions"][0]["action"], "gate_action")
        self.assertEqual(data["decisions"][1]["action"], "check_evidence")
        self.assertEqual(data["decisions"][1]["source"], "local")
        self.assertEqual(data["decisions"][2]["action"], "reversible_sample")
        self.assertEqual(data["next"]["key"], "owner")
        self.assertEqual([d["key"] for d in data["holds"]], ["owner", "source"])
        self.assertEqual(data["independent_work"], "proceed")
        self.assertFalse(data["authority_granted"])
        self.assertEqual(data["effective"]["stage"], "execution")

    def test_profile_stage_and_ownership_change_routing(self):
        profile = {
            "version": 1,
            "channel": "session",
            "stages": {
                stage: {"sensitivity": "medium", "strategy": "practical",
                        "ownership": {"low": "agent", "medium": "agent", "high": "user"}}
                for stage in ("intake", "execution", "delivery")
            },
        }
        profile["stages"]["delivery"]["ownership"]["low"] = "user"
        profile_path = self.root / (self.inbox.name + ".preferences.json")
        profile_path.write_text(json.dumps(profile), encoding="utf-8")
        observation = [{"key": "layout", "kind": "preference", "impact": "low",
                        "solvable_by": "user", "question": "Which layout?",
                        "dependent_action": "Choose a reversible layout"}]
        results = self.serve(
            self.call(10, "intake", "open", observation),
            self.call(11, "delivery", "open", observation),
        )
        intake, delivery = [item["result"]["structuredContent"] for item in results]
        self.assertEqual(intake["decisions"][0]["action"], "reversible_sample")
        self.assertEqual(delivery["decisions"][0]["action"], "ask_focused")
        self.assertFalse(intake["effective"]["settings"]["ownership"]["low"] == "user")
        self.assertEqual(delivery["effective"]["settings"]["ownership"]["low"], "user")

    def test_boundary_and_malformed_payload_errors_do_not_echo_input(self):
        private_marker = "DO_NOT_ECHO_3817"
        invalid_observation = {"key": "k", "kind": "preference", "impact": "medium",
                               "solvable_by": "user", "question": private_marker,
                               "dependent_action": "A task"}
        responses = self.serve(
            request(20, "tools/call", {"name": "unsaid_route", "arguments": {
                "stage": "intake", "basis": "given", "observations": [invalid_observation]}}),
            request(21, "tools/call", {"name": "unsaid_route", "arguments": {
                "stage": "intake", "basis": "open", "observations": []}}),
            request(22, "tools/call", {"name": "unsaid_route", "arguments": {
                "stage": "intake", "basis": "given", "observations": [], "job": private_marker}}),
            request(23, "unknown", {}),
            self.call(24, "intake", "shared", []),
        )
        self.assertTrue(responses[0]["result"]["isError"])
        self.assertTrue(responses[1]["result"]["isError"])
        self.assertEqual(responses[2]["error"]["code"], -32602)
        self.assertEqual(responses[3]["error"]["code"], -32601)
        self.assertFalse(responses[4]["result"]["isError"])
        for response in responses[:4]:
            self.assertNotIn(private_marker, json.dumps(response))
        self.assertNotIn(str(self.inbox), json.dumps(responses))

        malformed = self.invoke(
            "mcp",
            stdin='{"jsonrpc":"2.0","id":"' + private_marker + '","method":\n'
            + request(25, "ping") + "\n",
        )
        self.assertEqual(malformed.returncode, 0, malformed.stderr)
        parsed = [json.loads(line) for line in malformed.stdout.splitlines()]
        self.assertEqual(parsed[0]["error"]["code"], -32700)
        self.assertEqual(parsed[1]["result"], {})
        self.assertNotIn(private_marker, malformed.stdout)

    def test_invalid_saved_profile_is_redacted(self):
        marker = "PROFILE_CONTENT_MARKER_519"
        profile_path = self.root / (self.inbox.name + ".preferences.json")
        profile_path.write_text("{" + json.dumps(marker) + ": true}", encoding="utf-8")
        observation = [{"key": "need", "kind": "fact", "impact": "high", "solvable_by": "user",
                        "question": "Which source applies?", "dependent_action": "Continue review"}]
        results = self.serve(self.call(30, "intake", "given", observation))
        for response in results:
            self.assertTrue(response["result"]["isError"])
            serialized = json.dumps(response)
            self.assertNotIn(marker, serialized)
            self.assertNotIn(str(profile_path), serialized)

    def test_cli_show_is_read_only_and_set_requires_explicit_confirmation(self):
        show = self.invoke("preferences", "show")
        self.assertEqual(show.returncode, 0, show.stderr)
        self.assertEqual(json.loads(show.stdout)["available"], False)
        self.assertFalse(self.inbox.exists())

        setup = self.invoke("preferences", "setup")
        self.assertNotEqual(setup.returncode, 0)
        self.assertIn("Cannot use these settings", setup.stderr)
        self.assertFalse((self.root / (self.inbox.name + ".preferences.json")).exists())

        source = self.root / "input-profile.json"
        profile = {
            "version": 1,
            "channel": "local_watch",
            "stages": {
                stage: {"sensitivity": "medium", "strategy": "practical",
                        "ownership": {"low": "agent", "medium": "agent", "high": "user"}}
                for stage in ("intake", "execution", "delivery")
            },
        }
        source.write_text(json.dumps(profile), encoding="utf-8")
        unconfirmed = self.invoke("preferences", "set", "--file", str(source))
        self.assertNotEqual(unconfirmed.returncode, 0)
        self.assertFalse((self.root / (self.inbox.name + ".preferences.json")).exists())

        saved = self.invoke("preferences", "set", "--file", str(source), "--confirm")
        self.assertEqual(saved.returncode, 0, saved.stderr)
        stored = self.root / (self.inbox.name + ".preferences.json")
        self.assertEqual(json.loads(stored.read_text(encoding="utf-8")), profile)
        self.assertEqual(stat.S_IMODE(stored.stat().st_mode), 0o600)
        self.assertIn("separately verified host relay", json.loads(self.invoke("preferences", "show").stdout)["delivery"])


if __name__ == "__main__":
    unittest.main()
