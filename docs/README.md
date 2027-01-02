# Using Unsaid

[Home](../) · [Installation](install.md) · [How decisions work](decisions.md) · [Research](../research/)

## Your first session

1. **Choose one way to try it.** In ChatGPT, [paste the instructions with a request](../README.md#try-it). Use [the skill](install.md#standalone-skill) when you want to invoke it yourself, [a project rule](install.md#a-project-rule-or-another-host) for one workspace, or [local Codex setup](install.md#standing-installation-for-local-codex) across projects. [Other hosts](install.md#claude-code) have different activation rules.
2. **Try both sides of a decision.** In the [studio test](install.md#test-a-request), leave out the purpose once and specify it once. Check what the assistant asks and which number ends up in the report.
3. **Decide how often to be interrupted.** With the local plugin, you can [save a profile](install.md#preferences). A standalone instruction has no profile store.

## If the assistant asks too much or too little

| Symptom | What to check |
| --- | --- |
| It ignores the rule in a new session | [Check startup](install.md#if-setup-stops) before changing the wording. |
| It asks for something the project already says | Point it at the relevant source. [Detailed mode](decisions.md#tune-each-stage) permits a wider search of authorized local material. |
| It asks you to make a choice you delegated | State the scope of the delegation. The assistant still needs separate permission for a restricted action. |
| It acknowledges a correction but delivers the old version | Inspect the saved artifact. [A reply can settle only part of a task](decisions.md#three-examples). |
| You want to compare setups | [Record local outcomes](field.md) such as edits, interruptions and whether the work was usable unchanged. |

## For host developers

The model identifies a decision. The [router](decisions.md#host-contract) applies the saved settings to that observation. Your application owns delivery, authentication, the reply and the final action.

| Capability | Integration |
| --- | --- |
| Ask through a verified session | [One-step callback](host.md) |
| Keep independent work moving while a decision is open | [Pending decisions](pending.md) |
| Bind a question to a verified channel and recipient | [Relay](relay.md) |
| Apply an answer to the right revision | [Workflow and examples](workflow.md) |

These components are opt-in. Choosing email, Telegram or WhatsApp in a profile does not connect an account. Read the [privacy boundaries](../SECURITY.md) before adding a delivery channel.

[Upgrade or remove](install.md#upgrade-and-removal) · [Run the tests](../CONTRIBUTING.md#working-locally) · [Report a problem](../CONTRIBUTING.md)
