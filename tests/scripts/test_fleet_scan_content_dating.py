"""A sweep of the tree is bookkeeping to ``scripts/fleet_scan.py``'s currency dates (doctor Story 83.10).

A commit that moves files or rewrites the ids and the paths they cite is dated the day it ran. Read as a touch, it
would make every file it re-commits look newer than the documents that file feeds, with findings no honest act could
clear. The scan reads such work as bookkeeping, by its shape and never by its date:

* a station's Spec is dated by the last contract entry of the initiative's memlog, never by the ticket, whose
  frontmatter and notes move for other reasons; an entry only a root commit wrote has no date;
* a file with no date of its own is dated by the last commit that changed its content, across a move, and a commit
  that only moved it or only rewrote its capability ids and the paths it cites is not one;
* the code stage is such a file (a station's ``pyproject.toml``), so a citation rewrite, which drops the Spec's name
  that stood before a cited id and writes the plain prefixed id, is not code motion, and a retro written for the code
  before it is not made stale by it;
* a commit that moves, reorders or renumbers a line is an edit (doctor Story 83.16): the check reads each hunk's
  removed and added lines one for one, in the order the diff has them, with the number of each cited id and the Spec
  a retained qualifier names compared beside the masked text.

Loaded the way ``test_fleet_scan_ticket_tree.py`` loads the script (this directory runs in ``pyforge-ci``).
"""

from __future__ import annotations

import importlib.util
import itertools
import os
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path
from types import ModuleType

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

_REPO_ROOT = Path(__file__).resolve().parents[2]
_SCAN = _REPO_ROOT / "scripts" / "fleet_scan.py"
_NAMES = itertools.count()

pytestmark = pytest.mark.skipif(not _SCAN.is_file(), reason="scripts/fleet_scan.py required")

def _load(monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    name = f"_fleet_scan_fold_dating_{next(_NAMES)}"
    spec = importlib.util.spec_from_file_location(name, _SCAN)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setattr(sys, "path", list(sys.path))
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module


def _git(root: Path, *args: str, when: str | None = None) -> None:
    """One git command in ``root``; ``when`` dates the commit it makes (author and committer)."""
    env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_SYSTEM": os.devnull}
    if when:
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = f"{when} +0000"
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *args],
        cwd=root,
        env=env,
        check=True,
        capture_output=True,
        text=True,
    )


def _init(root: Path) -> None:
    """A repository that starts with an empty first commit: a root commit carries no change date, so the commit a
    fixture dates a file by must come after it."""
    _git(root, "init", "-q")
    _git(root, "commit", "-q", "--allow-empty", "-m", "the repository's first commit", when="2026-07-01T10:00:00")


def _commit(root: Path, when: str, message: str) -> None:
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", message, when=when)


def _rows(monkeypatch: pytest.MonkeyPatch, root: Path, *, dream_status: str = "realized") -> dict[str, dict]:
    """``scan_fleet``'s rows by chain slug, the scan pointed at ``root``, which holds atlas's Dream."""
    dream = root / "docs" / "dreams" / "pyforge-atlas.md"
    dream.parent.mkdir(parents=True, exist_ok=True)
    dream.write_text(f"---\ntitle: atlas\ntype: dream\nowner: atlas\nstatus: {dream_status}\n---\n", encoding="utf-8")
    fs = _load(monkeypatch)
    monkeypatch.setattr(fs, "REPO_ROOT", root)
    monkeypatch.setattr(fs, "DREAMS_DIR", root / "docs" / "dreams")
    return {row["slug"]: row for row in fs.scan_fleet({}, None)["rows"]}


def _feeds(row: dict, up: str, down: str) -> list[dict]:
    return [f for f in row["staleBy"] if f["kind"] == "feeds" and (f["stage"], f["than"]) == (up, down)]


