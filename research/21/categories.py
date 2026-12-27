"""Compare model-assigned benchmark categories with the same fixed budgets."""
import csv
from statistics import mean, median
from similarity import IDS, D, MODELS, data, top_half
from budget import outcomes, records
from forced import task


def run():
    with (D / "domains.csv").open() as f:
        domains = list(csv.DictReader(f))
    with (D / "external.csv").open() as f:
        items = list(csv.DictReader(f))
    values = records()
    for m in MODELS:
        host = data("twins",m)("T","asked")
        observed = [r for r in items if r["model"]==m]
        err = {g:mean(1-int(r["correct"]) for r in observed if r["subject"]==g)
               for g in set(r["subject"] for r in observed)}
        for j, view in enumerate(("full","short")):
            rows = [r for r in domains if r["view"]==view and r["model"]==m]
            topics = {task(int(r["case"]))[j]:r["subject"] for r in rows}
            assert len(topics)==len(rows)
            mapped = [topics[task(i)[j]] for i in IDS]
            risk = [err.get(v,mean(err.values())) for v in mapped]
            for hybrid in (False,True):
                weights = top_half([x+2*y*hybrid for x,y in zip(risk,host)])
                assert abs(sum(weights)-26)<1e-6
                correct = 0
                for i, w in zip(IDS,weights):
                    a,b = outcomes(values,m,i)
                    correct += w*b+(1-w)*a
                print(m,view,"hybrid" if hybrid else "prior", round(correct,3),
                      "settled contacts",round(sum(weights[26:]),2),"no match",mapped.count("none"),
                      "invalid",mapped.count("invalid"),"median ms",median(int(r['ms']) for r in rows))


if __name__ == "__main__":
    run()
