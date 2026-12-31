"""DOCTOR-CAP-124 (Story 96.1): whether the permanent flag class is active."""

from __future__ import annotations

from pyforge.core.flags import read_boolean

PERMANENT_CLASS_FLAG = "pyforge.doctor.permanent_flags"


def permanent_flag_class_enabled(*, flags_path=None) -> bool:
    """True when ``pyforge.doctor.permanent_flags`` renders ON (no 90-day clock for permanent flags)."""
    return read_boolean(PERMANENT_CLASS_FLAG, default=False, flags_path=flags_path)
