# Unsaid

The skill looks for a missing decision that would change the work. Its optional local router, `unsaid_route`, checks which action a saved profile calls for. Your host reads the sources, asks the question and completes the task.

## Run from this folder

Use Python 3.9 or newer on macOS or Linux. There are no Python package dependencies.

```sh
python3 -I -B run.py preferences setup
python3 -I -B run.py preferences show
python3 -I -B run.py preferences edit
```

Setup is optional and interactive. The default is medium sensitivity at each stage, practical evidence checks and in-session replies. The profile lives at `~/.config/unsaid/inbox.preferences.json`. Setup preserves existing choices. Editing applies only after confirmation. To try a separate profile, insert `--inbox /absolute/directory/inbox` before the subcommand, and give the server the same argument.

## Connect a host

Load `skills/unsaid/SKILL.md` and register `python3 -I -B /absolute/path/to/run.py mcp` as a local stdio server. Hosts with plugin support can load the included manifests. For an instruction-only host, use the body of the skill. Run `python3 -I -B run.py instructions` for the body with a compact tool signature.

Use a clean session. Ask for a usage report for two teams in a single studio, one there from 9 to 10 and the other from 9:30 to 11. If the distinction is unresolved, look for one question about overlapping time. Ask for studio occupancy and expect 120 minutes. Try again with that decision supplied up front. The assistant should proceed quietly.

The router evaluates up to three observations in dependency order. It returns advice and never grants permission, sends messages, reads the project or runs a second model. Keep external delivery off unless your host has an authorized, verified relay. Keep pending decisions in the host. Use a single installation per session.

[Installation, examples and evidence](https://github.com/detasar/unsaid-ai) · MIT license
