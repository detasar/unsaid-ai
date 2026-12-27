# Reproduce Study 23

[Findings](README.md) · [Tables](RESULTS.md) · [Original protocol](PLAN.md) · [Amendment](AMENDMENT.md) · [Interpretation](METHODS.md)

Use CPython 3.11 from this directory, with assertions enabled. Only the standard library is required. The first commands check instrument integrity. The last one rebuilds RESULTS.md.

```sh
python3.11 -B test_design.py
python3.11 -B construct.py
python3.11 -B audit_keys.py
python3.11 -B importer.py
python3.11 -B replication.py
python3.11 -B replay.py
python3.11 -B crosscheck.py
python3.11 -B ledger.py
python3.11 -B figure.py
python3.11 -B tables.py
```

The [host check](HOST.md) also needs the plugin directory from the repository. The other checks do not access a host, a subscription, a network service or personal preferences. The included indicators can reproduce selection, acceptance counts, reviewer filtering, paired differences, interval estimates and accounting. They cannot independently establish the quality of unseen question text. A new inference run can differ.

## What was fixed and when

| Record | Scope |
| --- | --- |
| [design.json](design.json) | Local hashes of the candidate space, development bank and protocol before search |
| [choice.json](choice.json) | Frozen selection scores, actors, prompts and winning vector |
| [sealed.json](sealed.json) | Pipeline, controls and original challenge materials, including the withdrawn bank X |
| [amended.json](amended.json) | Replacement [bank Y](challenge.json), generator, second parser, frozen choice and earlier seals |
| [fieldplan.json](fieldplan.json) | Separate [JSON import task](FIELDS.md), intake format and review instrument |

Times record local writes in UTC. These records cannot prove external preregistration. Earlier files remain available for audit. Only Y is used in the amended main comparison. X was withdrawn during collection before comparing outcomes. [Read the reason](AMENDMENT.md). Study results exclude the preliminary instrument pilot and the withdrawn requests.

## Development

- [dev.json](dev.json) contains 24 synthetic families. [DEV.md](DEV.md) describes their construction. [prior.md](prior.md) is the released 0.8.0 skill. The study uses its body without front matter.
- [blits.py](blits.py) regenerates 100 adaptive proposals. [history.json](history.json) records parent, target, vector, gain, reference and per-model scores. Digits index the six lists in [protocol.py](protocol.py). A digit 4 omits a clause. Each model gets equal weight before a separate minimum-model term. Each round has one family. The matched reference is 000000. It differs from the released policy.
- [probes.csv](probes.csv) contains 4,872 scored probes and 111 diagnostic draws. The keys combine run name, model, case, probe type and repetition. Discovery on open and settled briefs uses do and ds. Communication uses co and cs. A and B are substantive replies and N is a non-answer. The two communication repeats receive the same first reference advisory. The search uses a common neutral question for reply probes.
- [selection.csv](selection.csv) contains three candidate vectors on eight disjoint validation families. The historical field `strict` in choice.json denotes the **mechanical** validation count. It does not include masked question approval. The acknowledgement response contributes separately.

### Diagnostic scheduling correction

During search, the scheduler shuffled work and later matched results to the original list by position. Scored observations carried their own identifiers, but the third call could be scheduled on another cell. Of 111 discordant pairs, seven already had the proper diagnostic. We changed selection of the third cell to use the returned identifiers. We requested the remaining 104, reused the original first two and confirmed exact equality of all scored rows, all 100 decisions and the shortlist. [Extra draws](diagnostic-extras.csv) record 15 reference and 89 candidate calls outside the analysis. Thus 4,872 scored + 111 associated diagnostics + 104 surplus = 5,087 development calls in the ledger. Each cost appears once. No third draw replaced an original score. The replay requires a third **exactly** when the original two normalized decisions differ. The panels use a direct future-to-job association.

## Analytical data

| Files | Meaning |
| --- | --- |
| [primary.csv](primary.csv) | 26 paired cases × four actors × two scored starts × seven policies, with diagnostic rows in addition |
| [questions.csv](questions.csv) · [votes.csv](votes.csv) | De-identified keys for exact question strings within a case and individual reviewer votes, including controls |
| [fields.csv](fields.csv) · [field-questions.csv](field-questions.csv) · [field-votes.csv](field-votes.csv) | Separate 12-family import test with its own question IDs and five policies |
| [wide.csv](wide.csv) · [inventory.json](inventory.json) | Four common families on additional GPT configurations. Matching primary rows are reused in tables |
| [packets.csv](packets.csv) · [grouped.csv](grouped.csv) | Status of subscription packets and normalized decisions from complete orders. [Withdrawn calls](withdrawn-packets.csv) have no published outcomes |
| [accounting.csv](accounting.csv) | Aggregate API usage by phase, model and completion status, including the cost of failed instrumentation |

