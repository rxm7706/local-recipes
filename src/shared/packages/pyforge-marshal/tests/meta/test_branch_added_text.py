"""``tests/_support/branch_added_text.py`` reports what a branch adds, and follows a moved file (green-fix g7).

The two ``bmad-loop ingest`` guards (``test_27_2_portal_loop_homes.py``, ``test_skf_domain_skill.py``) read the text a
branch adds. A file the branch only moved is a changed path under its new name, but it adds none of the text it had.
Each case here builds a repository with a ``main`` branch and a ``work`` branch cut from it.
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

_HELPER_PATH = Path(__file__).resolve().parents[1] / "_support" / "branch_added_text.py"
_HELPER_MODULE = "pyforge_marshal_tests_support_branch_added_text"


def _load_helper() -> ModuleType:
    """``tests/_support`` is not a package on ``sys.path``; load the module by path, once per process."""
    loaded = sys.modules.get(_HELPER_MODULE)
    if loaded is not None:
        return loaded
    spec = importlib.util.spec_from_file_location(_HELPER_MODULE, _HELPER_PATH)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {_HELPER_PATH}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[_HELPER_MODULE] = module
    spec.loader.exec_module(module)
    return module


helper = _load_helper()

_BODY = "".join(f"line {n} of a proposal that says: does not wire a bmad-loop ingest yet\n" for n in range(1, 21))


def _git(repo: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
        check=True,
        capture_output=True,
    )


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    _git(tmp_path, "init", "-q", "-b", "main")
    (tmp_path / "old").mkdir()
    (tmp_path / "old" / "proposal.md").write_text(_BODY, encoding="utf-8")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-q", "-m", "base")
    _git(tmp_path, "checkout", "-q", "-b", "work")
    return tmp_path


def _commit(repo: Path) -> None:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "work")


def test_a_new_file_adds_its_whole_text(repo: Path) -> None:
    (repo / "new.md").write_text("a bmad-loop ingest wire\nsecond line\n", encoding="utf-8")
    _commit(repo)

    assert helper.added_text_since(repo, base="main") == {"new.md": "a bmad-loop ingest wire\nsecond line"}


def test_a_moved_file_adds_only_the_lines_the_move_changed(repo: Path) -> None:
    (repo / "new").mkdir()
    (repo / "old" / "proposal.md").rename(repo / "new" / "proposal.md")
    moved = (repo / "new" / "proposal.md").read_text(encoding="utf-8").replace("line 3 of", "LINE 3 of")
    (repo / "new" / "proposal.md").write_text(moved, encoding="utf-8")
    _commit(repo)

    added = helper.added_text_since(repo, base="main")

    assert set(added) == {"new/proposal.md"}
    assert added["new/proposal.md"] == "LINE 3 of a proposal that says: does not wire a bmad-loop ingest yet"


def test_a_moved_file_that_gains_a_marker_line_reports_that_line(repo: Path) -> None:
    (repo / "new").mkdir()
    (repo / "old" / "proposal.md").rename(repo / "new" / "proposal.md")
    with (repo / "new" / "proposal.md").open("a", encoding="utf-8") as handle:
        handle.write("and this branch wires a supervisor ingest\n")
    _commit(repo)

    assert helper.added_text_since(repo, base="main")["new/proposal.md"] == "and this branch wires a supervisor ingest"


def test_a_deleted_file_adds_nothing(repo: Path) -> None:
    (repo / "old" / "proposal.md").unlink()
    _commit(repo)

    assert helper.added_text_since(repo, base="main") == {}
