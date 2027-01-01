"""Story 95.1 (DOCTOR-CAP-123): ``pyforge.doctor.parallel_planning`` in each state."""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

from pyforge.doctor.parallel_planning import (
    PARALLEL_PLANNING_FLAG,
    parallel_planning_enabled,
)

flag_provider = make_flag_provider_fixture()


@flag_states("pyforge.doctor.parallel_planning")
def test_parallel_planning_enabled_follows_the_switch(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    on = flag_provider["pyforge.doctor.parallel_planning"]
    tree = flagd_tree(tmp_path, {PARALLEL_PLANNING_FLAG: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert parallel_planning_enabled() is on
    assert PARALLEL_PLANNING_FLAG == "pyforge.doctor.parallel_planning"
