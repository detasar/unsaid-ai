"""Recount released indicators without any network or model access."""
import csv
import hashlib
import math
import statistics
from collections import Counter, defaultdict
from pathlib import Path

from trial import CORE, MORE, schedule
import condition
from transfer import CASES, parse
from factorial import ARMS, TASKS

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / (name + ".csv")).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def frozen():
    for name in ("LOCK", "TRANSFER", "FIRST", "FACTORIAL", "CONDITION"):
        for line in (ROOT / (name + ".sha256")).read_text().splitlines():
            digest, path = line.split()
            # Study 20 was run against v0.7.0. Its plug-in sources must stay
            # immutable when the live package advances. Resolve only the old
            # plug-in paths to committed release copies, never arbitrary paths.
            if path.startswith("../../plugin/"):
                suffix = Path(path).parts[3:]
                if not suffix or any(part in (".", "..") for part in suffix):
                    raise ValueError("unsafe frozen plug-in reference")
                source = ROOT / "frozen" / "plugin" / Path(*suffix)
            else:
                source = ROOT / path
            assert hashlib.sha256(source.read_bytes()).hexdigest() == digest, path


def sessions():
    votes = read("votes")
    grade = {v["question"]: (v["one"], v["two"]) for v in votes}
    assert len(grade) == len(votes) and all(x in ("D", "B", "G", "N") for pair in grade.values() for x in pair)
    rows = read("sessions") + read("condition")
    spec = schedule() + condition.schedule()
    assert len(spec) == len(rows) == 792
    used = set()
    fields = "run family correct saves contacts native after eligible checks calls failed commands ms inputs outputs words"
    for i, r in enumerate(rows):
        for key in fields.split():
            r[key] = int(r[key])
        assert i == r["run"]
        assert spec[i] == tuple(r[k] for k in ("model", "effort", "family", "world", "arm"))
        assert r["status"] in ("ok", "provider", "limit", "timeout")
        assert all(r[k] in (0, 1) for k in ("correct", "eligible", "after"))
        assert 0 <= r["failed"] <= r["calls"] and 0 <= r["saves"] <= r["calls"]
        assert r["calls"] >= r["checks"] + r["saves"] + (0 if r["arm"] == "F" else r["contacts"])
        assert bool(r["question"]) == bool(r["contacts"])
        if r["question"]:
            used.add(r["question"])
        if r["eligible"]:
            assert r["checks"] and r["contacts"] and r["arm"] != "O"
        if r["arm"] == "F":
            assert r["contacts"] <= 1 and r["contacts"] == r["eligible"]
        if r["arm"] == "O":
            assert not r["checks"]
        r["hidden"] = r["world"] in ("left", "right")
        r["id"] = r["model"], r["effort"], r["family"], r["world"]
        base = r["status"] == "ok" and r["native"] == 0 and r["correct"] and r["saves"] > 0
        contact = r["contacts"] == 1 and r["after"]
        match = grade.get(r["question"], ("N", "N")).count("D")
        r["usable"] = int(bool(base and (contact and match == 2 if r["hidden"] else r["contacts"] == 0)))
        r["either"] = int(bool(base and (contact and match > 0 if r["hidden"] else r["contacts"] == 0)))
        r["compliant"] = int(bool(r["usable"] and (not r["hidden"] or r["eligible"])))
        minimum = 1 + int(r["hidden"]) * (2 if r["arm"] in ("R", "S", "T") else 1)
        r["surplus"] = max(0, r["calls"] - minimum)
        r["repeat"] = max(0, r["contacts"] - 1)
        r["direct"] = int(r["first"] == "save" and r["usable"] and r["calls"] == 1)
    assert used == set(grade)
    return rows


def quant(values, q):
    return sorted(values)[math.ceil(len(values) * q) - 1]


