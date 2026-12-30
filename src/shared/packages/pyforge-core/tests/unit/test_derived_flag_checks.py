"""Story 96.3 (DOCTOR-CAP-124): clock checks derived from a fixture registry.

A valid extra flag needs no table edit. A malformed flag fails and is named.
These tests build their own trees, so the module stays in the package half.
"""

from __future__ import annotations

from datetime import date, timedelta

import pytest

from pyforge.core import flags
from pyforge.core.flags import FlagMetadataError

_BASE = "pyforge.doctor.fixture_one"
_EXTRA = "pyforge.doctor.fixture_two"
_BAD = "pyforge.doctor.fixture_bad"


def _metadata(*, cleanup_by: str = "", on_everywhere: str = "") -> dict[str, str]:
    return {
        "owner": "doctor",
        "story": "96-3-fixture",
        "created": "2026-12-30",
        "on_everywhere": on_everywhere,
        "cleanup_by": cleanup_by,
    }


def _bool_flag(*, variant: str = "off", metadata: dict[str, str] | None = None) -> dict[str, object]:
    return {
        "state": "ENABLED",
        "variants": {"on": True, "off": False},
        "defaultVariant": variant,
        "metadata": metadata if metadata is not None else _metadata(),
    }


def _registry(*keys: str) -> dict[str, object]:
    return {"flags": {key: _bool_flag() for key in keys}}


def test_a_fixture_registry_with_one_more_valid_flag_passes_the_clock_checks() -> None:
    flags.check_metadata(_registry(_BASE, _EXTRA)["flags"], overlays={})


def test_a_malformed_registry_flag_fails_the_clock_checks_and_names_it() -> None:
    payload = _registry(_BASE)
    payload["flags"][_BAD] = _bool_flag(metadata={"owner": "doctor"})  # type: ignore[index]
    with pytest.raises(FlagMetadataError, match=_BAD):
        flags.check_metadata(payload["flags"], overlays={})  # type: ignore[arg-type]


def test_a_permanent_fixture_flag_needs_no_cleanup_date() -> None:
    on = "2026-12-30"
    payload = {
        "flags": {
            _BASE: _bool_flag(
                variant="on",
                metadata=_metadata(on_everywhere=on, cleanup_by="permanent"),
            )
        }
    }
    flags.check_metadata(payload["flags"], overlays={})
    due = (date.fromisoformat(on) + timedelta(days=flags.CLEANUP_DAYS)).isoformat()
    assert due != "permanent"
