"""Separate predicting benchmark error, positive labels and value of contact."""
import csv
import json
import random
from statistics import mean, median
from similarity import D, MODELS, IDS, smoothed, top_half, data
from budget import outcomes, records


def hits(priority, target):
    # Expected required cases found with exactly half of the slots.
    k = len(priority)//2
    threshold = sorted(priority)[k]
    tie = (k - sum(x > threshold for x in priority))/priority.count(threshold)
    return sum((tie if x == threshold else float(x > threshold))*y
               for x,y in zip(priority, target))


def run():
    with (D / "ambiguity.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 648
    neighbors = json.loads((D / "amb_neighbors.json").read_text())
    assert len(neighbors) == 160 and all(len(row) == 5 for row in neighbors)
    assert all(1 <= j <= 108 for row in neighbors for _,j in row)
    source, twin = neighbors[:108], neighbors[108:]
    nearest = [row[0][0] for row in source]
    print("CLAMBER test nearest cosine: median", round(median(nearest),3),
          ">=0.95",sum(x >= 0.95 for x in nearest), "max",round(max(nearest),3))
    errors, positives = [], []
    for m in MODELS:
        actor = sorted([r for r in rows if r["model"]==m],key=lambda r:int(r["id"]))
        assert [int(r["id"]) for r in actor] == list(range(1,217))
        gold = [int(r["target"]) for r in actor]
        assert sum(gold[:108]) == sum(gold[108:]) == 54
        assert len({r["index"] for r in actor}) == 216
        if errors:
            assert labels == gold
        labels = gold
        predicted = [int(r["response"]) for r in actor]
        assert all(y in (-1,0,1) for y in predicted)
        errors.append([int(p != y) for p,y in zip(predicted,gold)])
        positives.append(predicted[108:])
    pooled = list(map(mean, zip(*(e[:108] for e in errors))))
    saved = records()
    results = {}
    for k,m in enumerate(MODELS):
        train, test = errors[k][:108], errors[k][108:]
        print(m,"reference/test correct of 108",108-sum(train),108-sum(test),
              "invalid",sum(r["response"] == "-1" for r in rows if r["model"] == m))
        for name, prediction in (("constant",[mean(train)]*108),("individual",smoothed(source,train)),
                                 ("pooled",smoothed(source,pooled))):
            print("Brier",name,round(mean((a-b)**2 for a,b in zip(test,prediction)),4))
        print("Required contacts found of 54: random 27, neighbor labels",
              round(hits(smoothed(source,labels[:108]),labels[108:]),2),
              "own signal",round(hits(positives[k],labels[108:]),2))
        risk, need = smoothed(twin,train), smoothed(twin,labels[:108])
        host = data("twins",m)("T","asked")
        for name, score in (("random",[0]*52),("risk",risk),("need",need),("host",host),
                            ("host+risk",[2*h+p for h,p in zip(host,risk)]),
                            ("host+need",[2*h+p for h,p in zip(host,need)])):
            weights = top_half(score)
            assert abs(sum(weights)-26) < 1e-6
            results.setdefault(name,[]).append([])
            for i,w in zip(IDS,weights):
                direct,ask = outcomes(saved,m,i)
                results[name][k].append(direct+w*(ask-direct))
            print("twins",name,"correct",round(sum(results[name][k]),3),
                  "settled contacts",round(sum(weights[26:]),2))
    rng = random.Random(212128)
    for a,b in (("risk","random"),("need","random"),("host+risk","host"),("host+need","host")):
        delta = [100*mean(results[a][k][j]-results[b][k][j]
                 for k in range(3) for j in (i,i+26)) for i in range(26)]
        boot = sorted(sum(rng.choices(delta,k=26))/26 for _ in range(10000))
        print(f"{a} minus {b} {mean(delta):+.2f} [{boot[249]:+.2f}, {boot[9749]:+.2f}]")


if __name__ == "__main__":
    run()
