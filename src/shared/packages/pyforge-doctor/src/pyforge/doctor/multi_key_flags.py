"""DOCTOR-CAP-124 (Story 96.2): whether a Story may declare several flag keys."""

from __future__ import annotations

from pyforge.core.flags import read_boolean

MULTI_KEY_FLAGS_FLAG = "pyforge.doctor.multi_key_flags"


def multi_key_flags_enabled(*, flags_path=None) -> bool:
    """True when ``pyforge.doctor.multi_key_flags`` renders ON (several keys; retired exemptions for new Stories)."""
    return read_boolean(MULTI_KEY_FLAGS_FLAG, default=False, flags_path=flags_path)