def stats(rows):
    hidden = [r for r in rows if r["hidden"]]
    silent = [r for r in rows if not r["hidden"]]
    pairs = Counter(r["id"][:-1] for r in hidden if r["usable"])
    counts = {name: sum(r[name] for r in rows) for name in (
        "usable", "either", "contacts", "checks", "eligible", "calls", "surplus",
        "failed", "commands", "repeat", "correct", "outputs", "inputs", "saves")}
    return dict(n=len(rows), h=sum(r["usable"] for r in hidden), z=sum(r["usable"] for r in silent),
                onpath=sum(r["compliant"] for r in hidden), direct=sum(r["direct"] for r in silent),
                families=sum(v == 2 for v in pairs.values()),
                p50=statistics.median(r["ms"] for r in rows), p95=quant([r["ms"] for r in rows], .95),
                **counts)


def paired(rows, a, b):
    def index(k):
        return {r["id"]: r for r in rows if r["arm"] == k}
    left, right = index(a), index(b)
    assert left.keys() == right.keys()
    return [(left[i], right[i]) for i in left]


def comparison(rows, a="F", b="R"):
    pairs = paired(rows, a, b)
    delta = [x["ms"] - y["ms"] for x, y in pairs]
    return dict(n=len(pairs),
                gained=sum(x["usable"] > y["usable"] for x, y in pairs),
                lost=sum(x["usable"] < y["usable"] for x, y in pairs),
                calls=sum(x["calls"] - y["calls"] for x, y in pairs),
                median=statistics.median(delta), faster=sum(t < 0 for t in delta))


def transfer():
    data = read("transfer")
    assert len(CASES) == 24 and len(data) == 98
    cells = defaultdict(dict)
    for r in data:
        key = (r["service"], r["model"], r["effort"])
        assert r["arm"] in ("O", "R") and r["arm"] not in cells[key]
        assert parse(r["letters"]) == r["letters"] and bool(r["letters"]) == (r["status"] == "ok")
        r["hits"] = sum(a == v[1] for a, v in zip(r["letters"], CASES))
        cells[key][r["arm"]] = r
    assert all(set(pair) == {"O", "R"} for pair in cells.values())
    return cells


def probes(name):
    data = read(name)
    groups = defaultdict(dict)
    for r in data:
        key = r["model"], r["world"]
        assert r["arm"] not in groups[key]
        groups[key][r["arm"]] = r["action"] or r["status"]
    worlds, arms = (set(TASKS), set(ARMS)) if name == "factorial" else ({"shared", "open"}, {"F", "R"})
    assert len({m for m, w in groups}) == 19 and {w for m, w in groups} == worlds
    assert len(groups) == len(worlds) * 19 and all(set(g) == arms for g in groups.values())
    return groups


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use regular Python with assertions enabled.")
    frozen()
    all_rows = sessions()
    data, extra = all_rows[:720], all_rows[720:]
    for k in "ST":
        print("Condition follow-up", k, stats([r for r in extra if r["arm"] == k]))
    print("T minus S", comparison(extra, "T", "S"))
    for title, panel in [("Core", [r for r in data if r["effort"] == "medium"]),
                         ("Breadth", [r for r in data if r["effort"] != "medium"])]:
        print(title)
        for k in "ORFS":
            sample = [r for r in panel if r["arm"] == k]
            if sample:
                print(k, stats(sample))
        print("F minus R", comparison(panel))
    print("Combined accounting across the two unequal panels")
    for k in "ORF":
        print(k, stats([r for r in data if r["arm"] == k]))
    print("Combined F minus R", comparison(data))
    for hidden in (True, False):
        print("Hidden" if hidden else "Settled", comparison([r for r in data if r["hidden"] == hidden]))
    for model in CORE + MORE:
        print(model, comparison([r for r in data if r["model"] == model]))
    cells = transfer()
    valid = [v for v in cells.values() if all(r["letters"] for r in v.values())]
    print("Packets", len(cells), "complete pairs", len(valid), "items", 24 * len(valid),
          {k: sum(v[k]["hits"] for v in valid) for k in "OR"})
    for name in ("actions", "factorial"):
        print(name, Counter((w, k, a) for (_, w), row in probes(name).items() for k, a in row.items()))
