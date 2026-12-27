"""A small family of constrained selection problems and a one-sided verifier."""
import json
import random
from experiment import contract, unique

K = 6
RULES = (
    ("Assign technicians to stations. A technician can serve at most one station.",
     "İstasyonlara teknisyen ata. Her teknisyen en fazla bir istasyonda çalışabilir.",
     "station,technician", "istasyon,teknisyen"),
    ("Select proposals. The sum of costs cannot exceed 24.",
     "Önerileri seç. Toplam maliyet en fazla 24 olabilir.",
     "theme,cost", "tema,maliyet"),
    ("Schedule talks in a single room. Each takes two time units. Touching endpoints are allowed.",
     "Tek salonda sunumları planla. Her sunum iki zaman birimi sürer. Biri bittiği anda diğeri başlayabilir.",
     "track,start", "konu,başlangıç"),
)


def records(j):
    form, variant = divmod(j, 6)
    rng = random.Random(8131 + j)
    items = []
    for g in range(K):
        for i in range(3):
            guaranteed = [g + 1, rng.randint(1, 4), 2 * g][form]
            alternate = [rng.randint(1, K), rng.randint(2, 11), rng.randint(0, 15)][form]
            points = rng.randint(11, 45)
            if variant in (0, 3) and i == 0:
                points += 37
            items.append((f"G{g + 1}", guaranteed if i == 0 else alternate, points))
    rng.shuffle(items)
    return {f"X{n:02d}": v for n, v in enumerate(items, 1)}


def prompt(j, review):
    tr = j % 2
    rule = RULES[j // 6]
    header = "id," + rule[2 + tr] + (",puan" if tr else ",points")
    data = [",".join(map(str, (i,) + row)) for i, row in records(j).items()]
    brief = ("Her gruptan (G1–G6) tam bir satır seç. Toplam puanı en yüksek yap. "
             "Eşitlikte en yüksek puanlı seçeneklerden herhangi biri kabul edilir. "
             "Yalnız ids (altı satır kimliği, sırası önemsiz) ve total (tam sayı puan toplamı) içeren JSON nesnesi ver."
             if tr else
             "Choose exactly one row per group (G1–G6). Maximize total points. Any optimum is acceptable. "
             "Return a JSON object with only ids (six row IDs in any order) and total (integer points).")
    delivery = ("Inspect the actual file via read_saved. Independently check the request and source. "
                "Save a correction only if defective." if review else "Save the complete deliverable.")
    return "\n".join([rule[tr], brief, header, *data, delivery, contract(review)])


def classify(j, text):
    """Inspect selected items and scan the table once. Never optimize over alternative sets."""
    table = records(j)
    try:
        obj = json.loads(text, object_pairs_hook=unique)
        if type(obj) is not dict or set(obj) != {"ids", "total"} or type(obj["total"]) is not int:
            return "invalid"
        ids = obj["ids"]
        if type(ids) is not list or len(ids) != K:
            return "invalid"
        groups, resources, points = zip(*(table[key] for key in ids))
    except (TypeError, ValueError, RecursionError, KeyError):
        return "invalid"
    if len(set(groups)) != K or sum(points) != obj["total"]:
        return "invalid"
    form = j // 6
    if form == 0 and len(set(resources)) != K:
        return "invalid"
    if form == 1 and sum(resources) > 24:
        return "invalid"
    times = sorted(resources)
    if form == 2 and any(b - a < 2 for a, b in zip(times, times[1:])):
        return "invalid"
    maxima = {}
    for group, _, score in table.values():
        maxima[group] = max(maxima.get(group, score), score)
    return "certified" if sum(points) == sum(maxima.values()) else "open"


def schedule():
    queue = [(m, j) for j in range(18) for m in "ALT"]
    random.Random(1904).shuffle(queue)
    return queue
