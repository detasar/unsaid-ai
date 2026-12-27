"""Recompute Study 19 from anonymous observations. Run with Python 3.10+."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import experiment
from channel import cases
from text import batches
from receipt import results

HERE = Path(__file__).resolve().parent


def check(condition, problem):
    if not condition:
        raise ValueError(problem)


def read(file):
    with (HERE / file).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def verify_inputs():
    for lock in ("LOCK.sha256", "channel/B.sha256", "text/LOCK.sha256", "receipt/LOCK.sha256", "contract/E.sha256"):
        for line in (HERE / lock).read_text().splitlines():
            digest, name = line.split()
            path = (HERE / lock).parent / name
            check(hashlib.sha256(path.read_bytes()).hexdigest() == digest, name)


def accepted(row):
    return row["original"] == "pass" and row["status"] == "ok"


def repaired(row):
    return row["after"] == "pass" and row["review"] == "ok"


def flag(row, rule):
    if row["review"] == "skipped":
        return False
    return experiment.route(row["evidence"], int(row["confidence"]),
                            row["recommend"] == "1", int(row["prior"]))[rule]


def simulate(rows, rule):
    picked = [r for r in rows if flag(r, rule)]
    fixes = sum(not accepted(r) and repaired(r) for r in picked)
    losses = sum(accepted(r) and not repaired(r) for r in picked)
    first = sum(map(accepted, rows))
    eligible = [r for r in rows if r["review"] != "skipped"]
    available = sum(not accepted(r) and repaired(r) for r in eligible)
    net = sum(repaired(r) - accepted(r) for r in eligible)
    cost = sum(int(r["r_ms"]) for r in picked)
    full = sum(int(r["r_ms"]) for r in eligible)
    final = first + fixes - losses
    families = {}
    for row in rows:
        key = int(row["task"]) // 2
        passed = repaired(row) if flag(row, rule) else accepted(row)
        families[key] = families.get(key, True) and passed
    return dict(n=len(rows), checks=len(picked), faulty=sum(not accepted(r) for r in picked),
                fixed=fixes, lost=losses, missed=available - fixes, passed=final,
                review_ms=cost, total_ms=cost + sum(int(r["ms"]) for r in rows),
                tokens=sum(int(r["tokens"]) for r in rows) + sum(int(r["r_tokens"]) for r in picked),
                random_count=first + net * len(picked) / len(eligible) if eligible else first,
                random_time=first + net * cost / full if full else first,
                families=sum(families.values()))


def main_study():
    rows = read("outcomes.csv")
    check([(r["actor"], int(r["task"]), r["arm"]) for r in rows] == experiment.schedule(),
          "Original assignments or order changed")
    for r in rows:
        eligible = r["status"] == "ok" and int(r["saves"]) > 0
        check(eligible == (r["review"] != "skipped"), "Unassigned review")
        check(int(r["prior"]) <= int(r["commands"]), "Command order")
        check(int(r["gate"]) == flag(r, "combined"), "Prospective gate mismatch")
        if eligible:
            check(0 <= int(r["confidence"]) <= 100 and r["recommend"] in ("0", "1")
                  and r["evidence"] in ("none", "partial", "computed", "direct"), "Bad metadata")
            if not int(r["review_saves"]):
                check(r["after"] == r["original"], "Unwritten edit")
    result = {}
    for arm in "IR":
        for m in experiment.MODELS:
            block = [r for r in rows if r["actor"] == m and r["arm"] == arm]
            groups = {"total": block, "en": [r for r in block if int(r["task"]) < 16],
                      "tr": [r for r in block if int(r["task"]) >= 16]}
            result[m + arm] = {lang: {g: simulate(group, g) for g in experiment.GATES}
                               for lang, group in groups.items()}
    return result


def channel(folder="channel"):
    arms = "OIR" if folder == "channel" else "R"
    votes = read(folder + "/votes.csv")
    records = read(folder + "/observations.csv")
    labels = {}
    for v in votes:
        a, b = v["first"], v["second"]
        check(all(x in ("D", "B", "W", "N") for x in (a, b)), "Judgment")
        check((a == b and v["label"] == a) or (a != b and v["label"] in ("D", "B", "W", "N", "U")),
              "Adjudication")
        labels[v["question"]] = (v["task"], v["label"])
    check(len(labels) == len(votes) and set(labels) == {r["question"] for r in records} - {"-"},
          "Question list")
    check([(r["actor"], int(r["task"]), int(r["world"]), r["arm"]) for r in records]
          == [r for r in cases.schedule() if r[-1] in arms], "Contact assignments")
    for r in records:
        q = r["question"]
        check((q != "-") == (int(r["contacts"]) > 0) and (q == "-" or labels[q][0] == r["task"]),
              "Question reference")
        check(int(r["before"]) <= int(r["routes"]) - int(r["route_errors"]), "Route counts")
        check(r["arm"] != "O" or r["routes"] == "0", "Control received a router")
        r["known"] = r["world"] == "2"
        r["correct"] = r["status"] == "ok" and r["grade"] == "pass"
        r["direct"] = q != "-" and labels[q][1] == "D"
        question = r["contacts"] == "1" and r["direct"] and r["followed"] == "1"
        r["success"] = r["correct"] and r["native"] == "0" and (
            r["contacts"] == "0" if r["known"] else question)
    result = {}
    for m in experiment.MODELS:
        for arm in arms:
            block = [r for r in records if r["actor"] == m and r["arm"] == arm]
            hidden = [r for r in block if not r["known"]]
            result[m + arm] = dict(
                hidden=sum(r["success"] for r in hidden),
                families=sum(all(r["success"] for r in hidden if int(r["task"]) == j)
                             for j in range(len(cases.CASES))),
                known=sum(r["success"] for r in block if r["known"]),
                known_contacts=sum(int(r["contacts"]) for r in block if r["known"]),
                correct_hidden=sum(r["correct"] for r in hidden),
                questions=sum(int(r["contacts"]) for r in hidden),
                direct=sum(r["direct"] for r in hidden),
                routed=sum(int(r["before"]) for r in hidden),
                route_errors=sum(int(r["route_errors"]) for r in block),
                repeats=sum(max(int(r["contacts"]) - 1, 0) for r in block),
                native=sum(max(int(r["native"]), 0) for r in block),
                missing=sum(not int(r["saves"]) for r in block),
                incomplete=sum(r["status"] != "ok" for r in block),
                ms=sum(int(r["ms"]) for r in block), tokens=sum(int(r["tokens"]) for r in block))
    return result


def transfer():
    data = read("text/outcomes.csv")
    check([(r["actor"], int(r["packet"]), int(r["task"])) for r in data] ==
          [(m, i, j) for m in batches.MODELS for i, packet in enumerate(batches.PACKETS)
           for j in packet], "Transfer assignments")
    result = {}
    for actor in batches.MODELS:
        attempted = [r for r in data if r["actor"] == actor and r["complete"] == "1"]
        block = [r for r in attempted if r["review"] == "1"]
        for r in block:
            r.update(status="ok", review="ok", prior="0", evidence="none", ms="0", r_ms="0", tokens="0", r_tokens="0")
        result[actor] = dict(authored=len(attempted), first=sum(r["original"] == "pass" for r in attempted),
                             paired=len(block), missing=sum(r["original"] == "missing" for r in attempted))
        for rule in ("none", "all", "recommend", "confidence"):
            score = simulate(block, rule)
            result[actor][rule] = {key: score[key] for key in (
                "checks", "fixed", "lost", "missed", "passed", "random_count")}
    return result


def decisions(main, owner):
    update = True
    positive = False
    gates = {}
    for arm in "IR":
        gains = 0
        safe = True
        for m in experiment.MODELS:
            study = main[m + arm]
            results = study["total"]
            g, a = results["combined"], results["all"]
            base = results["none"]["passed"]
            safe &= (g["checks"] < a["checks"] and g["review_ms"] < a["review_ms"]
                     and not g["lost"] and g["passed"] >= results["recommend"]["passed"]
                     and g["passed"] >= max(base, g["random_time"])
                     and all(group["combined"]["passed"] >= group["all"]["passed"]
                             for group in study.values()))
            gains += g["passed"] > max(base, g["random_time"])
        gates[arm] = safe and gains >= 2
    for m in experiment.MODELS:
        change = (main[m + "R"]["total"]["none"]["passed"]
                  - main[m + "I"]["total"]["none"]["passed"])
        positive |= change > 0
        earlier, later = owner[m + "I"], owner[m + "R"]
        update &= (change >= 0 and all(earlier[k] <= later[k] for k in ("hidden", "families", "known"))
                   and all(earlier[k] >= later[k] for k in ("route_errors", "native", "repeats")))
    return dict(review_criteria=gates, replace_installed_policy=positive and update)


def adopt_contract(owner, replay):
    for name, v in replay.items():
        if any(v[k] < owner[name][k] for k in ("hidden", "families", "known", "routed")):
            return False
        if any(v[k] > owner[name][k] for k in ("route_errors", "repeats", "native")):
            return False
    return sum(v["route_errors"] for v in replay.values()) < sum(owner[n]["route_errors"] for n in replay)


def report():
    verify_inputs()
    main, owner, replay = main_study(), channel(), channel("contract")
    actions = decisions(main, owner)
    actions["adopt_contract"] = adopt_contract(owner, replay)
    return dict(main=main, channel=owner, contract=replay, transfer=transfer(),
                receipt=results.summarize(read('receipt/outcomes.csv')), decisions=actions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Include costs and language strata")
    if parser.parse_args().json:
        print(json.dumps(report(), sort_keys=True, indent=2))
    else:
        data = report()
        print("Independent review  /  passes by rule (checks)")
        for group, stats in data["main"].items():
            print(group, *(f"{k} {s['passed']} ({s['checks']})" for k, s in stats["total"].items()))
        print("\nOwner channel  /  hidden, complete pairs, silent controls")
        for group, stats in data["channel"].items():
            print(group, *(stats[k] for k in ("hidden", "families", "known")))
        print("\nText transfer  /  authored, paired, first passes on pairs, after review")
        for group, stats in data["transfer"].items():
            print(group, stats["authored"], stats["paired"], stats["none"]["passed"], stats["all"]["passed"])
        print("\nCertificate check  /  checks, passes")
        for group, stats in data["receipt"].items():
            print(group, *(f"{k} {stats[k]['checks']}, {stats[k]['passed']}" for k in results.GATES))
        print("\nContract regression  /  hidden, silent, failed calls")
        for group, s in data["contract"].items():
            print(group, s["hidden"], s["known"], s["route_errors"])
        print("\n", data["decisions"])
