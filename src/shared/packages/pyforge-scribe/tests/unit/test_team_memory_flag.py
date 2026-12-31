"""Story 72.2 (SCRIBE-CAP-52): ``pyforge.scribe.gate.team_memory`` in each of its states.

The flag is the permanent gate switch for the team-memory check. ON: the check runs.
OFF: the fallback holds and the team-memory check still runs. A missing key reads on.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

from pyforge.scribe.gate_flags import TEAM_MEMORY_FLAG, team_memory_gate_enabled

flag_provider = make_flag_provider_fixture()

pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    pytest.fail(f"{here} is not inside the repository")


@flag_states(TEAM_MEMORY_FLAG)
def test_team_memory_flag_states(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    on = flag_provider[TEAM_MEMORY_FLAG]
    tree = flagd_tree(tmp_path, {TEAM_MEMORY_FLAG: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert team_memory_gate_enabled(flags_path=tree) is on
    # Fallback: the team-memory check still has a live tree to read in either state.
    memory = _repo_root() / ".agents" / "memory" / "hubs" / "preflight-gates.md"
    assert memory.is_file()


def test_team_memory_flag_is_registered_on_in_the_live_tree() -> None:
    assert team_memory_gate_enabled() is True
