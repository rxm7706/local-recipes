"""Story 54.1 (MASON-CAP-39): ``pyforge.mason.gate.cfe_seam`` in each state.

Wave 1 removes the finished CFE history checks. Epic 245 later puts the
remaining seam tests behind this permanent switch. Until then each state
still reads, and the seam tests stay live.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.core.flags import read_boolean
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

FLAG_KEY = "pyforge.mason.gate.cfe_seam"

flag_provider = make_flag_provider_fixture()


@flag_states(FLAG_KEY)
def test_cfe_seam_flag_reads_each_state(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    on = flag_provider[FLAG_KEY]
    tree = flagd_tree(tmp_path, {FLAG_KEY: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert read_boolean(FLAG_KEY, flags_path=tree) is on
