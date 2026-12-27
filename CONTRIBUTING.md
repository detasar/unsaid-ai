# Contributing

The most helpful issue is a small fictional task that can go right in two different ways. Include two plausible uses, the one decision that separates them and a control where the answer is already present. Say what the recipient would do with the file. If a correct result was spoiled, show a synthetic example of what changed.

Do not include a real transcript, private dataset, account details, environment settings or an access token. Use [private reporting](SECURITY.md) for sensitive findings.

## Working locally

Use a fresh checkout and a POSIX environment. Python 3.10 or newer is recommended for reproducing the study. The router uses only the Python standard library.

```sh
python3 -B -m unittest discover -s tests
python3 -B research/19/recount.py
python3 -B research/19/audit.py
python3 -B research/20/recount.py
python3 -B research/20/audit.py
python3 -B research/20/invariants.py
python3 -B research/19/receipt/stress.py
python3 -B tools/build.py
```

The builder produces three reproducible packages in a new versioned directory under `dist/`. It refuses existing outputs. The archive inventory is explicit. Tests use temporary profiles and synthetic data.

## Evaluating a change

Name a failure mechanism and a competing explanation. Prefer a rule that helps across tasks. Include an example where applying it should make no difference. Keep the original schedule, cases, grades and exclusions intact. Put new tests in a new folder with a protocol written before scoring. Report unnecessary questions and regressions as well as wins. A new benchmark requires separate resources. The offline commands never start a model.
