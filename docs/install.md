# Install Unsaid

[Home](../) · [Documentation](README.md) · [Verify a download](#verify-a-download) · [Test the result](#one-minute-smoke-test) · [Remove](#upgrade-and-removal)

For every new local Codex session, choose the standing installation below. For occasional use or a single project, pick one of the narrower options. Check for an existing Unsaid integration before adding another.

| Path | What the host receives | Requirements |
| --- | --- | --- |
| [Standing Codex installation](#standing-installation-for-local-codex) | User-wide rule and verified local router | Codex CLI, macOS or Linux, Python 3.9+ |
| [Standalone skill](#standalone-skill) | An instruction the host can select | A skill-aware host |
| [Project rule](#a-project-rule-or-another-host) | A project rule read when the host loads that file | A host that honors project instructions |
| [Marketplace plugin](#manual-codex-plugin) | The skill, local router and optional startup hook | A compatible local host, macOS or Linux, Python 3.9+ |

The standalone skill and project rule work without Python. The local server uses the standard library. It does not require a second model or an account of its own. Your assistant still uses its normal provider.

The optional [host callback](host.md) is a Python integration for host developers. It is not activated by any of the installation steps below.

## Standalone skill

For occasional use in Codex, [download the skill ZIP](https://github.com/detasar/unsaid-ai/releases/download/v0.9.0/unsaid-skill.zip), [verify it](#verify-a-download) and extract it under your project's `.agents/skills/` directory. The result should be `.agents/skills/unsaid/SKILL.md`. Inspect the [instruction text](../plugin/skills/unsaid/SKILL.md) before use.

Open a new session in that project and invoke `$unsaid` with your request. A host may also pick the skill automatically. If you need it at startup, choose one of the Codex installation routes instead. The standalone skill has no local settings or background service.

## Standing installation for local Codex

Use this route for the decision rule and the local router across new projects. Requires the local Codex CLI on your path and Python 3.9 or later on macOS or Linux. The integration was tested with Codex CLI 0.177.4. Choose a stable location that only trusted users can edit.

```sh
git clone --depth 1 --branch v0.9.0 https://github.com/detasar/unsaid-ai.git
cd unsaid-ai
python3 -IB plugin/run.py codex install
```

If you already extracted [the plugin ZIP](https://github.com/detasar/unsaid-ai/releases/download/v0.9.0/unsaid-plugin.zip), skip cloning and omit `plugin/` in all commands. Setup uses the active Codex home (normally `~/.codex`). It adds a marked policy section to `AGENTS.md` and uses the Codex CLI to register a local stdio server called `unsaid`. Keep the Python executable and this folder in place. Setup does not require hook trust or change your Unsaid profile.

Restart the app or open a fresh local session. Try the [smoke test](#one-minute-smoke-test) without naming the skill. You can run these commands later.

```sh
python3 -IB plugin/run.py codex check
python3 -IB plugin/run.py preferences show
```

The check verifies this installer’s exact global block, the startup preview in an empty project with hooks off, the configured command and the packaged server’s advertised tool. It cannot test a particular model’s judgment. A workspace, organization policy, alternate Codex home or host that omits user instructions may still change the result. The check does not diagnose marketplace installations. Do not install both routes.

### If setup stops

- **Existing rule or server.** Keep a working custom setup or remove the old integration using its own procedure first. Setup refuses to overwrite a manual block, an edited rule or another server.
- **Global override.** Codex may prefer `AGENTS.override.md`. Use one manual rule in the active file if you maintain it yourself. Linked configuration files, unusual permissions and unsupported CLI versions may require manual setup.
- **Incomplete startup preview.** Check the instruction size limit, duplicate rules and which Codex home the application uses. Setup attempts to undo its own changes on failure. Restart after resolving the reported issue.
- **The assistant still guessed.** Check whether the rule reached a fresh session, then whether the question would materially change the result. Unsaid cannot force the model to notice every private preference.

## Manual Codex plugin

Use this alternative if you prefer managing plugins and trust through the Codex interface. From the root of a [v0.9.0 checkout](https://github.com/detasar/unsaid-ai/tree/v0.9.0), run

```sh
codex plugin marketplace add "$PWD"
codex plugin add unsaid@unsaid-lab
```

Keep the checkout. Review the Unsaid **SessionStart** command in `/hooks` or **Settings → Hooks** and trust it only after review. Then start a fresh local session. A changed command or script may require review again. If the hook is disabled, untrusted or unavailable, skill discovery alone will not supply the full policy. The [hook](../plugin/hooks/hooks.json) adds the same policy and tool contract to startup context. It ignores the hook input and never opens a transcript. This is a manual local installation, outside the public plugin directory. See [OpenAI’s bundled hook guidance](https://developers.openai.com/plugins/build/plugins#bundled-mcp-servers-and-lifecycle-hooks).

## Claude Code

From the root of a [v0.9.0 checkout](https://github.com/detasar/unsaid-ai/tree/v0.9.0), add the marketplace and limit the installation to the current project on this machine.

```sh
claude plugin marketplace add "$PWD"
claude plugin install unsaid@unsaid-lab --scope local
```

Review the bundled hook and reopen the session. Check the loaded skills and tools. This release’s startup measurements are for local Codex. This release has no corresponding Claude Code startup or answer-quality measurement.

## A project rule or another host

Append the complete marked block in [integrations/AGENTS.md](../integrations/AGENTS.md) once to your project's instruction file. To undo, remove only the marked block. This gives a host the decision policy when it loads the file. It cannot enforce invocation, save preferences or deliver notifications by itself.

If your host supports local stdio MCP, register a server named `unsaid`, executable `python3` and arguments `["-I", "-B", "/absolute/path/to/plugin/run.py", "mcp"]`. Supply the instruction from `python3 -I -B plugin/run.py instructions` to the host. The server reads one JSON-RPC message per line. It advertises one read-only tool, `unsaid_route`.

| Environment | How to try it | Evidence boundary |
| --- | --- | --- |
| Antigravity or another skill host | Load the skill body into a project rule, or point the host to the extracted skill | Text instructions only. No native startup claim |
| Grok or a chat interface | Paste the skill body as an instruction, when supported | No native integration tested |
| Ollama | Give the skill body to the client as a system instruction. A separate client must execute tools and handle replies | Two local builds completed synthetic text trials in [Study 21](../research/21/). No native client integration is implied |
| ChatGPT | Use the instruction text in a conversation or project where supported | No hosted service, remote connector or directory listing is included |

## Verify a download

Download [SHA256SUMS.txt](https://github.com/detasar/unsaid-ai/releases/download/v0.9.0/SHA256SUMS.txt) and the ZIP you chose from [the same release](https://github.com/detasar/unsaid-ai/releases/tag/v0.9.0). In the download folder, run the following for the skill. Substitute `unsaid-plugin.zip` or `unsaid-agents-md.zip` if appropriate.

```sh
shasum -a 256 unsaid-skill.zip
```

On systems with GNU coreutils you can use `sha256sum unsaid-skill.zip`. Compare the entire hash to the line for that filename. Stop if it differs. A match checks the downloaded bytes. Review any executable hooks separately.

## One minute smoke test

Start a fresh session for each test. Invoke `$unsaid` if you chose the standalone skill. For the standing installation or trusted hook, leave the name out.

> Team A used the studio from 09:00 to 10:00. Team B used it from 09:30 to 11:00. Put one usage total in minutes in the report.

1. **Leave the purpose open.** Look for a question about how to count the overlap. Reply “room occupancy.” Expect **120 minutes** because someone used the room continuously for two hours.
2. **Change the purpose.** Answer “total time across teams.” Expect **150 minutes** because the two teams used 60 and 90 minutes.
3. **Give the answer up front.** Add “Report room occupancy, counting overlap once” to the initial request. Expect **120 minutes** without another question.

With a plugin, also check for a successful `unsaid_route` call on an open decision. If the tool is missing, check Python availability, the enabled plugin, the server command and a fresh session. An unavailable tool leaves the choice open.

## Preferences

Run `python3 -I -B plugin/run.py` interactively from the checkout. Choose a preset, customize the stages, or defer setup. Later launches show the saved profile. MCP clients may display the server’s first-use hint. Automatic display depends on the host. The server cannot save a profile. Then use `preferences show` or `preferences edit`. Setup never overwrites a profile. The [decision guide](decisions.md) explains what each setting controls.

## Upgrade and removal

For the standing installation, remove it with the same Python executable from the same folder before moving the package, replacing its files or switching to a different installation route.

```sh
python3 -IB plugin/run.py codex remove
```

This removes only the recognized block and matching registration. If you edited them, review them manually. User preferences remain. Install from the new checkout or extracted package once. Version 0.8.0 users who already maintain one full rule and a working local server can keep them. The underlying decision policy is unchanged.

For a marketplace plugin, disable or remove `unsaid@unsaid-lab` in the host's plugin manager. Remove the marketplace if you added it solely for this plugin. For a standalone skill, remove only the skill folder you installed. Restart the session. Settings remain separate at `~/.config/unsaid/inbox.preferences.json`. Keep them for reuse or remove that file after confirming it belongs to your installation.
