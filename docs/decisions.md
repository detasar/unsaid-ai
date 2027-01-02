# A question has a cost

Ask where the answer would change the work. If the same output works for every credible use, keep going.

## How the decision travels

```mermaid
flowchart TD
  A[Request, reply or changed evidence] --> B{Would the work change?}
  B -->|No| Z[Continue]
  B -->|Yes| C[Check the brief and permitted sources]
  C --> D{What is unresolved?}
  D -->|Nothing| Z
  D -->|Fact| E[Check the identified source or ask]
  D -->|Preference| F{User owns it or impact reaches threshold?}
  D -->|Permission| H[Hold the action for explicit authority]
  F -->|No| G[Keep the choice reversible]
  F -->|Yes| I[Ask the first decision that matters]
  E --> K[Apply the evidence or reply]
  H --> K
  I --> K
  K --> A
  Z --> J[Inspect the saved result against the decision]
  G --> J
```

On a hold, the host can continue independent work. A host that cannot receive replies asynchronously may have to wait. A partial reply resolves only what it says. Bind it to this task and this revision. If a later instruction changes the goal, reconsider dependent choices.

## Three examples

**A board presentation.** A polished deck that expects a speaker can fail as a document sent ahead. Look for an agenda or sample in the supplied material. If still open, ask “Will you be presenting this live, or should someone be able to read it without you?” A reader needs the rationale on the page. A presenter may need one visual and a short speaking note. Ask about visual style only if it still changes the result. A reference can be easier to give than a style description.

**A code migration.** A repository declares its supported version in a build file. Read it. If a migration could break older clients and there is no compatibility policy, ask about the clients that must still work. Continue preparing fixtures. A request to draft the migration does not authorize applying it to production.

**A spreadsheet export.** The requester answers “one per customer.” Use the stable customer identifier supplied in the schema. Verify the saved rows against it. If one identifier can span regions and the recipient needs a per-region report, isolate that remaining decision. Do not ask for the file type again.

## Tune each stage

In the plugin folder containing `run.py`, run `python3 -IB run.py preferences setup` for the first setup or `python3 -IB run.py preferences edit` to change a saved profile. Choose `customize`, then keep or edit each stage. The final prompt displays the complete profile and asks for confirmation. The choices persist until you edit them.

| Stage | Example | A possible setting |
| --- | --- | --- |
| Intake | Choose the audience and deliverable | Medium, practical |
| Execution | Use authorized project facts while coding | High, detailed |
| Delivery | Check a file format the recipient depends on | Medium, practical |

The defaults are **medium** and **practical** for all stages. User ownership defaults to high impact. Low and medium default to the agent.

- **Sensitivity** is the lowest impact that warrants a preference question. Low includes minor edits. Medium includes changed meaning or significant rework. High covers unusable outcomes or costly reversals.
- **Ownership** lets the user reserve decisions by impact, even below the threshold. Agent ownership still respects the threshold. Neither setting can waive a permission or guess an indispensable fact.
- **Strategy** determines where to look. Practical checks the conversation and a specifically identified local fact. Detailed also considers relevant authorized local material. Research can check authorized external facts. Online popularity cannot decide an individual's taste.
- **Channel** defaults to this session. The local watcher, Telegram, email and WhatsApp choices are hints. Only an authorized host can provide [delivery](relay.md). The default router has no sender.

Terminal presets are optional. **Balanced** uses the three example rows above, **quiet** uses high and practical throughout, and **sensitive** uses low and research. Each preset uses this session. Choose `later` to leave settings untouched. A human who has chosen balanced can initialize a missing profile with `python3 -I -B plugin/run.py preferences first-use balanced --confirm`. This never replaces a profile. Only use it after the user selects that preset. [Study 21](../research/21/) found insufficient evidence for overriding a person's choices with benchmark scores.

A complete profile can also be imported with `preferences set --file profile.json --confirm` after human review. Supply the inner `profile` object returned by `preferences show`, including all three stages. Files are limited to 8 KiB. Keep them outside the repository. A concurrent change cancels a conflicting save. A profile read never writes a file.

## Host contract

The model finds differences in meaning. The router applies deterministic rules to the supplied observations. It cannot see missing observations. A host should keep private drafts, prompts and personal data out of tool arguments.

- Supply `stage`, `basis` and up to three `observations`, with the dependency first. Use `given` for decisive evidence, `delegated` for explicit discretion, `shared` for a common result, and `open` for unresolved differences.
- Choose the basis for the decision that remains. An unresolved preference requires `open` even when its impact falls below the threshold for asking. If both uses lead to the same result, there is no preference to route. Skip the call when nothing remains to resolve. Reserve an empty observation list for an explicit settings check.
- Each observation includes a short `key`, `kind`, `impact`, `solvable_by`, `question` and `dependent_action`. Use a specific authorized source for a fact. If the source is missing or inconclusive, change `solvable_by` to `user` and reevaluate.
- Resolve the first blocking observation. A pending source check can suppress a later question. The host must **send** any question selected in `next`, validate the reply and track pending decisions. The router neither records acceptance nor grants authority.
- A failed tool call settles nothing. Keep consequential work on hold and use the verified conversation. Never take a tool recommendation as permission to send, delete or publish anything.

The package does not automatically order a second model review. In [Study 19](../research/19/), a reviewer could introduce a defect as well as repair one.
