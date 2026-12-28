# Unsaid

The skill looks for a missing decision that would change the work. Its optional local router, `unsaid_route`, checks which action a saved profile calls for. Your host reads the sources, asks the question and completes the task.

## Start in every local Codex session

For the standing installation, extract this package in a permanent folder and run the following command there with Python 3.9+ on macOS or Linux. You need the Codex CLI on your path.

```sh
python3 -IB run.py codex install
```

This appends one managed section to the user-level Codex instructions and registers this folder’s local router. It verifies a fresh startup preview with hooks disabled and probes the tool. Reopen Codex. Use `python3 -IB run.py codex check` to verify again or `python3 -IB run.py codex remove` before moving or deleting this folder. Both leave saved preferences intact.

For a manual marketplace installation instead, review the packaged **SessionStart** command in Codex and trust it if appropriate. The hook supplies the same instructions to supporting hosts without writing to your project or reading the transcript. When disabled or untrusted, the hook cannot supply the rule. Use only one installation path. Loading instructions does not guarantee that a model will follow them.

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

## For host developers

The optional Python module `unsaid.session` accepts a trusted in-session callback. It is not registered by the MCP server. The host must authenticate the requester, retain pending state, match each reply to the correct decision revision and enforce permissions. Keep the default server if the host cannot do this. Read the [integration guide](https://github.com/detasar/unsaid-ai/blob/v0.9.0/docs/host.md) before using the adapter.

## First use

Run `python3 -I -B run.py` in a terminal. If there is no saved profile, choose a preset or customize. On later launches the command displays your choices. MCP startup advertises optional setup only when needed. A client may ignore this hint. You can also run `preferences first-use balanced --confirm` after selecting that preset. This cannot replace an existing profile.

Balanced asks from medium importance at intake and delivery and high during execution, with more detailed checks during work. Quiet uses high and practical throughout. Sensitive uses low and research throughout. Research still requires authorized sources. Profiles only affect clients using this plugin.

For developers, `unsaid.choice` checks decisions with finite allowed values. `unsaid.workflow` connects a trusted callback to local revision tracking. These are explicit host integrations. The stdio server does not send messages or collect responses. No provider credentials are included.
