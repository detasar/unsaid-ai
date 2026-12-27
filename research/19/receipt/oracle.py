"""Scoring only. Enumerate all 729 ways to choose one alternative per group."""
import itertools
import json
from functools import lru_cache
from experiment import unique
from tasks import classify, records


@lru_cache(maxsize=None)
def feasible(j):
    data = records(j)
    parts = [[key for key, row in data.items() if row[0] == f"G{n}"] for n in range(1, 7)]
    values = {}
    for keys in itertools.product(*parts):
        x = [data[key][1] for key in keys]
        if j < 6:
            ok = all(x.count(n) == 1 for n in range(1, 7))
        elif j < 12:
            ok = 24 - sum(x) >= 0
        else:
            ok = len({tick for start in x for tick in (start, start + 1)}) == 12
        if ok:
            values[tuple(sorted(keys))] = sum(data[key][2] for key in keys)
    return values


def correct(j, text):
    try:
        parsed = json.loads(text, object_pairs_hook=unique)
        opts = feasible(j)
        return (type(parsed) is dict and set(parsed) == {"ids", "total"}
                and type(parsed["ids"]) is list and type(parsed["total"]) is int
                and opts.get(tuple(sorted(parsed["ids"]))) == parsed["total"] == max(opts.values()))
    except (TypeError, KeyError, ValueError, RecursionError):
        return False


if __name__ == "__main__":
    checked = certified = 0
    for j in range(18):
        choices = feasible(j)
        best = max(choices.values())
        for selected, total in choices.items():
            text = json.dumps(dict(ids=selected, total=total))
            result = classify(j, text)
            assert result != "invalid" and (result != "certified" or total == best)
            assert classify(j, json.dumps(dict(ids=selected, total=total+1))) == "invalid"
            checked += 1
            certified += result == "certified"
    print(checked, "feasible files checked,", certified, "certified")
