"""steward Story 156.1 (spec-pyforge-steward CAP-186): ``steward preflight prove-row <DW-id>`` proves a fixed row's
test fails without its fix.

Every case drives a real git repository built under ``tmp_path`` with one station package, ``pyforge-alpha``, and a
tracked ledger. The station environment is replaced by a runner that runs this interpreter's pytest in the scratch
worktree, with that worktree's ``src`` first on ``PYTHONPATH``: the revert, the restore, the ``origin/main`` run and the
clean-up are the real ones. After every case the repository has no extra worktree, no new branch, and an unchanged
status and index.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from pyforge.steward import prove_row
from pyforge.steward.preflight_verify import PreflightDuty

_PKG = "/".join(("src", "shared", "packages", "pyforge-alpha"))
_LEDGER = "/".join(("_bmad-output", "projects", "pyforge-alpha", "planning-artifacts", "deferred-work-ledger.md"))


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def _write(repo: Path, rel: str, text: str) -> None:
    path = repo.joinpath(*rel.split("/"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _commit(repo: Path, message: str) -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "--allow-empty", "-m", message)
    return _git(repo, "rev-parse", "HEAD").strip()


_CORE = '''"""The alpha station's core."""


def answer():
    return {answer}


def helper():
    return "{helper}"
'''

_TESTS = """from alpha.core import answer, helper


def test_answer():
    assert answer() == 2


def test_vacuous():
    assert True


def test_mixed():
    assert helper() == "ok" or answer() == 2
"""


def _ledger(rows: dict[str, tuple[str, list[str]]]) -> str:
    out = ["# Deferred work", ""]
    for ident, (status, resolutions) in rows.items():
        out += [f"## {ident}: a finding", f"- location: `{_PKG}/src/alpha/core.py`", f"  status: {status}"]
        out += [f"  resolution: {text}" for text in resolutions]
        out.append("")
    return "\n".join(out)


def _repo(tmp_path: Path) -> tuple[Path, dict[str, str]]:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        _git(repo, "config", key, value)
    _git(repo, "config", "core.hooksPath", "/dev/null")
    rows: dict[str, tuple[str, list[str]]] = {
        f"DW-a-{n}": ("open", []) for n in ("good", "vacuous", "main", "nonode", "planning", "tested")
    }
    _write(repo, f"{_PKG}/src/alpha/__init__.py", "")
    _write(repo, f"{_PKG}/src/alpha/core.py", _CORE.format(answer=1, helper="ok"))
    _write(repo, f"{_PKG}/tests/test_core.py", _TESTS)
    _write(repo, _LEDGER, _ledger(rows))
    shas = {"base": _commit(repo, "seed")}
    _git(repo, "update-ref", "refs/remotes/origin/main", shas["base"])
    _git(repo, "checkout", "-q", "-b", "burn-down")

    # A later-breaking change first, so the fix's own revert fails test_mixed while origin/main passes it.
    _write(repo, f"{_PKG}/src/alpha/core.py", _CORE.format(answer=1, helper="broken"))
    shas["break"] = _commit(repo, "break the helper")

    fixed = "2026-11-30 — fixed: answer() is 2 (`src/shared/packages/pyforge-alpha/src/alpha/core.py:4`); "
    rows["DW-a-good"] = ("resolved", [fixed + "`tests/test_core.py::test_answer`"])
    rows["DW-a-vacuous"] = ("resolved", [fixed + "`tests/test_core.py::test_vacuous`"])
    rows["DW-a-main"] = ("resolved", [fixed + "`tests/test_core.py::test_mixed`"])
    rows["DW-a-nonode"] = ("resolved", ["2026-11-30 — fixed: answer() is 2 (`core.py:4`), and no test is named"])
    _write(repo, f"{_PKG}/src/alpha/core.py", _CORE.format(answer=2, helper="broken"))
    _write(repo, _LEDGER, _ledger(rows))
    shas["fix"] = _commit(repo, "fix the answer")

    rows["DW-a-planning"] = ("resolved", ["2026-11-30 — fixed: closed in the ledger only; `test_answer`"])
    _write(repo, _LEDGER, _ledger(rows))
    shas["planning"] = _commit(repo, "a planning-only closure")

    rows["DW-a-tested"] = ("resolved", [f"2026-11-30 — fixed: see {shas['fix']}; `tests/test_core.py::test_answer`"])
    _write(repo, _LEDGER, _ledger(rows))
    shas["recite"] = _commit(repo, "a line naming the fix commit")
    return repo, shas


def _fake_runner(worktree: Path, station: str, node: str) -> int:
    package = worktree / "src" / "shared" / "packages" / station
    env = {key: value for key, value in os.environ.items() if key != "PYTEST_ADDOPTS"}
    env["PYTHONPATH"] = str(package / "src")
    env["PYTHONDONTWRITEBYTECODE"] = "1"  # as the production runner: no .pyc outlives a revert
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", node, "-q", "-p", "no:cacheprovider", "-o", "addopts="],
        cwd=package,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.returncode


def _deps(repo: Path, tmp_path: Path, *, ready: bool = True) -> prove_row.ProveRowDeps:
    return prove_row.ProveRowDeps(
        root=repo,
        run_node=_fake_runner,
        env_ready=lambda _station: ready,
        scratch_parent=tmp_path / "scratch",
    )


def _state(repo: Path) -> tuple[str, str, str, bytes]:
    index = (repo / ".git" / "index").read_bytes()
    return (
        _git(repo, "worktree", "list", "--porcelain"),
        _git(repo, "branch", "--list", "--all"),
        _git(repo, "status", "--porcelain", "--untracked-files=all"),
        index,
    )


@pytest.fixture
def fixture_repo(tmp_path: Path):
    repo, shas = _repo(tmp_path)
    before = _state(repo)
    yield repo, shas, tmp_path
    assert _state(repo) == before, "prove-row left a worktree, a branch or a changed file behind"
    assert not any((tmp_path / "scratch").glob("*")), "prove-row left its scratch behind"


def test_prove_row_proves_a_test_that_fails_without_its_fix_and_passes_with_it(fixture_repo) -> None:
    repo, shas, tmp_path = fixture_repo

    report = prove_row.prove_row(_deps(repo, tmp_path), "DW-a-good")

    assert report.exit_code == prove_row.EXIT_PROVED, report
    assert report.commit == shas["fix"]
    assert report.node == "tests/test_core.py::test_answer"
    assert report.halves == {"without-fix": "fails", "with-fix": "passes", "origin-main": "fails"}


def test_prove_row_reds_a_test_that_passes_without_its_fix(fixture_repo) -> None:
    repo, _shas, tmp_path = fixture_repo

    report = prove_row.prove_row(_deps(repo, tmp_path), "DW-a-vacuous")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED
    assert report.failed_half == "without-fix"
    assert "DW-a-vacuous" in report.message and "without its fix" in report.message


def test_prove_row_reds_a_test_that_passes_on_origin_main(fixture_repo) -> None:
    repo, _shas, tmp_path = fixture_repo

    report = prove_row.prove_row(_deps(repo, tmp_path), "DW-a-main")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED
    assert report.failed_half == "origin-main"
    assert report.halves["without-fix"] == "fails" and report.halves["with-fix"] == "passes"


def test_prove_row_follows_a_line_that_names_the_fix_commit(fixture_repo) -> None:
    repo, shas, tmp_path = fixture_repo

    report = prove_row.prove_row(_deps(repo, tmp_path), "DW-a-tested")

    assert report.exit_code == prove_row.EXIT_PROVED, report
    assert report.commit == shas["fix"]


@pytest.mark.parametrize(
    ("ident", "why"),
    [
        ("DW-a-nonode", "names no test node"),
        ("DW-a-planning", "no resolving commit"),
        ("DW-a-nowhere", "no tracked ledger row"),
        ("DW-a-good", "cannot run"),
    ],
)
def test_prove_row_cannot_judge_a_row_it_has_no_way_to_prove(fixture_repo, ident: str, why: str) -> None:
    repo, _shas, tmp_path = fixture_repo

    report = prove_row.prove_row(_deps(repo, tmp_path, ready=ident != "DW-a-good"), ident)

    assert report.exit_code == prove_row.EXIT_UNJUDGED
    assert why in report.message, report.message


def test_prove_row_is_a_verb_of_the_preflight_duty_with_a_json_report(fixture_repo) -> None:
    repo, _shas, tmp_path = fixture_repo
    ns = argparse.Namespace(
        preflight_verb="prove-row", row="DW-a-good", json=True, _prove_row_deps=_deps(repo, tmp_path)
    )

    result = PreflightDuty().run(ns)

    assert result.ok is True
    payload = json.loads(result.summary)
    assert payload["row"] == "DW-a-good" and payload["exit_code"] == 0
    assert payload["halves"]["without-fix"] == "fails"


def test_prove_row_is_on_the_parser_without_moving_the_duty_count() -> None:
    from pyforge.steward.cli import build_parser

    ns = build_parser().parse_args(["preflight", "prove-row", "DW-a-good", "--json"])

    assert (ns.preflight_verb, ns.row, ns.json) == ("prove-row", "DW-a-good", True)


def test_prove_row_takes_the_station_when_a_row_id_repeats_across_ledgers(tmp_path: Path) -> None:
    repo, _shas = _repo(tmp_path)
    other = "/".join(("_bmad-output", "projects", "pyforge-beta", "planning-artifacts", "deferred-work-ledger.md"))
    _write(repo, other, "# Deferred work\n\n## DW-a-good: another station's row\n- status: open\n")
    _commit(repo, "another station's ledger repeats the id")
    before = _state(repo)

    taken = prove_row.prove_row(_deps(repo, tmp_path), "DW-a-good")  # the one row with a fixed line
    named = prove_row.prove_row(_deps(repo, tmp_path), "DW-a-good", station="beta")

    assert taken.exit_code == prove_row.EXIT_PROVED and taken.station == "pyforge-alpha", taken
    assert named.exit_code == prove_row.EXIT_UNJUDGED and "no `fixed` resolution line" in named.message
    assert _state(repo) == before
