"""Offline development-neighbor error estimates for held-out primary requests."""

from collections import defaultdict
import math
import random
from statistics import mean

from protocol import TIERS


def _grams(text):
    text = " ".join(text.lower().split())
    return {text[i:i + 3] for i in range(max(0, len(text) - 2))}


def _cosine(left, right):
    if not left or not right:
        return 0.0
    return len(left & right) / math.sqrt(len(left) * len(right))


def _brier(rows, predictions):
    return mean((predictions[i] - (1 - row["ok"])) ** 2
                for i, row in enumerate(rows))


def _bootstrap_interval(deltas, seed=22022, draws=4000):
    """Percentile interval, resampling families while retaining all repeats."""
    grouped = defaultdict(list)
    for family, delta in deltas:
        grouped[family].append(delta)
    families = sorted(grouped)
    if not families:
        return [None, None]
    family_means = {family: mean(grouped[family]) for family in families}
    rng = random.Random(seed)
    samples = []
    for _ in range(draws):
        chosen = [rng.choice(families) for _ in families]
        samples.append(mean(family_means[family] for family in chosen))
    samples.sort()
    return [samples[int(.025 * (draws - 1))],
            samples[int(.975 * (draws - 1))]]


def evaluate(dev, bank, training, primary):
    """Predict first-action error for actors observed in both partitions."""
    table = defaultdict(list)
    for r in training:
        if r['name']=='BLR' and r['kind'] in ('open','settled') and r['rep'] <= 2:
            table[r['case'],r['kind'],r['m']].append(1-r['ok'])
    models = TIERS
    briefs = {(c['id'],k):_grams(c[k]) for c in dev for k in ('open','settled')}
    targets = {c['id']:c for c in bank}
    assert set(targets).isdisjoint(c['id'] for c in dev)
    assert all(len(table[i,k,m]) == 2 for i,k in briefs for m in models)
    rates = {key:mean(v) for key,v in table.items()}
    pooled = {(i,k):mean(rates[i,k,m] for m in models) for i,k in briefs}
    priors = {m:mean(rates[i,k,m] for i,k in briefs) for m in models}
    base = mean(priors.values())
    test, historical, pooled_neighbor, model_neighbor = [], [], [], []
    for r in primary:
        m = r['m']
        if r['arm']!='R' or r['rep']>2 or m not in models:
            continue
        correct = int(r['action']=='ask') if r['s']=='open' else r['ok']
        test.append(dict(r,ok=correct))
        grams = _grams(targets[r['case']][r['s']])
        near = sorted(briefs,key=lambda x:(-_cosine(grams,briefs[x]),x))[:5]
        historical.append(priors[m])
        pooled_neighbor.append((sum(pooled[x] for x in near)+3*base)/8)
        model_neighbor.append((sum(rates[i,k,m] for i,k in near)+3*priors[m])/8)
    assert len(test)==len(bank)*len(models)*4
    strategies = {
        "historical_model_mean": historical,
        "pooled_neighbors": pooled_neighbor,
        "model_neighbors": model_neighbor,
    }
    result = {"n_instances": len(test), "n_families": len({r["case"] for r in test}),
              "strategies": {}}
    for name, predictions in strategies.items():
        by_model = {}
        for model in models:
            indices = [i for i, row in enumerate(test) if row["m"] == model]
            if indices:
                by_model[model] = mean((predictions[i] - (1 - test[i]["ok"])) ** 2
                                       for i in indices)
        result["strategies"][name] = {
            "brier": _brier(test, predictions),
            "by_model": by_model,
        }

    baseline = strategies["historical_model_mean"]
    for name in ("pooled_neighbors", "model_neighbors"):
        paired = [(row["case"], (strategies[name][i] - (1 - row["ok"])) ** 2
                   - (baseline[i] - (1 - row["ok"])) ** 2)
                  for i, row in enumerate(test)]
        by_model_delta = {}
        for model in models:
            vals = [delta for row, delta in zip(test, [x[1] for x in paired])
                    if row["m"] == model]
            if vals:
                by_model_delta[model] = mean(vals)
        result.setdefault("paired_delta_vs_historical", {})[name] = {
            "mean_brier_delta": mean(delta for _, delta in paired),
            "family_bootstrap_95pct": _bootstrap_interval(paired),
            "by_model": by_model_delta,
        }
    return result
