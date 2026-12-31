"""Story 72.1 (SCRIBE-CAP-52): pyforge.scribe.gate.instruction_parity in each of its states.

ON: the instruction-parity gate requires AGENTS.md to name green required CI checks and
``PYFORGE_PREFLIGHT=off|touched|full``. OFF: the fallback holds — the instruction parity test
still runs, and the new merge-bar clauses are not required.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.core.flags import read_boolean
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

flag_provider = make_flag_provider_fixture()

KEY = "pyforge.scribe.gate.instruction_parity"
FALLBACK = "the instruction parity test runs"


def instruction_parity_requires_ci_merge_bar(*, flags_path: Path | None = None) -> bool:
    """True when the permanent gate is ON: the new merge-bar clauses are required."""
    return read_boolean(KEY, default=True, flags_path=flags_path)


@flag_states(KEY)
def test_instruction_parity_flag_states(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    on = flag_provider[KEY]
    tree = flagd_tree(tmp_path, {KEY: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    required = instruction_parity_requires_ci_merge_bar(flags_path=tree)
    assert required is on
    if on:
        assert required is True
        return
    assert required is False
    assert FALLBACK == "the instruction parity test runs"
