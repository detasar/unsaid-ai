# Changelog

## 0.7.0 · 27 December 2026

- Added an optional [Python host adapter](docs/host.md). It can check policy and send the first eligible question in one operation. It is opt-in and has no built-in messaging client.
- Kept the default skill, AGENTS.md rule, read-only MCP interface and saved preference format unchanged. Existing users do not need to reinstall for the same interaction policy.
- Added [Study 20](research/20/), its controlled comparison and its exploratory follow-ups. The measurements separate silent work, eligible routing, final artifacts and elapsed time.
- Added a [working paper](paper/) tracing the prototype, failed interventions, measurement corrections and the current evidence. It includes a standalone LaTeX source.

## 0.6.0 · 27 December 2026

First public edition in this repository.

- The same short policy is available as a skill, an AGENTS.md block and a local plugin.
- The optional router reads human-selected stage preferences and returns one next decision. The host owns questions, replies and pending work.
- The plugin ships with local Codex and Claude Code marketplace manifests. The installed Codex package passed a live routing smoke test. Claude Code installation was verified separately from the text study.
- [Study 19](research/19/) reports the change from the earlier instruction, the cost of asking, unsuccessful review strategies, a restricted certificate experiment and a rejected contract variation.
- The release includes an offline recount, a separate SQLite check and reproducible ZIP archives.

Earlier experimental systems kept additional state and could be connected to external delivery channels. This release leaves that responsibility to the host. It does not include a background service, automatic contact or a second reviewer.
