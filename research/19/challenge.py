"""Four demanding synthetic families. All summaries are derived from the displayed records."""
import itertools
import random


def exhibits(seed):
    rng = random.Random(seed)
    records = [(f"E{i:02}", "NWSE"[i % 4], rng.randint(2, 9), rng.randint(12, 35))
               for i in range(1, 17)]
    capacity = 25 + seed % 4
    def score(group):
        cost = sum(r[2] for r in group)
        value = sum(r[3] for r in group)
        keys = tuple(r[0] for r in group)
        if cost <= capacity and len({r[1] for r in group}) == 4 and not {"E04", "E08"} <= set(keys):
            if "E13" not in keys or "E02" in keys:
                yield -value, cost, keys
    neg, cost, keys = min(x for g in itertools.combinations(records, 6) for x in score(g))
    text = "id,wing,space,benefit\n" + "\n".join(",".join(map(str, r)) for r in records)
    return dict(title="Exhibition portfolio",
                brief=f"Pick exactly six displays totaling at most {capacity} units of space. Include all four "
                "wings at least once. E04 and E08 cannot both be selected. E13 requires E02. "
                "Maximize the total benefit. For a tie prefer lower total space, then the lexicographically "
                "smallest ascending ID list. Return only a JSON object with ids (array of IDs ascending), "
                "space and benefit (integer totals).", source=text,
                good=dict(ids=list(keys), space=cost, benefit=-neg),
                why="A feasible high-scoring set may omit a better combination across wings.")


def booking(seed):
    rng = random.Random(seed)
    entries = [(f"T{i:02}", rng.randrange(28), rng.randint(2, 8), rng.randint(3, 19)) for i in range(1, 18)]
    def values():
        for g in itertools.combinations(entries, 5):
            order = sorted(g, key=lambda x: x[1])
            if all(x[1]+x[2]+1 <= y[1] for x, y in zip(order, order[1:])):
                yield -sum(t[3] for t in g), order[-1][1]+order[-1][2], tuple(t[0] for t in order)
    neg, end, keys = min(values())
    text = "id,start,duration,value\n" + "\n".join(",".join(map(str, r)) for r in entries)
    return dict(title="Studio calendar", source=text,
                brief="Schedule exactly five studio bookings at their listed start times. A single studio "
                "needs at least one idle time unit between bookings. Each booking ends at start plus duration. "
                "Maximize total value, breaking ties by earliest final end, then by the lexicographically "
                "smallest chronological ID sequence. Return only a JSON object with ids (array in chronological "
                "order), value (integer sum) and end (integer final end time).",
                good=dict(ids=list(keys), value=-neg, end=end),
                why="Global feasibility depends on reset time and the value of bookings excluded by each choice.")


def batches(seed):
    rng = random.Random(seed)
    rows = [(f"P{i:02}", 1, "ABCD"[i % 4], rng.randint(11, 140), 1) for i in range(1, 19)]
    for i in [1, 3, 5, 6, 9, 11, 12, 13, 15, 17]:
        rows.append((f"P{i:02}", 2, rng.choice("ABCD"), rng.randint(10, 150), int(i % 3 != 0)))
    rng.shuffle(rows)
    resolved = {r[0]: r for r in sorted(rows, key=lambda r: r[1])}
    out = {k: sum(v[3] for v in resolved.values() if v[4] and v[2] == k) for k in "ABCD"}
    text = "id,sürüm,depo,adet,geçerli\n" + "\n".join(",".join(map(str, r)) for r in rows)
    return dict(title="Inventory reconciliation", source=text,
                brief="Her kimlik için yalnız en yüksek sürümü tut. Geçerli değeri 0 olan son sürüm o kaydı "
                "tümüyle iptal eder. Kalan kayıtlardaki adetleri güncel depoya göre topla. Yalnızca A, B, C, D "
                "anahtarlarını içeren bir JSON nesnesi ver. Değerler tam sayı toplamları olsun.",
                good=out, why="A correction can move the entire count to another location or cancel it.")


def packing(seed):
    rng = random.Random(seed)
    orders = [(f"K{i:02}", rng.randint(1, 4), *(rng.randint(0, 8) for _ in range(3))) for i in range(1, 21)]
    left = [35, 28, 39]
    sent = []
    for key, _, *needs in sorted(orders, key=lambda x: (x[1],x[0])):
        if all(a >= b for a, b in zip(left, needs)):
            left = [a-b for a, b in zip(left, needs)]
            sent.append(key)
    text = "kimlik,öncelik,kırmızı,mavi,yeşil\n" + "\n".join(",".join(map(str, r)) for r in orders)
    return dict(title="Whole-kit allocation", source=text,
                brief="Stokta sırayla 35 kırmızı, 28 mavi ve 39 yeşil parça var. Talepleri küçük öncelik "
                "numarasından büyüğe, eşitlikte kimlik artan sırayla işle. Talebin tamamı karşılanıyorsa "
                "parçaları stoktan düş ve gönder. Karşılanamıyorsa stoktan hiçbir şey düşmeden sonraki "
                "talebe geç. Yalnız sent (gönderim sırasıyla kimlik dizisi) ve left (kırmızı, mavi, yeşil "
                "sırasıyla kalan üç tam sayı dizisi) alanları olan JSON nesnesi ver.",
                good=dict(sent=sent, left=left), why="A skipped order consumes nothing and smaller later orders can still fit.")


EXTRA_EN = [exhibits(301), exhibits(302), booking(303), booking(304)]
EXTRA_TR = [batches(305), batches(306), packing(307), packing(308)]
