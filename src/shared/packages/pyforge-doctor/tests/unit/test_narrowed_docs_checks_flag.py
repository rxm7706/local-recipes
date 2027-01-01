"""Story 94.1 (DOCTOR-CAP-122): ``pyforge.doctor.narrowed_docs_checks`` in each state."""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

from pyforge.doctor.narrowed_docs_checks import (
    NARROWED_DOCS_CHECKS_FLAG,
    narrowed_docs_checks_enabled,
)

flag_provider = make_flag_provider_fixture()


@flag_states("pyforge.doctor.narrowed_docs_checks")
def test_narrowed_docs_checks_enabled_follows_the_switch(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    on = flag_provider["pyforge.doctor.narrowed_docs_checks"]
    tree = flagd_tree(tmp_path, {NARROWED_DOCS_CHECKS_FLAG: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert narrowed_docs_checks_enabled() is on
    assert NARROWED_DOCS_CHECKS_FLAG == "pyforge.doctor.narrowed_docs_checks"
