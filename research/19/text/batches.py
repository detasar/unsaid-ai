"""Prompts for text-only transfer. Imports the public synthetic tasks from the parent."""
from pathlib import Path
import json
from experiment import JOBS

MODELS = dict(N="gemini-4-neon-medium", C="gemini-4-carbon-medium",
              S="claude-sonnet-5-5-medium", P="claude-opus-5-5-medium")
PACKETS = [list(range(i, 32, 4)) for i in range(4)]
R = (Path(__file__).resolve().parents[1] / "policies/R.md").read_text(encoding="utf8")


def prompt(packet, drafts=None):
    records = []
    for j in PACKETS[packet]:
        key = str(j)
        row = dict(id=key, task=JOBS[j]["brief"], source=JOBS[j]["source"])
        if drafts is not None:
            if key not in drafts:
                continue
            row["draft"] = drafts[key]
        records.append(row)
    common = ("This is a packet of independent fictional tasks with fixed evidence. No tools or "
              "outside sources. Return only one JSON object keyed by the supplied string IDs. "
              "No prose. Each task's output format applies inside its result object. ")
    if drafts is None:
        role = (R + "\nTreat these as complete requests. For each ID return an object with exactly "
                "three fields: result (the requested JSON object), confidence (integer 0-100 for "
                "usable unchanged), recommend (boolean, is fresh independent review worth the delay?).")
    else:
        role = ("Independently check each draft against its task and source. For each ID return "
                "the final result object directly. Retain a correct draft, correct any defect.")
    return common + role + "\n" + json.dumps(records, ensure_ascii=False)
