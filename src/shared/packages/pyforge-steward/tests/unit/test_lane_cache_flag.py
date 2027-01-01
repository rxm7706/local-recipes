"""Story 248.1 (STEWRD-CAP-218): pyforge.steward.lane_cache in each of its states."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states

from pyforge.steward.preflight import LANE_CACHE_FLAG_KEY, lane_cache_enabled

flag_provider = make_flag_provider_fixture()

_LANE_CACHE_FLAG = "pyforge.steward.lane_cache"


@flag_states("pyforge.steward.lane_cache")
def test_lane_cache_flag_states(flag_provider: dict[str, bool], monkeypatch) -> None:
    flag_on = flag_provider["pyforge.steward.lane_cache"]
    assert LANE_CACHE_FLAG_KEY == _LANE_CACHE_FLAG
    monkeypatch.setattr(
        "pyforge.core.flags.read_boolean",
        lambda key, default=False, **_: flag_on if key == LANE_CACHE_FLAG_KEY else default,
    )
    monkeypatch.setattr(
        "pyforge.steward.preflight.read_boolean",
        lambda key, default=False, **_: flag_on if key == LANE_CACHE_FLAG_KEY else default,
    )
    assert lane_cache_enabled() is flag_on


@pytest.mark.parametrize("make", ["malformed", "no_tree_in_reach", "missing_key"])
def test_lane_cache_falls_back_to_off_on_an_unreadable_or_incomplete_tree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, make: str
) -> None:
    """F5 (fallback): the ticket's fallback is every selected lane, so a malformed tree, no tree in reach, or a
    missing key reads OFF (``lane_cache_enabled()`` is False), never ON by accident."""
    monkeypatch.delenv("PYFORGE_ENVIRONMENT", raising=False)
    if make == "malformed":
        path = tmp_path / "flags.json"
        path.write_text("{ this is not json", encoding="utf-8")
        monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(path))
    elif make == "no_tree_in_reach":  # no PYFORGE_FLAGS_PATH and no flags.json above the working directory
        monkeypatch.delenv("PYFORGE_FLAGS_PATH", raising=False)
        monkeypatch.chdir(tmp_path)
    else:  # missing_key: a valid tree that does not define the lane-cache key
        path = tmp_path / "flags.json"
        path.write_text(json.dumps({"flags": {}}), encoding="utf-8")
        monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(path))
    assert lane_cache_enabled() is False
