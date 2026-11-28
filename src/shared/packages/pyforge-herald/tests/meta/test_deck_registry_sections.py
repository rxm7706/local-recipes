"""No deck README carries a ``## Design project`` section (spec-pyforge-herald
CAP-30, as amended 2026-11-28).

Every presentation lives in the repository, with no Design twin and no
registry section that points at a Design project: the Claude Design bridge
(CAP-4) retired on 2026-11-28, and with it the README section and its parser
(herald Story 67.3). This test reads the real ``presentations/`` tree and
fails by name on any deck README that still carries a ``## Design project``
heading, whatever its wording after those two words.
"""

from __future__ import annotations

from pathlib import Path

import pytest

# Story 52.1 (spec-pyforge-steward:CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

_RETIRED_HEADING = "## Design project"


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "presentations").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + presentations/)")


def design_project_headings(text: str) -> list[int]:
    """The 1-based line numbers of every ``## Design project`` heading in ``text``."""
    return [number for number, line in enumerate(text.splitlines(), 1) if line.startswith(_RETIRED_HEADING)]


def test_no_deck_readme_carries_a_design_project_section():
    root = _repo_root()
    readmes = sorted((root / "presentations").glob("*/README.md"))
    assert readmes, "expected at least one presentations/*/README.md"

    failures = [
        f"{readme.relative_to(root)}:{line}: a `## Design project` section (retired with spec-pyforge-herald CAP-4)"
        for readme in readmes
        for line in design_project_headings(readme.read_text(encoding="utf-8"))
    ]
    assert not failures, "\n".join(failures)


@pytest.mark.parametrize(
    ("text", "lines"),
    [
        ("# Deck\n\n## Design project (the bridge's far end)\nPrototype lives in ...\n", [3]),
        ("# Deck\n## Design project\n", [2]),
        ("# Deck\n\n## Ledger\n### Design project notes\n", []),
        ("# Deck\n\nThe Design project is gone.\n", []),
    ],
)
def test_planted_a_design_project_heading_is_found_by_line(text: str, lines: list[int]):
    assert design_project_headings(text) == lines
