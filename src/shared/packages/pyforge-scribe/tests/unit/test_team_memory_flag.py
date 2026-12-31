"""Story 72.2 (SCRIBE-CAP-52): ``pyforge.scribe.gate.team_memory`` in each of its states.

The flag is the permanent gate switch for the team-memory check. ON: the check runs.
OFF: the fallback holds and the team-memory check still runs. A missing key reads on.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from pyforge.core.flags import read_boolean
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

flag_provider = make_flag_provider_fixture()
KEY = "pyforge.scribe.gate.team_memory"

pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    pytest.fail(f"{here} is not inside the repository")


@flag_states(KEY)
def test_team_memory_flag_states(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    on = flag_provider[KEY]
    tree = flagd_tree(tmp_path, {KEY: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert read_boolean(KEY, default=True, flags_path=tree) is on
    # Fallback: the team-memory check still has a live tree to read in either state.
    memory = _repo_root() / ".agents" / "memory" / "hubs" / "preflight-gates.md"
    assert memory.is_file()
    if not on:
        assert memory.read_text(encoding="utf-8")


def test_team_memory_flag_is_registered_on_in_the_live_tree() -> None:
    flags = json.loads((_repo_root() / "src" / "platform" / "config" / "flags.json").read_text(encoding="utf-8"))
    entry = flags["flags"][KEY]
    assert entry["defaultVariant"] == "on"
    assert entry["variants"] == {"on": True, "off": False}
    assert entry["metadata"]["cleanup_by"] == "permanent"
    overlays = json.loads(
        (_repo_root() / "src" / "platform" / "config" / "flag-overlays.json").read_text(encoding="utf-8")
    )
    for env in ("production", "staging", "dev"):
        assert overlays[env][KEY] == "on"
