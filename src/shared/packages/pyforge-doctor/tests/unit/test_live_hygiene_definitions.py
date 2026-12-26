"""Doctor Story 58.1 (DOCTOR-CAP-97) -- the live-tree half of
``test_hygiene_definitions.py``: the row that reads its fixture straight off
disk, this repository's own station README. Every inlined or synthetic row
stays in ``test_hygiene_definitions.py`` (the package half).
"""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.doctor import hygiene_definitions as hd

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _require_repo_root() -> Path:
    """This repository's root, resolved when a test runs (never at import time)."""
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


def test_is_readme_placeholder_false_for_the_live_readme():
    """Negative: this repo's current, live README carries real per-station
    prose, post-CAP-4."""
    repo_root = _require_repo_root()
    fixture = repo_root / "_bmad-output" / "projects" / "pyforge-doctor" / "README.md"
    content = fixture.read_text(encoding="utf-8")
    assert hd.is_readme_placeholder(content) is False
