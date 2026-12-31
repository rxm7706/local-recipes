"""DOCTOR-CAP-124 (Story 96.3): whether flag registry checks derive from the registry."""

from __future__ import annotations

from pyforge.core.flags import read_boolean

DERIVED_FLAG_CHECKS_FLAG = "pyforge.doctor.derived_flag_checks"


def derived_flag_checks_enabled(*, flags_path=None) -> bool:
    """True when ``pyforge.doctor.derived_flag_checks`` renders ON (checks read the registry, not a table)."""
    return read_boolean(DERIVED_FLAG_CHECKS_FLAG, default=False, flags_path=flags_path)
