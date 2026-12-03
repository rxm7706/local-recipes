"""Meta test -- Story 6.2's untracked-artifact guarantee (AD-12/AD-36),
mirroring ``test_rendered_policy_untracked.py``'s exact three-part shape
for a second derived artifact: ``.bmad-loop/skill-projection.json``
(``cli/adapters.py::run_adapters_sync``'s manifest) and the projected
skill tree(s) themselves under ``.agents/``. Both are DERIVED (AD-12):
regenerable from the canonical ``.claude/skills`` tree, never hand-edited,
and must never ride a loop-home's own ``git push origin HEAD:main`` onto
every other project -- the same F-1-class bleed
``test_rendered_policy_untracked.py`` already guards for
``.bmad-loop/policy.toml``.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

# Story 116.2 (spec-pyforge-marshal:CAP-305): this module reads the repository outside this package, so it runs in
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


def test_gitignore_covers_projected_agents_tree():
    repo_root = _repo_root()
    gitignore_lines = {line.strip() for line in (repo_root / ".gitignore").read_text(encoding="utf-8").splitlines()}
    assert "/.agents/" in gitignore_lines, ".gitignore must contain a literal '/.agents/' line"


#: An untracked path under the projected tree: a name scribe Story 43.3's curated tuple
#: (``scripts/harness_projection.py``) does not hold, so nothing tracks it.
UNTRACKED_PROJECTED_ENTRY = ".agents/skills/not-a-curated-skill"


def test_git_check_ignore_covers_projected_agents_tree():
    """A projected, untracked entry under ``.agents/`` never rides a loop home's push.

    Scribe Story 43.3 force-adds its curated links under ``.agents/skills``, after which git no
    longer reports the directory itself as ignored; the guarantee this test was written for is
    about the untracked entries a projection adds below it, so it checks one of those."""
    repo_root = _repo_root()
    tracked = subprocess.run(
        ["git", "ls-files", "--", UNTRACKED_PROJECTED_ENTRY],
        cwd=repo_root,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert tracked.returncode == 0, tracked.stderr
    assert tracked.stdout.strip() == "", f"{UNTRACKED_PROJECTED_ENTRY} must stay untracked: {tracked.stdout!r}"
    result = subprocess.run(
        ["git", "check-ignore", "-q", UNTRACKED_PROJECTED_ENTRY],
        cwd=repo_root,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, (
        f"git check-ignore says {UNTRACKED_PROJECTED_ENTRY} is NOT effectively ignored "
        f"(rc={result.returncode}): {result.stderr!r}"
    )
