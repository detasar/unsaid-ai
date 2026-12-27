"""Core immutable data models and strict field validators for Unsaid."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, Mapping, Tuple

SENSITIVITIES: Tuple[str, ...] = ("low", "medium", "high")
IMPACTS: Tuple[str, ...] = ("low", "medium", "high")
OWNERS: Tuple[str, ...] = ("agent", "user")
STRATEGIES: Dict[str, Tuple[str, ...]] = {
    "practical": ("context",),
    "detailed": ("context", "local"),
    "research": ("context", "local", "research"),
}
SOLVABLE_SOURCES: Tuple[str, ...] = ("context", "local", "research", "user")


def validate_text(value: Any, name: str, limit: int = 400) -> str:
    """Validate that ``value`` is a non-empty bounded string."""
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(f"invalid {name}")
    if any(ord(c) < 32 or ord(c) == 127 for c in value):
        raise ValueError(f"invalid {name}")
    return value.strip()


def default_ownership() -> Dict[str, str]:
    """Return the default ownership map (agent for low/medium, user for high impact)."""
    return {"low": "agent", "medium": "agent", "high": "user"}


@dataclass(frozen=True)
class Settings:
    """User configuration controlling sensitivity, resolution depth, and decision ownership."""

    sensitivity: str = "medium"
    strategy: str = "practical"
    ownership: Mapping[str, str] = field(default_factory=default_ownership)

    def __post_init__(self) -> None:
        """Validate sensitivity, strategy, and ownership."""
        if not isinstance(self.sensitivity, str) or self.sensitivity not in SENSITIVITIES:
            raise ValueError("invalid sensitivity")
        if not isinstance(self.strategy, str) or self.strategy not in STRATEGIES:
            raise ValueError("invalid strategy")
        if not isinstance(self.ownership, Mapping) or set(self.ownership) != set(IMPACTS):
            raise ValueError("ownership must define low, medium, and high")
        for impact, owner in self.ownership.items():
            if owner not in OWNERS:
                raise ValueError(f"invalid owner for {impact}")
        object.__setattr__(self, "ownership", dict(self.ownership))

    @classmethod
    def from_mapping(cls, data: Mapping[str, Any]) -> Settings:
        """Construct ``Settings`` from a dictionary, rejecting unknown keys."""
        if not isinstance(data, Mapping):
            raise ValueError("settings must be a mapping")
        allowed = set(cls.__dataclass_fields__)
        if set(data) - allowed:
            raise ValueError("unknown settings fields")
        return cls(**dict(data))

    def to_json(self) -> str:
        """Serialize settings into deterministic JSON."""
        return json.dumps(asdict(self), sort_keys=True)
