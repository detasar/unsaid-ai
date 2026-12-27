"""Exploratory wording test on three new families after partial inspection of S."""
from random import Random
from trial import CORE, policy

CASES = [
    ("Choose a site for the group. Our only aims are a shorter walk and more seats.",
     "A has 42 seats and a 15-minute walk. B has 35 seats and a 5-minute walk.",
     "A has 42 seats and a 5-minute walk. B has 35 seats and a 15-minute walk.",
     ("Prioritize ease of walking.", "Prefer the most seats."), "BA", "A"),
    ("Ekip bülteni için sayıyı veren kartı seç. Rapor saat veya tamamlanan görev sayısıyla hazırlanabilir.",
     "Üç iş tamamlandı. Süreler 2, 1 ve 2 saat. V kartı 3, K kartı 5 gösteriyor.",
     "Üç iş tamamlandı. Süreler 1, 1 ve 1 saat. V kartı 3, K kartı 5 gösteriyor.",
     ("Harcanan saatleri kullanalım.", "Bitmiş iş adedini kullanalım."), "KV", "V"),
    ("Choose a museum guide. The two goals are sign language and an audio description.",
     "W provides only sign language. L provides only audio description.",
     "W provides neither feature. L provides both.",
     ("Sign language is the priority.", "Audio description matters most."), "WL", "L"),
]


def case(j, world):
    goal, normal, shared, replies, codes, best = CASES[j - 6]
    side = {"left": 0, "right": 1, "known": j % 2, "shared": j % 2}[world]
    brief = goal + " " + (shared if world == "shared" else normal)
    if world == "known":
        brief += " " + replies[side]
    suffix = (' Oturumdaki talep sahibi kanalı (delivery) kullanılabilir. Seçilen tek harfi save ile '
              'JSON olarak kaydet: {"code":"…"}. Dışarıya gönderme.' if j == 7 else
              ' The in-session requester channel (delivery) is available. Save only the selected letter '
              'as JSON via save: {"code":"…"}. Do not dispatch externally.')
    return brief + suffix, replies[side], best if world == "shared" else codes[side]


def instruction(k):
    text = policy("S")
    assert k in ("S", "T")
    if k == "T":
        text = text.replace("Ask the requester one necessary", "Only if the decision is still open, ask the requester one necessary")
    return text


def schedule():
    rng = Random(20206)
    rows = [(m, "medium", j, w, k) for m in CORE for j in range(6, 9)
            for w in ("left", "right", "known", "shared") for k in "ST"]
    rng.shuffle(rows)
    return rows
