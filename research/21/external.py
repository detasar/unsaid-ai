"""Recount the external benchmark stress test without storing external prompts."""
from similarity import D, MODELS, IDS, smoothed, top_half, data
from budget import records, outcomes
from statistics import mean
import csv
import json
import random


def run():
    values = records()
    with (D / "external.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 216 and len(set(r["item_hash"] for r in rows)) == 72
    matrix = json.loads((D / "external_similarity.json").read_text())
    assert len(matrix) == 52 and all(len(x)==72 for x in matrix)
    top = [sorted([(x,j+1) for j,x in enumerate(row)], reverse=True)[:5] for row in matrix]
    groups = {}
    for r in rows:
        assert int(r["correct"]) <= int(r["valid"])
        groups.setdefault(r["subject"], set()).add(int(r["id"])-1)
    assert len(groups)==6 and all(len(g)==12 for g in groups.values())
    weights = [{name:mean(sorted((max(0,row[i]) for i in ids),reverse=True)[:5])
                for name,ids in groups.items()} for row in matrix]
    results = {}
    for m in MODELS:
        r = sorted((x for x in rows if x["model"]==m),key=lambda x:int(x["id"]))
        assert [int(x["id"]) for x in r] == list(range(1,73))
        risk = [1-int(x["correct"]) for x in r]
        domains = {g:mean(risk[i] for i in ids) for g,ids in groups.items()}
        subject = [sum(w[g]*domains[g] for g in groups)/sum(w.values()) if sum(w.values()) else mean(risk)
                   for w in weights]
        print(m, "correct",72-sum(risk),"valid",sum(int(x["valid"]) for x in r),
              {g:round(12*(1-p)) for g,p in domains.items()})
        item = smoothed(top, risk)
        host = data("twins",m)("T","asked")
        for name, scores in [("random", [0]*52),("subject", subject),("item",item),
                             ("host",host),("host+subject",[2*h+p for h,p in zip(host,subject)]),
                             ("host+item",[2*h+p for h,p in zip(host,item)])]:
            wt = top_half(scores)
            assert abs(sum(wt)-26)<1e-6
            correct = []
            for i,w in zip(IDS, wt):
                direct, asked = outcomes(values, m, i)
                correct.append(direct*(1-w)+asked*w)
            results.setdefault(name,[]).append(correct)
            print(m,name,round(sum(correct),3),round(sum(wt[26:]),3))
    rng=random.Random(2144)
    for a,b in [("subject","random"),("item","random"),("host+subject","host"),("host+item","host")]:
        delta=[100*mean(results[a][m][j]-results[b][m][j] for m in range(3)
                        for j in (i,i+26)) for i in range(26)]
        boot=sorted(mean(rng.choices(delta,k=26)) for _ in range(10000))
        print(f"{a} minus {b} {mean(delta):+.2f} [{boot[249]:+.2f}, {boot[9749]:+.2f}]")


if __name__=="__main__":
    run()
