"""Summarize a one-sided certificate without consulting the scoring oracle."""
from .tasks import schedule

GATES = {
    "never": lambda r: False,
    "always": lambda r: True,
    "invalid_only": lambda r: r["state"] == "invalid",
    "uncertified": lambda r: r["state"] != "certified",
    "recommend": lambda r: r["recommend"] == "1",
}


def totals(rows, choose):
    reviewed = [r for r in rows if r["state"] != "skipped" and choose(r)]
    fixes = sum(r["original"] == "0" and r["after"] == "1" for r in reviewed)
    losses = sum(r["original"] == "1" and r["after"] == "0" for r in reviewed)
    count = sum(int(r["original"]) for r in rows)
    return dict(checks=len(reviewed), already_correct=sum(int(r["original"]) for r in reviewed),
                fixed=fixes, lost=losses, passed=count + fixes - losses,
                r_ms=sum(int(r["r_ms"]) for r in reviewed))


def summarize(rows):
    if [(r["actor"], int(r["task"])) for r in rows] != schedule():
        raise ValueError("Receipt schedule mismatch")
    for row in rows:
        if row["state"] not in ("skipped", "invalid", "open", "certified"):
            raise ValueError("Unknown state")
        if row["state"] == "certified" and row["original"] != "1":
            raise ValueError("Invalid certificate")
        if row["state"] == "invalid" and row["original"] != "0":
            raise ValueError("Rejected an optimum")
    result = {}
    for model in "ALT":
        group = [r for r in rows if r["actor"] == model]
        summary = {name: totals(group, choose) for name, choose in GATES.items()}
        summary["states"] = {name: sum(r["state"] == name for r in group)
                             for name in ("invalid", "open", "certified", "skipped")}
        summary["check_ns"] = sum(int(r["ns"]) for r in group)
        result[model] = summary
    return result
