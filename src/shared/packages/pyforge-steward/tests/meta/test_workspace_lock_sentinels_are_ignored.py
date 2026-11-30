"""DW-FU-13-1: the flock sentinels the steward duties leave in ``.steward/`` are gitignored (live tree).

``workspace._locked_bookkeeping`` and ``keys._locked_inventory`` each take an exclusive ``flock`` on a
permanent, empty ``.<name>.lock`` file beside the file they guard (the sentinel is never deleted, by design).
A sentinel the root ``.gitignore`` does not name is an untracked file in the checkout the duty ran in: it makes
``workspace start`` / ``workspace clean`` leave the checkout dirty, which blocks ``workspace clean --delete`` and
fails every clean-tree gate (the scoped spec-surface stamp).

The test runs each real locker in a scratch git repository carrying the repository's own ``.gitignore``, takes
the sentinel names from what the lockers create, and asks ``git`` -- not the file text -- whether each is ignored
and whether the scratch checkout stays clean.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from pyforge.steward import keys, workspace

# Story 117.4 (spec-pyforge-steward:CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

ROOT = Path(__file__).resolve().parents[6]

GUARDED_FILES = [
    pytest.param(workspace._locked_bookkeeping, workspace._BOOKKEEPING_RELATIVE_PATH, id="workspace-bookkeeping"),
    pytest.param(keys._locked_inventory, keys._INVENTORY_RELATIVE_PATH, id="keys-inventory"),
]


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=False)


@pytest.fixture
def scratch_repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    assert _git(repo, "init", "-q").returncode == 0
    (repo / ".gitignore").write_text((ROOT / ".gitignore").read_text(encoding="utf-8"), encoding="utf-8")
    return repo


@pytest.mark.parametrize(("locker", "relative"), GUARDED_FILES)
def test_the_sentinel_a_locker_leaves_is_ignored_and_the_checkout_stays_clean(
    scratch_repo: Path, locker, relative: Path
) -> None:
    guarded = scratch_repo / relative
    with locker(guarded):
        pass
    sentinels = sorted(p.relative_to(scratch_repo).as_posix() for p in guarded.parent.iterdir())
    assert sentinels, f"{locker.__name__} left no sentinel beside {relative}; the test would be vacuous"
    for sentinel in sentinels:
        ignored = _git(scratch_repo, "check-ignore", "-q", sentinel)
        assert ignored.returncode == 0, f"{sentinel} (left by {locker.__name__}) is not in the root .gitignore"
    status = _git(scratch_repo, "status", "--porcelain", "--untracked-files=all")
    assert status.returncode == 0
    untracked = [line for line in status.stdout.splitlines() if ".steward/" in line]
    assert untracked == [], f"{locker.__name__} leaves the checkout dirty: {untracked}"
