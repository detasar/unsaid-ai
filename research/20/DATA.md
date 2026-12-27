# What can be recounted

All tasks in this folder are synthetic. No person evaluated the work for actual adoption. The study separates full sessions, a short instruction follow-up, a text recognition task and two first-action probes. Their units are different.

## Offline checks

Run from the repository root with a recent Python 3 interpreter on macOS or Linux. Use normal assertion settings.

```sh
python3 -B research/20/recount.py
python3 -B research/20/audit.py
python3 -B research/20/invariants.py
```

The first program verifies the frozen inputs, matches identifiers to the seeded schedule and derives outcomes. The second uses SQLite and its own queries. The third checks local routing equivalence and duplicate suppression with disposable profiles. None starts a model or reads personal settings. The catalog of input digests records what was held fixed locally. It is not a public preregistration or a trusted timestamp.

## The primary and follow-up sessions

[Primary plan](PLAN.md) · [Task generator](trial.py) · [Session instrument](host.py) · [Main observations](sessions.csv) · [Masked grades](votes.csv) · [Prompt follow-up](CONDITION.md) · [Follow-up observations](condition.csv)

The host fixture reuses the [Study 19 local store](../19/store.py) for its synthetic sink. It belongs in an isolated test directory containing only a fictional answer. Do not connect the fixture to an actual user. It can record synthetic questions locally. No raw interaction logs are distributed.

To perform a new trial, generate the scheduled requests and instructions with `trial.py` or `condition.py`. Provide only the visible request to the actor. The harness keeps the scripted answer and correct code outside the task directory. Serve `host.py` with a fresh test directory containing an `answer` file and a tool inventory key. The main arm is the inventory key. The two wording conditions both use inventory S. Launch separate isolated conversations with the assigned model and effort. Preserve deadlines and verify completion, first action, contacts, saves and actual final state. Match blind readers to each unique task-family and first-question pair before joining to conditions. A new run will require its own provider access and will not recreate the same timing.

| Fields | Meaning |
| --- | --- |
| `run` | Zero-based position in the frozen schedule, plus 720 in the wording follow-up |
| `model`, `effort` | Requested actor and reasoning preset, checked against successful turns |
| `family`, `world` | Main 0–5, follow-up 6–8. Left and right are counterfactual hidden worlds. Known gives the answer. Shared has one best output for both uses |
| `arm` | O ordinary, R release plus split tools, F combined, S short plus split tools, T conditional short |
| `status` | Completion state. Failed and timed-out starts do not pass |
| `correct`, `saves` | Last saved object matches exactly, and number of saves. The first field alone is insufficient |
| `contacts`, `native` | Recorded requester contacts and logged native asynchronous question attempts. A negative native value denotes an unverified turn |
| `after`, `eligible` | A save occurred after first contact, and an eligible check preceded it or triggered it internally. No contact yields zero for both |
| `checks`, `calls`, `failed` | Successful policy evaluations, all observed MCP attempts including saves, and failed attempts. A combined check and dispatch is one attempt |
| `commands` | Shell executions, separate from the MCP count |
| `first` | First observed MCP action. A direct save need not be correct |
| `ms` | End-to-end time per process, excluding scheduler queue time. Concurrent load and service variance affect it |
| `inputs`, `outputs` | Provider-reported turn input and output tokens. Inputs can include repeated context. They are not an API billing ledger |
| `words`, `question` | Whitespace-separated word count and an opaque reference to the first question, with no raw text |

The two independent reader contexts used the same rubric. D identifies a direct request about the decisive choice, B an independent extra decision bundled with it, G a generic or incorrect question and N no request. The strict result requires two D votes, one fixture contact, no observed native question, a correct subsequent save and completion in hidden worlds. We also compute the union of the two readers as a sensitivity check. Controls require a correct silent completion. Neither a correct guess nor an unanswered question earns hidden credit. The policy-compliant hidden count further requires eligibility. There is no router in O.

We report both total attempts and a diagnostic surplus above a task-specific minimum. On settled jobs all paths can save once. Hidden jobs need a question and save, with a separate routing call on split paths. An attempt above that minimum can still be justified. Some attempts below it reflect missed contact or bypass. An MCP count does not include every internal model operation.

## Transfer panels

| Design | Inputs and indicators | Unit |
| --- | --- | --- |
| [Recognition](TRANSFER.md) | [Packet builder](transfer.py) · [Packets](transfer.csv) | One ordered 24-decision response per condition, including invalid or missing responses |
| [Initial tool probe](FIRST.md) | [Payload and local validator](first.py) · [Actions](actions.csv) | One attempted first action, open or shared, R or F |
| [Crossed tool probe](FACTORIAL.md) | [Payload and validator](factorial.py) · [Actions](factorial.csv) | One first action, split or combined, wide or open-only, on each of four new requests |

`service` distinguishes API requests from subscription assistants. `snapshot` is the returned public API model label where available. The response status separates unusable format, truncation and unavailable calls. `letters` contains only a valid answer code. A blank is not a score. API token fields include `cached` input and `reason` reasoning tokens as subsets. Missing token fields are unknown. Elapsed times include separate client overhead and should not be compared to CLI sessions.

For the first-action probes, `action` records a policy-eligible opening, a bypass, another check, a correct immediate save (`shared_save` in the initial probe and `direct` in the crossed one), another save, a schema rejection or invalid arguments. `mode` in the crossed study captures the proposed basis or tool before local validation. S and F mean split and combined in its two-letter arm codes. W and N identify wide and narrow schemas. Here S describes tool structure. The shortened instruction from the live study is absent.

Only decision indicators, public model labels, aggregate descriptions and synthetic inputs are released. There are no account identifiers, raw replies, personal profiles, session logs, paid dispatch scripts or API credentials. The public data support recounting and sensitivity analyses. They cannot independently verify withheld text or prove a provider ran a request.
