"""Story 96.4 (DOCTOR-CAP-124): ``pyforge.doctor.gate_flag_reader`` in each state."""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

from pyforge.doctor.gate_flag_reader import GATE_FLAG_READER_FLAG, gate_flag_reader_enabled

flag_provider = make_flag_provider_fixture()


@flag_states("pyforge.doctor.gate_flag_reader")
def test_gate_flag_reader_enabled_follows_the_switch(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    on = flag_provider["pyforge.doctor.gate_flag_reader"]
    tree = flagd_tree(tmp_path, {GATE_FLAG_READER_FLAG: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert gate_flag_reader_enabled() is on
    assert GATE_FLAG_READER_FLAG == "pyforge.doctor.gate_flag_reader"
