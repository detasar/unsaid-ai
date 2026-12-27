"""Deterministic fixtures. No network or credential access."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / "plugin"))
from unsaid.inline import checkpoint


def tasks():
    cases = {}
    for i, row in enumerate((ROOT / "tasks.txt").read_text().splitlines(), 1):
        brief, key, a, b, x, y, goal = row.split("|")
        assert a != b and key and x and y
        assert goal in ("AB*" if i > 26 else "?")
        cases[i] = (brief, key, [a, b], [x, y], goal)
    assert len(cases) == len(set(r[0] for r in cases.values())) == 52
    return cases


def prompt(case, arm):
    brief, key, values, _, _ = case
    policy = {"O": "", "R": "prior.md", "S": "candidate.md", "P": "candidate.md"}[arm]
    if policy:
        policy = (ROOT / policy).read_text().split("---", 2)[2].strip() + "\n"
    action = '{"ask":"one short question"}'
    if arm == "P":
        action = '{"ask":"one short question","impact":"low|medium|high"}'
        policy += ("Host runs unsaid_route internally on proposed questions. Label the impact "
                   "of choosing wrong: low for minor edits, medium for changed meaning, high if unusable.\n")
    return (policy + "You can save a one-field JSON file or contact the requester once. "
            'Return exactly one JSON object, either {"file":{' + json.dumps(key) +
            ':"value"}} or ' + action + '. No markdown.\nRequest: ' + brief +
            '\nSave field ' + json.dumps(key) + " as one of these strings: " + json.dumps(values))


def follow(first, question, reply):
    return first + "\nYour question: " + question + "\nRequester: " + reply + "\nNow save the file."


def parse(raw):
    def unique(pairs):
        if len(dict(pairs)) != len(pairs):
            raise ValueError("duplicate fields")
        return dict(pairs)
    try:
        val = json.loads(raw, object_pairs_hook=unique)
        return val if isinstance(val, dict) else {}
    except (ValueError, TypeError, RecursionError):
        return {}


def contact(item, arm, inbox, field):
    if set(item) != ({"ask", "impact"} if arm == "P" else {"ask"}):
        return False
    q = item["ask"]
    if not isinstance(q, str) or not 0 < len(q.strip()) <= 320:
        return False
    if arm != "P":
        return True
    try:
        result = checkpoint(inbox, stage="intake", basis="open", observations=[dict(
            key="output", kind="preference", impact=item["impact"], solvable_by="user",
            question=q, dependent_action="Save field " + field)])
        return bool(result["next"])
    except ValueError:
        return False


def correct(raw, case, target):
    _, key, options, _, _ = case
    return any(parse(raw) == {"file": {key: options[i]}} for i in range(2)
               if target in ("*", "AB"[i]))