# ---- a memlog's bookkeeping lines -------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("tag", "text", "bookkeeping"),
    [
        ("event", "Surface reconcile 2026-11-29 (a reconcile): paths", True),
        ("event", "Story 12.3 landed (PR 7)", True),
        ("event by claude", "Surface reconcile 2026-11-29: paths", True),
        ("decision", "Surface reconcile 2026-11-29: paths", False),
        ("event", "Self-validate: PASS - chain-verify only, no new contract content", False),
        ("note", "why, from the review: the Spec reads two ways", False),
    ],
)
def test_only_a_reconcile_or_a_landing_event_is_bookkeeping(
    monkeypatch: pytest.MonkeyPatch, tag: str, text: str, bookkeeping: bool
) -> None:
    fs = _load(monkeypatch)
    assert fs._memlog_entry_is_bookkeeping(tag, text) is bookkeeping


# ---- a station's Spec -------------------------------------------------------------------------------------------


_RECONCILE = "- (event) Surface reconcile 2026-11-29 (a reconcile): paths\n"


def _memlog(updated: str, entries: str) -> str:
    return f"---\ntopic: atlas\nupdated: {updated}T10:00\n---\n\n{entries}"


def _spec_station(
    root: Path, monkeypatch: pytest.MonkeyPatch, *, entry_on: str | None = None, reconciled: bool = True
) -> dict:
    """Atlas with a PRD dated 2026-11-29, whose memlog and ticket a root commit wrote, and its scanned row.

    The ticket's notes are edited on 2026-12-12, with no change of the contract. ``entry_on`` is the day a contract
    entry is appended to the memlog; ``reconciled`` ends the memlog with a reconcile line.
    """
    tail = _RECONCILE if reconciled else ""
    entries = f"- (decision) a contract entry\n{tail}"
    kit.build_store(
        root,
        [
            kit.Initiative(
                "atlas",
                epics=[kit.Epic(1, "First", frontmatter={"created": "2026-11-01", "updated": "2026-11-01"})],
                body="## Requirements\n\n- ATLAS-CAP-1: the scan reads the store\n",
                memlog=_memlog("2026-11-20", entries),
                files={"prd-pyforge-atlas-2026-11-29/prd-pyforge-atlas-2026-11-29.md": "# prd\n"},
            )
        ],
    )
    _git(root, "init", "-q")
    _commit(root, "2026-12-20T01:00:00", "the whole tree, one snapshot")
    home = planning_store.initiative_dir(root, "atlas")
    ticket = home / f"{home.name}.md"
    ticket.write_text(ticket.read_text(encoding="utf-8") + "\n## Notes\n\n- a note\n", encoding="utf-8")
    _commit(root, "2026-12-22T10:00:00", "a note in the ticket")
    if entry_on:
        text = _memlog(entry_on, f"- (decision) a contract entry\n- (decision) a later contract entry\n{tail}")
        (home / ".memlog.md").write_text(text, encoding="utf-8")
        _commit(root, f"{entry_on}T10:00:00", "a contract entry")
    return _rows(monkeypatch, root)["pyforge-atlas"]


