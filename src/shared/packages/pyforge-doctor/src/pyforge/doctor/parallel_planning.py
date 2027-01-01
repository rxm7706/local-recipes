"""DOCTOR-CAP-123 (Story 95.1): whether bookkeeping memlog entries go to per-Story files."""

from __future__ import annotations

from pyforge.core.flags import read_boolean

PARALLEL_PLANNING_FLAG = "pyforge.doctor.parallel_planning"


def parallel_planning_enabled(*, flags_path=None) -> bool:
    """True when ``pyforge.doctor.parallel_planning`` renders ON (per-Story bookkeeping files)."""
    return read_boolean(PARALLEL_PLANNING_FLAG, default=False, flags_path=flags_path)
