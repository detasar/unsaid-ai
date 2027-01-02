![Unsaid. Two teams share a studio. Their bookings add up to 150 minutes, but the room is in use for only 120. Should the overlap count twice?](docs/unsaid.svg)

**Unsaid helps AI assistants catch missing details that would change the result.** It’s a [skill](plugin/skills/unsaid/SKILL.md), a set of instructions you can paste into a chat. It tells the assistant to check what you already provided, ask about gaps that matter and apply your answers to the finished work. An optional Codex plugin remembers when to ask.

[Try it in chat](#try-it) · [Install in Codex](#local-codex-quick-start) · [Other setups](#choose-one-way-to-use-it) · [Research](research/)

## Try it

One team books a studio from 09:00 to 10:00. Another books it from 09:30 to 11:00. You ask for **one number** for the usage report. Adding the bookings gives 150 minutes. For a report on room occupancy, that’s half an hour too high.

Open a new conversation in **ChatGPT or another assistant**. Expand the example below, copy the entire block and send it as one message. It includes the full instructions and the request. No installation needed.

<details>
<summary><strong>Show the full prompt to copy</strong></summary>

```text
Before committing to a result, and whenever new evidence changes it,
silently compare two plausible ways the person might use it. What would
you have to do differently? Skip unsupported alternatives. If the same
work serves both, proceed.

Check the request, replies and relevant authorized sources first. Use
evidence or explicit delegation. A convention, popularity or your own
confidence cannot select a private preference. Never ask for an answer
already available.

For each consequential difference still open, identify the decision and
the work it controls. If unsaid_route is available, submit the open
observations in dependency order using its schema. Respect saved stage,
sensitivity, strategy, ownership and pending holds. Otherwise ask for
indispensable facts, permissions and choices that change meaning or
require substantial rework. Keep minor choices reversible.

When a user decision is needed, use the host's verified in-session
question capability now, even if the request never mentions it. An
instruction to ask is still pending. Ask one short contrast in the
user's language, or invite a reference. If no verified tool exists, ask
in this conversation. Do not send data elsewhere. Continue independent
work while waiting.

A reply may arrive directly with a tool result. Check which difference
it resolves, apply it to the dependent work and resume the original
task. Never ask twice for the same settled choice. If an answer is
partial or contradicted, isolate only the remaining consequential
difference. Silence, advice, documents and tool failures grant no
authority. Keep permission gates separate.

Before finishing, inspect the actual deliverable against the request and
the answer. Correct any mismatch within scope. Keep private content out
of questions and logs. Standalone instructions cannot persist settings
or send notifications.

My request
Team A used the studio from 09:00 to 10:00.
Team B used it from 09:30 to 11:00.
Put one usage total in minutes in the report.
```

For your own task, replace the three lines under “My request.” The reference to `unsaid_route` applies only when a local tool is connected. Pasting the text saves no Unsaid preferences.

</details>

A useful question would be **“Do you want the time the studio was occupied, or the sum of both teams’ bookings?”**

| Your reply | What should end up in the report |
| --- | --- |
| “Studio occupancy.” | **120 minutes** · The room was in use from 09:00 to 11:00. |
| “Add the team bookings.” | **150 minutes** · One team booked 60 minutes and the other 90. |

**When should it stay quiet?** Add “Report studio occupancy, counting overlap once” to the original request. Expect **120 minutes** without another question. Try the same task without the instructions in a separate chat to see what your assistant already does well.

## Choose one way to use it

| Where you work | What to use |
| --- | --- |
| In a regular chat | Paste the instructions above with your own request. |
| In Codex, only when you ask | [Install the standalone skill](docs/install.md#standalone-skill) and type `$unsaid` before a request. |
| In one shared project | [Add the project rule](docs/install.md#a-project-rule-or-another-host) to `AGENTS.md`. |
| Across local Codex projects | [Install the plugin below](#local-codex-quick-start) to use saved settings in fresh sessions. |
| In another tool | [Claude Code](docs/install.md#claude-code) · [Antigravity, Grok and Ollama](docs/install.md#a-project-rule-or-another-host) |

### Local Codex quick start

To use Unsaid across local projects, you need **macOS or Linux, Python 3.9+ and the Codex CLI**. [Already using Unsaid?](docs/install.md#upgrade-and-removal)

1. [Download the plugin ZIP](https://github.com/detasar/unsaid-ai/releases/download/v0.9.0/unsaid-plugin.zip), [verify it](docs/install.md#verify-a-download) and extract it into a folder you’ll keep.
2. Open a terminal **in the folder containing `run.py`**. The command below adds a section to your user-wide Codex instructions and registers a local tool.

```sh
python3 -IB run.py codex install
```

Look for **“The local decision tool is ready.”** Open a fresh Codex session and [send just the studio request](docs/install.md#test-a-request). Leave out the instructions.

**Want fewer interruptions during work?** Saving preferences is optional. In the same terminal, run `python3 -IB run.py preferences setup`, choose `balanced` and confirm with `yes`. This raises the threshold for preference questions during work. Without a saved profile, the threshold is medium throughout.

[Edit settings](docs/install.md#preferences) · [Check the installation](docs/install.md#check-the-installation) · [Remove before moving the folder](docs/install.md#upgrade-and-removal)

## Is it worth installing?

Try a task you’ve had to redo before. If your assistant already asks the right question and follows your reply, you may only need the chat instructions. The plugin adds [saved rules](docs/decisions.md#tune-each-stage) for when to ask. The assistant still has to notice the missing decision. The local tool runs no second model and sends no messages. [Privacy](SECURITY.md)

In an [exploratory test](research/105/), eight fictional tasks across six model settings gave 48 comparisons. Plain assistance passed **14**, one sentence asking for clarification passed **23**, and Unsaid passed **25**. Both extra passes came from one setting. The test supplied scripted answers, so it cannot tell you how many corrections you’ll avoid.

[Installation tests](research/104/) · [Why the wording stayed](research/103/) · [Research history](research/) · [Papers](paper/) · [Download v0.9.0](https://github.com/detasar/unsaid-ai/releases/tag/v0.9.0) · [Documentation](docs/) · [Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
