"""Offline transfer analysis. Inputs contain synthetic tasks and outcome indicators."""
import csv
import json
import math
import random
import re
from collections import Counter
from pathlib import Path
from statistics import mean

D = Path(__file__).resolve().parent
MODELS = ("gpt-6-luna", "gpt-6.1-terra", "gpt-6.3-astra")
IDS = range(1, 53)


def features(text):
    s = " ".join(re.findall(r"\w+", text.casefold()))
    return Counter(["w:" + t for t in s.split()] +
                   ["g:" + s[k:k+3] for k in range(len(s)-2)])


def sparse(field):
    ref, test = [[features(row.split("|")[field]) for row in
                  (D / name).read_text().splitlines()] for name in ("tasks.txt", "twins.txt")]
    df = Counter(term for doc in ref for term in doc)

    def unit(counts):
        x = {k: n*(1+math.log(53/(1+df[k]))) for k, n in counts.items() if k in df}
        norm = math.sqrt(sum(a*a for a in x.values()))
        return {k: v/norm for k, v in x.items()}

    bank = list(map(unit, ref))
    return [sorted([(sum(w*doc.get(k, 0) for k, w in q.items()), j+1)
                    for j, doc in enumerate(bank)], reverse=True)[:5] for q in map(unit, test)]


def smoothed(neighbors, labels):
    prior = mean(labels)
    return [(prior + sum(max(w, 0)*labels[j-1] for w, j in row)) /
            (1+sum(max(w, 0) for w, j in row)) for row in neighbors]


def top_half(scores):
    cutoff = sorted(scores)[26]
    tie = (26-sum(v > cutoff for v in scores))/scores.count(cutoff)
    return [tie if v == cutoff else float(v > cutoff) for v in scores]


def data(which, model):
    with (D / "outcomes.csv").open() as f:
        values = {(int(v["case"]), v["arm"]): v for v in csv.DictReader(f)
                  if v["panel"] == which and v["model"] == model and v["effort"] == "low"}
    return lambda arm, key="passes": [int(values[i, arm][key]) for i in IDS]


def diff(a, b):
    return [x-y for x, y in zip(a, b)]


def evaluate():
    neighbors = {"tfidf": sparse(0), "tfidf-field": sparse(1),
                 **json.loads((D / "neighbors.json").read_text())}
    rng = random.Random(21008)
    print("Model | predictor | failures Brier | effect MSE | wins/52 | contacts | matched pairs ordered")
    for m in MODELS:
        train, test = data("original", m), data("twins", m)
        risk = [1-v for v in train("O")]
        effect = diff(train("T"), train("O"))
        truth = [1-v for v in test("O")]
        gains = diff(test("T"), test("O"))
        contacts = diff(test("T", "asked"), test("O", "asked"))

        def outcome(weights, base, changes):
            return sum(base) + sum(w*v for w, v in zip(weights, changes))

        def report(key, risks, effects, priority):
            weights = top_half(priority)
            wins = outcome(weights, test("O"), gains)
            asks = outcome(weights, test("O", "asked"), contacts)
            pairs = sum((a > b)+.5*(a == b) for a, b in zip(priority[:26], priority[26:]))
            brier = mean(x*x for x in diff(truth, risks))
            mse = mean(x*x for x in diff(gains, effects))
            print(f"{m} | {key} | {brier:.4f} | {mse:.4f} | {wins:.2f} | {asks:.2f} | {pairs:g}/26")

        report("constant", [mean(risk)]*52, [mean(effect)]*52, [0]*52)
        for view, knn in neighbors.items():
            pred, uplift = smoothed(knn, risk), smoothed(knn, effect)
            report(view+" risk", pred, uplift, pred)
            report(view+" gain", pred, uplift, uplift)
            sims = []
            for _ in range(1000):
                shuffled = rng.sample(risk, len(risk))
                w = top_half(smoothed(knn, shuffled))
                sims.append(outcome(w, test("O"), gains))
            print(f"{m} | {view} shuffled risk, mean {mean(sims):.2f}, "
                  f"central 95% range [{sorted(sims)[24]:.2f}, {sorted(sims)[974]:.2f}]")
        print(m, "T contacts", sum(test("T", "asked")), "T score", sum(test("T")),
              "O score", sum(test("O")), "R score", sum(test("R")))


if __name__ == "__main__":
    evaluate()
