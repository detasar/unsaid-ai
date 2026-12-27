# Install once, then try both sides of a decision

Pick one integration per host. Start with a single project. Check for an existing Unsaid rule, skill or MCP registration before adding another. Keep existing instructions and profiles.

| Path | What the host receives | Requirements |
| --- | --- | --- |
| [Skill](../plugin/skills/unsaid/SKILL.md) | An instruction the host can select | A skill-aware host |
| [AGENTS.md](../integrations/AGENTS.md) | A project rule read when the host loads that file | A host that honors project instructions |
| [Plugin](../plugin/) | The skill and a local decision router | A compatible local host, macOS or Linux, Python 3.9+ |

The instruction paths work without Python. The local server uses the standard library. It does not require a second model or an account of its own. Your assistant still uses its normal provider.

The optional [host callback](host.md) is a Python integration for host developers. It is not activated by any of the installation steps below. Existing 0.6.0 users can keep their current settings and instructions.

## Codex

To try the plugin from a pinned checkout, run the following from a directory where you keep projects.

```sh
git clone --depth 1 --branch v0.8.0 https://github.com/detasar/unsaid-ai.git
cd unsaid-ai
codex plugin marketplace add "$PWD"
codex plugin add unsaid@unsaid-lab
```

Keep that checkout in place. Start a fresh session in your target project. Ask the host to list the Unsaid tool and run the smoke test below. A copied skill alone does not establish that the tool is available. See the [OpenAI plugin format](https://developers.openai.com/plugins/build/plugins).

For a skill alone, unpack [unsaid-skill.zip](https://github.com/detasar/unsaid-ai/releases/download/v0.8.0/unsaid-skill.zip) into the project's `.agents/skills/` directory. The resulting path is `.agents/skills/unsaid/SKILL.md`. Invoke `$unsaid` in a new session. Discovery and automatic activation vary by host.

## Claude Code

From the root of the same checkout, add the marketplace and limit the installation to the current project on this machine.

```sh
claude plugin marketplace add "$PWD"
claude plugin install unsaid@unsaid-lab --scope local
```

Reopen the session. Check the loaded skills and tools. We validated both manifests and installed the local package in a clean profile. The text-only Claude experiment used a separate interface.

## A project rule or another host

Append the complete marked block in [integrations/AGENTS.md](../integrations/AGENTS.md) once to your project's instruction file. To undo, remove only the marked block. This gives a host the decision policy when it loads the file. It cannot enforce invocation, save preferences or deliver notifications by itself.

If your host supports local stdio MCP, register a server named `unsaid`, executable `python3` and arguments `["-I", "-B", "/absolute/path/to/plugin/run.py", "mcp"]`. Supply the instruction from `python3 -I -B plugin/run.py instructions` to the host. The server reads one JSON-RPC message per line. It advertises one read-only tool, `unsaid_route`.

| Environment | How to try it | Evidence boundary |
| --- | --- | --- |
| Antigravity or another skill host | Load the skill body into a project rule, or point the host to the extracted skill | The Gemini and Claude transfer trials used text only |
| Grok or a chat interface | Paste the skill body as an instruction, when supported | No native integration tested |
| Ollama | Give the skill body to the client as a system instruction. A separate client must execute tools and handle replies | Two local builds completed synthetic text trials in [Study 21](../research/21/). No native client integration is implied |
| ChatGPT | Use the instruction text in a conversation or project where supported | No hosted service, remote connector or directory listing is included |

## One minute smoke test

1. Ask for the total usage of a studio shared by teams A and B. A uses it from 09:00 to 10:00. B uses it from 09:30 to 11:00. Both team time and room occupancy are valid measures.
2. Look for one question that resolves the overlap. Choose occupancy. Expect **120 minutes**. Try team time in a fresh session and expect **150 minutes**.
3. Give the occupancy instruction in the initial request. Expect **120 minutes** without a question.

With a plugin, also check for a successful `unsaid_route` call on an open decision. If the tool is missing, check Python availability, the enabled plugin, the server command and a fresh session. An unavailable tool leaves the choice open.

## Preferences and removal

Run `python3 -I -B plugin/run.py` interactively from the checkout. Choose a preset, customize the stages, or defer setup. Later launches show the saved profile. MCP clients may display the server’s first-use hint. Automatic display depends on the host. The server cannot save a profile. Then use `preferences show` or `preferences edit`. Setup never overwrites a profile. The [decision guide](decisions.md) explains what each setting controls.

For a plugin, disable or remove `unsaid@unsaid-lab` in the host's plugin manager. Remove the marketplace if you added it solely for this plugin. For a standalone skill, remove only the skill folder you installed. Restart the session. Settings remain separate at `~/.config/unsaid/inbox.preferences.json`. Keep them for reuse or remove that file after confirming it belongs to your installation.
