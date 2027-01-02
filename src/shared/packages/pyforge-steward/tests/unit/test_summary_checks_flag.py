"""Story 241.1: pyforge.steward.gate.summary_checks in each of its states."""

from __future__ import annotations

from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states

from pyforge.steward.summary_checks import FLAG_KEY, enabled, judge

flag_provider = make_flag_provider_fixture()


@flag_states("pyforge.steward.gate.summary_checks")
def test_summary_checks_flag_states(flag_provider: dict[str, bool], monkeypatch) -> None:
    flag_on = flag_provider["pyforge.steward.gate.summary_checks"]
    assert FLAG_KEY == "pyforge.steward.gate.summary_checks"
    monkeypatch.setattr(
        "pyforge.core.gate_flags.gate_on",
        lambda name, key, default=True, **_: flag_on if key == FLAG_KEY else default,
    )
    assert enabled() is flag_on
    skipped = judge({"suite": "skipped"}, flag_on=flag_on)
    failed = judge({"suite": "failure"}, flag_on=flag_on)
    if flag_on:
        assert skipped.ok is True
        assert failed.ok is False
    else:
        # Fallback: each workflow reports its jobs as before; the summary step is not the gate.
        assert skipped.ok is True
        assert failed.ok is True
