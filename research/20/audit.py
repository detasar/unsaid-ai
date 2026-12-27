"""Independent checks of the published rows. No prompts, model calls or dependencies."""
from collections import Counter
import csv
from pathlib import Path
import sqlite3
from statistics import median

BASE = Path(__file__).resolve().parent


def load(db, table):
    with (BASE / (table + ".csv")).open(encoding="utf8", newline="") as f:
        rows = csv.reader(f)
        names = next(rows)
        assert all(n.isidentifier() for n in names)
        fields = ", ".join('"' + name + '" TEXT' for name in names)
        db.execute(f'create table "{table}" ({fields})')
        slots = ", ".join("?" for _ in names)
        db.executemany(f'insert into "{table}" values ({slots})', rows)


def audit():
    db = sqlite3.connect(":memory:")
    select = db.execute
    for t in ("votes", "sessions", "condition", "actions", "factorial", "transfer"):
        load(db, t)
    select("insert into sessions select * from condition")
    select("create unique index ids on sessions(run)")
    select("create unique index grid on sessions(model, effort, arm, family, world)")
    select("create unique index masked on votes(question)")
    assert select("select count(*) from sessions").fetchone() == (792,)
    assert not select("""select model,effort,arm,family from sessions group by 1,2,3,4
                         having count(*)<>4 or count(distinct world)<>4""").fetchall()
    assert not select("""select run from sessions left join votes using(question)
                         where contacts<>'0' and one is null""").fetchall()
    select("""create view scored as
        select *, case when status <> 'ok' or native <> '0' or correct <> '1' or saves = '0' then 0
          when world in ('known','shared') then contacts='0'
          when contacts='1' and one='D' and two='D' and "after"='1' then 1
          else 0 end as passed from sessions left join votes using(question)""")
    print("Wording follow-up", select("""select arm, sum(passed and world in ('known','shared')),
          sum(passed and world in ('left','right')) from scored where cast(run as integer)>=720 group by arm""").fetchall())
    report = select("""select effort='medium', arm, count(*), sum(passed),
        sum((world in ('left','right'))*passed),sum(contacts),sum(calls),sum(failed)
        from scored where cast(run as integer)<720 group by 1,2 order by 1,2""").fetchall()
    print("Medium, arm, starts, usable, hidden, contacts, attempts, errors")
    for r in report:
        print(*r)
    for medium in (1, 0):
        pairs = select("""select f.passed-r.passed, f.ms-r.ms, f.calls-r.calls
            from scored f join scored r using(model,effort,family,world)
            where f.arm='F' and r.arm='R' and (f.effort='medium')=?""", (medium,)).fetchall()
        assert len(pairs) == (72 if medium else 144)
        print("F minus R", len(pairs), Counter(p[0] for p in pairs),
              "ms", median(p[1] for p in pairs), "calls", sum(p[2] for p in pairs))
    for name, size in (("actions", 76), ("factorial", 304)):
        select(f'create unique index "by_{name}" on "{name}"(model,world,arm)')
        assert select(f'select count(*) from "{name}"').fetchone() == (size,)
        print(name, select(f"""select arm, sum(action='eligible' and world in ('open','trade','meaning')),
               sum(action in ('direct','shared_save')) from "{name}" group by 1""").fetchall())
    select("create unique index packets on transfer(service, model, effort, arm)")
    assert select("select count(*) from transfer").fetchone() == (98,)
    from transfer import CASES
    expected = "".join(c[1] for c in CASES)
    assert Counter(expected) == {k: 4 for k in "ABCDEF"}
    pairs = select("""select a.letters,b.letters from transfer a join transfer b using(service,model,effort)
                   where a.arm='O' and b.arm='R' and length(a.letters)=24 and length(b.letters)=24""").fetchall()
    totals = [sum(sum(letter == expected[j] for j, letter in enumerate(row[k])) for row in pairs) for k in (0, 1)]
    assert (len(pairs), totals) == (37, [858, 864])
    print("Valid packet pairs", len(pairs), totals)
    db.close()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use regular Python with assertions enabled.")
    audit()
