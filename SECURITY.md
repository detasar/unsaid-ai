# Privacy and security

The optional plugin runs locally over standard input and output. Its router can read a small profile. Profile changes require a separate human command. The tool is advisory and does not authorize actions, track pending replies, launch a model or send notifications.

The optional standing installer changes the current user’s Codex instructions and registers the package via the local Codex CLI. Keep that folder under your control. Setup checks a fresh instruction preview without printing its contents. As with ordinary Codex startup, configured services may initialize. The separate marketplace hook contributes only packaged instructions, ignores its input, and performs no setup, network calls, transcript access or user-file edits. Check the hook before granting trust. Do not enable both integrations.

The opt-in Python adapter can dispatch once through a callback supplied by the host. It does not verify user identity, authorize an operation, retain answers or reconcile restarts. The host must own those checks. Never expose a callback to an untrusted model as a raw sending function. See the [host contract](docs/host.md).

The optional [workflow](docs/workflow.md) can persist opaque identifiers in a private SQLite ledger. Keep its directory private. Use random non-secret IDs. Store addresses, provider IDs and any content needed for recovery in protected host storage. The host must authenticate every inbound event, bind its sender, thread and revision, deduplicate it and verify meaning. A channel preference alone authorizes no contact. The separate [field counter](docs/field.md) writes private summary records only when invoked. Neither feature is enabled by the MCP server.

The host controls what is passed to the tool, what is logged, who can see a question and what external actions are possible. Use short, non-sensitive observations. Keep profiles outside version control. Do not share real conversations, raw tool results, account details or credentials in reports.

If you discover a sensitive issue, use the repository's **Security** tab and **Report a vulnerability** when available. If private reporting is unavailable, open a public issue requesting a private contact channel without including details of the finding. If you accidentally expose a credential, revoke it at the issuing service.

## Public research records

Release archives use an explicit file list. Public study materials vary. Some include only anonymous outcome counters. [Study 103](research/103/#reading-the-record) also includes model outputs for invented briefs and the corresponding reader labels. [Study 105](research/105/) provides an aggregate report. Keep real conversations, host logs, profiles, account identifiers and credentials out of every submission.

The data guides for [Study 19](research/19/DATA.md), [Study 20](research/20/DATA.md) and [Study 21](research/21/DATA.md) explain which checks can be repeated from the public files.
