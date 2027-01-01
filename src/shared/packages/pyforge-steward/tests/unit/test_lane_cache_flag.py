"""Story 248.1 (STEWRD-CAP-218): pyforge.steward.lane_cache in each of its states."""

from __future__ import annotations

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
