# Contributing to Unsaid

[Home](./) · [Documentation](docs/) · [Research guide](research/) · [Private security reporting](SECURITY.md)

## Send a counterexample

A useful report shows where asking would change the work and where the same question would waste someone's time. Invent a small task. You can copy this outline into a [new issue](https://github.com/detasar/unsaid-ai/issues/new).

- **Request.** What did the assistant receive?
- **Two plausible uses.** What would the recipient do differently with the result?
- **Evidence.** Which details are already available to the assistant? Which choice belongs to the person?
- **Expected behavior.** What should the assistant ask, check or do directly?
- **Control.** Change one detail so the question becomes unnecessary.
- **Observed outcome.** What did the assistant do? What, if anything, needed correction?

A reply can introduce a third option or withdraw the request. Include that turn if it changes the interpretation. For example, after being asked “slides or a memo?” the requester might cancel the meeting and ask for an email.

**Use fictional data throughout.** Keep transcripts, original files, credentials, private settings and account details out of issues and pull requests. [Report sensitive findings privately](SECURITY.md).

## Working locally

Run the offline suite from the repository root on macOS or Linux. Python 3.11 is a convenient choice for the study scripts as well. The plugin itself uses only the Python standard library.

```sh
python3 -B -m unittest discover -s tests
```

For a package change, run `python3 -B tools/build.py` in a fresh checkout. The builder uses an explicit list of files and creates three deterministic ZIPs and their checksums in a versioned subdirectory of `dist/`. It refuses to overwrite an existing build.

For Codex integration changes, see the [isolated first-request test](research/104/#reproduce-a-smaller-end-to-end-check). It needs a local Codex CLI. The standard test suite uses temporary profiles and synthetic data.

## Check a research result

Run these commands from the repository root with Python 3.11 and assertions enabled. They use recorded evidence without calling a model. Start with [Study 103](research/103/) to see the scorer and an independent recount of the same comparison.

```sh
python3.11 -IB research/103/test_scoring.py
python3.11 -IB research/103/score.py
python3.11 -IB research/103/verify_delivery.py
python3.11 -IB research/103/diagnostics.py
```

<details>
<summary>Earlier offline checks for Studies 19–24</summary>

```sh
python3.11 -B research/19/recount.py
python3.11 -B research/19/audit.py
python3.11 -B research/19/receipt/stress.py
python3.11 -B research/20/recount.py
python3.11 -B research/20/audit.py
python3.11 -B research/20/invariants.py
python3.11 -B research/21/recount.py
python3.11 -B research/21/budget.py
python3.11 -B research/22/replay.py
python3.11 -B research/23/replay.py
python3.11 -B research/23/crosscheck.py
python3.11 -B research/24/replay.py
python3.11 -B research/24/crosscheck.py
```

Each data guide explains what a row represents and which results can be independently checked. [19](research/19/DATA.md) · [20](research/20/DATA.md) · [21](research/21/DATA.md) · [22](research/22/DATA.md) · [23](research/23/DATA.md) · [24](research/24/DATA.md)

</details>

## Evaluating a change

Describe a general cause for the failure and the strongest competing explanation. Give the simpler approach the same information and question budget. Check a new task, a case where the proposed change should do nothing, and a case where it might damage a correct result.

Preserve old tasks, grades, missing observations and corrections. For new experiments, write the protocol before scoring and keep the results in a separate directory. Report losses and unnecessary questions alongside gains. State who supplied each decisive fact. Add an entry to the [research guide](research/) that explains what changed and what the evidence leaves unresolved.
