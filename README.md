![Unsaid. Team A books 9 to 10 and team B books 9:30 to 11. Is that 150 minutes of team time or 120 minutes of room use?](docs/unsaid.svg)

# Unsaid

**Help an AI assistant notice the decision you left out.** Unsaid is a small, open-source skill and an optional local plugin. It asks the assistant to check what you already gave it, find the choice that would change the work and apply your answer to the actual deliverable.

[Install](docs/install.md) · [Try an example](#try-it) · [Set preferences](docs/decisions.md) · [Read the paper](paper/) · [Compare models](research/21/RESULTS.md) · [Download v0.8.0](https://github.com/detasar/unsaid-ai/releases/tag/v0.8.0)

## Try it

> Put one usage number in the studio report. Team A booked 9 to 10. Team B booked 9:30 to 11.

A useful question is **“Do you need total team time or time the room was occupied?”**

For a staffing report the teams contributed **150 minutes**. For a building report the room was occupied for **120 minutes**. Both calculations work. The purpose of the report decides which one to use.

If the brief already says “room occupancy,” the assistant should give 120 and move on.

## Choose one way to use it

| You want | Use | What you get |
| --- | --- | --- |
| A quick trial | [Skill ZIP](https://github.com/detasar/unsaid-ai/releases/download/v0.8.0/unsaid-skill.zip) | One readable instruction, no runtime |
| A rule for a project | [AGENTS.md block](integrations/AGENTS.md) | Paste the marked section into your existing file |
| Persistent preferences | [Plugin ZIP](https://github.com/detasar/unsaid-ai/releases/download/v0.8.0/unsaid-plugin.zip) | Skill, local settings and a read-only MCP tool |

### Codex quick start

```sh
git clone --depth 1 --branch v0.8.0 https://github.com/detasar/unsaid-ai.git
cd unsaid-ai
codex plugin marketplace add "$PWD"
codex plugin add unsaid@unsaid-lab
```

Open a fresh session. Try the studio example twice, first with the purpose missing, then with it supplied. The plugin runs on macOS or Linux with Python 3.9+ and uses only the standard library.

[Claude Code, other hosts and removal](docs/install.md) · [Inspect the skill](plugin/skills/unsaid/SKILL.md) · [Verify downloads](https://github.com/detasar/unsaid-ai/releases/download/v0.8.0/SHA256SUMS.txt)

## How much should it ask?

Run `python3 -I -B plugin/run.py` in a terminal to choose a preset or customize the profile. On later runs it shows your saved choices. Use `preferences edit` to change them. You can choose a different setting at the start, during work and before delivery.

| Sensitivity | Ask when a choice affects… |
| --- | --- |
| Low | Even a small edit you want to control |
| **Medium** · default | Meaning, substantial rework or a larger consequence |
| High | Whether the result can be used, or a costly reversal |

You can reserve decisions regardless of threshold. A missing permission still blocks the action. [See how facts, preferences and permissions differ](docs/decisions.md).

## What works, and where it breaks

**A model can know the topic and still miss the decision.** We paired each of 26 short briefs with a version that already contained the answer. On open briefs the assistant had to ask and produce the right export for two different replies. On the others it had to deliver quietly.

| 52 requests per model | Ordinary instructions | Released skill text | Experimental fixed choices |
| --- | ---: | ---: | ---: |
| GPT-6 Luna | 29 | 34 | 40 |
| GPT-6.1 Terra | 36 | 38 | 41 |
| GPT-6.3 Astra | 43 | 37 | 34 |

Each cell counts complete passes at low effort. These are synthetic, one-field tasks. The last approach improved two models and hurt the third. It stays opt-in. We found no reliable reason to change how often the assistant asks based on scores from similar benchmark questions.

[Study 21 and the benchmark experiment](research/21/) · [All scores](research/21/RESULTS.md) · [Scientific review](paper/REVIEW.md) · [Why a second check can fail](research/21/README.md#5-is-a-second-reading-worth-the-cost)

In [Study 20](research/20/) the skill with the router passed 208 of 216 scripted jobs, compared with 187 for the ordinary host. Combining a policy check and a question into one operation saved tool calls but lost nine net successes. Those tasks and scoring rules differ from Study 21. Neither study measures human satisfaction.

## Build it into a host

The assistant identifies a consequential gap. The router reads your stage settings. The host decides how to check evidence, deliver a question, keep unrelated work moving and verify the final result.

[One-step callback](docs/host.md) · [Choices and delayed replies](docs/workflow.md) · [Channel requirements](docs/relay.md) · [Measure real use locally](docs/field.md)

## The research story

A question can repeat the right topic and still miss the decision. A measurement tool can miss a question entirely. A review can spoil a correct file. The [working paper](paper/) follows those failures from the first prototype through Study 21, including the experiments that never shipped.

[Download the paper](https://github.com/detasar/unsaid-ai/releases/download/v0.8.0/Unsaid-Through-Study-21.pdf) · [LaTeX source](paper/main.tex) · [Evidence index](paper/RECORDS.md) · [Study 19](research/19/) · [History](CHANGELOG.md)

## What stays local

The router reads a small settings file and evaluates the observations the host supplies. It has no network client, telemetry, message sender or model of its own. Your AI host still handles the conversation under its own settings. Keep sensitive content out of tool arguments. [Privacy and reporting](SECURITY.md)

## Check the evidence

```sh
python3 -B -m unittest discover -s tests
python3 -B research/20/recount.py
python3 -B research/20/audit.py
python3 -B research/21/recount.py
python3 -B research/21/budget.py
```

These checks run offline. [Contribute a counterexample](CONTRIBUTING.md) · [MIT license](LICENSE)
