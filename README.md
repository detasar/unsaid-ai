![Unsaid. Team A books 9 to 10 and team B books 9:30 to 11. Is that 150 minutes of team time or 120 minutes of room use?](docs/unsaid.svg)

# Unsaid

**Help an AI assistant notice the decision you left out.** Unsaid is a small, open-source skill and an optional local plugin. It asks the assistant to check what you already gave it, find the choice that would change the work and apply your answer to the actual deliverable.

[Install](docs/install.md) · [Try an example](#try-it) · [Set preferences](docs/decisions.md) · [Read the paper](paper/) · [Compare models](research/20/RESULTS.md) · [Download v0.7.0](https://github.com/detasar/unsaid-ai/releases/tag/v0.7.0)

## Try it

> Put one usage number in the studio report. Team A booked 9 to 10. Team B booked 9:30 to 11.

A useful question is **“Do you need total team time or time the room was occupied?”**

For a staffing report the teams contributed **150 minutes**. For a building report the room was occupied for **120 minutes**. Both calculations work. The purpose of the report decides which one to use.

If the brief already says “room occupancy,” the assistant should give 120 and move on.

## Choose one way to use it

| You want | Use | What you get |
| --- | --- | --- |
| A quick trial | [Skill ZIP](https://github.com/detasar/unsaid-ai/releases/download/v0.7.0/unsaid-skill.zip) | One readable instruction, no runtime |
| A rule for a project | [AGENTS.md block](integrations/AGENTS.md) | Paste the marked section into your existing file |
| Persistent preferences | [Plugin ZIP](https://github.com/detasar/unsaid-ai/releases/download/v0.7.0/unsaid-plugin.zip) | Skill, local settings and a read-only MCP tool |

### Codex quick start

```sh
git clone --depth 1 --branch v0.7.0 https://github.com/detasar/unsaid-ai.git
cd unsaid-ai
codex plugin marketplace add "$PWD"
codex plugin add unsaid@unsaid-lab
```

Open a fresh session. Try the studio example twice, first with the purpose missing, then with it supplied. The plugin runs on macOS or Linux with Python 3.9+ and uses only the standard library.

[Claude Code, other hosts and removal](docs/install.md) · [Inspect the skill](plugin/skills/unsaid/SKILL.md) · [Verify downloads](https://github.com/detasar/unsaid-ai/releases/download/v0.7.0/SHA256SUMS.txt)

## How much should it ask?

Run `python3 -I -B plugin/run.py preferences setup` once if you want to change the defaults. You can choose a different setting at the start, during work and before delivery.

| Sensitivity | Ask when a choice affects… |
| --- | --- |
| Low | Even a small edit you want to control |
| **Medium** · default | Meaning, substantial rework or a larger consequence |
| High | Whether the result can be used, or a costly reversal |

You can reserve decisions regardless of threshold. A missing permission still blocks the action. [See how facts, preferences and permissions differ](docs/decisions.md).

## What we measured

**Can the assistant save a step without losing the user's decision?** In the main three-model panel, each interface handled 72 jobs at medium effort. Half needed a question. The others already had an answer or had a result that worked either way.

| Interface | Hidden | Both worlds | Silent controls | Tool calls | Median |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ordinary host | 24/36 | 10/18 | 34/36 | 101 | 11.06 s |
| Released skill + router | 35/36 | 17/18 | 32/36 | 208 | 15.25 s |
| Combined host callback | 33/36 | 16/18 | 32/36 | 157 | 14.26 s |

The released policy passed **208/216** jobs, the combined callback **199/216** and the ordinary host **187/216**. Each total includes 72 jobs at medium effort and 144 at low or high effort across nine models. The latter panel repeats just two task families. Combining the tools cut attempts from 604 to 458 and reduced median paired time by 1.38 seconds. It also lost 13 successes and gained four. The callback stays opt-in.

These are scripted English and Turkish tasks with immediate replies. They measure usable files and tool behavior. We have no human satisfaction data. An extra check can be justified, and skipping a required check can look fast.

[Read Study 20](research/20/) · [Compare every model and effort](research/20/RESULTS.md) · [See the host adapter](docs/host.md)

## The research story

A question can repeat the right topic and still miss the decision. A measurement tool can miss a question entirely. A review can spoil a correct file. The [working paper](paper/) follows those failures from the first prototype through Study 20, including the experiments that never shipped.

[Download the paper](https://github.com/detasar/unsaid-ai/releases/download/v0.7.0/Unsaid-Through-Study-20.pdf) · [LaTeX source](paper/main.tex) · [Evidence index](paper/RECORDS.md) · [Study 19](research/19/) · [History](CHANGELOG.md)

## What stays local

The router reads a small settings file and evaluates the observations the host supplies. It has no network client, telemetry, message sender or model of its own. Your AI host still handles the conversation under its own settings. Keep sensitive content out of tool arguments. [Privacy and reporting](SECURITY.md)

## Check the evidence

```sh
python3 -B -m unittest discover -s tests
python3 -B research/20/recount.py
python3 -B research/20/audit.py
```

These checks run offline. [Contribute a counterexample](CONTRIBUTING.md) · [MIT license](LICENSE)
