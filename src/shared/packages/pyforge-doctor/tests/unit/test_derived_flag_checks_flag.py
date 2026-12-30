"""Story 96.3 (DOCTOR-CAP-124): ``pyforge.doctor.derived_flag_checks`` in each state."""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

from pyforge.doctor.derived_flag_checks import DERIVED_FLAG_CHECKS_FLAG, derived_flag_checks_enabled

flag_provider = make_flag_provider_fixture()


@flag_states("pyforge.doctor.derived_flag_checks")
def test_derived_flag_checks_enabled_follows_the_switch(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    on = flag_provider["pyforge.doctor.derived_flag_checks"]
    tree = flagd_tree(tmp_path, {DERIVED_FLAG_CHECKS_FLAG: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert derived_flag_checks_enabled() is on
