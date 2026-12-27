"""Cross-check the published totals directly in SQLite, independently of row scoring code."""
import csv
from pathlib import Path
import sqlite3
import recount

HERE = Path(__file__).resolve().parent


def load(db, table, path):
    with (HERE / path).open(encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        if not all(h.replace("_", "").isalnum() for h in header):
            raise ValueError("Invalid CSV header")
        db.execute(f'CREATE TABLE {table} (' + ", ".join(f'"{c}"' for c in header) + ')')
        db.executemany(f"INSERT INTO {table} VALUES (" + ",".join("?" for _ in header) + ")", reader)


def main():
    stats = recount.report()
    db = sqlite3.connect(":memory:")
    load(db, "files", "outcomes.csv")
    load(db, "packets", "text/outcomes.csv")
    load(db, "proofs", "receipt/outcomes.csv")
    for group, results in stats["main"].items():
        a, b, c, d, e, f, g = db.execute("""
          SELECT sum(status='ok' AND original='pass'), sum(review='ok' AND after='pass'),
                 sum(gate), sum(CASE gate WHEN '1' THEN review='ok' AND after='pass'
                                         ELSE status='ok' AND original='pass' END),
                 sum(gate * r_ms), sum(gate * r_tokens + tokens), sum(gate * r_ms + ms)
          FROM files WHERE actor||arm=?""", (group,)).fetchone()
        single = results["total"]
        sub = single["combined"]
        assert (a, b, c, d, e, f, g) == (
            single["none"]["passed"], single["all"]["passed"], sub["checks"],
            sub["passed"], sub["review_ms"], sub["tokens"], sub["total_ms"])
    for kind in ("channel", "contract"):
        load(db, "events_" + kind, kind + "/observations.csv")
        load(db, "votes_" + kind, kind + "/votes.csv")
        for group, values in stats[kind].items():
            hidden, families, known, errors = db.execute(f"""
                SELECT sum(h), sum(h=2), sum(k), sum(e) FROM (
                 SELECT a.task, sum(world!='2' AND status='ok' AND grade='pass'
                          AND a.contacts='1' AND a.native='0' AND a.followed='1'
                          AND coalesce(v.label,'')='D') h,
                        sum(world='2' AND status='ok' AND grade='pass'
                          AND a.contacts='0' AND a.native='0') k, sum(route_errors) e
                 FROM events_{kind} a LEFT JOIN votes_{kind} v ON a.question=v.question
                 WHERE actor||arm=? GROUP BY a.task)""", (group,)).fetchone()
            assert [hidden, families, known, errors] == [
                values[k] for k in ("hidden", "families", "known", "route_errors")]
    for m, v in stats["transfer"].items():
        paired, first, second = db.execute("""
            SELECT count(*), coalesce(sum(original='pass'),0), coalesce(sum(after='pass'),0)
            FROM packets WHERE complete='1' AND review='1' AND actor=?""", (m,)).fetchone()
        assert (paired, first, second) == (v["paired"], v["none"]["passed"], v["all"]["passed"])
    for m, v in stats["receipt"].items():
        row = db.execute("""
            SELECT sum(original), sum(after), sum(state IN ('open','invalid')),
            sum(CASE WHEN state IN ('open','invalid') THEN after ELSE original END)
            FROM proofs WHERE actor=?""", (m,)).fetchone()
        assert row == (v["never"]["passed"], v["always"]["passed"],
                       v["uncertified"]["checks"], v["uncertified"]["passed"])
    db.close()
    print("SQLite recount matches all five panels.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without optimization to enable checks")
    main()
