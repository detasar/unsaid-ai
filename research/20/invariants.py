"""Differential host checks, independent of any models. No production profile."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "plugin"))
from unsaid.models import IMPACTS, OWNERS, STRATEGIES, SOLVABLE_SOURCES
from unsaid.preferences import CHANNELS, STAGES, ProfileStore, default_profile
from unsaid.route import route
from unsaid.session import DecisionSession


def check():
    counts = Counter()
    with tempfile.TemporaryDirectory() as folder:
        inbox = Path(folder) / "inbox"
        original = None
        for channel, stage, sensitivity, strategy, owner in product(
                CHANNELS, STAGES, IMPACTS, STRATEGIES, OWNERS):
            profile = default_profile()
            profile["channel"] = channel
            profile["stages"][stage].update(
                sensitivity=sensitivity, strategy=strategy, ownership=dict.fromkeys(IMPACTS, owner))
            with ProfileStore(inbox, create=True) as profiles:
                profiles.save(profile, original)
            original = profile
            for kind, impact, source in product(
                    ("fact", "preference", "permission"), IMPACTS, SOLVABLE_SOURCES):
                item = dict(key="a", question="Which alternative?", dependent_action="Prepare local file",
                            kind=kind, impact=impact, solvable_by=source)
                tail = dict(item, key="b", kind="preference", impact="high", solvable_by="user")
                for items in ([item], [item, tail]):
                    calls = []
                    session = DecisionSession(inbox, lambda key, q: calls.append((key, q)))
                    args = dict(stage=stage, observations=items, basis="open")
                    expected = route(inbox, **args)
                    result = session.resolve(**args)
                    assert result["policy"] == expected and not expected["authority_granted"]
                    next_item = expected["next"]
                    eligible = (channel == "session" and next_item is not None
                                and next_item["action"] == "ask_focused")
                    assert calls == ([(next_item["key"], next_item["question"])] if eligible else [])
                    if kind == "permission" or (kind == "fact" and source == "local"):
                        assert not calls
                    assert result["status"] == ("pending" if eligible else "routed")
                    before = len(calls)
                    session.resolve(**args)
                    assert len(calls) == before
                    counts["dispatched" if before else "silent"] += 1
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use regular Python with assertions enabled.")
    print(check())
