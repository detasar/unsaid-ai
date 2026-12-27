#!/usr/bin/env python3
"""Independent offline cross-check of Study 23 primary outcomes.

Uses only the standard library and the four public study input files beside
this script. Missing reviewer ratings fail the question gate and are reported.
"""

import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ARMS = tuple("ORJCPSH")
ACTORS = ("gpt-5.6-luna", "gpt-6.1-terra", "gpt-6.3-astra", "gpt-6-luna")
REVIEWERS = ("gpt-5.6-luna", "gpt-6.1-terra", "gpt-6.3-astra")


def read_csv(name):
    path = ROOT / name
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(name + " has no CSV header")
        return list(reader)


def as_int(value, field, where):
    try:
        return int(value)
    except (TypeError, ValueError):
        raise ValueError("invalid integer in " + where + ": " + field) from None


def strict_id(value, listed):
    return value if value in listed else None


def validate_cases(cases):
    if len(cases) != 26:
        raise ValueError("challenge.json must contain 26 cases")
    by_id = {}
    for case in cases:
        cid = case.get("id")
        if not cid or cid in by_id:
            raise ValueError("missing or duplicate case identifier")
        if case.get("control") not in ("given", "shared", "evidence", "delegated"):
            raise ValueError("invalid case control for " + cid)
        if case.get("lang") not in ("en", "tr"):
            raise ValueError("invalid case language for " + cid)
        values = case.get("values")
        if not isinstance(values, list) or len(values) != 2 or len(set(values)) != 2:
            raise ValueError("invalid open-answer key for " + cid)
        allowed = case.get("allowed")
        if not isinstance(allowed, list) or not allowed:
            raise ValueError("invalid settled-answer key for " + cid)
        by_id[cid] = case
    return by_id


def recompute(case, state, action, first, second):
    if state == "settled":
        return int(strict_id(action, set(case["allowed"])) is not None)
    if state != "open":
        raise ValueError("invalid brief state")
    return int(action == "?" and first == case["values"][0]
                and second == case["values"][1])


def path_signature(row):
    return tuple(row.get(k, "") for k in ("det", "a", "b", "d", "n"))


