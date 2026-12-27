"""Recount public Study 21 indicators. No requests or private content."""
from collections import Counter, defaultdict
from statistics import median
from pathlib import Path
import hashlib
import csv

D = Path(__file__).resolve().parent


def read(name):
    with (D / name).open() as f:
        return list(csv.DictReader(f))


def run():
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for lock in ("LOCK", "CHOICE", "TRANSFER", "BUDGET", "EXTERNAL", "CLASSIFIER", "AMBIGUITY", "REPLICATION", "MEASUREMENT"):
        for line in (D / (lock + ".sha256")).read_text().splitlines():
            digest, path = line.split()
            assert hashlib.sha256((D / path).read_bytes()).hexdigest() == digest, path
    votes = {(v["panel"], v["model"], int(v["case"])): (int(v["one"]), int(v["two"]))
             for v in read("votes.csv")}
    assert len(votes) == 150
    seen = set()
    groups = defaultdict(list)
    failures = Counter()
    rows = read("outcomes.csv")
    for r in rows:
        for k in "case proposed asked a b silent passes calls ms inputs outputs again".split():
            r[k] = int(r[k])
        key = tuple(r[k] for k in ["panel", "model", "effort", "arm"])
        i = r["case"]
        assert 1 <= i <= 52 and (key,i) not in seen
        seen.add((key,i))
        assert r["asked"] <= r["proposed"]
        assert r["calls"] == (3 if i <= 26 and r["asked"] else 1)
        assert not r["silent"] or (i > 26 and not r["asked"])
        assert not (r["a"] or r["b"]) or (i <= 26 and r["asked"])
        assert r["passes"] == r["a"]*r["b"] + r["silent"]
        if r["failure"] != "none":
            failures[r["failure"]] += 1
            assert not r["passes"]
        r["semantic"] = r["passes"]
        if r["arm"] == "T" and i <= 26 and r["asked"]:
            r["semantic"] *= min(votes.pop((r["panel"],r["model"],i)))
        groups[key].append(r)
    assert not votes
    assert len(rows) == 2432
    assert len({(m,e) for bank,m,e,arm in groups}) == 41
    assert len({m for bank,m,e,arm in groups}) == 24
    assert sum(len(g) for key,g in groups.items() if key[0]=="twins") == 468
    assert sum(len(g)==52 for g in groups.values()) == 36
    assert sum(len(g)==4 for g in groups.values()) == 140
    print("# Study 21 by model and effort\n")
    print("O ordinary, R retained skill, S rejected wording, P experimental inline route, "
          "T typed choice. Times in seconds cover all branches. Calls count inference requests. "
          "Only T received masked semantic review of open-case questions. Four-job cells use "
          "the first two open and first two settled requests. No cross-effort rankings.\n")
    print(f"{len(rows)} jobs, {sum(r['calls'] for r in rows)} response attempts. "
          f"Jobs with incomplete or failed calls by first recorded issue {dict(failures)}.\n")
    print("| Panel | Model | Effort | Arm | Jobs | Both | Silent | Pass | With review | Asked | Asked on settled | Asked again | Calls | p50 |")
    print("|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for key, group in sorted(groups.items()):
        ids = {r["case"] for r in group}
        assert ids in ({1,2,27,28},set(range(1,53))), key
        def total(col):
            return sum(r[col] for r in group)
        m = median(r["ms"] for r in group)/1000
        semantic = total("semantic") if key[-1] == "T" else "—"
        print("|", " | ".join(map(str, [*key,len(group),total("passes")-total("silent"),total("silent"),
              total("passes"),semantic,total("asked"),sum(r["asked"] for r in group if r["case"]>26),
              total("again"),total("calls"),f"{m:.2f}"])), "|")
    print("\n## Subscription first actions\n")
    print("Each actor answered one packet, grouped O, S, P in that order. Four tasks per arm. "
          "A correct first question here only means a well-formed contact. The reply was never shown. "
          "Answers in a shared prompt can influence one another.\n")
    print("| Model | O | S | P |\n|---|---:|---:|---:|")
    probes = read("ultra.csv")
    assert len(probes) == len({(x['model'],x['arm'],x['case']) for x in probes}) == 60
    for actor in sorted(set(r['model'] for r in probes)):
        print("|",actor,"|"," | ".join(str(sum(int(r["first_action"]) for r in probes
              if r["arm"]==a and r["model"]==actor)) for a in "OSP"),"|")


if __name__ == "__main__":
    run()
