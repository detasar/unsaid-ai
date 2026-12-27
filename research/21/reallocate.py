"""Post hoc sensitivity. Refit the half-budget cutoff in each resample."""
from budget import records, outcomes
from similarity import IDS, MODELS, data, D
import csv
from random import Random


def run():
    rows = list(csv.DictReader((D / "measures.csv").open()))
    assert len(rows) == 468 and all(int(r["flag"]) in (0,1) for r in rows)
    signal = {(r["model"],int(r["case"]),r["variant"]):int(r["flag"]) for r in rows}
    value = records()
    rules = ["original", "repeat", "reverse", "test"]
    # Precompute the gain of contact in each family and each priority tier.
    tables = []
    for m in MODELS:
        host = data("twins",m)("T","asked")
        gains = {i:b-a for i in IDS for a,b in [outcomes(value,m,i)]}
        tiers = []
        for rule in rules:
            groups = [[] for _ in range(4)]
            for i in IDS:
                order = 2*host[i-1]+(signal[m,i,rule] if rule!="original" else 0)
                groups[order].append(((i-1)%26,gains[i]))
            tiers.append(groups[::-1])
        tables.append(tiers)
    def utility(groups, counts):
        remaining, delivery_gain = 26,0
        for group in groups:
            n = sum(counts[i] for i,_ in group)
            if n:
                delivery_gain += min(remaining,n)/n*sum(counts[i]*g for i,g in group)
                remaining -= min(remaining,n)
            if not remaining:
                break
        assert not remaining
        return delivery_gain
    def run_one(counts):
        return [sum(utility(t[k],counts) for t in tables) for k in range(len(rules))]
    actual = run_one([1]*26)
    print("Added correct files relative to direct action, out of 156")
    print(dict(zip(rules,[round(x,3) for x in actual])))
    dist = []
    rng = Random(2171)
    for _ in range(10000):
        counts = [0]*26
        for i in rng.choices(range(26),k=26):
            counts[i]+=1
        dist.append(run_one(counts))
    for a,b in [(3,1),(3,0),(1,0),(2,0)]:
        samples = sorted(100*(d[a]-d[b])/156 for d in dist)
        print(f"{rules[a]} minus {rules[b]}: {100*(actual[a]-actual[b])/156:+.2f} "
              f"[{samples[249]:+.2f}, {samples[9749]:+.2f}] pp")


if __name__=="__main__":
    run()
