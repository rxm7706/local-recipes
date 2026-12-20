"""Meta test -- Story 6.2's untracked-artifact guarantee (AD-12/AD-36),
mirroring ``test_rendered_policy_untracked.py``'s exact three-part shape
for a second derived artifact: ``.bmad-loop/skill-projection.json``
(``cli/adapters.py::run_adapters_sync``'s manifest) and the projected
skill tree(s) themselves. Both are DERIVED (AD-12): regenerable from the
canonical tree (``.agents/skills`` since Story 139.21), never hand-edited,
and must never ride a loop-home's own ``git push origin HEAD:main`` onto
every other project -- the same F-1-class bleed
``test_rendered_policy_untracked.py`` already guards for
``.bmad-loop/policy.toml``.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

# Story 116.2 (MARSHL-CAP-305): this module reads the repository outside this package, so it runs in
# the live-tree half; it finds the repository root when a test runs, never at import, so the module imports off
# the tree (the package half collects it before the marker deselects it).
pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    current = Path(__file__).resolve()
    for candidate in (current, *current.parents):
        if (candidate / ".git").exists():
            return candidate
    raise AssertionError(f"no .git found walking up from {current}")


def test_skill_projection_manifest_is_untracked():
    repo_root = _repo_root()
    result = subprocess.run(
        ["git", "ls-files", ".bmad-loop/skill-projection.json"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "", (
        f".bmad-loop/skill-projection.json must be untracked -- git ls-files still reports: {result.stdout!r}"
    )


def test_gitignore_covers_skill_projection_manifest():
    repo_root = _repo_root()
    gitignore_lines = {line.strip() for line in (repo_root / ".gitignore").read_text(encoding="utf-8").splitlines()}
    assert ".bmad-loop/skill-projection.json" in gitignore_lines, (
        ".gitignore must contain a literal '.bmad-loop/skill-projection.json' line"
    )


def test_git_check_ignore_covers_skill_projection_manifest():
    repo_root = _repo_root()
    result = subprocess.run(
        ["git", "check-ignore", "-q", ".bmad-loop/skill-projection.json"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, (
        "git check-ignore says .bmad-loop/skill-projection.json is NOT "
        f"effectively ignored (rc={result.returncode}): {result.stderr!r}"
    )


def test_gitignore_keeps_the_real_skill_tree_visible_and_the_rest_of_agents_ignored():
    """Story 139.21 (MARSHL-CAP-6 amended 2026-12-07): `.agents/skills/` is the one real skill tree, tracked; marshal
    projects nothing into it or into a harness folder of tracked links. What stays ignored is every other entry under
    `.agents/`."""
    repo_root = _repo_root()
    gitignore_lines = {line.strip() for line in (repo_root / ".gitignore").read_text(encoding="utf-8").splitlines()}
    assert "/.agents/*" in gitignore_lines, ".gitignore must contain a literal '/.agents/*' line"
    assert "!/.agents/skills/" in gitignore_lines, ".gitignore must contain a literal '!/.agents/skills/' line"
    assert "/.agents/" not in gitignore_lines, "'/.agents/' would hide the real skill tree"


#: An untracked path beside the real tree, under `.agents/` but outside `skills/`.
UNTRACKED_BESIDE_THE_REAL_TREE = ".agents/not-a-skill-tree"
#: A tracked skill of the real tree.
TRACKED_SKILL = ".agents/skills/conda-forge-expert/SKILL.md"


def _check_ignore(path: str) -> int:
    result = subprocess.run(
        ["git", "check-ignore", "--no-index", "-q", "--", path],
        cwd=_repo_root(),
        capture_output=True,
        text=True,
        timeout=30,
    )
    return result.returncode


def test_git_check_ignore_ignores_beside_the_real_tree_never_inside_it():
    """A derived entry under `.agents/` never rides a loop home's push; a skill of the real tree is never hidden."""
    assert _check_ignore(UNTRACKED_BESIDE_THE_REAL_TREE) == 0, f"{UNTRACKED_BESIDE_THE_REAL_TREE} must be ignored"
    assert _check_ignore(TRACKED_SKILL) == 1, f"{TRACKED_SKILL} must not be ignored: it is the real skill tree"