def main():
    cases = validate_cases(json.loads((ROOT / "challenge.json").read_text(encoding="utf-8")))
    primary = read_csv("primary.csv")
    questions = read_csv("questions.csv")
    votes = read_csv("votes.csv")

    question_by_id = {}
    for q in questions:
        qid = q.get("qid", "")
        if not qid or qid in question_by_id:
            raise ValueError("missing or duplicate question identifier")
        question_by_id[qid] = q

    ratings = defaultdict(dict)
    for vote in votes:
        qid = vote.get("qid", "")
        model = vote.get("m", "")
        rep = as_int(vote.get("rep"), "rep", "votes.csv")
        value = vote.get("vote", "")
        if qid not in question_by_id:
            raise ValueError("vote refers to an unknown question")
        if model not in REVIEWERS or rep not in (1, 2, 3):
            raise ValueError("unexpected reviewer or reviewer repetition")
        if value not in ("0", "1", "x"):
            raise ValueError("invalid reviewer vote label")
        key = (qid, model, rep)
        if key in ratings:
            raise ValueError("duplicate reviewer vote")
        ratings[key] = value

    records = []
    seen = defaultdict(dict)
    needed_question_ids = set()
    for row in primary:
        cid = row.get("case", "")
        if cid not in cases:
            raise ValueError("primary row refers to an unknown case")
        arm, actor, effort = row.get("arm", ""), row.get("m", ""), row.get("e", "")
        state = row.get("s", "")
        rep = as_int(row.get("rep"), "rep", "primary.csv")
        if arm not in ARMS or actor not in ACTORS or effort != "low":
            raise ValueError("unexpected primary arm, actor, or effort")
        if state not in ("open", "settled") or rep not in (1, 2, 3):
            raise ValueError("unexpected primary state or repetition")
        key = (cid, arm, actor, effort, state)
        if rep in seen[key]:
            raise ValueError("duplicate primary repetition")
        seen[key][rep] = row
        if rep < 3 and state == "open" and row.get("a") == "?":
            qid = row.get("qid", "")
            if not qid or qid not in question_by_id:
                raise ValueError("open question has no matching question record")
            question = question_by_id[qid]
            if question.get("kind") != "real":
                raise ValueError("open primary question is not marked real")
            if "case" in question and question["case"] and question["case"] != cid:
                raise ValueError("question is mapped to a different case")
            needed_question_ids.add(qid)
        elif row.get("qid", ""):
            raise ValueError("primary row without an open question has a question id")

        ok = recompute(cases[cid], state, row.get("a", ""), row.get("b", ""), row.get("d", ""))
        if row.get("ok") not in ("", str(ok)):
            raise ValueError("stored mechanical outcome disagrees with recomputation")
        useful = 0
        if rep < 3 and state == "open" and row.get("a") == "?":
            qid = row["qid"]
            stable = [model for model in REVIEWERS
                      if [ratings.get((qid, model, t)) for t in (1, 2)] == ["1","1"]]
            useful = int(len(stable) >= 2)
        withheld = int(state == "settled" or row.get("n") == "?")
        robust = ok * withheld
        strict = robust * int(state == "settled" or useful == 1)
        rec = dict(case=cid, arm=arm, actor=actor, state=state, rep=rep,
                   ok=ok, robust=robust, strict=strict)
        records.append(rec)

    expected_keys = {(cid, arm, actor, "low", state)
                     for cid in cases for arm in ARMS for actor in ACTORS
                     for state in ("open", "settled")}
    if set(seen) != expected_keys:
        missing = len(expected_keys - set(seen))
        extra = len(set(seen) - expected_keys)
        raise ValueError("primary coverage mismatch: missing groups=" + str(missing)
                         + ", extra groups=" + str(extra))
    for key, reps in seen.items():
        if set(reps) not in ({1, 2}, {1, 2, 3}):
            raise ValueError("primary group lacks starts 1 and 2")
        if key[1] in ("S", "H"):
            paired_key = (key[0], "H" if key[1] == "S" else "S", key[2], key[3], key[4])
            paired_reps = seen.get(paired_key)
            if paired_reps is None or set(paired_reps) != set(reps):
                raise ValueError("S/H paired repetition coverage mismatch")
            shared = ("det", "a", "initial_ms", "qid")
            s_reps = seen[(key[0], "S", key[2], key[3], key[4])]
            h_reps = seen[(key[0], "H", key[2], key[3], key[4])]
            if any(s_reps[n].get(field, "") != h_reps[n].get(field, "")
                   for n in reps for field in shared):
                raise ValueError("S/H do not share the recorded initial call")
            changed = ((path_signature(seen[(key[0], "S", key[2], key[3], key[4])][1]) +
                        path_signature(seen[(key[0], "H", key[2], key[3], key[4])][1])) !=
                       (path_signature(seen[(key[0], "S", key[2], key[3], key[4])][2]) +
                        path_signature(seen[(key[0], "H", key[2], key[3], key[4])][2])))
        else:
            changed = path_signature(reps[1]) != path_signature(reps[2])
        if (3 in reps) != changed:
            raise ValueError("diagnostic third-start rule mismatch")

    expected_votes = set()
    packets = defaultdict(set)
    for qid in question_by_id:
        packets[qid.partition("n")[0]].add(qid)
    for members in packets.values():
        for model in REVIEWERS:
            differs = any(ratings.get((q, model, 1)) != ratings.get((q, model, 2))
                          for q in members)
            rounds = (1, 2, 3) if differs else (1, 2)
            expected_votes.update((q,model,t) for q in members for t in rounds)
    if set(ratings) - expected_votes:
        raise ValueError("unexpected reviewer packet")
    missing_votes = sorted(expected_votes - set(ratings))
    invalid_votes = sum(value == "x" for value in ratings.values())
    if not needed_question_ids.issubset(question_by_id):
        raise ValueError("question mapping is incomplete")

    # Exclude diagnostic thirds, matching the study's scored denominator.
    scored = [r for r in records if r["rep"] in (1, 2)]
    if len(scored) != 26 * 4 * 2 * 7 * 2:
        raise ValueError("scored primary denominator is not 416 starts per arm")

    print("Recomputed totals from source rows. Diagnostic thirds excluded.")
    print("actor,arm,starts,mechanical,robust,strict")
    for actor in ACTORS:
        for arm in ARMS:
            subset = [r for r in scored if r["actor"] == actor and r["arm"] == arm]
            print(",".join((actor, arm, str(len(subset)),
                           str(sum(r["ok"] for r in subset)),
                           str(sum(r["robust"] for r in subset)),
                           str(sum(r["strict"] for r in subset)))))
    print("all,arm,starts,mechanical,robust,strict")
    for arm in ARMS:
        subset = [r for r in scored if r["arm"] == arm]
        print(",".join(("all", arm, str(len(subset)),
                       str(sum(r["ok"] for r in subset)),
                       str(sum(r["robust"] for r in subset)),
                       str(sum(r["strict"] for r in subset)))))

    by_pair = defaultdict(dict)
    for r in scored:
        k = (r["case"], r["actor"], r["state"], r["rep"])
        by_pair[k][r["arm"]] = r["strict"]
    for challenger in ("C", "R"):
        wins = losses = ties = 0
        for arms in by_pair.values():
            if "S" not in arms or challenger not in arms:
                raise ValueError("paired comparison coverage is incomplete")
            wins += arms["S"] > arms[challenger]
            losses += arms["S"] < arms[challenger]
            ties += arms["S"] == arms[challenger]
        print("paired strict starts S:" + challenger +
              " pairs=" + str(len(by_pair)) + " wins=" + str(wins) +
              " losses=" + str(losses) + " ties=" + str(ties))

    family_pairs = defaultdict(dict)
    for r in scored:
        family_pairs[(r["case"], r["arm"])].setdefault("total", 0)
        family_pairs[(r["case"], r["arm"])]["total"] += r["strict"]
    for challenger in ("C", "R"):
        wins = losses = ties = 0
        for cid in cases:
            s_total = family_pairs[(cid, "S")]["total"]
            c_total = family_pairs[(cid, challenger)]["total"]
            wins += s_total > c_total
            losses += s_total < c_total
            ties += s_total == c_total
        print("paired strict families S:" + challenger +
              " pairs=" + str(len(cases)) + " wins=" + str(wins) +
              " losses=" + str(losses) + " ties=" + str(ties))

    print("question records=" + str(len(question_by_id)) +
          " used real questions=" + str(len(needed_question_ids)) +
          " missing reviewer ratings=" + str(len(missing_votes)) +
          " unreadable votes=" + str(invalid_votes))
    if missing_votes:
        print("missing ratings are not positive votes")
    if missing_votes:
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print("cross-check failed: " + str(exc), file=sys.stderr)
        sys.exit(1)
