"""Replication sample. Does not expose public question text in counts."""
from sample import sample
import json
import random
import re


def pick(raw):
    short = sample(raw)
    seen = {" ".join(q.casefold().split()) for *_,q in short}
    rows = [json.loads(json.loads(line)) for line in raw.decode().splitlines()]
    rng = random.Random(21807)
    extended = []
    for g in ("FD","LA","MC"):
        for y in (0,1):
            candidates = []
            for i,r in enumerate(rows):
                if (r["category"],r["require_clarification"]) != (g,y):
                    continue
                text = r["question"]
                key = " ".join(text.casefold().split())
                if not key or key in seen or re.search(r"@|http|www\.|\d{7,}",key):
                    continue
                candidates.append((i,g,y,text))
                seen.add(key)
            extended.extend(rng.sample(candidates,18))
    return short + extended

