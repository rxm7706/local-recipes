"""Story 245.1: skip the doctor suite when ``station_suites`` is off on origin/main."""

from __future__ import annotations

import pytest


def pytest_sessionstart(session: pytest.Session) -> None:
    """Skip the suite when ``station_suites`` is off on origin/main."""
    del session
    try:
        from pyforge.core.gate_flags import skip_script_if_off
    except ImportError:
        return
    skipped = skip_script_if_off("station_suites")
    if skipped is not None:
        pytest.exit("skipped station_suites: switch off", returncode=0)
