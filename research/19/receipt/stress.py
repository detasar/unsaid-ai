"""Post hoc challenge set. Exhaust the choice space, including infeasible alternatives."""
from collections import Counter
import itertools
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from oracle import feasible
from tasks import classify, records


def tabulate():
    counts = Counter()
    for j in range(18):
        table = records(j)
        possible = feasible(j)
        best = max(possible.values())
        groups = [[k for k, row in table.items() if row[0] == g] for g in sorted({r[0] for r in table.values()})]
        for keys in itertools.product(*groups):
            value = possible.get(tuple(sorted(keys)))
            truth = "infeasible" if value is None else "optimal" if value == best else "inferior"
            score = sum(table[key][2] for key in keys)
            status = classify(j, json.dumps({"ids": keys, "total": score}))
            if (status == "certified" and truth != "optimal") or ((status == "invalid") != (value is None)):
                raise ValueError("Counterexample to a claimed property")
            counts[(truth, status)] += 1
            if classify(j, json.dumps({"ids": keys, "total": score + 1})) != "invalid":
                raise ValueError("Inconsistent sum")
    return counts


if __name__ == "__main__":
    for pair, n in sorted(tabulate().items()):
        print(*pair, n)
