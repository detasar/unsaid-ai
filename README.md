![Unsaid. Team A books 9 to 10 and team B books 9:30 to 11. Is that 150 minutes of team time or 120 minutes of room use?](docs/unsaid.svg)

# Unsaid

**Help an AI assistant notice the decision you left out.** Unsaid is a small, open-source skill and an optional local plugin. It asks the assistant to check what you already gave it, find the choice that would change the work and apply your answer to the actual deliverable.

[Install](docs/install.md) · [Try an example](#try-it) · [Set preferences](docs/decisions.md) · [Read the study](research/19/) · [Download v0.6.0](https://github.com/detasar/unsaid-ai/releases/tag/v0.6.0)

## Try it

> Put one usage number in the studio report. Team A booked 9 to 10. Team B booked 9:30 to 11.

A useful question is **“Do you need total team time or time the room was occupied?”**

For a staffing report the teams contributed **150 minutes**. For a building report the room was occupied for **120 minutes**. Both calculations work. The purpose of the report decides which one to use.

If the brief already says “room occupancy,” the assistant should give 120 and move on.

## Choose one way to use it

| You want | Use | What you get |
| --- | --- | --- |
| A quick trial | [Skill ZIP](https://github.com/detasar/unsaid-ai/releases/download/v0.6.0/unsaid-skill.zip) | One readable instruction, no runtime |
| A rule for a project | [AGENTS.md block](integrations/AGENTS.md) | Paste the marked section into your existing file |
| Persistent preferences | [Plugin ZIP](https://github.com/detasar/unsaid-ai/releases/download/v0.6.0/unsaid-plugin.zip) | Skill, local settings and a read-only MCP tool |

### Codex quick start

```sh
git clone --depth 1 --branch v0.6.0 https://github.com/detasar/unsaid-ai.git
cd unsaid-ai
codex plugin marketplace add "$PWD"
codex plugin add unsaid@unsaid-lab
```

Open a fresh session. Try the studio example twice, first with the purpose missing, then with it supplied. The plugin runs on macOS or Linux with Python 3.9+ and uses only the standard library.

[Claude Code, other hosts and removal](docs/install.md) · [Inspect the skill](plugin/skills/unsaid/SKILL.md) · [Verify downloads](https://github.com/detasar/unsaid-ai/releases/download/v0.6.0/SHA256SUMS.txt)

## How much should it ask?

Run `python3 -I -B plugin/run.py preferences setup` once if you want to change the defaults. You can choose a different setting at the start, during work and before delivery.

| Sensitivity | Ask when a choice affects… |
| --- | --- |
| Low | Even a small edit you want to control |
| **Medium** · default | Meaning, substantial rework or a larger consequence |
| High | Whether the result can be used, or a costly reversal |

You can reserve decisions regardless of threshold. A missing permission still blocks the action. [See how facts, preferences and permissions differ](docs/decisions.md).

## What we measured

**Can the assistant ask once and deliver the right file?** In a controlled test, a scripted requester had two opposite answers to each of six questions. Success required a relevant question through the designated channel and a correct saved file. A separate control put the decision in the brief.

| Model | Without Unsaid | With the shorter policy and router | Quiet when already answered |
| --- | ---: | ---: | ---: |
| GPT-6.3 Astra | 12/12 | 12/12 | 6/6 |
| GPT-6 Luna | 8/12 | 12/12 | 6/6 |
| GPT-6.1 Terra | 11/12 | 12/12 | 6/6 |

These are small synthetic tests in English and Turkish. The host exposed a question tool in every condition. The previous integration also scored 36/36. Median session time rose from 12.58 seconds without the integration to 17.12 seconds with the shorter policy. Five of 68 router calls failed, though all 36 hidden cases had a successful call before the question. The test did not measure human satisfaction, automatic skill activation or everyday reliability.

**Should a second model session check everything?** Reviewing all 192 files fixed four errors and spoiled three correct answers. Every author rated its file at least 98% likely to be usable. Automatic second reviews stay off.

[Study 19 and its limitations](research/19/) · [Preprint PDF](https://github.com/detasar/unsaid-ai/releases/download/v0.6.0/Study-19.pdf) · [Experimental data](research/19/DATA.md) · [History](CHANGELOG.md)

## What stays local

The router reads a small settings file and evaluates the observations the host supplies. It has no network client, telemetry, message sender or model of its own. Your AI host still handles the conversation under its own settings. Keep sensitive content out of tool arguments. [Privacy and reporting](SECURITY.md)

## Check the evidence

```sh
python3 -B -m unittest discover -s tests
python3 -B research/19/recount.py
python3 -B research/19/audit.py
```

These checks run offline. [Contribute a counterexample](CONTRIBUTING.md) · [MIT license](LICENSE)
