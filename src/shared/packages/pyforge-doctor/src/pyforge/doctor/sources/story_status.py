"""What a Story's status and key mean to the two guards that read them (Story 41.2).

One definition for ``sources/ledger.py`` and ``sources/marshal.py``, so terminal
status membership and story-key sets stay identical across both guards.
"""

from __future__ import annotations

import re

__all__ = (
    "TERMINAL",
    "is_epic_aggregate_key",
)

TERMINAL = frozenset({"done"})

_EPIC_AGGREGATE_KEY_RE = re.compile(r"^epic-\d+(?:-retrospective)?$")


def is_epic_aggregate_key(key: str) -> bool:
    """``epic-N`` and ``epic-N-retrospective`` keys are roll-ups, not stories."""
    return _EPIC_AGGREGATE_KEY_RE.fullmatch(key) is not None
