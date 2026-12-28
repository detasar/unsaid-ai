"""Explicit human setup for persistent Codex instructions. Never called by a hook or MCP."""
import fcntl
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile

from .cli import instructions

ROOT = Path(__file__).resolve().parents[1]
ARGS = ["-I", "-B", str(ROOT / "run.py"), "mcp"]
START = b"<!-- UNSAID:START -->"
END = b"<!-- UNSAID:END -->"
MAX_BYTES = 1024 * 1024


class Conflict(Exception):
    """An actionable error without sensitive file contents."""


def _read(path):
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    except FileNotFoundError:
        return None
    with os.fdopen(fd, "rb") as f:
        meta = os.fstat(fd)
        if not stat.S_ISREG(meta.st_mode) or meta.st_nlink != 1 or meta.st_uid != os.getuid():
            raise Conflict("Use a regular, user-owned instruction file.")
        raw = f.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES or b"\0" in raw:
            raise Conflict("Check the size and format of the instruction file.")
        raw.decode("utf-8")
        return raw


def _replace(path, original, updated):
    """Change only a still-current file. Never follow a symlink or truncate in place."""
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        try:
            if updated is not None:
                if original is not None:
                    shutil.copystat(path, tmp, follow_symlinks=False)
                f.write(updated)
                f.flush()
                os.fsync(f.fileno())
            if _read(path) != original:
                raise Conflict("Your instructions changed during setup. Inspect them before retrying.")
            if updated is None:
                path.unlink()
            elif original is None:
                os.link(tmp, path)
            else:
                os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)


def _codex(*args):
    # stdout can contain unrelated settings or prompt context. Never print it.
    # A repository-level rule must never pass a user-scope test.
    with tempfile.TemporaryDirectory() as work:
        (Path(work) / ".git").mkdir()
        run = subprocess.run(["codex", "--no-daemon", *args], stdin=subprocess.DEVNULL,
                             capture_output=True, timeout=45, cwd=work)
    if run.returncode:
        raise Conflict("Codex could not complete the local check. Check the CLI and its configuration.")
    return run.stdout


def _server():
    rows = json.loads(_codex("mcp", "list", "--json"))
    if not isinstance(rows, list) or not all(isinstance(x, dict) and "name" in x for x in rows):
        raise Conflict("Unsupported Codex server inventory.")
    found = [x for x in rows if x["name"] == "unsaid"]
    if len(found) > 1:
        raise Conflict("Several Unsaid servers are configured. Keep one installation.")
    if not found:
        return None
    row = json.loads(_codex("mcp", "get", "unsaid", "--json"))
    if not isinstance(row, dict) or row.get("name") != "unsaid":
        raise Conflict("Unexpected Unsaid server registration.")
    return row


def _ours(server):
    transport = server.get("transport", {})
    return (server.get("enabled") and transport.get("type") == "stdio"
            and transport.get("command") == sys.executable and transport.get("args") == ARGS
            and not any(transport.get(k) for k in ("env", "env_vars", "cwd"))
            and not any(server.get(k) is not None for k in
                        ("enabled_tools", "disabled_tools", "startup_timeout_sec", "tool_timeout_sec")))


def _probe():
    # Only execute this package's fixed command. Never run a command taken from external settings.
    payload = b'{"jsonrpc":"2.0","id":1,"method":"tools/list"}\n'
    result = subprocess.run([sys.executable, *ARGS], input=payload, capture_output=True, timeout=10)
    if result.returncode:
        raise Conflict("The local Unsaid server failed to start.")
    tools = json.loads(result.stdout).get("result", {}).get("tools", [])
    if not any(t.get("name") == "unsaid_route" for t in tools):
        raise Conflict("Unsaid did not advertise its decision tool.")


def _check(home, policy):
    raw = _read(home / "AGENTS.md") or b""
    if not any(_block(policy, flag) in raw for flag in [True, False]):
        raise Conflict("No matching user-scope installation. This check is for codex install only.")
    if (_read(home / "AGENTS.override.md") or b"").strip():
        raise Conflict("A user-scope override can mask the installed rule.")
    packets = json.loads(_codex("debug", "prompt-input", "--disable", "hooks",
                                "Prepare a handover for the volunteers."))
    body = policy.rsplit("\n", 1)[0]
    texts = [p.get("text", "") for item in packets for p in item.get("content", [])]
    if sum(t.count(body) for t in texts) != 1 or sum(t.count(policy) for t in texts) != 1:
        raise Conflict("Expected one full standing rule. Check overrides, duplicate rules and instruction limits.")
    server = _server()
    if not server or not _ours(server):
        raise Conflict("The managed server is missing, disabled or changed.")
    _probe()
    print("One full standing rule in a clean Codex startup preview. The local decision tool is ready.")


def _block(policy, created):
    # Distinguish our own block from a manually maintained portable instruction.
    label = b"created" if created else b"appended"
    return ((b"" if created else b"\n\n") + START + b"\n<!-- Managed by Unsaid: " +
            label + b" -->\n" + policy.encode("utf-8") + b"\n" + END + b"\n")


def _change(home, op, policy):
    path = home / "AGENTS.md"
    if op == "install" and (_read(home / "AGENTS.override.md") or b"").strip():
        raise Conflict("A global override is active. Use a manual rule in the active file.")
    original = _read(path)
    raw = original or b""
    block = next((b for b in (_block(policy, True), _block(policy, False)) if b in raw), None)
    if raw.count(START) != int(bool(block)) or raw.count(END) != int(bool(block)):
        raise Conflict("Existing or edited Unsaid instructions found. Preserve them and use codex check.")
    server = _server()
    if server and (not block or not _ours(server)):
        raise Conflict("Another installation or edited server exists. Keep one Unsaid integration.")
    if op == "remove":
        if block:
            restored = raw.replace(block, b"", 1)
            if not restored and block == _block(policy, True):
                restored = None
            _replace(path, original, restored)
            if server:
                try:
                    _codex("mcp", "remove", "unsaid")
                except BaseException:
                    _replace(path, restored, original)
                    raise
        print("No managed Unsaid installation remains. Preferences are unchanged.")
        return
    updated = raw + _block(policy, original is None)
    if not block:
        _replace(path, original, updated)
    added = False
    try:
        if not server:
            _codex("mcp", "add", "unsaid", "--", sys.executable, *ARGS)
            added = True
        _check(home, policy)
    except BaseException:
        try:
            if added and _ours(_server() or {}):
                _codex("mcp", "remove", "unsaid")
        finally:
            if not block:
                _replace(path, updated, original)
        raise
    print("Keep this package in place. Start a fresh Codex session.")


def manage(op):
    try:
        policy = instructions()
        home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
        if op == "check":
            _check(home, policy)
        else:
            if not home.is_absolute() or home.is_symlink():
                raise Conflict("Choose an absolute, non-symlink Codex home.")
            if (home / "config.toml").is_symlink():
                raise Conflict("Manage your linked Codex configuration manually.")
            home.mkdir(mode=0o700, exist_ok=True)
            fd = os.open(home, os.O_DIRECTORY | os.O_NOFOLLOW)
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                _change(home, op, policy)
            finally:
                os.close(fd)
        return 0
    except Conflict as exc:
        print(str(exc), file=sys.stderr)
    except (OSError, ValueError, TypeError, AttributeError, subprocess.SubprocessError):
        print("Cannot verify Unsaid. Check Codex, file permissions and the local configuration.", file=sys.stderr)
    return 1
