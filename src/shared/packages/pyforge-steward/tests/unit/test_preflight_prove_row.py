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
from collections.abc import Callable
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


# ---------------------------------------------------------------------------------------------------------------------
# Story 157.1, commit A (spec-pyforge-steward CAP-186, amended 2026-11-30; row DW-steward-cursor-pilot-2026-11-30-1):
# a new test in a test file origin/main already has is proved, its origin-main half `absent` (rule 1), and a node under
# the repository's own `tests/` runs from the worktree root in pyforge-guild (rule 2). Each case reaches the change
# through `main([...])`, with the production runner and readiness, and asserts first that main did not crash (D49).
# ---------------------------------------------------------------------------------------------------------------------

_ROOT_TEST = "/".join(("tests", "scripts", "test_root_alpha.py"))
_EXIT_CRASH = 70
_HEADER = "Traceback (most recent call last):"
_GROUP_HEADER = "  + Exception Group Traceback (most recent call last):"


def _exception_line(stderr: str) -> str:
    """The line Python printed for the exception that ended ``main``, read after the last traceback header of either
    form (Story 157.1, rule 4): a note, a chained cause and a group's member are never read."""
    lines = stderr.splitlines()
    last: tuple[int, bool] | None = None
    for i, line in enumerate(lines):
        if line in (_HEADER, _GROUP_HEADER):
            last = (i, line == _GROUP_HEADER)
    if last is None:
        return "(no traceback)"
    start, group = last
    for line in lines[start + 1 :]:
        if group and line.startswith("  | ") and not line[4:5].isspace():
            return line[4:]
        if not group and line and not line[0].isspace():
            return line
    return "(no exception line)"


class _PixiStandIn:
    """The production runner's ``PosixProcess``: runs ``pixi run ... -e <env> python -m pytest <node> ...`` as this
    interpreter's pytest, in the cwd and with the environment the runner chose, and records the environment and
    whether the cwd is the worktree's root (it holds the worktree's ``.git`` file)."""

    calls: list[tuple[str, bool]] = []

    def run(self, argv: list[str], *, cwd: Path, timeout_s: float, env: dict[str, str]) -> subprocess.CompletedProcess:
        _PixiStandIn.calls.append((argv[argv.index("-e") + 1], (Path(cwd) / ".git").exists()))
        tail = argv[argv.index("python") + 1 :]
        return subprocess.run(
            [sys.executable, *tail, "-o", "addopts="], cwd=cwd, env=env, capture_output=True, text=True, check=False
        )


