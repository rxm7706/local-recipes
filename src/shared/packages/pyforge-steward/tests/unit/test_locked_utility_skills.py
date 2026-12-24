"""Story 46.4 (DW-FU-15-3-4) and Story 164.1: the committed lock holds exactly the ten utility skills.

The names stand here as a list, so that an upstream skill added or removed fails loudly. The module reads the live lock
and module set, so it is a live-tree test.
"""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree


def _live_repo() -> Path:
    """The repository root this test file sits in (the tree that holds `scripts/bmad-loop-worktree`)."""
    for ancestor in Path(__file__).resolve().parents:
        if (ancestor / "scripts/bmad-loop-worktree").is_file():
            return ancestor
    raise AssertionError("no ancestor of this test file holds scripts/bmad-loop-worktree")


_UTILITY_SKILLS_EXPECTED_NAMES: frozenset[str] = frozenset(
    {
        "bmad-os-audit-file-refs",
        "bmad-os-changelog",
        "bmad-os-changelog-social",
        "bmad-os-diataxis",
        "bmad-os-editorial-review-translation",
        "bmad-os-findings-triage",
        "bmad-os-gh-triage",
        "bmad-os-review-pr",
        "bmad-os-root-cause-analysis",
        "bmad-os-skill-to-bundle",
    }
)


def _locked_skill_names(repo: Path, source_name: str) -> set[str]:
    """The `skills-lock.json` entries whose source is the module set's `[[source]]` named `source_name`.

    The source's repository is read from `docs/governance/bmad-module-set.toml` (Story 164.1), never re-declared."""
    module_set = tomllib.loads((repo / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8"))
    repos = [source["repo"] for source in module_set["source"] if source["name"] == source_name]
    assert len(repos) == 1, f"bmad-module-set.toml names {len(repos)} source(s) called {source_name!r}"
    lock = json.loads((repo / "skills-lock.json").read_text(encoding="utf-8"))
    return {name for name, entry in lock["skills"].items() if entry.get("source") == repos[0]}


def test_the_lock_holds_exactly_the_ten_utility_skills():
    """DW-FU-15-3-4 (utility-skills half; the CIS half already closed by Story 46.8): the ten `bmad-os-*` utility
    skills are exactly these names, so an upstream skill added or removed fails here loudly. Since the move to BMAD v7
    they come from the committed Skills CLI lock (Story 164.1; operator ruling 2026-12-07 (ar)), not from a Guild
    share tree: the lock's entries from the utility source are exactly the ten. `bmad-os-docs-audit` is the estate's
    own skill, on the estate's list, and has no lock entry."""
    assert _locked_skill_names(_live_repo(), "utility") == _UTILITY_SKILLS_EXPECTED_NAMES