A panel row identifies model (m), effort (e), frozen vector (v), arm, case, task state (s) and repetition (rep). The discovery response or draft (det) can be an ID, two IDs separated by +, a question marker or an invalid response. A field detector reports open or ready. The initial action is a. Continuations b and d follow answers A and B. The response after the acknowledgement is n. A question is `?`, an invalid response is `-` and a branch that never ran is empty. `ok` records both correct reply outputs after asking, or a permitted immediate output on a settled brief. Only open questions on scored starts have a question ID (qid). In each packet z followed by a number identifies the packet, and n followed by a number identifies its item. If any rating changes, the entire packet receives a third draw. Reviewer votes are 1, 0 or x for unreadable. A question needs two reviewers each voting 1 twice.

Input and output tokens (ip, op), summed request time (ms) and their initial-call subtotals exclude user time. Bad counts service issues, invalid indicates any unparsed normalized action. Missing responses fail the relevant step. A missing discovery note can be replaced by a placeholder, so the communicator can still succeed. H reuses S discovery and first action. Per-arm usage includes those shared calls, while the accounting ledger counts each once. Repeated starts and all three alternate replies simulate possible futures, not ordinary single-user cost.

## Reproduction limits

[The instrument](pipeline.py) accepts a completion callback. [The importer](importer.py) tests JSON field output. [Review](review.py) and [field review](field_review.py) contain the rubrics. Raw text, client identifiers, user data and private transport code are excluded. Most tasks are English and a minority are Turkish. No real conversations were used. No files from a private working environment are needed to audit the published arithmetic. Some secret scanners classify a hash beside a name containing the word “keys” as a credential. The entry for audit_keys.py in amended.json is the SHA-256 digest of that public file. replay.py verifies it directly. No scanner exception is installed.

## Additional analysis

- [Fork plan](forkplan.json) records an exploratory comparison added after observing the number of premature choices in the JSON import runs. [The protocol](FORKS.md) describes the five branches. [continuations.csv](continuations.csv) uses source 0 for the common question or 1 and 2 for the original S question on that numbered start. The tuple of family, actor and source identifies the history. The repeated response draw has its own rep. No prior execution contributes to this comparison.
- [briefs.csv](briefs.csv) is a UTF-8 table with a pipe delimiter. All other CSVs use a comma. [Construct](construct.py) renders the common source record. The [independent semantic check](VALIDITY.md) is a model review of the rendered replacement cases. The [separate recount](crosscheck.py) uses only the public CSVs and replacement bank to reconstruct primary scores without importing the scoring pipeline.
- The generator, masking logic and score code are runnable without a provider. The checks use fixed Python random seeds for case order, search proposals and bootstrap resampling. They cannot reproduce model nondeterminism. All decisions shown are synthetic.

- [Confirmation plan](confirmplan.json) freezes a separate [response-only evaluation](REPLICATION.md). [fixtures24.csv](fixtures24.csv) contains authored requests, scripted questions and replies, plus the two allowed codes. [replication.csv](replication.csv) contains fresh observations. Within each case and model, group the five rows with the same policy and scored repetition. In both response tests, A and B are substantive replies, N is a receipt, T adds a detail without settling the choice, and D delegates discretion. Report errors per branch as well as complete blocks.

## Resource use

31,217 API calls, including diagnostic calls, the pilot, the withdrawn bank and graders. Of these 31,094 returned complete, 74 were incomplete and 49 timed out. Only complete text entered the parser. The token estimate at the recorded standard rates is **USD 59.09**. Keeping the local reservation for calls with missing usage raises it to **USD 72.10**. These are estimates. The provider invoice may differ.

| Phase | Requests | Measured USD | With reservations |
| --- | ---: | ---: | ---: |
| branch | 3,393 | 1.92 | 1.92 |
| fgrade | 296 | 0.72 | 0.72 |
| fields | 2,516 | 1.75 | 1.75 |
| grade | 1,163 | 3.45 | 3.45 |
| pilot | 42 | 0.03 | 0.03 |
| primary | 8,389 | 5.84 | 5.84 |
| ref | 704 | 0.49 | 0.49 |
| replicate | 3,901 | 2.72 | 2.72 |
| search | 4,383 | 3.16 | 3.16 |
| select | 1,085 | 0.84 | 0.84 |
| wide | 3,440 | 33.38 | 44.72 |
| withdrawn-primary | 1,338 | 1.18 | 1.18 |
| withdrawn-wide | 567 | 3.62 | 5.31 |

Ref and search cover the BLITS probes. Grade and fgrade count masked review calls for the primary and field panels. Branch and replicate refer to the post hoc continuations. Phase totals may differ by a cent when rounded. The separate subscription test used 28 packets on Y, including 27 usable packets. There were 42 excluded packets from the withdrawn bank and two separate design consultations. None enters the API ledger.
