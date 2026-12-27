"""Equal-budget replay. Run after similarity.py from any directory."""
import csv
import json
import random
from statistics import mean
from similarity import D, IDS, MODELS, data, diff, smoothed, sparse, top_half
from forced import task


def records():
    with (D / "fixed.csv").open() as f:
        rows = list(csv.DictReader(f))
    values = {(r["model"], int(r["case"]), r["world"]): r["output"] for r in rows}
    assert len(rows) == len(values) == 390
    assert all(v in ("A", "B", "invalid") for v in values.values())
    return values


def outcomes(values, model, i):
    goal = task(i)[-1]
    worlds = "AB" if goal == "?" else goal
    return tuple(mean(int(values[model, i, w if asked else "-"] == w)
                      for w in worlds) for asked in (False, True))


def compare():
    values = records()
    raw = json.loads((D / "neighbors.json").read_text())
    assert all(task(i)[1] == task(i+26)[1] for i in range(1, 27))
    # Same string, same score. No exploitation of floating point jitter.
    field = {}
    short = [field.setdefault(task(i)[1], raw["dense-field"][i-1]) for i in IDS]
    assert short[:26] == short[26:]
    dense = raw["dense"]
    train = [data("original", m) for m in MODELS]
    risks = [[1-x for x in t("O")] for t in train]
    pooled = list(map(mean, zip(*risks)))
    estimates = {}
    print("Each allocation uses 26 simulated questions. Fractional ties are expectations.")
    print("model | priority | expected correct out of 52 | settled contacts")
    for k, m in enumerate(MODELS):
        direct, ask = zip(*(outcomes(values, m, i) for i in IDS))
        test = data("twins", m)
        signal = test("T", "asked")
        risk = smoothed(dense, risks[k])
        gain = smoothed(dense, diff(train[k]("T"), train[k]("O")))
        rules = {
            "random": [0]*52, "sparse": smoothed(sparse(0), risks[k]),
            "short": smoothed(short, risks[k]), "dense": risk, "gain": gain,
            "pooled": smoothed(dense, pooled), "swapped": smoothed(dense, risks[(k+1)%3]),
            "host": signal, "hybrid": [2*s+r for s, r in zip(signal, risk)],
            "hybrid-gain": [3*s+r for s, r in zip(signal, gain)],
        }
        for rule, priority in rules.items():
            weights = top_half(priority)
            assert abs(sum(weights)-26) < 1e-6
            expected = [a+w*(b-a) for a, b, w in zip(direct, ask, weights)]
            estimates.setdefault(rule, []).append(expected)
            print(f"{m} | {rule} | {sum(expected):.2f} | {sum(weights[26:]):.2f}")
    rng = random.Random(212004)
    print("Fixed-allocation cluster bootstrap. Mean difference in percentage points.")
    for a, b in [("dense","random"), ("dense","pooled"), ("dense","swapped"),
                 ("gain","random"), ("host","random"), ("hybrid","host"), ("hybrid-gain","host")]:
        delta = [100*mean(estimates[a][m][j]-estimates[b][m][j]
                          for m in range(3) for j in (i,i+26)) for i in range(26)]
        boot = sorted(sum(rng.choices(delta, k=26))/26 for _ in range(10000))
        print(f"{a} minus {b}: {mean(delta):+.2f} [{boot[249]:+.2f}, {boot[9749]:+.2f}]")


if __name__ == "__main__":
    compare()