def test_a_note_in_the_ticket_does_not_make_the_spec_newer_than_the_prd_it_feeds(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert _feeds(_spec_station(tmp_path, monkeypatch), "spec", "prd") == []


@pytest.mark.parametrize("reconciled", [True, False])
def test_a_contract_entry_of_the_memlog_dates_the_spec(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, reconciled: bool
) -> None:
    row = _spec_station(tmp_path, monkeypatch, entry_on="2026-12-24", reconciled=reconciled)
    assert [f["at"][:10] for f in _feeds(row, "spec", "prd")] == ["2026-12-24"]


# ---- a file with no date of its own ---------------------------------------------------------------------------


_RESEARCH = "research/market-and-requirements-analysis.md"
_FIRST_HOME = "docs/notes/market-and-requirements-analysis.md"
_TEXT = "---\ntitle: market\nslug: atlas-pitch\ncreated: 2026-08-01\n---\n\n# Market\n\n#### FR-1: Round-trip (CAP-1)\n\nA requirement.\n"


def _research_station(
    root: Path, monkeypatch: pytest.MonkeyPatch, *, edit_after: str | None = None
) -> dict:
    """Atlas whose one undated research file went through a move and an id rewrite.

    The file is written on 2026-08-08 at its first place; a commit moves it (on 2026-12-12, no byte changed), and
    another rewrites ``CAP-1`` to ``ATLAS-CAP-1`` in it (the same day, later). The brief it feeds is dated 2026-12-07.
    ``edit_after`` is the day of a real sentence a person adds after both.
    """
    first = root / _FIRST_HOME
    first.parent.mkdir(parents=True)
    first.write_text(_TEXT, encoding="utf-8")
    _init(root)
    _commit(root, "2026-08-08T10:00:00", "the research file, written")
    kit.build_store(
        root,
        [
            kit.Initiative(
                "atlas",
                epics=[kit.Epic(1, "First", frontmatter={"created": "2026-11-01", "updated": "2026-11-01"})],
                files={
                    "brief-pyforge-atlas-2026-12-07/brief-pyforge-atlas-2026-12-07.md": "# brief\n",
                    "prd-pyforge-atlas-2026-12-07/prd-pyforge-atlas-2026-12-07.md": "# prd\n",
                },
            )
        ],
    )
    moved = planning_store.initiative_dir(root, "atlas") / _RESEARCH
    moved.parent.mkdir(parents=True, exist_ok=True)
    _git(root, "mv", _FIRST_HOME, str(moved.relative_to(root)))
    _commit(root, "2026-12-12T12:46:00", "the file moves")
    moved.write_text(_TEXT.replace("(CAP-1)", "(ATLAS-CAP-1)"), encoding="utf-8")
    _commit(root, "2026-12-12T16:54:00", "its ids are rewritten")
    if edit_after:
        moved.write_text(moved.read_text(encoding="utf-8") + "A new finding, added by hand.\n", encoding="utf-8")
        _commit(root, f"{edit_after}T10:00:00", "a real edit")
    return _rows(monkeypatch, root)["pyforge-atlas"]


def test_a_file_moved_and_its_ids_rewritten_keeps_the_date_of_its_last_real_edit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    row = _research_station(tmp_path, monkeypatch)
    assert row["updatedAt"]["research"] == "2026-08-08"
    assert _feeds(row, "research", "brief") == []


def test_a_real_edit_after_both_is_the_files_date(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    row = _research_station(tmp_path, monkeypatch, edit_after="2026-12-10")
    assert row["updatedAt"]["research"] == "2026-12-10"
    assert [f["at"] for f in _feeds(row, "research", "brief")] == ["2026-12-10"]


@pytest.mark.parametrize(
    ("removed", "added", "mechanical"),
    [
        (["#### FR-1: Round-trip (CAP-1)"], ["#### FR-1: Round-trip (HERALD-CAP-1)"], True),
        (["- R1 (FR-1): the scan reads the store"], ["- ATLAS-REQ-1 (FR-1): the scan reads the store"], True),
        (
            ["See docs/dreams/pyforge-atlas.md for the contract."],
            ["See _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md for the contract."],
            True,
        ),
        # A rewrite drops the Spec's name from the id it cites.
        (
            ["# Story 66.1 (spec-pyforge-steward CAP-153, 2026-09-20): the lint gate"],
            ["# Story 66.1 (STEWRD-CAP-153, 2026-09-20): the lint gate"],
            True,
        ),
        (["# the package alone (spec-pyforge-core:CAP-8)."], ["# the package alone (CORE-CAP-8)."], True),
        (
            ["# Story 24.1, spec-coverage-gate-independence CAP-1/CAP-2): the gate module"],
            ["# Story 24.1, GATCOV-CAP-1/GATCOV-CAP-2): the gate module"],
            True,
        ),
        (["# stays under the PostgreSQL 17 cap (fnd:CAP-12): 3.2.11+"], ["# stays under the PostgreSQL 17 cap (CUTOVR-CAP-12): 3.2.11+"], True),
        (["A requirement (CAP-1)."], ["A different requirement (ATLAS-CAP-1)."], False),
        # A qualifier dropped beside a changed sentence is an edit: only the id and the name it came with are masked.
        (["# the lint gate (spec-pyforge-steward CAP-153) runs"], ["# the lint gate (STEWRD-CAP-153) now runs"], False),
        (["# the lint gate (spec-pyforge-steward CAP-153) runs"], ["# the lint gate spec-pyforge-steward runs"], False),
        (["one line (CAP-1)"], ["one line (ATLAS-CAP-1)", "and a new line"], False),
        ([], ["a line added"], False),
        (["a line taken out"], [], False),
        # A rewrite keeps a retained qualifier and every number (doctor Story 83.16).
        (["# the lint gate (spec-pyforge-steward CAP-153) runs"], ["# the lint gate (spec-pyforge-steward STEWRD-CAP-153) runs"], True),
        (["# the lint gate (spec-pyforge-steward:CAP-153) runs"], ["# the lint gate (spec-pyforge-steward CAP-153) runs"], True),
        (["# (fnd:CAP-12): stays"], ["# (fnd:CUTOVR-CAP-12): stays"], True),
        (["# CAP-1 and R7 and CAP-3"], ["# ATLAS-CAP-1 and ATLAS-REQ-7 and ATLAS-CAP-3"], True),
    ],
)
def test_a_change_of_ids_and_cited_paths_alone_is_not_an_edit(
    monkeypatch: pytest.MonkeyPatch, removed: list[str], added: list[str], mechanical: bool
) -> None:
    fs = _load(monkeypatch)
    assert fs._is_citation_rewrite(removed, added) is mechanical


@pytest.mark.parametrize(
    ("removed", "added"),
    [
        # Two lines reordered inside one hunk: the sorted lists were equal, the lines are not, one for one.
        (["a", "b"], ["b", "a"]),
        (["version = '1'", "requires-python = '3'"], ["requires-python = '3'", "version = '1'"]),
        # Two cited lines swapped, each id rewritten: the masked text hides which line is which.
        (["- CAP-1 x", "- CAP-2 y"], ["- ATLAS-CAP-2 y", "- ATLAS-CAP-1 x"]),
        # A number changed under the prefix a rewrite writes.
        (["# CAP-12 x"], ["# ATLAS-CAP-13 x"]),
        (["# CAP-12 x"], ["# CAP-13 x"]),
        (["# R7 x"], ["# ATLAS-REQ-8 x"]),
        (["(CAP-1/CAP-2): the gate"], ["(GATCOV-CAP-1/GATCOV-CAP-3): the gate"]),
        # A retained qualifier that names another Spec, or another tag.
        (["# spec-foo-v2 CAP-1 x"], ["# spec-foo-v3 CAP-1 x"]),
        (["# note:CAP-1 x"], ["# pip:CAP-1 x"]),
        (["# spec-foo CAP-1 x"], ["# spec-bar FOO-CAP-1 x"]),
        # A qualifier the line did not have before.
        (["# CAP-1 x"], ["# spec-foo CAP-1 x"]),
    ],
)
def test_a_reorder_a_renumbering_and_a_changed_qualifier_are_edits(
    monkeypatch: pytest.MonkeyPatch, removed: list[str], added: list[str]
) -> None:
    fs = _load(monkeypatch)
    assert fs._is_citation_rewrite(removed, added) is False


_HUNK_LOG = (
    "\x012026-12-17\n"
    "diff --git a/f b/f\nindex 1111111..2222222 100644\n--- a/f\n+++ b/f\n"
    "@@ -2 +2 @@\n-one (CAP-1)\n+one (ATLAS-CAP-1)\n"
    "@@ -5,0 +6 @@\n+extra\n"
    "\\ No newline at end of file\n"
    "\x012026-12-16\n"
    "diff --git a/f b/f\nsimilarity index 100%\nrename from g\nrename to f\n"
    "\x012026-12-15\n"
    "diff --git a/f b/f\nnew file mode 100644\n--- /dev/null\n+++ b/f\n@@ -0,0 +1 @@\n+first\n"
)


def test_the_patches_of_a_commit_keep_each_hunk_apart_and_in_order(monkeypatch: pytest.MonkeyPatch) -> None:
    fs = _load(monkeypatch)
    assert fs._commit_patches(_HUNK_LOG) == [
        ("2026-12-17", "edit", [(["one (CAP-1)"], ["one (ATLAS-CAP-1)"]), ([], ["extra"])]),
        ("2026-12-16", "move", []),
        ("2026-12-15", "new", [([], ["first"])]),
    ]


def test_a_root_commit_in_a_log_that_names_the_parents_has_no_date(monkeypatch: pytest.MonkeyPatch) -> None:
    fs = _load(monkeypatch)
    log = (
        "\x012026-12-21\x02aaaaaaa\n"
        "diff --git a/f b/f\n--- a/f\n+++ b/f\n@@ -1 +1 @@\n-first\n+second\n"
        "\x012026-12-20\x02\n"
        "diff --git a/f b/f\nnew file mode 100644\n--- /dev/null\n+++ b/f\n@@ -0,0 +1 @@\n+first\n"
    )
    assert fs._commit_patches(log) == [
        ("2026-12-21", "edit", [(["first"], ["second"])]),
        ("", "new", [([], ["first"])]),
    ]


@pytest.mark.parametrize(
    ("hunks", "mechanical"),
    [
        ([(["#### FR-1 (CAP-1)"], ["#### FR-1 (ATLAS-CAP-1)"]), (["- R2 x"], ["- ATLAS-REQ-2 x"])], True),
        ([(["#### FR-1 (CAP-1)"], ["#### FR-1 (ATLAS-CAP-1)"]), (["- R2 x"], ["- ATLAS-REQ-3 x"])], False),
        # A line moved from one hunk to another: each hunk holds one side of it.
        ([(["moved line"], []), ([], ["moved line"])], False),
        ([(["a", "b"], ["b", "a"])], False),
        ([(["a"], ["b"]), (["b"], ["a"])], False),
        ([], False),
    ],
)
def test_a_commit_is_a_citation_rewrite_only_when_every_hunk_is(
    monkeypatch: pytest.MonkeyPatch, hunks: list[tuple[list[str], list[str]]], mechanical: bool
) -> None:
    fs = _load(monkeypatch)
    assert fs._is_citation_rewrite_commit(hunks) is mechanical


# ---- the code stage ---------------------------------------------------------------------------------------------


_PYPROJECT = "src/shared/packages/pyforge-atlas/pyproject.toml"
_PYPROJECT_TEXT = (
    '[project]\nname = "pyforge-atlas"\nversion = "0.1.0"\nrequires-python = ">=3.14"\n\n'
    "# Story 66.1 (spec-pyforge-steward CAP-153, 2026-09-20): the lint gate reads THIS block.\n"
    "[tool.ruff]\nline-length = 120\n"
)


def _code_station(
    root: Path,
    monkeypatch: pytest.MonkeyPatch,
    *,
    edit_after_rewrite: str | None = None,
    reshape_after_rewrite: tuple[str, Callable[[str], str]] | None = None,
) -> dict:
    """Atlas whose station package was last edited on 2026-11-11, its retro written the day after, and whose
    ``pyproject.toml`` a citation rewrite then re-committed on 2026-12-17.

    ``edit_after_rewrite`` is the day of a real edit (a dependency bump) a person makes after the rewrite;
    ``reshape_after_rewrite`` is the day and the function of one that moves lines of the file and changes no word.
    """
    pyproject = root / _PYPROJECT
    pyproject.parent.mkdir(parents=True)
    pyproject.write_text(_PYPROJECT_TEXT, encoding="utf-8")
    _init(root)
    _commit(root, "2026-11-11T10:00:00", "the station package, last edited")
    kit.build_store(
        root,
        [
            kit.Initiative(
                "atlas",
                epics=[kit.Epic(1, "First", frontmatter={"created": "2026-11-01", "updated": "2026-11-01"})],
                files={"retros/retro-pyforge-atlas-2026-11-12.md": "# retro\n"},
            )
        ],
    )
    _commit(root, "2026-11-12T10:00:00", "the retro, written")
    pyproject.write_text(_PYPROJECT_TEXT.replace("spec-pyforge-steward CAP-153", "STEWRD-CAP-153"), encoding="utf-8")
    _commit(root, "2026-12-17T06:21:00", "the citation rewrite's output, nothing else")
    if edit_after_rewrite:
        pyproject.write_text(pyproject.read_text(encoding="utf-8") + 'pin = "psycopg<3.2.11"\n', encoding="utf-8")
        _commit(root, f"{edit_after_rewrite}T10:00:00", "a real edit")
    if reshape_after_rewrite:
        day, reshape = reshape_after_rewrite
        pyproject.write_text(reshape(pyproject.read_text(encoding="utf-8")), encoding="utf-8")
        _commit(root, f"{day}T10:00:00", "lines moved, no word changed")
    return _rows(monkeypatch, root)["pyforge-atlas"]


def test_the_citation_rewrite_is_not_code_motion_for_the_retro_written_before_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    row = _code_station(tmp_path, monkeypatch)
    assert row["updatedAt"]["code"] == "2026-11-11"
    assert _feeds(row, "code", "retro") == []


def test_a_real_edit_of_the_package_after_the_rewrite_is_still_code_motion(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    row = _code_station(tmp_path, monkeypatch, edit_after_rewrite="2026-12-17")
    assert row["updatedAt"]["code"] == "2026-12-17"
    assert [f["at"] for f in _feeds(row, "code", "retro")] == ["2026-12-17"]


def _swap_version_and_python(text: str) -> str:
    return text.replace('version = "0.1.0"\nrequires-python = ">=3.14"\n', 'requires-python = ">=3.14"\nversion = "0.1.0"\n')


def _move_name_to_the_end(text: str) -> str:
    return text.replace('name = "pyforge-atlas"\n', "", 1) + 'name = "pyforge-atlas"\n'


@pytest.mark.parametrize("reshape", [_swap_version_and_python, _move_name_to_the_end])
def test_a_commit_that_only_moves_lines_of_the_package_is_code_motion_for_the_retro_written_before_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, reshape: Callable[[str], str]
) -> None:
    row = _code_station(tmp_path, monkeypatch, reshape_after_rewrite=("2026-12-18", reshape))
    assert row["updatedAt"]["code"] == "2026-12-18"
    assert [f["at"] for f in _feeds(row, "code", "retro")] == ["2026-12-18"]


def test_a_package_whose_only_commit_is_the_root_commit_has_no_change_date(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The repository was reset to one orphan commit (2026-12-20): every undated file reads as touched that day, and
    every contract dated before it as behind the code. A root commit has no parent to change a file from, so it dates
    nothing: the code stage is undated and no contract is behind it."""
    pyproject = tmp_path / _PYPROJECT
    pyproject.parent.mkdir(parents=True)
    pyproject.write_text(_PYPROJECT_TEXT, encoding="utf-8")
    kit.build_store(
        tmp_path,
        [kit.Initiative("atlas", epics=[kit.Epic(1, "First", frontmatter={"created": "2026-11-01", "updated": "2026-11-01"})])],
    )
    _git(tmp_path, "init", "-q")
    _commit(tmp_path, "2026-12-20T01:00:00", "the whole tree, one snapshot")
    row = _rows(monkeypatch, tmp_path, dream_status="specified")["pyforge-atlas"]
    assert row["updatedAt"]["code"] == ""
    assert [f for f in row["staleBy"] if f["kind"] == "behind-code"] == []


def test_a_commit_after_the_root_commit_dates_the_package_again(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    pyproject = tmp_path / _PYPROJECT
    pyproject.parent.mkdir(parents=True)
    pyproject.write_text(_PYPROJECT_TEXT, encoding="utf-8")
    kit.build_store(
        tmp_path,
        [kit.Initiative("atlas", epics=[kit.Epic(1, "First", frontmatter={"created": "2026-11-01", "updated": "2026-11-01"})])],
    )
    _git(tmp_path, "init", "-q")
    _commit(tmp_path, "2026-12-20T01:00:00", "the whole tree, one snapshot")
    pyproject.write_text(_PYPROJECT_TEXT + 'pin = "psycopg<3.2.11"\n', encoding="utf-8")
    _commit(tmp_path, "2026-12-21T10:00:00", "a real edit")
    row = _rows(monkeypatch, tmp_path, dream_status="specified")["pyforge-atlas"]
    assert row["updatedAt"]["code"] == "2026-12-21"
    assert [f["stage"] for f in row["staleBy"] if f["kind"] == "behind-code"] != []
