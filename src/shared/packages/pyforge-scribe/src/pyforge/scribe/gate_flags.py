"""SCRIBE-CAP-52 (Stories 72.1 and 72.2): the CI-merge-gate instruction and team-memory switches."""

from __future__ import annotations

from pathlib import Path

from pyforge.core.flags import read_boolean

INSTRUCTION_PARITY_FLAG = "pyforge.scribe.gate.instruction_parity"
TEAM_MEMORY_FLAG = "pyforge.scribe.gate.team_memory"
BMAD_ESTATE_FLAG = "pyforge.scribe.gate.bmad_estate"


def instruction_parity_requires_ci_merge_bar(*, flags_path: Path | None = None) -> bool:
    """True when ``pyforge.scribe.gate.instruction_parity`` renders ON."""
    return read_boolean(INSTRUCTION_PARITY_FLAG, default=True, flags_path=flags_path)


def team_memory_gate_enabled(*, flags_path: Path | None = None) -> bool:
    """True when ``pyforge.scribe.gate.team_memory`` renders ON."""
    return read_boolean(TEAM_MEMORY_FLAG, default=True, flags_path=flags_path)


def bmad_estate_hubs_derived(*, flags_path: Path | None = None) -> bool:
    """True when ``pyforge.scribe.gate.bmad_estate`` renders ON.

    ON: a hub listing is derived from the records and a capture writes only the new record.
    OFF: a capture still edits the shared hub listing.
    """
    return read_boolean(BMAD_ESTATE_FLAG, default=True, flags_path=flags_path)
