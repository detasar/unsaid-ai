![Unsaid. Two teams share a studio. Their bookings add up to 150 minutes, but the room is in use for only 120. Should the overlap count twice?](docs/unsaid.svg)

**Unsaid helps an AI assistant spot a missing decision before it does the wrong work.** The skill is a short set of instructions. It tells the assistant to check what you already supplied, ask when the answer matters and verify the result against your reply. The optional local plugin applies your preferences about when to ask.

[Install](docs/install.md) · [Read the skill](plugin/skills/unsaid/SKILL.md) · [Research and results](research/) · [Papers](paper/) · [Download v0.9.0](https://github.com/detasar/unsaid-ai/releases/tag/v0.9.0)

## Try it

> Turn these notes into a presentation for the board.

A useful question might be **“Will you present it live, or will board members read it on their own?”**

For a live talk, the assistant can put the argument in your speaker notes. For a deck sent ahead, the argument has to be visible on the slides. If the meeting invite already says “pre-read,” the assistant should use that information and get to work.

Try the [studio example](docs/install.md#one-minute-smoke-test) for a test with an exact answer, including a case where the assistant should stay quiet.

## Choose one way to use it

| Where you want it | Start here |
| --- | --- |
| On demand | [Download the skill](https://github.com/detasar/unsaid-ai/releases/download/v0.9.0/unsaid-skill.zip) and [invoke it](docs/install.md#standalone-skill) |
| In one project | Copy the [AGENTS.md block](integrations/AGENTS.md) into the project instructions |
| In new local Codex sessions | Use the standing installation below or the [marketplace hook](docs/install.md#manual-codex-plugin) |
| In another assistant | [Claude Code](docs/install.md#claude-code) · [ChatGPT, Antigravity, Grok, Ollama and other hosts](docs/install.md#a-project-rule-or-another-host) |

### Local Codex quick start

On macOS or Linux with Git, the Codex CLI and Python 3.9+, clone into a folder you plan to keep. This adds a marked section to your **user-wide Codex instructions** and registers a local decision tool. [Already installed?](docs/install.md#upgrade-and-removal)

```sh
git clone --depth 1 --branch v0.9.0 https://github.com/detasar/unsaid-ai.git
cd unsaid-ai
python3 -IB plugin/run.py codex install
```

Open a fresh session. Run `python3 -IB plugin/run.py codex check` in the checkout to verify setup. Run `python3 -IB plugin/run.py` in a terminal to [set preferences](docs/decisions.md#tune-each-stage) for the start, middle and end of a task. [Remove the installation](docs/install.md#upgrade-and-removal) before moving the folder.

## What the tests show

- **Did the instructions load?** In a [local Codex test](research/104/), the full rule reached the first request in 10/10 sessions with the standing installation and 10/10 with the enabled hook. A test receiver captured the requests.
- **Did the assistant ask and deliver?** On eight synthetic tasks across six ChatGPT settings, the retained instructions passed [39 of 48 comparisons](research/103/) against 33 for a proposed rewrite. Each pass required a relevant question and correct deliveries for two simulated clients in both runs.
- **Would it save you a correction?** That remains open. In a [separate test](research/105/), plain assistance passed 14 of 48 cases, a one-sentence instruction passed 23 and Unsaid passed 25. Every assistant received the same scripted update, even if it never asked.

## How it fits together

The assistant spots the gap. With the local plugin, you can [choose a low, medium or high threshold](docs/decisions.md#tune-each-stage) for preference questions at each stage. For example, you can invite questions about the brief, then limit interruptions during work to decisions that would be costly to reverse. The settings persist until you change them.

Your assistant handles the conversation and any external action. The local tool starts no second model and sends no messages. [Privacy and security](SECURITY.md)

[Documentation](docs/) · [Research guide](research/) · [Contribute a test case](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT license](LICENSE)
