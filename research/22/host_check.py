#!/usr/bin/env python3
"""Offline smoke checks for the installed Unsaid launcher or local release source.

All profiles and inbox paths are synthetic and live inside temporary directories.
Output contains check identifiers and counts only.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from typing import Dict, List, Optional


ROOT = Path(__file__).resolve().parents[2]
SOURCE_RUNNER = ROOT / "plugin" / "run.py"
EXPECTED_VERSION = "0.8.0"


def target_command(executable: Optional[str]) -> List[str]:
    if executable:
        return [str(Path(executable).expanduser())]
    installed = shutil.which("unsaid")
    if installed:
        return [installed]
    return [sys.executable, "-I", "-B", str(SOURCE_RUNNER)]


def invoke(command: List[str], home: Path, inbox: Path, *args: str,
           stdin: str = "") -> subprocess.CompletedProcess[str]:
    env = {"HOME": str(home), "PATH": "/usr/bin:/bin"}
    return subprocess.run(
        [*command, "--inbox", str(inbox), *args],
        cwd=ROOT,
        env=env,
        input=stdin,
        text=True,
        capture_output=True,
        timeout=10,
        check=False,
    )


def rpc(identity: int, method: str, params: Optional[Dict] = None) -> str:
    request = {"jsonrpc": "2.0", "id": identity, "method": method}
    if params is not None:
        request["params"] = params
    return json.dumps(request, separators=(",", ":"))


def call(identity: int, stage: str, basis: str, observations: List[dict]) -> str:
    return rpc(identity, "tools/call", {"name": "unsaid_route", "arguments": {
        "stage": stage, "basis": basis, "observations": observations,
    }})


def empty_profile() -> dict:
    return {"version": 1, "channel": "session", "stages": {
        stage: {"sensitivity": "medium", "strategy": "practical",
                "ownership": {"low": "agent", "medium": "agent", "high": "user"}}
        for stage in ("intake", "execution", "delivery")
    }}


def ensure(condition: bool) -> None:
    if not condition:
        raise AssertionError


def check_missing_profile(command: List[str], root: Path) -> None:
    home, inbox = root / "home", root / "inbox"
    home.mkdir()
    result = invoke(command, home, inbox, "preferences", "show")
    ensure(result.returncode == 0)
    value = json.loads(result.stdout)
    ensure(value.get("available") is False and value.get("profile") is None)
    ensure(not Path(str(inbox) + ".preferences.json").exists())


def check_instruction_contract(command: List[str], root: Path) -> None:
    home, inbox = root / "home", root / "inbox"
    home.mkdir()
    result = invoke(command, home, inbox, "instructions")
    ensure(result.returncode == 0)
    for token in ("stage: intake|execution|delivery", "basis: given|delegated|shared|open",
                  "observations: [", "Omit job", "The host keeps pending decisions"):
        ensure(token in result.stdout)
    ensure(not Path(str(inbox) + ".preferences.json").exists())


def check_router_boundaries(command: List[str], root: Path) -> None:
    home, inbox = root / "home", root / "inbox"
    home.mkdir()
    observations = [
        {"key": "gate", "kind": "permission", "impact": "high", "solvable_by": "user",
         "question": "May the synthetic action proceed?", "dependent_action": "Continue the synthetic action"},
        {"key": "source", "kind": "fact", "impact": "medium", "solvable_by": "local",
         "question": "Check the synthetic source", "dependent_action": "Use the checked fact"},
        {"key": "choice", "kind": "preference", "impact": "low", "solvable_by": "user",
         "question": "Which sample should be shown?", "dependent_action": "Prepare a reversible sample"},
    ]
    stream = "\n".join((rpc(1, "initialize", {"protocolVersion": "2025-03-26"}),
                         call(2, "execution", "open", observations))) + "\n"
    result = invoke(command, home, inbox, "mcp", stdin=stream)
    ensure(result.returncode == 0)
    rows = [json.loads(line) for line in result.stdout.splitlines()]
    ensure(len(rows) == 2 and rows[0]["result"]["serverInfo"]["version"] == EXPECTED_VERSION)
    data = rows[1]["result"]["structuredContent"]
    ensure([item["action"] for item in data["decisions"]] ==
           ["gate_action", "check_evidence", "reversible_sample"])
    ensure(data["next"]["key"] == "gate")
    ensure([item["key"] for item in data["holds"]] == ["gate", "source"])
    ensure(data["independent_work"] == "proceed" and data["authority_granted"] is False)
    ensure(not Path(str(inbox) + ".preferences.json").exists())


def check_invalid_input_redaction(command: List[str], root: Path) -> None:
    home, inbox = root / "home", root / "inbox"
    home.mkdir()
    marker = "SYNTHETIC_PRIVATE_MARKER_1742"
    invalid = [{"key": "private", "kind": "preference", "impact": "low",
                "solvable_by": "user", "question": marker,
                "dependent_action": "Synthetic malformed test"}]
    stream = "\n".join((call(1, "intake", "given", invalid),
                         call(2, "invalid-stage", "open", []))) + "\n"
    result = invoke(command, home, inbox, "mcp", stdin=stream)
    ensure(result.returncode == 0)
    rows = [json.loads(line) for line in result.stdout.splitlines()]
    ensure(len(rows) == 2)
    ensure(rows[0]["result"]["isError"] is True)
    ensure(rows[1]["result"]["isError"] is True)
    ensure(marker not in result.stdout and marker not in result.stderr)
    ensure(not Path(str(inbox) + ".preferences.json").exists())


def check_saved_stage_profile(command: List[str], root: Path) -> None:
    home, inbox = root / "home", root / "inbox"
    home.mkdir()
    profile = empty_profile()
    profile["stages"]["delivery"]["ownership"]["low"] = "user"
    profile_path = Path(str(inbox) + ".preferences.json")
    profile_path.parent.mkdir(parents=True, exist_ok=True)
    profile_path.write_text(json.dumps(profile), encoding="utf-8")
    item = [{"key": "layout", "kind": "preference", "impact": "low",
             "solvable_by": "user", "question": "Which reversible layout?",
             "dependent_action": "Prepare the selected sample"}]
    stream = "\n".join((call(1, "intake", "open", item),
                         call(2, "delivery", "open", item))) + "\n"
    result = invoke(command, home, inbox, "mcp", stdin=stream)
    ensure(result.returncode == 0)
    rows = [json.loads(line)["result"]["structuredContent"] for line in result.stdout.splitlines()]
    ensure([row["decisions"][0]["action"] for row in rows] ==
           ["reversible_sample", "ask_focused"])
    ensure(rows[1]["effective"]["settings"]["ownership"]["low"] == "user")


CHECKS = (
    ("missing_profile_read_only", check_missing_profile),
    ("instruction_contract", check_instruction_contract),
    ("router_boundaries", check_router_boundaries),
    ("invalid_input_redaction", check_invalid_input_redaction),
    ("saved_stage_profile", check_saved_stage_profile),
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--executable", help="optional installed launcher path")
    args = parser.parse_args()
    command = target_command(args.executable)
    version = subprocess.run([*command, "--version"], cwd=ROOT,
                             env={"HOME": tempfile.gettempdir(), "PATH": "/usr/bin:/bin"},
                             text=True, capture_output=True, timeout=10, check=False)
    if version.returncode != 0 or version.stdout.strip() != EXPECTED_VERSION:
        print("FAIL release_version")
        print("Summary: 0 passed, 1 failed, 10 synthetic executions not run")
        return 1
    failures = []
    passed = 0
    for name, check in CHECKS:
        for repetition in (1, 2):
            try:
                with tempfile.TemporaryDirectory(prefix="unsaid-host-check-") as folder:
                    check(command, Path(folder))
            except Exception:
                failures.append((name, repetition))
            else:
                passed += 1
    for name, repetition in failures:
        print(f"FAIL {name} repetition {repetition}")
    if not failures:
        for name, _ in CHECKS:
            print(f"PASS {name} twice")
        print(f"PASS release_version {EXPECTED_VERSION}")
    print(f"Summary: {passed} passed, {len(failures)} failed, 10 synthetic executions")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
