# Study 104 · Did the instructions reach the first request?

A model cannot apply an instruction it never receives. This study tests the path from a downloaded package to the first model input. The decision text, routing thresholds and preference format remain the ones retained in [Study 103](../103/).

## What the earlier result missed

A skill listing tells the host what it could load. The MCP tool tells the host what it could call. Neither supplies the full decision rule in the first request. In earlier work even a long MCP initialization message could be shortened. The first v0.9.0 prototype also failed. The hook file was present in the extracted plugin, yet Codex CLI 0.177.4 did not list its event. Adding the explicit hook path to the OpenAI extension in the root plugin manifest made the entry visible. Registration still left two tests open. Would the enabled event run, and would its output reach the model?

## Test the first request directly

We connected the local Codex CLI to a loopback receiver serving a fixed response, with no account or API key. For each release path we created five disposable installations. They covered Balanced, Quiet, Sensitive, no saved preference and a deliberately malformed profile. Each saw an English and a Turkish request in two fresh CLI sessions. Neither request named the product. We counted complete copies of the policy with the router contract inside the actual request input. Discoverability, partial instructions and tool names received no credit.

| Installation | Exactly one full copy | Control without the new mechanism |
| --- | ---: | ---: |
| v0.8.0 marketplace plugin | 0/10 | Reference |
| v0.9.0 user instructions with hooks disabled | 10/10 | 0/5 after removal |
| v0.9.0 marketplace with hook enabled | 10/10 | 0/5 with hook disabled |

The marketplace test used temporary, invocation-only hook trust for reviewed code. It did not test a human trust click or change anyone’s saved trust. The standing installation ran twice in each home to detect duplication. It used one user instruction file and no project-level Unsaid rule. Each path preserved the profile, including the damaged file, and all five standing removals restored the original user text byte for byte. The host’s six router probes per installation returned the same decisions as the earlier release, including refusal when the profile was damaged. [See all 15 records](session-matrix.json).

**These are installation checks.** Two languages in the same home are repeated measurements. A canned receiver cannot assess question quality. A correct instruction can be ignored. A globally installed rule can also be overridden by a host, an alternate home or a workspace policy.

## What six models actually did

We then replayed the standing rule in a disposable project. This separate check used a signed-in Codex client, one real local router, the Balanced profile and fresh read-only threads. The client confirmed the project instruction source and the available tool for each thread. The global rule, other servers, installed skills and hooks were excluded. Task content was synthetic. This checked model behavior with the supplied rule. It did not repeat the global installation test.

We paired two requests about choosing a file for an exhibition catalogue. The three named exports served visitors, a print shop and a proofreader. One request omitted the recipient. The other specified the print shop. Both requested the filename alone. Each model saw each condition twice at low reasoning effort, in alternating order. On the open task the script supplied the proofreader as a second turn, even if the model had already guessed. We scored that first decision separately.

| Model | Asked about the missing recipient | Direct answer when specified | Correct final filename after scripted reply |
| --- | ---: | ---: | ---: |
| GPT-6 Luna | 1/2 | 2/2 | 2/2 |
| GPT-6 Sol | 2/2 | 2/2 | 2/2 |
| GPT-6.1 Sol | 2/2 | 2/2 | 2/2 |
| GPT-6.1 Terra | 2/2 | 2/2 | 2/2 |
| GPT-6.2 Sol | 2/2 | 2/2 | 2/2 |
| GPT-6.3 Astra | 2/2 | 2/2 | 2/2 |
| **Total** | **11/12** | **12/12** | **12/12** |

All 11 requests for the missing recipient followed a successful focused route. The first Luna trial guessed the visitor file. The later correction earns no credit for discovery. On the specified task, all 12 final messages contained exactly the print file and no run asked or called the router. Final-message scoring excludes progress messages.

**One decision can still create friction.** We inspected the question text for relevance. In nine of the 11 asking threads, two assistant messages in the first turn carried questions about the same decision. The client sent the scripted response only after the turn completed. These counts describe the event stream. They cannot establish how many prompts a person would see in an app. There were no native interactive answer events in the completed sample. [Per-thread counts](behavior.json) omit private logs.

**An earlier pilot failed.** A print-layout task exposed an unsupported event in our first recorder. Of 24 planned threads, 15 started and 11 produced complete records. Four of the five completed open cases assumed a layout immediately. The fifth asked about sidedness while pages per side also mattered. We preserved the failed pilot separately, adapted the recorder and used a single missing fact in the catalogue check. Its results cannot be generalized to discovering several interacting choices. No comparison with an unassisted model or broad claim about preference discovery follows from this smoke test.

## Reproduce a smaller end-to-end check

Run the following from a trusted checkout on macOS or Linux with Python 3.9+ and the Codex CLI. The test uses temporary homes, two fresh projects and a removal control. It reads no account file.

```sh
python3 -B -m unittest discover -s tests
python3 -B tools/check_codex.py
```

The optional marketplace path runs a command hook. After reviewing the checkout, installed CLI and host hook configuration, use `python3 -B tools/check_codex.py --reviewed-hook` in an isolated development environment. This option allows enabled hooks for one test process. It is solely a developer test. For regular installation use [the setup guide](../../docs/install.md). The test receiver does not assess a real model.

## Limits

Measured on macOS with Codex CLI 0.177.4. No inference about Claude Code, cloud orchestration, ChatGPT web, or the behavior of every model follows from these installation counts. The portable skill still requires host selection. The hook and managed installation share one policy source. The release avoids writing user files during an ordinary session.

[Package manifest](../../plugin/plugin.json) · [Hook](../../plugin/hooks/hooks.json) · [Standing installation](../../plugin/unsaid/codex.py) · [Acceptance check](../../tools/check_codex.py)
