"""Roadmap gate flag read (Story 77.1, HERALD-CAP-69).

``pyforge.herald.gate.roadmap`` on: a Story status change touches no tracked roadmap file, and the Pages
build renders the current roadmap. Off: a status change still regenerates the tracked page. The Pages
build reads the resolved state from ``PYFORGE_GATE_ROADMAP``, exported by ``pages_env``. A missing or
unreadable flag reads on.
"""

from __future__ import annotations

from pathlib import Path

from pyforge.core.gate_flags import gate_on

GATE_ROADMAP_FLAG = "pyforge.herald.gate.roadmap"


def gate_roadmap_enabled(*, flags_path: Path | str | None = None) -> bool:
    return gate_on("roadmap", GATE_ROADMAP_FLAG, flags_path=flags_path, default=True)
