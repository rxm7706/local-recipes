"""The kit's own suite needs no session-wide setup.

Until Story 118.1 (TEST-CAP-7) this file put the host's portal package on ``sys.path``
and configured its web framework at session start, so no kit test collected on a root without the host. The one
module that needs the host, ``tests/unit/test_station_api_contract.py``, now does that setup in a module-scoped
fixture and is marked ``live_tree``; ``pyforge-core`` is a run-dependency of the kit, so it imports from the
environment with no path insertion.
"""

from __future__ import annotations

import pytest


def pytest_sessionstart(session: pytest.Session) -> None:
    """Story 245.1: skip the suite when ``station_suites`` is off on origin/main."""
    del session
    try:
        from pyforge.core.gate_flags import skip_script_if_off
    except ImportError:
        return
    skipped = skip_script_if_off("station_suites")
    if skipped is not None:
        pytest.exit("skipped station_suites: switch off", returncode=0)
