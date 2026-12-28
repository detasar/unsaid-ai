"""Human settings, instruction rendering and local host entry points."""
import argparse
import json
import os
import sys
from pathlib import Path

from .models import IMPACTS, OWNERS, SENSITIVITIES, STRATEGIES
from .preferences import (STAGES, CHANNELS, PRESETS, preset, ProfileStore, default_profile,
                          inspect_profile, read_profile_fd, validate_profile)


def _choose(label: str, choices: tuple, current: str) -> str:
    """Ask a bounded human choice; Enter preserves the current value."""
    while True:
        print(f"{label} ({'/'.join(choices)}) [{current}]: ", end="", file=sys.stderr, flush=True)
        value = input().strip() or current
        if value in choices:
            return value
        print("Choose one of the listed values.", file=sys.stderr)


def _preferences(args: argparse.Namespace) -> int:
    """Read or explicitly save human preferences; never called by hooks or MCP."""
    operation = args.preferences_op
    if operation == "show":
        print(json.dumps(inspect_profile(args.inbox), sort_keys=True))
        return 0
    interactive = sys.stdin.isatty() and sys.stderr.isatty()
    if operation not in ("set", "first-use") and not interactive:
        raise ValueError("setup/edit require a human terminal. Use set --file PATH --confirm")
    with ProfileStore(args.inbox, create=True) as store:
        original = store.read()
        if operation in ("setup", "first-use") and original is not None:
            print("Preferences already exist. Use preferences edit to change them.", file=sys.stderr)
            return 0
        if operation == "edit" and original is None:
            raise ValueError("no saved profile. Use preferences setup")
        value = validate_profile(original) if original is not None else default_profile()
        if operation == "first-use":
            if not args.confirm:
                raise ValueError("a personal selection is required")
            value = preset(args.preset)
        elif operation == "set":
            source = Path(args.file).expanduser()
            with ProfileStore(source) as source_store:
                if source_store.fd is None:
                    raise ValueError("profile input directory unavailable")
                fd = os.open(source.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK,
                             dir_fd=source_store.fd)
                try:
                    value = read_profile_fd(fd)
                finally:
                    os.close(fd)
        else:
            print("Low includes minor gaps. Medium covers meaningful decisions and high covers critical ones. "
                  "Practical checks the brief and named factual sources. Detailed adds local context. Research adds authorized external sources. Other channels need a host relay. "
                  "Ownership controls delegated choices, never permission for irreversible action.", file=sys.stderr)
            print("Balanced: medium/practical at intake and delivery, high/detailed during work. "
                  "Quiet: high/practical throughout. Sensitive: low/research throughout. "
                  "Presets use the session. Customize for other choices.", file=sys.stderr)
            mode = _choose("Human preferences", ("defaults", *PRESETS, "customize", "later"),
                           "customize" if operation == "edit" else "defaults")
            if mode == "later":
                return 0
            if mode in PRESETS:
                value = preset(mode)
            elif mode == "defaults":
                value = default_profile()
            else:
                for stage in STAGES:
                    fields = value["stages"][stage]
                    mode = _choose(stage, ("keep", "customize"), "keep")
                    if mode == "keep":
                        continue
                    fields["sensitivity"] = _choose("Sensitivity", SENSITIVITIES, fields["sensitivity"])
                    fields["strategy"] = _choose("Strategy", tuple(STRATEGIES), fields["strategy"])
                    for impact in IMPACTS:
                        fields["ownership"][impact] = _choose(impact + " impact owner", OWNERS,
                                                              fields["ownership"][impact])
                value["channel"] = _choose("Preferred channel", CHANNELS, value["channel"])
        print(json.dumps(value, sort_keys=True), file=sys.stderr)
        confirmed = operation in ("set", "first-use") and args.confirm
        if not confirmed:
            if not interactive:
                raise ValueError("saving requires explicit --confirm from the human")
            confirmed = _choose("Save these preferences?", ("no", "yes"), "no") == "yes"
        if not confirmed:
            return 0
        store.save(value, original)
        print(json.dumps({"saved": True, "profile": value}, sort_keys=True))
    return 0


def instructions() -> str:
    """Use one policy source for the host event and the manual rule."""
    from .route import signature
    skill = Path(__file__).resolve().parents[1] / "skills" / "unsaid" / "SKILL.md"
    front, _, body = skill.read_text(encoding="utf-8").split("---", 2)
    if front or not body.strip():
        raise ValueError("Invalid skill")
    return body.strip() + "\n" + signature()


def main():
    parser = argparse.ArgumentParser(prog="unsaid")
    parser.add_argument("--inbox", type=Path, default=Path.home() / ".config" / "unsaid" / "inbox",
                        help="Settings live beside this file. The router never opens the inbox.")
    from . import __version__
    parser.add_argument("--version", action="version", version=__version__)
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("instructions", help="Print the policy with the optional router call shape")
    sub.add_parser("session-start", help="Supply the bundled policy to a host startup hook")
    codex = sub.add_parser("codex", help="Manage the standing rule and local server for Codex")
    codex.add_argument("operation", choices=("install", "check", "remove"))
    sub.add_parser("mcp", help="Start the local read-only stdio server")
    options = sub.add_parser("preferences").add_subparsers(dest="preferences_op", required=True)
    for name in ("show", "setup", "edit"):
        options.add_parser(name)
    first = options.add_parser("first-use", help="Save a chosen preset only if no profile exists")
    first.add_argument("preset", choices=tuple(PRESETS))
    first.add_argument("--confirm", action="store_true", required=True)
    put = options.add_parser("set")
    put.add_argument("--file", required=True)
    put.add_argument("--confirm", action="store_true")
    args = parser.parse_args()
    try:
        if args.cmd is None:
            args.preferences_op = "show" if inspect_profile(args.inbox)["available"] else "setup"
            return _preferences(args)
        if args.cmd in ("instructions", "session-start"):
            try:
                policy = instructions()
            except (OSError, ValueError):
                print("Unsaid policy unavailable. Check the installed package.", file=sys.stderr)
                return 1
            if args.cmd == "session-start":
                # Never open transcripts or forward the host payload. This event only adds context.
                print(json.dumps({"hookSpecificOutput": {
                    "hookEventName": "SessionStart", "additionalContext": policy}}))
            else:
                print(policy)
            return 0
        if args.cmd == "codex":
            from .codex import manage
            return manage(args.operation)
        if args.cmd == "mcp":
            from .server import serve
            serve(args.inbox)
            return 0
        return _preferences(args)
    except (ValueError, OSError, EOFError, RecursionError):
        print("Cannot use these settings. Check the profile, input and permissions.", file=sys.stderr)
        return 1
