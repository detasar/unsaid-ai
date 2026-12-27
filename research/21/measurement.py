"""Repetition, ordering and a different criterion for the same export."""
from statistics import mean, median
import csv
import random
from similarity import D, IDS, MODELS, data, top_half
from budget import outcomes, records


def run():
    base = records()
    with (D / "measures.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows)==len({(r["model"],r["case"],r["variant"]) for r in rows})==468
    gold = [int(i<=26) for i in IDS]
    estimates = {}
    for m in MODELS:
        original = data("twins",m)("T","asked")
        print(m,"original correct", sum(a==b for a,b in zip(gold,original)),
              "pairs",sum(a==1 and b==0 for a,b in zip(original,original[26:])))
        rules = {"original":original}
        for variant in ("repeat","reverse","test"):
            observed = sorted((r for r in rows if r["model"]==m and r["variant"]==variant),
                              key=lambda x:int(x["case"]))
            assert [int(r["case"]) for r in observed]==list(IDS)
            flag = [int(r["flag"]) for r in observed]
            assert set(flag) <= {0,1,-1}
            scores = [x if x>=0 else .5 for x in flag]
            rules[variant] = scores
            rules["original+"+variant] = [2*x+y for x,y in zip(original,scores)]
            table = [(x==a,x==b) for x,a,b in zip(gold,original,flag)]
            print(variant, "correct", sum(b for a,b in table),
                  "pairs",sum(a==1 and b==0 for a,b in zip(flag,flag[26:])),
                  "corrected",table.count((False,True)),"spoiled",table.count((True,False)),
                  "shared failures",table.count((False,False)), "invalid",flag.count(-1),
                  "tokens",sum(int(r['inputs'])+int(r['outputs']) for r in observed),
                  "median ms",median(int(r["ms"]) for r in observed))
        for rule,scores in rules.items():
            w = top_half(scores)
            assert abs(sum(w)-26)<1e-7
            results = []
            for i,p in zip(IDS,w):
                a,b = outcomes(base,m,i)
                results.append(a+p*(b-a))
            estimates.setdefault(rule,[]).append(results)
            print(rule,"expected correct",round(sum(results),3),
                  "settled contacts",round(sum(w[26:]),3))
    rng = random.Random(2170)
    for a,b in [("original+test","original+repeat"),("original+test","original"),
                ("original+repeat","original"),("original+reverse","original"),("test","original")]:
        d = [100*mean(estimates[a][m][j]-estimates[b][m][j] for m in range(3)
                 for j in (i,i+26)) for i in range(26)]
        draws = sorted(sum(rng.choices(d,k=26))/26 for _ in range(10000))
        print(f"{a} minus {b}: {mean(d):+.2f} [{draws[249]:+.2f}, {draws[9749]:+.2f}] pp")


if __name__=="__main__":
    run()
