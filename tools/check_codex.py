"""Optional offline Codex startup check using isolated homes and loopback only.

Requires Python 3.9+ and a local Codex CLI. No user settings, credentials, or
external inference requests are used. Only pass --reviewed-hook after reviewing
the hook and host environment. This opts into per-process hook trust in the
disposable marketplace test. It never grants persistent trust.
"""
from __future__ import annotations

import http.server
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import build  # noqa: E402

PROMPT, ANSWER = "Prepare a brief handover note.", "Ready."


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for child in value.values():
            yield from strings(child)
    elif isinstance(value, list):
        for child in value:
            yield from strings(child)


class Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *_args):
        pass

    def do_POST(self):
        if self.path != "/v1/responses":
            self.send_error(404)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 1_000_000:
                self.send_error(413)
                return
            request = json.loads(self.rfile.read(size))
            if not isinstance(request, dict) or request.get("stream") is not True:
                self.send_error(400)
                return
            self.server.requests.append(request)
        except (ValueError, TypeError, json.JSONDecodeError):
            self.send_error(400)
            return
        mid, rid = "msg_local", "resp_local"
        message = {"id": mid, "type": "message", "status": "completed", "role": "assistant",
                   "content": [{"type": "output_text", "text": ANSWER, "annotations": []}]}
        final = {"id": rid, "object": "response", "status": "completed",
                 "model": "unsaid-local-check", "output": [message]}
        events = [
            {"type": "response.created", "response": dict(final, status="in_progress", output=[])},
            {"type": "response.output_item.added", "output_index": 0,
             "item": {"id": mid, "type": "message", "status": "in_progress", "role": "assistant", "content": []}},
            {"type": "response.content_part.added", "item_id": mid, "output_index": 0, "content_index": 0,
             "part": {"type": "output_text", "text": ""}},
            {"type": "response.output_text.delta", "item_id": mid, "output_index": 0,
             "content_index": 0, "delta": ANSWER},
            {"type": "response.output_text.done", "item_id": mid, "output_index": 0,
             "content_index": 0, "text": ANSWER},
            {"type": "response.content_part.done", "item_id": mid, "output_index": 0, "content_index": 0,
             "part": {"type": "output_text", "text": ANSWER, "annotations": []}},
            {"type": "response.output_item.done", "output_index": 0, "item": message},
            {"type": "response.completed", "response": final},
        ]
        body = "".join("event: {}\ndata: {}\n\n".format(
            event["type"], json.dumps(event, separators=(",", ":"))) for event in events).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class Server(http.server.ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self):
        super().__init__(("127.0.0.1", 0), Handler)
        self.requests = []


def env_for(root):
    return {"PATH": os.environ.get("PATH", ""), "HOME": str(root / "home"),
            "CODEX_HOME": str(root / "home" / ".codex"), "TMPDIR": str(root / "tmp"),
            "XDG_CONFIG_HOME": str(root / "home" / ".config"),
            "XDG_CACHE_HOME": str(root / "home" / ".cache"),
            "XDG_DATA_HOME": str(root / "home" / ".local" / "share"),
            "LANG": "en_US.UTF-8", "LC_ALL": "en_US.UTF-8", "CODEX_CLI_DISABLE_AUTO_UPDATE": "1"}


def run(command, root, env, timeout=90):
    result = subprocess.run(command, cwd=root, env=env, stdin=subprocess.DEVNULL,
                            capture_output=True, text=True, timeout=timeout)
    if result.returncode:
        action = " ".join(Path(arg).name if "/" in arg else arg for arg in command[:4])
        raise RuntimeError("Local Codex step failed: {} ({})".format(action, result.returncode))
    return result.stdout


def package_into(root):
    package = root / "package"
    package.mkdir()
    data = build.archive(ROOT, build.INVENTORY["unsaid-plugin.zip"])
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        if archive.testzip() is not None:
            raise ValueError("Broken plugin archive")
        archive.extractall(package)
    return package


def provider(env, url):
    Path(env["CODEX_HOME"], "config.toml").write_text(
        'model = "unsaid-local-check"\nmodel_provider = "unsaid_local_check"\n'
        'approval_policy = "never"\nsandbox_mode = "read-only"\n'
        '[model_providers.unsaid_local_check]\nname = "Local test"\n'
        'base_url = "{}"\nwire_api = "responses"\nrequires_openai_auth = false\n'
        'request_max_retries = 0\nstream_max_retries = 0\n'.format(url))


def session(codex, work, env, hooks):
    command = [codex, "--no-daemon", "exec", "--strict-config", "--ephemeral", "--json",
               "--sandbox", "read-only", "--skip-git-repo-check",
               "--disable", "shell_tool",
               "--enable" if hooks else "--disable", "hooks", "-C", str(work), PROMPT]
    if hooks:
        # This test is for a reviewed source tree in a disposable home, never for end users.
        if Path(env["CODEX_HOME"]) != work.parent / "plugin-home" / "home" / ".codex":
            raise AssertionError("Expected the disposable marketplace home")
        command.insert(3, "--dangerously-bypass-hook-trust")
    return run(command, work, env)


