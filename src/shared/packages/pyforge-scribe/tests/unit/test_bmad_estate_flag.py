"""Story 73.1 (SCRIBE-CAP-53): ``pyforge.scribe.gate.bmad_estate`` in each of its states.

ON: a capture writes only the new record, and a hub read derives its listing.
OFF: a capture still edits the shared hub listing.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

from pyforge.scribe.capture import capture
from pyforge.scribe.gate_flags import BMAD_ESTATE_FLAG, bmad_estate_hubs_derived

flag_provider = make_flag_provider_fixture()

_BMAD_ESTATE_FLAG = "pyforge.scribe.gate.bmad_estate"


@pytest.fixture()
def memory_root(tmp_path: Path) -> Path:
    root = tmp_path / ".agents" / "memory"
    root.mkdir(parents=True)
    (root / "MEMORY.md").write_text("# Team Memory Index\n", encoding="utf-8")
    (root / "hubs").mkdir()
    for hub in ("feedback", "project", "reference"):
        (root / "hubs" / f"{hub}.md").write_text(f"# {hub.title()}\n\n## Entries\n", encoding="utf-8")
    return root


@flag_states(_BMAD_ESTATE_FLAG)
def test_bmad_estate_flag_states(
    flag_provider: dict[str, bool],
    memory_root: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert _BMAD_ESTATE_FLAG == BMAD_ESTATE_FLAG
    on = flag_provider[_BMAD_ESTATE_FLAG]
    tree = flagd_tree(tmp_path, {_BMAD_ESTATE_FLAG: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert bmad_estate_hubs_derived(flags_path=tree) is on

    hub_path = memory_root / "hubs" / "project.md"
    before = hub_path.read_bytes()
    result = capture(memory_root, "project", "A ruling for the flag states.")
    after = hub_path.read_bytes()
    if on:
        assert after == before
        assert result.path.is_file()
        return
    assert after != before
    assert result.memory_index_line in hub_path.read_text(encoding="utf-8")
