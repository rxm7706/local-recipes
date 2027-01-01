"""DOCTOR-CAP-122 (Story 94.1): whether narrowed docs checks skip the spec-surface stamp and its drift gate."""

from __future__ import annotations

from pyforge.core.flags import read_boolean

NARROWED_DOCS_CHECKS_FLAG = "pyforge.doctor.narrowed_docs_checks"


def narrowed_docs_checks_enabled(*, flags_path=None) -> bool:
    """True when ``pyforge.doctor.narrowed_docs_checks`` renders ON (no spec-surface stamp, and drift does not gate)."""
    return read_boolean(NARROWED_DOCS_CHECKS_FLAG, default=False, flags_path=flags_path)