def _main_repo(tmp_path: Path) -> Path:
    """A repository whose fix commit adds a test to the existing ``tests/test_core.py`` (row ``DW-a-new``) and a node
    under the repository's own ``tests/`` (row ``DW-a-root``); both station environments read as materialized."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        _git(repo, "config", key, value)
    _git(repo, "config", "core.hooksPath", "/dev/null")
    for environment in ("pyforge-alpha", "pyforge-guild"):
        _write(repo, f".pixi/envs/{environment}/conda-meta/pixi", "")
    _write(repo, ".gitignore", ".pixi/\n")
    rows: dict[str, tuple[str, list[str]]] = {"DW-a-new": ("open", []), "DW-a-root": ("open", [])}
    _write(repo, f"{_PKG}/src/alpha/__init__.py", "")
    _write(repo, f"{_PKG}/src/alpha/core.py", _CORE.format(answer=1, helper="ok"))
    _write(repo, f"{_PKG}/tests/test_core.py", _TESTS)
    _write(repo, _LEDGER, _ledger(rows))
    _git(repo, "update-ref", "refs/remotes/origin/main", _commit(repo, "seed"))
    _git(repo, "checkout", "-q", "-b", "burn-down")

    fixed = "2026-12-01 — fixed: answer() is 2 (`src/shared/packages/pyforge-alpha/src/alpha/core.py:4`); "
    rows["DW-a-new"] = ("resolved", [fixed + "`tests/test_core.py::test_answer_is_two`"])
    rows["DW-a-root"] = ("resolved", [fixed + f"`{_ROOT_TEST}::test_root_answer`"])
    _write(repo, f"{_PKG}/src/alpha/core.py", _CORE.format(answer=2, helper="ok"))
    _write(repo, f"{_PKG}/tests/test_core.py", _TESTS + "\n\ndef test_answer_is_two():\n    assert answer() == 2\n")
    _write(repo, _ROOT_TEST, "from alpha.core import answer\n\n\ndef test_root_answer():\n    assert answer() == 2\n")
    _write(repo, _LEDGER, _ledger(rows))
    _commit(repo, "fix the answer, with a new test in an existing file and one under the root's tests/")
    return repo


def _prove_through_main(
    repo: Path, ident: str, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> dict:
    """``steward preflight prove-row <ident> --station alpha --json`` through ``main``, the production runner and
    readiness reading ``repo``; asserts first that main did not crash (``crash: <exception line>``, D49)."""
    from pyforge.steward import bootstrap
    from pyforge.steward.cli import main

    monkeypatch.setattr(bootstrap, "repo_root", lambda: repo)
    monkeypatch.setattr(prove_row, "PosixProcess", _PixiStandIn)
    _PixiStandIn.calls = []
    code = main(["preflight", "prove-row", ident, "--station", "alpha", "--json"])
    out, err = capsys.readouterr()
    assert code != _EXIT_CRASH, f"crash: {_exception_line(err)}"
    report = json.loads(out)
    report["main_exit"] = code
    return report


def test_prove_row_main_proves_a_new_test_in_a_test_file_origin_main_already_has(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _main_repo(tmp_path)
    before = _state(repo)

    report = _prove_through_main(repo, "DW-a-new", monkeypatch, capsys)

    assert report["main_exit"] == 0 and report["exit_code"] == 0, report
    assert report["halves"] == {"without-fix": "fails", "with-fix": "passes", "origin-main": "absent"}
    assert report["node"] == "tests/test_core.py::test_answer_is_two"
    assert report["environment"] == "pyforge-alpha"
    assert _PixiStandIn.calls and all(env == "pyforge-alpha" and not at_root for env, at_root in _PixiStandIn.calls)
    assert _state(repo) == before


def test_prove_row_main_judges_a_node_under_the_root_tests_in_pyforge_guild(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _main_repo(tmp_path)
    before = _state(repo)

    report = _prove_through_main(repo, "DW-a-root", monkeypatch, capsys)

    assert report["main_exit"] == 0 and report["exit_code"] == 0, report
    assert report["node"] == f"{_ROOT_TEST}::test_root_answer"
    assert report["environment"] == "pyforge-guild"
    assert report["halves"] == {"without-fix": "fails", "with-fix": "passes", "origin-main": "absent"}
    assert _PixiStandIn.calls and all(env == "pyforge-guild" and at_root for env, at_root in _PixiStandIn.calls)
    assert _state(repo) == before


# ---------------------------------------------------------------------------------------------------------------------
# Story 157.1, commit A's review follow-up (M1): regression cases for rules 1 and 2's edges, run in-process with a
# runner that, like the production one, runs a root node from the worktree's root. Not proof nodes.
# ---------------------------------------------------------------------------------------------------------------------


def _root_aware_runner(worktree: Path, environment: str, node: str) -> int:
    package = worktree / "src" / "shared" / "packages" / environment
    env = {key: value for key, value in os.environ.items() if key != "PYTEST_ADDOPTS"}
    env["PYTHONPATH"] = os.pathsep.join(str(p) for p in (worktree / "src" / "shared" / "packages").glob("*/src"))
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", node, "-q", "-p", "no:cacheprovider", "-o", "addopts="],
        cwd=package if package.is_dir() else worktree,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.returncode


def _edge_repo(
    tmp_path: Path, seed_tests: str, fixed_tests: str, root_seed: str | None, root_fixed: str | None
) -> Path:
    """origin/main seeds the station's tests (and a root test); the branch breaks the helper, then fixes the answer,
    writing the given tests, and resolves rows DW-a-param, DW-a-rootmain, DW-a-class and DW-a-rootready."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        _git(repo, "config", key, value)
    _git(repo, "config", "core.hooksPath", "/dev/null")
    names = ("param", "rootmain", "class", "rootready")
    rows: dict[str, tuple[str, list[str]]] = {f"DW-a-{n}": ("open", []) for n in names}
    _write(repo, f"{_PKG}/src/alpha/__init__.py", "")
    _write(repo, f"{_PKG}/src/alpha/core.py", _CORE.format(answer=1, helper="ok"))
    _write(repo, f"{_PKG}/tests/test_core.py", seed_tests)
    if root_seed is not None:
        _write(repo, _ROOT_TEST, root_seed)
    _write(repo, _LEDGER, _ledger(rows))
    _git(repo, "update-ref", "refs/remotes/origin/main", _commit(repo, "seed"))
    _git(repo, "checkout", "-q", "-b", "burn-down")
    _write(repo, f"{_PKG}/src/alpha/core.py", _CORE.format(answer=1, helper="broken"))
    _commit(repo, "break the helper")
    fixed = "2026-12-01 — fixed: answer() is 2 (`src/shared/packages/pyforge-alpha/src/alpha/core.py:4`); "
    rows["DW-a-param"] = ("resolved", [fixed + "`tests/test_core.py::test_param[2]`"])
    rows["DW-a-rootmain"] = ("resolved", [fixed + f"`{_ROOT_TEST}::test_root_mixed`"])
    rows["DW-a-class"] = ("resolved", [fixed + "`tests/test_core.py::TestNew::test_in_class`"])
    rows["DW-a-rootready"] = ("resolved", [fixed + f"`{_ROOT_TEST}::test_root_mixed`"])
    _write(repo, f"{_PKG}/src/alpha/core.py", _CORE.format(answer=2, helper="broken"))
    _write(repo, f"{_PKG}/tests/test_core.py", fixed_tests)
    if root_fixed is not None:
        _write(repo, _ROOT_TEST, root_fixed)
    _write(repo, _LEDGER, _ledger(rows))
    _commit(repo, "fix the answer")
    return repo


