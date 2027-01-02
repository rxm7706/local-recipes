"""SCRIBE-CAP-52 (Stories 72.1 and 72.2): the CI-merge-gate instruction and team-memory switches."""

from __future__ import annotations

from pathlib import Path

from pyforge.core.gate_flags import gate_on

INSTRUCTION_PARITY_FLAG = "pyforge.scribe.gate.instruction_parity"
TEAM_MEMORY_FLAG = "pyforge.scribe.gate.team_memory"
BMAD_ESTATE_FLAG = "pyforge.scribe.gate.bmad_estate"


def instruction_parity_requires_ci_merge_bar(*, flags_path: Path | None = None) -> bool:
    """True when ``pyforge.scribe.gate.instruction_parity`` renders ON."""
    return gate_on("instruction_parity", INSTRUCTION_PARITY_FLAG, flags_path=flags_path, default=True)


def team_memory_gate_enabled(*, flags_path: Path | None = None) -> bool:
    """True when ``pyforge.scribe.gate.team_memory`` renders ON."""
    return gate_on("team_memory", TEAM_MEMORY_FLAG, flags_path=flags_path, default=True)


def bmad_estate_hubs_derived(*, flags_path: Path | None = None) -> bool:
    """True when ``pyforge.scribe.gate.bmad_estate`` renders ON.

    ON: a hub listing is derived from the records and a capture writes only the new record.
    OFF: a capture still edits the shared hub listing.
    """
    return gate_on("bmad_estate", BMAD_ESTATE_FLAG, flags_path=flags_path, default=True)
