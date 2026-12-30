"""Story 96.2 (DOCTOR-CAP-124): ``pyforge.doctor.multi_key_flags`` in each state."""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

from pyforge.doctor.multi_key_flags import MULTI_KEY_FLAGS_FLAG, multi_key_flags_enabled

flag_provider = make_flag_provider_fixture()


@flag_states("pyforge.doctor.multi_key_flags")
def test_multi_key_flags_enabled_follows_the_switch(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    on = flag_provider["pyforge.doctor.multi_key_flags"]
    tree = flagd_tree(tmp_path, {MULTI_KEY_FLAGS_FLAG: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert multi_key_flags_enabled() is on
