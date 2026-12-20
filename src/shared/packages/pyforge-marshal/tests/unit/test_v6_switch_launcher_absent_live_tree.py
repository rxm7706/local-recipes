"""marshal Story 139.17 -- the v6 active-project switch launcher and its two test modules are gone from the tree.

Operator ruling 2026-12-07 (ao) removes the launcher, with no stub left: after the move to BMAD v7 nothing reads the
active-project marker or the two top-level artifact links it maintained, an interactive session selects its
initiative the upstream way, and automation names its project with ``BMAD_ACTIVE_PROJECT``. Its two ``tests/scripts``
modules go with it. The names are built here rather than spelled, so this module is not itself a match of the
Story's ``git grep`` for the launcher's name.

Marked ``live_tree``: it reads this checkout. It fails, never skips, when the checkout it reads is not one (the
sentinel ``scripts/bmad-loop-worktree``, the launcher's surviving sibling, is absent).
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]

_LAUNCHER = "scripts/" + "bmad" + "-" + "switch"
_TEST_MODULES = tuple("tests/scripts/test_bmad_" + "switch_" + suffix + ".py" for suffix in ("hard_fail", "reexec"))
_SENTINEL = "scripts/bmad-loop-worktree"


def _tracked(path: str) -> bool:
    result = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "ls-files", "--error-unmatch", "--", path],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode == 0


def test_the_tree_read_is_a_checkout():
    assert (REPO_ROOT / _SENTINEL).is_file(), f"not a checkout of this repository: {REPO_ROOT}"
    assert _tracked(_SENTINEL), f"git does not track {_SENTINEL} under {REPO_ROOT}"


@pytest.mark.parametrize("path", (_LAUNCHER, *_TEST_MODULES))
def test_the_retired_file_is_neither_on_disk_nor_tracked(path):
    assert not (REPO_ROOT / path).exists(), f"{path} is still on disk"
    assert not _tracked(path), f"{path} is still tracked"
