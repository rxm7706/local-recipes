"""Story 241.2: pyforge.steward.gate.prove_rows in each of its states."""

from __future__ import annotations

from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states

from pyforge.steward.prove_rows_gate import FLAG_KEY, enabled, run_ci_step, skip_preflight_lane

flag_provider = make_flag_provider_fixture()

_PROVE_ROWS_FLAG = "pyforge.steward.gate.prove_rows"


@flag_states("pyforge.steward.gate.prove_rows")
def test_prove_rows_flag_states(flag_provider: dict[str, bool], monkeypatch) -> None:
    flag_on = flag_provider["pyforge.steward.gate.prove_rows"]
    assert FLAG_KEY == "pyforge.steward.gate.prove_rows"
    assert FLAG_KEY == _PROVE_ROWS_FLAG
    monkeypatch.setattr(
        "pyforge.steward.prove_rows_gate.enabled",
        lambda **_: flag_on,
    )
    ci = run_ci_step(prove=lambda: 0)
    lane = skip_preflight_lane()
    if flag_on:
        assert enabled() is True
        assert ci.skipped is False
        assert ci.exit_code == 0
        assert lane.skipped is False
    else:
        assert ci.skipped is True
        assert ci.exit_code == 0
        assert "skip" in ci.record.lower()
        assert lane.skipped is True
        assert "skip" in lane.record.lower()