_PARAM_SEED = (
    "import pytest\nfrom alpha.core import answer\n\n\n"
    "@pytest.mark.parametrize('v', [1])\ndef test_param(v):\n    assert answer() >= v\n\n\n"
    "def test_in_class():\n    assert True\n"
)
_PARAM_FIXED = (
    "import pytest\nfrom alpha.core import answer\n\n\n"
    "@pytest.mark.parametrize('v', [1, 2])\ndef test_param(v):\n    assert answer() >= v\n\n\n"
    "def test_in_class():\n    assert True\n\n\n"
    "class TestNew:\n    def test_in_class(self):\n        assert answer() == 2\n"
)
_ROOT_MIXED = (
    "from alpha.core import answer, helper\n\n\ndef test_root_mixed():\n    assert helper() == 'ok' or answer() == 2\n"
)


def _edge_deps(repo: Path, tmp_path: Path, ready: Callable[[str], bool] = lambda _e: True) -> prove_row.ProveRowDeps:
    return prove_row.ProveRowDeps(
        root=repo, run_node=_root_aware_runner, env_ready=ready, scratch_parent=tmp_path / "scratch"
    )


def test_prove_row_runs_a_parametrized_node_on_origin_main_and_cannot_judge_an_id_it_lacks(tmp_path: Path) -> None:
    repo = _edge_repo(tmp_path, _PARAM_SEED, _PARAM_FIXED, None, None)

    report = prove_row.prove_row(_edge_deps(repo, tmp_path), "DW-a-param")

    assert report.exit_code == prove_row.EXIT_UNJUDGED, report
    assert "pytest exited 4" in report.message, report.message


def test_prove_row_runs_a_root_node_origin_main_defines_and_reds_it_when_it_passes_there(tmp_path: Path) -> None:
    repo = _edge_repo(tmp_path, _PARAM_SEED, _PARAM_FIXED, _ROOT_MIXED, _ROOT_MIXED)

    report = prove_row.prove_row(_edge_deps(repo, tmp_path), "DW-a-rootmain")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED, report
    assert report.failed_half == "origin-main" and report.environment == "pyforge-guild", report
    assert report.halves == {"without-fix": "fails", "with-fix": "passes", "origin-main": "passes"}


def test_prove_row_reads_a_class_node_absent_when_origin_main_lacks_its_class(tmp_path: Path) -> None:
    repo = _edge_repo(tmp_path, _PARAM_SEED, _PARAM_FIXED, None, None)

    report = prove_row.prove_row(_edge_deps(repo, tmp_path), "DW-a-class")

    assert report.exit_code == prove_row.EXIT_PROVED, report
    assert report.halves["origin-main"] == "absent"


def test_prove_row_cannot_judge_a_root_node_when_pyforge_guild_is_not_materialized(tmp_path: Path) -> None:
    repo = _edge_repo(tmp_path, _PARAM_SEED, _PARAM_FIXED, None, _ROOT_MIXED)

    report = prove_row.prove_row(_edge_deps(repo, tmp_path, lambda env: env != "pyforge-guild"), "DW-a-rootready")

    assert report.exit_code == prove_row.EXIT_UNJUDGED, report
    assert "pyforge-guild" in report.message and "cannot run here" in report.message, report.message
