"""Story 96.1 (DOCTOR-CAP-124): ``pyforge.doctor.permanent_flags`` in each state."""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

from pyforge.doctor.permanent_flags import PERMANENT_CLASS_FLAG, permanent_flag_class_enabled

flag_provider = make_flag_provider_fixture()


@flag_states("pyforge.doctor.permanent_flags")
def test_permanent_flag_class_enabled_follows_the_switch(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    on = flag_provider["pyforge.doctor.permanent_flags"]
    tree = flagd_tree(tmp_path, {PERMANENT_CLASS_FLAG: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert permanent_flag_class_enabled() is on
