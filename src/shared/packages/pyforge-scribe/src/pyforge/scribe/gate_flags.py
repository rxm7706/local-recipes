"""SCRIBE-CAP-52 (Stories 72.1 and 72.2): the CI-merge-gate instruction and team-memory switches."""

from __future__ import annotations

from pathlib import Path

from pyforge.core.flags import read_boolean

INSTRUCTION_PARITY_FLAG = "pyforge.scribe.gate.instruction_parity"
TEAM_MEMORY_FLAG = "pyforge.scribe.gate.team_memory"


def instruction_parity_requires_ci_merge_bar(*, flags_path: Path | None = None) -> bool:
    """True when ``pyforge.scribe.gate.instruction_parity`` renders ON."""
    return read_boolean(INSTRUCTION_PARITY_FLAG, default=True, flags_path=flags_path)


def team_memory_gate_enabled(*, flags_path: Path | None = None) -> bool:
    """True when ``pyforge.scribe.gate.team_memory`` renders ON."""
    return read_boolean(TEAM_MEMORY_FLAG, default=True, flags_path=flags_path)