def one_request(server, before, policy, output, *, expected):
    requests = server.requests[before:]
    if len(requests) != 1:
        raise AssertionError("Expected exactly one loopback model request")
    visible = "\n".join(strings(requests[0]["input"]))
    count = visible.count(policy)
    if count != expected:
        raise AssertionError("Expected {} exact policy copies in model request, received {}".format(expected, count))
    if ANSWER not in output:
        raise AssertionError("Fake local model response did not finish the turn")


def main():
    if os.name != "posix":
        raise SystemExit("This optional test supports POSIX systems only.")
    codex, python = shutil.which("codex"), shutil.which("python3")
    if not codex or not python:
        raise SystemExit("Install Codex CLI and Python 3 first.")
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")

    with tempfile.TemporaryDirectory(prefix="unsaid-codex-check-") as tmp:
        root = Path(tmp).resolve()
        for name in ("home", "tmp", "managed-1", "managed-2", "removed", "plugin-1", "plugin-off"):
            (root / name).mkdir()
        plugin = package_into(root)
        base_env = env_for(root)
        policy = run([python, "-I", "-B", str(plugin / "run.py"), "instructions"], root,
                     base_env).strip()
        if not policy or "unsaid_route" not in policy:
            raise AssertionError("Packaged policy or router signature is missing")

        server = Server()
        worker = threading.Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            # Case one uses the package's explicit, verified user-scope installer.
            managed_root = root / "managed-home"
            (managed_root / "home" / ".codex").mkdir(parents=True)
            (managed_root / "home" / ".config").mkdir()
            (managed_root / "tmp").mkdir()
            managed_env = env_for(managed_root)
            base_url = "http://127.0.0.1:{}/v1".format(server.server_address[1])
            provider(managed_env, base_url)
            provider_lines = Path(managed_env["CODEX_HOME"], "config.toml").read_text().splitlines()
            run([python, "-I", "-B", str(plugin / "run.py"), "codex", "install"], root, managed_env)
            config = Path(managed_env["CODEX_HOME"], "config.toml").read_text().splitlines()
            if not all(line in config for line in provider_lines):
                raise AssertionError("Install changed the isolated model provider")
            agents = Path(managed_env["CODEX_HOME"], "AGENTS.md")
            if not agents.is_file() or agents.read_text().count(policy) != 1:
                raise AssertionError("Install did not add one full global rule")
            for work in (root / "managed-1", root / "managed-2"):
                before = len(server.requests)
                output = session(codex, work, managed_env, hooks=False)
                one_request(server, before, policy, output, expected=1)
            run([python, "-I", "-B", str(plugin / "run.py"), "codex", "remove"], root, managed_env)
            if agents.exists():
                raise AssertionError("Remove left the managed rule in place")
            before = len(server.requests)
            output = session(codex, root / "removed", managed_env, hooks=False)
            one_request(server, before, policy, output, expected=0)

            if "--reviewed-hook" not in sys.argv:
                print("PASS  Two fresh standing sessions and the removal control.")
                return

            # Case two tests the plugin-bundled SessionStart hook in a separate home.
            plugin_home = root / "plugin-home"
            (plugin_home / "home" / ".codex").mkdir(parents=True)
            (plugin_home / "tmp").mkdir()
            plugin_env = env_for(plugin_home)
            provider(plugin_env, base_url)
            market = plugin_home / "marketplace"
            (market / ".agents" / "plugins").mkdir(parents=True)
            shutil.copytree(plugin, market / "plugin")
            (market / ".agents" / "plugins" / "marketplace.json").write_text(json.dumps({
                "name": "unsaid-local-check",
                "plugins": [{"name": "unsaid", "source": {"source": "local", "path": "./plugin"}}],
            }) + "\n")
            run([codex, "--no-daemon", "plugin", "marketplace", "add", str(market)], root, plugin_env)
            run([codex, "--no-daemon", "plugin", "add", "unsaid@unsaid-local-check"], root, plugin_env)
            listing = json.loads(run([codex, "--no-daemon", "plugin", "list", "--json"], root, plugin_env))
            installed = listing.get("installed", []) if isinstance(listing, dict) else []
            if not any(item.get("name") == "unsaid" and item.get("enabled") for item in installed):
                raise AssertionError("The synthetic plugin is not enabled in its isolated home")
            before = len(server.requests)
            output = session(codex, root / "plugin-1", plugin_env, hooks=True)
            one_request(server, before, policy, output, expected=1)
            before = len(server.requests)
            output = session(codex, root / "plugin-off", plugin_env, hooks=False)
            one_request(server, before, policy, output, expected=0)
        finally:
            server.shutdown()
            server.server_close()
            worker.join(timeout=3)

    print("PASS  Managed install: two fresh sessions each sent one full policy copy.")
    print("PASS  Managed remove: the next session omitted the policy.")
    print("PASS  Plugin SessionStart hook: enabled and disabled controls behaved as expected.")
    print("PASS  All requests used a local canned response without credentials.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, json.JSONDecodeError) as exc:
        detail = str(exc) if isinstance(exc, RuntimeError) else type(exc).__name__
        print("FAIL  {}".format(detail), file=sys.stderr)
        raise SystemExit(1)
