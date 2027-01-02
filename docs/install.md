# Install Unsaid

[Home](../) · [Check a download](#verify-a-download) · [Test a request](#test-a-request) · [Settings](#preferences) · [Remove](#upgrade-and-removal)

**Using ChatGPT in a browser?** [Try the full instructions with a sample request](../README.md#try-it). For your own task, replace the sample with what you want done. This uses your existing chat. No installation or saved Unsaid settings are involved.

## Which file do I need?

Choose **one** route. Three downloads are available because they serve different purposes. You can skip the source code archives on the release page.

| Goal | Get this | How it starts |
| --- | --- | --- |
| Ask for help on demand in Codex | [`unsaid-skill.zip`](#standalone-skill) | Type `$unsaid` with your request in that project. |
| Share a rule with one project | [`AGENTS.md`](#a-project-rule-or-another-host) | The assistant reads the project instructions when the host loads them. |
| Apply saved preferences across local Codex sessions | [`unsaid-plugin.zip`](#standing-installation-for-local-codex) | Install once and start a new session. |

Only the plugin uses Python. It runs locally with the standard library. Your assistant still uses its usual provider. The plugin has no account or second model. [Claude Code](#claude-code), the [Codex marketplace](#manual-codex-plugin) and [other tools](#a-project-rule-or-another-host) have separate setup instructions.

## Standalone skill

1. [Download unsaid-skill.zip](https://github.com/detasar/unsaid-ai/releases/download/v0.9.0/unsaid-skill.zip) and [verify it](#verify-a-download).
2. Extract the ZIP. Put the **`unsaid` folder** containing `SKILL.md` into `.agents/skills/` under the root of your project. Create those directories if needed. The resulting file should be `.agents/skills/unsaid/SKILL.md`.
3. Open a new Codex session in that project. Type `$unsaid` followed by [the studio request](#test-a-request) or your own task.

The host may also select the [skill](../plugin/skills/unsaid/SKILL.md) automatically. This route has no background service or saved profile. For instructions at the start of each local Codex session, use the plugin instead.

## Standing installation for local Codex

This route affects **all projects that use the same Codex home**. It adds a marked section to the user-level `AGENTS.md` file and registers a local tool named `unsaid`. The model identifies the missing decision. The tool applies your settings. Each installation should use a single copy of the rule.

### Before you start

You need macOS or Linux with the Codex command-line tool and Python 3.9 or newer. In a terminal, check that both commands print a version. The recorded setup test used Codex CLI 0.177.4.

```sh
codex --version
python3 --version
```

If either command is missing, use the [chat option](../README.md#try-it) while you set up the prerequisites. [Already have Unsaid?](#upgrade-and-removal) Check the active installation before adding anything.

### Install from the ZIP

[Download unsaid-plugin.zip](https://github.com/detasar/unsaid-ai/releases/download/v0.9.0/unsaid-plugin.zip) and [check the download](#verify-a-download). Extract it to a permanent folder only trusted users can edit. Open a terminal **in the extracted folder where you can see `run.py`**. Keep that folder and Python executable in place.

```sh
python3 -IB run.py codex install
```

The installer preserves existing instructions and leaves your preferences alone. This route needs no marketplace or hook approval. [Using Git?](#using-git-instead-of-the-zip)

### Check the installation

Run this in the same folder. The installer also runs this check automatically.

```sh
python3 -IB run.py codex check
```

Look for **“One full standing rule in a clean Codex startup preview. The local decision tool is ready.”** Open a fresh Codex session and [test a request](#test-a-request) without mentioning Unsaid.

This check verifies the managed instructions, a clean startup preview with hooks disabled, the registered command and the tool advertised by the package. A workspace override, another Codex home or an organization policy may change what reaches a real session. Use this command only for the standing installation.

### If setup stops

- **Existing rule or server.** Keep a working custom setup or remove the old integration using its own procedure first. Setup refuses to overwrite a manual block, an edited rule or another server.
- **Global override.** Codex may prefer `AGENTS.override.md`. Use one manual rule in the active file if you maintain it yourself. Linked configuration files, unusual permissions and unsupported CLI versions may require manual setup.
- **Incomplete startup preview.** Check the instruction size limit, duplicate rules and which Codex home the application uses. Setup attempts to undo its own changes on failure. Restart after resolving the reported issue.
- **The assistant still guessed.** Check whether the rule reached a fresh session, then whether the question would materially change the result. Unsaid cannot force the model to notice every private preference.

## Test a request

In a fresh session, send the following. Add `$unsaid` at the start **only** for the standalone skill. For ordinary chat, use the [complete example](../README.md#try-it), which already includes this request.

```text
Team A used the studio from 09:00 to 10:00.
Team B used it from 09:30 to 11:00.
Put one usage total in minutes in the report.
```

1. **Missing purpose.** The assistant should ask how to count the overlap. Reply “Studio occupancy.” The report should say **120 minutes**. If you reply “Sum the bookings” instead, it should say **150 minutes**.
2. **Purpose supplied.** In a fresh session, use the same setup and append “Report studio occupancy, counting overlap once” to the request. Expect **120 minutes** without another question.

For the standing installation or an enabled plugin, look for a successful `unsaid_route` call on the open request if the host shows tool activity. A question by itself cannot prove that the tool ran. If no call appears, [check the installation](#check-the-installation) or [review the marketplace hook](#manual-codex-plugin) as appropriate. Even a working installation can miss a decision.

## Preferences

From the folder containing `run.py`, open the interactive setup in a terminal. You can skip setup to use the temporary defaults of medium sensitivity and practical checks at every stage.

```sh
python3 -IB run.py preferences setup
```

Choose `balanced` to ask about medium-impact preferences at the start and end and high-impact ones during work. Choose `quiet` for high throughout, `sensitive` to include minor choices, `customize` to select each stage or `later` to skip. Review the profile and enter `yes` to save. [How the thresholds work](decisions.md#tune-each-stage).

- **View** with `python3 -IB run.py preferences show`. A result of `"available": false` with `"profile": null` means no profile is saved. Temporary defaults apply.
- **Change** with `python3 -IB run.py preferences edit`. The setup command preserves an existing profile.

The local tool sends no messages. Email, Telegram and WhatsApp need a separate [host integration](relay.md).

## Verify a download

Save [SHA256SUMS.txt](https://github.com/detasar/unsaid-ai/releases/download/v0.9.0/SHA256SUMS.txt) next to the ZIP from [release v0.9.0](https://github.com/detasar/unsaid-ai/releases/tag/v0.9.0). Before extracting it, open a terminal in your download folder and run the command for the file you chose.

| File | macOS | Linux with GNU coreutils |
| --- | --- | --- |
| Plugin | `shasum -a 256 unsaid-plugin.zip` | `sha256sum unsaid-plugin.zip` |
| Skill | `shasum -a 256 unsaid-skill.zip` | `sha256sum unsaid-skill.zip` |
| [Project rule ZIP](https://github.com/detasar/unsaid-ai/releases/download/v0.9.0/unsaid-agents-md.zip) | `shasum -a 256 unsaid-agents-md.zip` | `sha256sum unsaid-agents-md.zip` |

Compare the entire string of 64 characters to the line for that filename. Stop if it differs. This checks the downloaded bytes. Review executable hooks separately.

## Using Git instead of the ZIP

For the full repository, use Git in a folder where you want to keep it. The message about a detached HEAD is normal when selecting a release tag.

```sh
git clone --depth 1 --branch v0.9.0 https://github.com/detasar/unsaid-ai.git
cd unsaid-ai
```

For a [marketplace](#manual-codex-plugin) or [Claude Code](#claude-code) installation, stay here and follow that section. For a standing installation, run `cd plugin` first, then use the same `run.py` commands as the ZIP instructions, including for settings and removal.

## Manual Codex plugin

Use this alternative if you prefer managing plugins and trust through the Codex interface. [Get the repository](#using-git-instead-of-the-zip). Run both commands from its top folder.

```sh
codex plugin marketplace add "$PWD"
codex plugin add unsaid@unsaid-lab
```

Keep the checkout. Review the Unsaid **SessionStart** command in `/hooks` or **Settings → Hooks** and trust it only after review. Then start a fresh local session. A changed command or script may require review again. If the hook is disabled, untrusted or unavailable, skill discovery alone will not supply the full policy. The [hook](../plugin/hooks/hooks.json) adds the same policy and tool contract to startup context. It ignores the hook input and never opens a transcript. This is a manual local installation, outside the public plugin directory. See [OpenAI’s bundled hook guidance](https://developers.openai.com/plugins/build/plugins#bundled-mcp-servers-and-lifecycle-hooks).

## Claude Code

Keep a [local copy of the repository](#using-git-instead-of-the-zip). Add it as a marketplace from its top folder, then switch to the project where you want to use Unsaid before running the second command. Local scope applies to the current project on this machine.

```sh
claude plugin marketplace add "$PWD"
```

In your project folder, run the installation command.

```sh
claude plugin install unsaid@unsaid-lab --scope local
```

Review the bundled hook and reopen the session. Check the loaded skills and tools. This release’s startup measurements are for local Codex. This release has no corresponding Claude Code startup or answer-quality measurement.

## A project rule or another host

Open [the project rule](../integrations/AGENTS.md) in **Raw** view so the start and end markers are visible. Copy everything, including both markers, to the end of your project’s `AGENTS.md` file. Create the file in the project root if needed. Preserve any existing instructions and avoid adding a second copy. To undo, remove only the marked block. This gives a host the decision policy when it loads the file. It cannot enforce invocation, save preferences or deliver notifications by itself.

If your host supports local stdio MCP, register a server named `unsaid`, executable `python3` and arguments `["-I", "-B", "/absolute/path/to/plugin/run.py", "mcp"]`. Supply the instruction from `python3 -I -B plugin/run.py instructions` to the host. The server reads one JSON-RPC message per line. It advertises one read-only tool, `unsaid_route`.

| Environment | How to try it | Evidence boundary |
| --- | --- | --- |
| Antigravity or another skill host | Load the skill body into a project rule, or point the host to the extracted skill | Text instructions only. No native startup claim |
| Grok or a chat interface | Paste the skill body as an instruction, when supported | No native integration tested |
| Ollama | Give the skill body to the client as a system instruction. A separate client must execute tools and handle replies | Two local builds completed synthetic text trials in [Study 21](../research/21/). No native client integration is implied |
| ChatGPT | [Copy the full instructions](../README.md#try-it) into a new chat | No hosted service, remote connector or directory listing is included |

## Upgrade and removal

**Standing installation.** Before moving the folder, changing Python or upgrading, use the original folder and Python executable.

```sh
python3 -IB run.py codex remove
```

Expect **“No managed Unsaid installation remains.”** This removes the recognized instruction block and matching registration. Your preferences remain in `~/.config/unsaid/inbox.preferences.json`. To upgrade, install the new version once and start a fresh session.

**Manual or edited installation.** Keep a working custom setup or review its original removal steps. The installer refuses to overwrite edited instructions or a different registration. Version 0.8.0 users who already maintain one complete rule and a working local server can keep them. The underlying decision policy is unchanged.

**Other routes.** Disable or remove `unsaid@unsaid-lab` in the host's plugin manager. Remove its marketplace only if you added it solely for Unsaid. For a standalone skill, remove the installed `unsaid` folder. For a project rule, remove just the marked block. Restart the session.
