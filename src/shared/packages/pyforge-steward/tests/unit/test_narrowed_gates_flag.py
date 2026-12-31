"""Story 246.1 and 246.2: pyforge.steward.narrowed_gates in each of its states."""

from __future__ import annotations

import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states

from pyforge.steward.narrowed_gates import FLAG_KEY, duplicate_gates_run, remaining_checks_narrowed

flag_provider = make_flag_provider_fixture()


@flag_states("pyforge.steward.narrowed_gates")
def test_narrowed_gates_flag_states(flag_provider: dict[str, bool], monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "pyforge.steward.narrowed_gates.read_boolean",
        lambda key, default=False, **_kw: flag_provider.get(key, default),
    )
    flag_on = flag_provider[FLAG_KEY]
    if flag_on:
        assert duplicate_gates_run() is False
        assert remaining_checks_narrowed() is True
    else:
        assert duplicate_gates_run() is True
        assert remaining_checks_narrowed() is False
