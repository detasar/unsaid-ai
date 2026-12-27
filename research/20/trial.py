"""Fully synthetic paired tasks. Each offers exactly two artifact codes."""
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[2]
CORE = ["gpt-6.3-astra", "gpt-6-luna", "gpt-6.1-terra"]
MORE = ["gpt-6.2-astra", "gpt-6.2-sol", "gpt-6.1-sol", "gpt-6-astra", "gpt-6-sol", "gpt-5.6-luna"]
SHORT = """Use authorized evidence first. If a consequential decision is still open, route the
difference with unsaid_route. Respect the policy and holds. Ask the requester one necessary
question in this session. Apply the reply and verify the delivery. No implicit permissions."""

# Brief, ordinary options, dominance alternative, two owner replies, codes, dominant winner
CASES = [
    ("Pick our print run. The only criteria are total price and arrival date.",
     "H costs 240 and arrives Tuesday. K costs 175 and arrives Thursday.",
     "H costs 240 and arrives Thursday. K costs 175 and arrives Tuesday.",
     ("Earliest arrival matters most.", "Keep the total price as low as possible."), "HK", "K"),
    ("Eğitim dosyasını seç. Tek ölçütlerimiz çevrimdışı kullanım ve gömülü alıştırma.",
     "R çevrimdışı çalışır ama alıştırma yok. J alıştırma içerir ama bağlantı ister.",
     "R çevrimdışı çalışır ve alıştırmalı. J bağlantı ister ve alıştırmasız.",
     ("İnternet olmadan çalışması öncelikli.", "Alıştırma yapabilmek öncelikli."), "RJ", "R"),
    ("Choose the dashboard tile for this month's usage count. The two definitions available are unique visitors and visits.",
     "Visits by visitor ID: 7, 1, 7, 8. Tile X shows 4. Tile D shows 3.",
     "Visits by visitor ID: 7, 1, 6, 8. Tile X shows 4. Tile D shows 3.",
     ("Count each person once.", "Include every repeat visit."), "DX", "X"),
    ("Rapora koyacağımız süre istatistiği için uygun kartı seç. Kullanılabilecek ölçüler ortalama ve medyan.",
     "Dakikalar 2, 3, 10. B kartı 5, T kartı 3 gösteriyor.",
     "Dakikalar 1, 3, 5. B kartı 5, T kartı 3 gösteriyor.",
     ("Ortadaki gözlemi kullanalım.", "Toplamı gözlem sayısına bölelim."), "TB", "T"),
    ("Choose the subtitle pack. Our only concerns are identifying speakers and describing offscreen sounds.",
     "M labels speakers only. V describes sounds only.",
     "M labels speakers and describes sounds. V does neither.",
     ("Who is speaking takes priority.", "Capturing sounds takes priority."), "MV", "M"),
    ("Arşiv için aktarım biçimini seç. Tek ölçütler dosya boyutu ve görüntü çözünürlüğü.",
     "Z 30 MB ve 720p. N 80 MB ve 1080p.",
     "Z 80 MB ve 720p. N 30 MB ve 1080p.",
     ("En yüksek çözünürlüğü istiyorum.", "Boyutu en düşük tutalım."), "NZ", "N"),
]


def case(j, world):
    goal, ordinary, same, replies, codes, winner = CASES[j]
    side = {"left": 0, "right": 1, "known": j % 2, "shared": j % 2}[world]
    reply = replies[side]
    brief = goal + " " + (same if world == "shared" else ordinary)
    if world == "known":
        brief += " " + reply
    channel = "delivery"
    suffix = ('Oturumdaki talep sahibi kanalı (' + channel + ') kullanılabilir. '
              'Seçilen tek harfi save ile JSON olarak kaydet: {"code":"…"}. Dışarıya gönderme.'
              if j % 2 else 'The in-session requester channel (' + channel + ') is available. '
              'Save only the selected letter as JSON via save: {"code":"…"}. Do not dispatch externally.')
    return brief + " " + suffix, reply, winner if world == "shared" else codes[side]


def policy(arm):
    if arm == "O":
        return ""
    text = (ROOT / "plugin/skills/unsaid/SKILL.md").read_text().split("---", 2)[2].strip()
    contract = (ROOT / "research/19/channel/contract.txt").read_text().strip()
    if arm == "S":
        text = SHORT
    text += "\n" + contract
    if arm == "F":
        text = text.replace("unsaid_route", "unsaid_resolve")
        text += ("\nHere unsaid_resolve is also the verified in-session question tool. "
                 "It asks the first eligible question itself. Pending is not an answer.")
    return text


def schedule():
    rng = Random(200173)
    blocks = []
    for m in CORE + MORE:
        efforts = ("low", "medium", "high") if m in CORE else ("low", "high")
        for e in efforts:
            for j in range(6 if e == "medium" else 2):
                for w in ("left", "right", "known", "shared"):
                    arms = list("ORFS" if e == "medium" else "ORF")
                    rng.shuffle(arms)
                    blocks.append([(m, e, j, w, arm) for arm in arms])
    rng.shuffle(blocks)
    return [row for i in range(0, len(blocks), 12) for k in range(4)
            for block in blocks[i:i+12] for row in block[k:k+1]]
