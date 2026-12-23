"""Marshal Story 141.1 (MARSHL-CAP-313): no reader of marshal's output names the deprecated build skill.

The run-watch skill reads ``marshal watch``'s ``pattern`` value, the fleet picture advises the operator which
engine to run, and the station's compiled skill tells an agent what ``factory dispatch`` launches. Each names the
skill a dispatch launches, ``bmad-agent-dev``, and never the deprecated alias ``bmad-build-auto``. The package's own
source is held to the same rule in ``test_build_skill_callers.py``.

These files sit outside this package, so the module is ``live_tree`` and finds the repository root when a test runs,
never at import (Story 116.2).
"""

from __future__ import annotations

from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

DEPRECATED = "bmad-build-auto"


READERS = (
    ".agents/skills/marshal-run-watch/SKILL.md",
    "scripts/fleet_picture.py",
    ".agents/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md",
    ".agents/skills/pyforge-marshal/active/pyforge-marshal/references/full-cli-contracts.md",
)


@pytest.mark.parametrize("relpath", READERS)
def test_a_reader_of_marshal_s_output_names_the_skill_a_dispatch_launches(relpath: str) -> None:
    text = (Path(__file__).resolve().parents[6] / relpath).read_text(encoding="utf-8")
    assert [line.strip() for line in text.splitlines() if DEPRECATED in line] == []
    assert "bmad-agent-dev" in text
