# Changelog

## First use · 2 January 2027

- Added a complete chat example and a check for both asking and staying quiet. [Try it](README.md#try-it) without installing anything.
- Separated [ZIP and Git setup](docs/install.md), explained the optional preference profile and clarified how to verify and remove the local Codex installation. The release files and policy are unchanged.

## Documentation · 1 January 2027

- Added [setup and integration guides](docs/), a [research overview](research/) and an [index of working papers](paper/).
- Summarized [Study 105 and its follow-ups](research/105/), including the limitations of scripted answers. The v0.9.0 downloads, decision policy and historical scores are unchanged.

## 0.9.0 · 29 December 2026

- Added a standing Codex installation with setup, verification and removal commands. The manual marketplace plugin can now supply the full decision policy at session start after hook review. Use one path per host.
- Added [first-request acceptance tests](research/104/), package regression checks and [upgrade instructions](docs/install.md#upgrade-and-removal). Kept the v0.8.0 skill, portable rule, preference schema and router behavior.

## Study 103 · Research closeout · 28 December 2026

- Added the [working paper](research/103/Unsaid-Final-Review.pdf), [history](research/103/HISTORY.md), [offline viewer](research/103/Unsaid-Explorer.html) and [paired comparison](research/103/). The challenger passed 33 of 48 primary pairs against 39 for v0.8.0. The skill, portable rule, plugin, downloads and saved settings are unchanged.

## Study 24 · 28 December 2026

- Added the [decision ownership study](research/24/), the [interdisciplinary review](research/24/TRANSFER.md), and [all 100 adaptive proposals](research/24/ROUNDS.md). The method compares user-held, delegated and already settled choices in English and Turkish.
- Recorded [review corrections](research/24/AUDIT.md), [an independent recount](research/24/crosscheck.py), [model results](research/24/RESULTS.md) and an expanded [working paper](paper/). The candidate missed consequential decisions on informal requests. The runtime, saved settings and published v0.8.0 packages are unchanged.

## Study 23 · 28 December 2026

- Added the [three-stage experiment](research/23/) with 100 adaptive rounds, an amended paired comparison, a JSON import test and controlled reply histories. The study records a scheduling correction and withdrawal of a faulty test bank. The separated policy did not meet adoption criteria. Version 0.8.0, its downloads and saved preferences remain unchanged.
- Updated the [working paper](paper/) and added a [separate offline recount](research/23/crosscheck.py) and [usage audit](research/23/ledger.py).

## Research update · 28 December 2026

- Published [Study 22](research/22/) with the 100-step BLITS trace, primary comparison, evaluator checks, transfer results and working paper. The challenger missed the advancement criteria. Runtime, installable skill, downloads and saved choices stay at 0.8.0.

## 0.8.0 · 28 December 2026

- Added terminal first use, three optional presets, stage editing and a setup hint for compatible MCP hosts. Existing profiles remain in place. No default sensitivity changes.
- Added opt-in Python functions for finite decisions, in-process checks, a restart-safe claim ledger and host-verified reply handling. A host supplies all messaging and authorization. Added a separate local counter for voluntary outcome reports.
- Published [Study 21](research/21/), matched short briefs, experiments with benchmark similarity, an updated [paper](paper/) and the [evidence search](research/21/SEARCH.md). The new wording and benchmark-dependent sensitivity did not earn promotion. The skill and portable rule stay unchanged.
- Preserved the code inputs measured in Study 20 for a reproducible historical recount. The historical data and scores are unchanged.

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
