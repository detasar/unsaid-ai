"""Stratified sensitivity of the CLAMBER result to item selection."""
from statistics import mean, median
import random
import csv
import json
from ambiguity import hits
from similarity import D, MODELS, smoothed


def run():
    rows = []
    for table in ("ambiguity.csv", "additional.csv"):
        with (D/table).open() as f:
            rows += list(csv.DictReader(f))
    assert len(rows)==972
    lengths = json.loads((D/"lengths.json").read_text())
    assert len(lengths)==324
    errors, predictions = [], []
    for m in MODELS:
        actor = sorted((r for r in rows if r["model"]==m), key=lambda r:int(r["id"]))
        assert [int(r["id"]) for r in actor]==list(range(1,325))
        assert len({r["index"] for r in actor})==324
        labels = [(r["category"],int(r["target"]),int(r["index"])) for r in actor]
        if errors:
            assert labels==reference
        reference = labels
        y = [t[1] for t in labels]
        val = [int(r["response"]) for r in actor]
        predictions.append(val)
        errors.append([int(a!=b) for a,b in zip(val,y)])
    assert all(sum(y[i:i+108])==54 for i in (0,108,216))
    rng = random.Random(210011)
    for first,name in [(108,"amb_neighbors.json"),(216,"additional.json")]:
        group = slice(first,first+108)
        near = json.loads((D/name).read_text())[:108]
        assert len(near)==108 and all(1<=j<=108 for row in near for _,j in row)
        print(name,"median characters",median(lengths[group]),"nearest cosine >=0.95",
              sum(row[0][0]>=0.95 for row in near))
        strata = {}
        for i, (g,q,_) in enumerate(labels[group]):
            strata.setdefault((g,q),[]).append(i)
        assert len(strata)==6 and all(len(s)==18 for s in strata.values())
        # Weight by distance in characters. Equal distances get equal weight.
        by_length = []
        for n in lengths[group]:
            candidates = [(1/(1+abs(n-l)),j+1) for j,l in enumerate(lengths[:108])]
            cutoff = sorted(candidates, reverse=True)[4][0]
            by_length.append([(w,j) for w,j in candidates if w>=cutoff])
        print("Required at 54: neighbors",round(hits(smoothed(near,y[:108]),y[group]),2),
              "length",round(hits(smoothed(by_length,y[:108]),y[group]),2))
        losses = {}
        for k,m in enumerate(MODELS):
            train = errors[k][:108]
            others = [mean(errors[j][i] for j in range(3) if j!=k) for i in range(108)]
            probes = {"constant":[mean(train)]*108,"length":smoothed(by_length,train),
                      "own":smoothed(near,train),"others":smoothed(near,others),
                      "pooled":smoothed(near,[mean(v) for v in zip(train,others,others)])}
            for rule, p in probes.items():
                losses.setdefault(rule,[]).append([(a-b)**2 for a,b in zip(errors[k][group],p)])
            print(m, "correct",108-sum(errors[k][group]),"invalid",predictions[k][group].count(-1),
                  "required",round(hits(predictions[k][group],y[group]),2),
                  "Brier", {key:round(mean(values[-1]),4) for key,values in losses.items()})
        for source in ("constant","length","others"):
            savings = [mean(losses[source][k][i]-losses["own"][k][i] for k in range(3)) for i in range(108)]
            draws = sorted(sum(savings[i] for s in strata.values()
                               for i in rng.choices(s,k=len(s)))/108 for _ in range(10000))
            print(f"{source} minus own {mean(savings):+.4f} [{draws[249]:+.4f}, {draws[9749]:+.4f}]")


if __name__ == "__main__":
    run()
