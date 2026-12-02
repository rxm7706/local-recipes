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
from pathlib import Path, PurePosixPath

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
    junit = f"--junitxml={worktree / '.prove-row-junit.xml'}"
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", *node.split(), "-q", "-p", "no:cacheprovider", "-o", "addopts=", junit],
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
    junit = f"--junitxml={worktree / '.prove-row-junit.xml'}"
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", *node.split(), "-q", "-p", "no:cacheprovider", "-o", "addopts=", junit],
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


# ---------------------------------------------------------------------------------------------------------------------
# Story 157.1, rules 3 to 6, landed with Story 157.2 (spec-pyforge-steward CAP-186): the fix's own tree, a failure of
# the node read from its JUnit report, --per-hunk, and the preparatory commits. Each case drives a fixture repository
# with one station package; the classifier's own cases call its pure helpers in-process.
# ---------------------------------------------------------------------------------------------------------------------

_ALPHA = f"{_PKG}/src/alpha"
_PAD = "\n".join(f"# padding {n}" for n in range(9))


def _blocks(*blocks: str) -> str:
    """A module of blocks, each far enough from the next that `git diff`'s hunks never merge."""
    return '"""alpha.core."""\n\n' + f"\n\n{_PAD}\n\n".join(blocks) + "\n"


class _Fix:
    """A fixture repository for --per-hunk: ``origin/main`` at its seed, a branch on top, a ledger with open rows."""

    def __init__(self, tmp_path: Path, files: dict[str, str], rows: tuple[str, ...], location: str = "core.py") -> None:
        self.tmp_path = tmp_path
        self.path = tmp_path / "repo"
        self.path.mkdir()
        _git(self.path, "init", "-q", "--initial-branch=main")
        for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
            _git(self.path, "config", key, value)
        _git(self.path, "config", "core.hooksPath", "/dev/null")
        self.rows: dict[str, list[str]] = {ident: [] for ident in rows}
        self.status: dict[str, str] = {ident: "open" for ident in rows}
        self.location = location
        _write(self.path, f"{_ALPHA}/__init__.py", "")
        self.put(files)
        self.base = self.commit("seed")
        _git(self.path, "update-ref", "refs/remotes/origin/main", self.base)
        _git(self.path, "checkout", "-q", "-b", "burn-down")

    def put(self, files: dict[str, str | None]) -> None:
        for rel, text in files.items():
            path = self.path.joinpath(*rel.split("/"))
            if text is None:
                path.unlink()
            else:
                _write(self.path, rel, text)

    def ledger(self) -> str:
        out = ["# Deferred work", ""]
        for ident, lines in self.rows.items():
            out += [
                f"## {ident}: a finding",
                f"- location: `{_ALPHA}/{self.location}`",
                f"  status: {self.status[ident]}",
            ]
            out += [f"  resolution: {line}" for line in lines]
            out.append("")
        return "\n".join(out)

    def commit(self, message: str) -> str:
        _write(self.path, _LEDGER, self.ledger())
        return _commit(self.path, message)

    def close(self, ident: str, *nodes: str) -> None:
        self.status[ident] = "resolved"
        named = "; ".join(f"`tests/test_core.py::{node}`" for node in nodes)
        self.rows[ident].append(f"2026-12-01 — fixed: `{_ALPHA}/core.py:3`; {named}")

    def prove(self, ident: str, *, per_hunk: bool = True) -> prove_row.Report:
        deps = prove_row.ProveRowDeps(
            root=self.path, run_node=_fake_runner, env_ready=lambda _e: True, scratch_parent=self.tmp_path / "scratch"
        )
        return prove_row.prove_row(deps, ident, per_hunk=per_hunk)


def _hunk_verdicts(report: prove_row.Report) -> list[tuple[str, str, str | None]]:
    return [(PurePosixPath(str(h["file"])).name, str(h["verdict"]), h.get("why")) for h in report.hunks]  # type: ignore[misc]


_CORE_BASE = _blocks("def answer():\n    return 1", "def other():\n    return 'o'", "UNUSED = 1")
_TEST_ANSWER = "from alpha import core\n\n\ndef test_answer():\n    assert core.answer() == 2\n"


def test_per_hunk_reads_a_pure_add_another_hunk_calls_as_a_covered_name_error(tmp_path: Path) -> None:
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-h-1",))
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return helper()", "def other():\n    return 'o'",
                                         "UNUSED = 1", "def helper():\n    return 2")})  # fmt: skip
    fix.close("DW-h-1", "test_answer")
    fix.commit("fix through a new helper")

    report = fix.prove("DW-h-1")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    verdicts = _hunk_verdicts(report)
    assert ("core.py", "pinned", None) in verdicts
    assert ("core.py", "not-judged", "name-error") in verdicts
    named = [h for h in report.hunks if h["why"] == "name-error"][0]
    pinned = [h for h in report.hunks if h["verdict"] == "pinned"][0]
    assert named["used_by"] == [{"commit": pinned["commit"], "file": pinned["file"], "header": pinned["header"]}]
    assert report.fix_commits == [report.commit] and report.not_judged == 1


def test_per_hunk_reds_a_hunk_no_node_pins_and_names_it(tmp_path: Path) -> None:
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-h-2",))
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'changed'",
                                         "UNUSED = 1")})  # fmt: skip
    fix.close("DW-h-2", "test_answer")
    fix.commit("fix, with a second change no test pins")

    report = fix.prove("DW-h-2")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED and report.failed_half == "hunk", report.message
    unpinned = [h for h in report.hunks if h["verdict"] == "unpinned"]
    assert len(unpinned) == 1 and unpinned[0]["why"] == "every node passes"
    assert str(unpinned[0]["header"]) in report.message


def test_per_hunk_reds_a_hunk_that_adds_a_name_and_changes_another_line(tmp_path: Path) -> None:
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-h-3",))
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return helper()", "def other():\n    return 'o'",
                                         "UNUSED = 3\n\n\ndef helper():\n    return 2")})  # fmt: skip
    fix.close("DW-h-3", "test_answer")
    fix.commit("fix, its helper beside an unrelated change")

    report = fix.prove("DW-h-3")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED, report.message
    assert ("core.py", "unpinned", "unjudged on a hunk that is not a pure add") in _hunk_verdicts(report)


def test_per_hunk_reads_a_pure_add_only_a_test_uses_as_uncovered(tmp_path: Path) -> None:
    tests = _TEST_ANSWER + "\n\ndef test_extra():\n    assert core.extra() == 3\n"
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-h-4",))
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1",
                                         "def extra():\n    return 3"), f"{_PKG}/tests/test_core.py": tests})  # fmt: skip
    fix.close("DW-h-4", "test_answer", "test_extra")
    fix.commit("fix, with a helper only a test reaches")

    report = fix.prove("DW-h-4")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED, report.message
    assert ("core.py", "unpinned", "name-error, uncovered") in _hunk_verdicts(report)
    extra = [h for h in report.hunks if h["why"] == "name-error, uncovered"][0]
    results = {r["node"]: r["result"] for r in extra["results"]}  # type: ignore[union-attr]
    assert results == {"tests/test_core.py::test_answer": "passes", "tests/test_core.py::test_extra": "unjudged"}


def test_per_hunk_lists_an_inert_and_a_not_python_hunk(tmp_path: Path) -> None:
    core = _blocks("def answer():\n    return 1", "# a comment", "UNUSED = 1")
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": core, f"{_PKG}/tests/test_core.py": _TEST_ANSWER,
                          f"{_PKG}/README.md": "alpha\n"}, ("DW-h-5",))  # fmt: skip
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "# a comment, reworded", "UNUSED = 1"),
             f"{_PKG}/README.md": "alpha, fixed\n"})  # fmt: skip
    fix.close("DW-h-5", "test_answer")
    fix.commit("fix, with a comment and a readme")

    report = fix.prove("DW-h-5")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    verdicts = _hunk_verdicts(report)
    assert ("core.py", "inert", "inert") in verdicts and ("README.md", "not-judged", "not-python") in verdicts
    assert report.not_judged == 1


def test_per_hunk_never_lets_another_rows_node_pin_this_rows_hunk(tmp_path: Path) -> None:
    tests = _TEST_ANSWER + "\n\ndef test_other():\n    assert core.other() == 'p'\n"
    fix = _Fix(
        tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-h-6", "DW-h-7")
    )
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'p'", "UNUSED = 1"),
             f"{_PKG}/tests/test_core.py": tests})  # fmt: skip
    fix.close("DW-h-6", "test_answer")
    fix.close("DW-h-7", "test_other")
    fix.commit("one commit fixes two rows")

    report = fix.prove("DW-h-6")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED, report.message
    assert [v for _f, v, _w in _hunk_verdicts(report)].count("unpinned") == 1


def test_a_fix_of_two_commits_is_judged_as_one_at_the_last_ones_tree(tmp_path: Path) -> None:
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-h-8",))
    fix.put(
        {f"{_ALPHA}/core.py": _blocks("def answer():\n    return 1 + 0", "def other():\n    return 'o'", "UNUSED = 1")}
    )
    fix.close("DW-h-8", "test_answer")
    first = fix.commit("a first attempt")
    fix.put(
        {f"{_ALPHA}/core.py": _blocks("def answer():\n    return 1 + 1", "def other():\n    return 'o'", "UNUSED = 1")}
    )
    fix.close("DW-h-8", "test_answer")
    fix.rows["DW-h-8"][-1] += " (the review's follow-up)"
    second = fix.commit("the review's follow-up rewrites the same line")

    report = fix.prove("DW-h-8")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert report.fix_commits == [first, second] and report.commit == second
    assert [v for _f, v, _w in _hunk_verdicts(report)] == ["pinned"]
    assert report.hunks[0]["commit"] == second


def test_a_test_only_follow_up_that_re_cites_the_row_joins_its_fix(tmp_path: Path) -> None:
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": "def test_nothing():\n    pass\n"},
               ("DW-h-9",))  # fmt: skip
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1")})
    fix.close("DW-h-9", "test_nothing")
    code = fix.commit("fix, with a vacuous test")
    fix.put(
        {
            f"{_PKG}/tests/test_core.py": "def test_nothing():\n    pass\n\n\n"
            + _TEST_ANSWER.replace("from alpha", "from alpha", 1)
        }
    )
    fix.close("DW-h-9", "test_answer")
    follow = fix.commit("a test-only follow-up names a node of its own")

    report = fix.prove("DW-h-9")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert report.fix_commits == [code, follow] and report.commit == code
    assert report.node == "tests/test_core.py::test_answer" and report.halves["origin-main"] == "absent"


def test_a_later_commit_that_rewrites_the_fixs_context_never_stops_the_proof(tmp_path: Path) -> None:
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-h-10",))
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1")})
    fix.close("DW-h-10", "test_answer")
    fix.commit("fix")
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    # reworded around the fix\n    return 2", "def other():\n    return 'o'",
                                         "UNUSED = 1")})  # fmt: skip
    fix.commit("a later rewrite of the fix's context")

    report = fix.prove("DW-h-10", per_hunk=False)

    assert report.exit_code == prove_row.EXIT_PROVED, report.message


def test_a_node_head_no_longer_has_cannot_be_judged(tmp_path: Path) -> None:
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-h-11",))
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1")})
    fix.close("DW-h-11", "test_answer")
    fix.commit("fix")
    fix.put({f"{_PKG}/tests/test_core.py": "def test_renamed():\n    pass\n"})
    fix.commit("the test goes")

    report = fix.prove("DW-h-11", per_hunk=False)

    assert report.exit_code == prove_row.EXIT_UNJUDGED and "HEAD no longer has" in report.message


@pytest.mark.parametrize(
    ("test_body", "unjudged"),
    [
        pytest.param(
            "def test_answer():\n    assert core.helper() == 2\n", True, id="attribute-error-on-a-removed-name"
        ),
        pytest.param(
            "def test_answer():\n    assert core.absent_always() == 2\n",
            False,
            id="attribute-error-on-a-name-never-there",
        ),
        pytest.param(
            "from alpha.core import helper\n\n\ndef test_answer():\n    assert helper() == 2\n",
            True,
            id="collection-error",
        ),
        pytest.param(
            "def test_answer():\n    assert core.answer() == 2, \"saw NameError: name 'helper' is not defined\"\n",
            False,
            id="an-assertion-quoting-a-name-error",
        ),
        pytest.param(
            "import pytest\n\n\n@pytest.fixture\ndef ready():\n    return core.helper()\n\n\ndef test_answer(ready):\n    assert ready == 2\n",
            True,
            id="setup-error-on-a-removed-name",
        ),
        pytest.param(
            "import traceback\n\n\ndef test_answer():\n    try:\n        core.helper()\n"
            "    except Exception as exc:\n        raise AssertionError('crash: ' + traceback.format_exception_only(exc)[0].strip())\n"
            "    assert core.answer() == 2\n",
            True,
            id="a-crash-on-a-removed-name",
        ),
    ],
)
def test_without_its_fix_a_node_is_unjudged_only_on_a_name_the_reversal_removes(
    tmp_path: Path, test_body: str, unjudged: bool
) -> None:
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": "def test_answer():\n    pass\n"},
               ("DW-h-12",))  # fmt: skip
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return helper()", "def other():\n    return 'o'", "UNUSED = 1",
                                         "def helper():\n    return 2"),
             f"{_PKG}/tests/test_core.py": "from alpha import core\n\n\n" + test_body})  # fmt: skip
    fix.close("DW-h-12", "test_answer")
    fix.commit("fix")

    report = fix.prove("DW-h-12", per_hunk=False)

    if unjudged:
        assert report.exit_code == prove_row.EXIT_UNJUDGED and "only errors on the missing name" in report.message, (
            report
        )
    else:
        assert report.exit_code in (prove_row.EXIT_PROVED, prove_row.EXIT_NOT_PROVED), report
        assert report.halves["without-fix"] == "fails", report


def test_the_exception_line_of_each_junit_shape(tmp_path: Path) -> None:
    junit = tmp_path / "j.xml"
    junit.write_text(
        "<testsuites><testsuite>"
        '<testcase classname="tests.test_core" name="test_a"><failure message="AssertionError: crash: NameError: name '
        '&apos;x&apos; is not defined&#10;assert False">t</failure></testcase>'
        '<testcase classname="tests.test_core" name="test_b"><error message="failed on setup with &quot;TypeError: '
        'bad&quot;">t</error></testcase>'
        '<testcase classname="" name="tests.test_mod"><error message="collection failure">'
        "E   first\nE   ImportError: cannot import name 'y' from 'alpha.core'\n</error></testcase>"
        "</testsuite></testsuites>",
        encoding="utf-8",
    )

    results = prove_row._junit_results(
        junit, ["tests/test_core.py::test_a", "tests/test_core.py::test_b", "tests/test_mod.py::test_c"]
    )

    assert results == {
        "tests/test_core.py::test_a": ("fails", "AssertionError: crash: NameError: name 'x' is not defined"),
        "tests/test_core.py::test_b": ("fails", "TypeError: bad"),
        "tests/test_mod.py::test_c": ("fails", "ImportError: cannot import name 'y' from 'alpha.core'"),
    }
    deleted = ({"x", "y"}, set(), set())
    assert prove_row._missing_name("AssertionError: crash: NameError: name 'x' is not defined", deleted) == "x"
    assert prove_row._missing_name("ImportError: cannot import name 'y' from 'alpha.core'", deleted) == "y"
    assert prove_row._missing_name("AssertionError: saw NameError: name 'x' is not defined", deleted) is None
    assert prove_row._missing_name("NameError: name 'z' is not defined", deleted) is None
    assert (
        prove_row._missing_name("ModuleNotFoundError: No module named 'alpha.new.sub'", (set(), set(), {"alpha.new"}))
        == "alpha.new.sub"
    )


@pytest.mark.parametrize(
    ("before", "after", "pure"),
    [
        pytest.param("X = 1\n", "X = 1\n\n\ndef helper():\n    return 2\n", True, id="a-def"),
        pytest.param("X = 1\n", "X = 1\nLIMIT = frozenset({1, 2})\n", True, id="a-constant-of-literals"),
        pytest.param("import os\n", "import os, re\n", True, id="an-import-name"),
        pytest.param(
            "from re import compile\n", "from re import compile, escape\n", True, id="a-name-added-to-an-import"
        ),
        pytest.param("class C:\n    a = 1\n", "class C:\n    a = 1\n    b = 2\n", True, id="a-class-member"),
        pytest.param(
            "def gather():\n    return 1\n",
            "def gather():\n    return 1\n\n\ndef gather():\n    return 2\n",
            False,
            id="a-second-def",
        ),
        pytest.param("X = 1\n", "X = 1\n\n\ndef open():\n    return 1\n", False, id="a-def-shadowing-a-builtin"),
        pytest.param("import os\n", "import os\nfrom re import sub as os\n", False, id="an-import-shadowing-a-name"),
        pytest.param(
            "X = 1\n",
            "import functools\nX = 1\n\n\n@functools.cache\ndef helper():\n    return 2\n",
            False,
            id="a-decorated-def",
        ),
        pytest.param("R = {}\n", "R = {}\nY = R.setdefault('k', 1)\n", False, id="a-call-in-a-value"),
        pytest.param(
            "R = {}\n", "R = {}\n\n\ndef f(x=R.setdefault('k', 1)):\n    return x\n", False, id="a-call-in-a-default"
        ),
        pytest.param(
            "X = 1\n",
            "X = 1\n\n\nclass M(type):\n    pass\n\n\nclass K(metaclass=M):\n    pass\n",
            False,
            id="a-class-keyword",
        ),
        pytest.param("X = 1\n", "X = 1\n\n\nclass K:\n    print('built')\n", False, id="a-bare-call-in-a-class-body"),
        pytest.param(
            "from typing import NamedTuple\n",
            "from typing import NamedTuple\n\n\nclass P(NamedTuple):\n    x: int\n",
            False,
            id="a-named-tuple",
        ),
        pytest.param("X = 1\n", "from __future__ import annotations\nX = 1\n", False, id="a-future-import"),
        pytest.param(
            "X = 1\n",
            "X = 1\n\n\nclass P:\n    @property\n    def size(self):\n        return 1\n",
            True,
            id="a-property-in-an-added-class",
        ),
        pytest.param(
            "class B:\n    def run(self):\n        return 1\n\n\nclass C(B):\n    pass\n",
            "class B:\n    def run(self):\n        return 1\n\n\nclass C(B):\n    def run(self):\n        return 2\n",
            False,
            id="an-override-of-a-repository-base",
        ),
        pytest.param(
            "class C:\n    pass\n",
            "class C:\n    def __str__(self):\n        return 'c'\n",
            False,
            id="an-override-of-object",
        ),
        pytest.param(
            "import functools\n\n\n@functools.total_ordering\nclass C:\n    def __lt__(self, o):\n        return True\n",
            "import functools\n\n\n@functools.total_ordering\nclass C:\n    def __lt__(self, o):\n        return True\n\n    def size(self):\n        return 1\n",
            False,
            id="a-member-of-a-decorated-class",
        ),
        pytest.param(
            "from collections import UserDict\n\n\nclass C(UserDict):\n    pass\n",
            "from collections import UserDict\n\n\nclass C(UserDict):\n    def size(self):\n        return 1\n",
            False,
            id="a-member-on-an-outside-base",
        ),
        pytest.param(
            "from collections import UserDict\n",
            "from collections import UserDict\n\n\nclass C(UserDict):\n    pass\n",
            False,
            id="a-class-on-an-outside-base",
        ),
        pytest.param(
            "from enum import StrEnum\n\n\nclass S(StrEnum):\n    A = 'a'\n",
            "from enum import StrEnum\n\n\nclass S(StrEnum):\n    A = 'a'\n    B = 'b'\n",
            True,
            id="an-enum-member",
        ),
        pytest.param(
            "from enum import StrEnum\n\n\nclass S(StrEnum):\n    A = 'a'\n",
            "from enum import StrEnum\n\n\nclass S(StrEnum):\n    A = 'a'\n\n    @classmethod\n    def _missing_(cls, value):\n        return None\n",
            False,
            id="a-missing-hook-on-an-enum",
        ),
        pytest.param(
            "import abc\n",
            "import abc\n\n\nclass A(abc.ABC):\n    @abc.abstractmethod\n    def run(self):\n        ...\n",
            True,
            id="an-abstract-method-of-an-added-class",
        ),
    ],
)
def test_a_pure_add_binds_only_unbound_names_and_runs_nothing_at_load(before: str, after: str, pure: bool) -> None:
    result = prove_row._pure_add(after, before, "alpha.core", lambda _path: None, {})

    assert (result is not None) is pure, result


def test_a_use_is_bound_to_the_names_binding() -> None:
    def hunk(text: str) -> prove_row._Hunk:
        found = prove_row._Hunk("c", f"{_ALPHA}/user.py", "@@ -1 +1 @@", [], 1, len(text.splitlines()))
        found.added = set(range(1, len(text.splitlines()) + 1))
        return found

    target = "alpha.core"
    cases = {
        "from alpha.core import helper\nX = helper()\n": True,
        "from alpha import core\nX = core.helper()\n": True,
        "def f():\n    from . import core\n    return core.helper()\n": True,
        "def f(lane):\n    return lane.helper\n": False,
        "def f(core):\n    return core.helper()\n": False,
    }
    for text, used in cases.items():
        tree = prove_row._parse(text)
        assert prove_row._uses(hunk(text), tree, "alpha.user", target, {"helper"}, set()) is used, text


def test_preparatory_commits_are_judged_pure_adds_prepared_wiring_unpinned(tmp_path: Path) -> None:
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE + "REGISTRY = {}\n", f"{_PKG}/tests/test_core.py": _TEST_ANSWER},
               ("DW-p-1",))  # fmt: skip
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 1", "def other():\n    return 'o'", "UNUSED = 1",
                                         "def helper():\n    return 2") + "REGISTRY = {}\n"})  # fmt: skip
    fix.commit("prepare: a helper")
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return helper()", "def other():\n    return 'o'",
                                         "UNUSED = 1", "def helper():\n    return 2") + "REGISTRY = {}\n"})  # fmt: skip
    fix.close("DW-p-1", "test_answer")
    fix.commit("fix through the prepared helper")

    report = fix.prove("DW-p-1")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert ("core.py", "prepared", "prepared") in _hunk_verdicts(report)
    assert len(report.window["commits"]) == 1  # type: ignore[arg-type]


def test_a_preparatory_registry_row_is_unpinned(tmp_path: Path) -> None:
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE + "REGISTRY = {}\n", f"{_PKG}/tests/test_core.py": _TEST_ANSWER},
               ("DW-p-2",))  # fmt: skip
    fix.put({f"{_ALPHA}/core.py": _CORE_BASE + "REGISTRY = {}\nREGISTRY['answer'] = 2\n"})
    fix.commit("prepare: a registry row")
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1")
             + "REGISTRY = {}\nREGISTRY['answer'] = 2\n"})  # fmt: skip
    fix.close("DW-p-2", "test_answer")
    fix.commit("fix")

    report = fix.prove("DW-p-2")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED, report.message
    assert ("core.py", "unpinned", "preparatory, not a pure add") in _hunk_verdicts(report)


def test_a_commit_between_the_fix_and_its_test_only_follow_up_is_in_the_window(tmp_path: Path) -> None:
    tests = "from alpha import core\n\n\ndef test_answer():\n    assert core.answer() == 2\n"
    seed = _blocks(
        "def answer():\n    return 1", "def other():\n    return 'o'", "UNUSED = 1", "def value():\n    return 1"
    )
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": seed, f"{_PKG}/tests/test_core.py": "def test_nothing():\n    pass\n"},
               ("DW-p-3",))  # fmt: skip
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return value()", "def other():\n    return 'o'", "UNUSED = 1",
                                         "def value():\n    return 1")})  # fmt: skip
    fix.close("DW-p-3", "test_nothing")
    fix.commit("the fix's call site")
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return value()", "def other():\n    return 'o'", "UNUSED = 1",
                                         "def value():\n    return 2")})  # fmt: skip
    between = fix.commit("the behaviour, outside the fix")
    fix.put({f"{_PKG}/tests/test_core.py": tests})
    fix.close("DW-p-3", "test_answer")
    fix.commit("a test-only follow-up re-cites the row")

    report = fix.prove("DW-p-3")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED, report.message
    assert report.window["commits"] == [between]
    assert ("core.py", "unpinned", "preparatory, not a pure add") in _hunk_verdicts(report)


def test_prove_rows_main_judges_the_branch_hunk_by_hunk_and_writes_its_report(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    from pyforge.steward import bootstrap
    from pyforge.steward.cli import main

    fix = _Fix(
        tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-m-1", "DW-m-2")
    )
    for environment in ("pyforge-alpha", "pyforge-guild"):
        _write(fix.path, f".pixi/envs/{environment}/conda-meta/pixi", "")
    _write(fix.path, ".gitignore", ".pixi/\n.steward/\n")
    fix.commit("ignore the environments")
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return helper()", "def other():\n    return 'o'",
                                         "UNUSED = 1", "def helper():\n    return 2")})  # fmt: skip
    fix.close("DW-m-1", "test_answer")
    fix.commit("fix through a new helper")
    monkeypatch.setattr(bootstrap, "repo_root", lambda: fix.path)
    monkeypatch.setattr(prove_row, "PosixProcess", _PixiStandIn)
    monkeypatch.setenv("PYFORGE_PREFLIGHT_RUN_ID", "run-157-2")

    code = main(["preflight", "prove-rows", "--per-hunk", "--json"])
    out, err = capsys.readouterr()

    assert code != _EXIT_CRASH, f"crash: {_exception_line(err)}"
    assert code == 0, out
    report = json.loads(out)
    assert [row["row"] for row in report["rows"]] == ["DW-m-1"] and report["exit_code"] == 0
    hunks = report["rows"][0]["hunks"]
    assert {h["verdict"] for h in hunks} == {"pinned", "not-judged"} and report["not_judged"] == 1
    saved = json.loads((fix.path / ".steward" / "preflight" / "prove-rows" / "run-157-2.json").read_text())
    assert saved["rows"][0]["row"] == "DW-m-1"
    text_code = main(["preflight", "prove-rows", "--per-hunk"])
    text, _err = capsys.readouterr()
    assert text_code == 0 and "not-judged: src/shared/packages/pyforge-alpha/src/alpha/core.py" in text, text
    one = main(["preflight", "prove-row", "DW-m-1", "--station", "alpha", "--per-hunk"])
    text, err = capsys.readouterr()
    assert one != _EXIT_CRASH, f"crash: {_exception_line(err)}"
    assert one == 0 and "not-judged: src/shared/packages/pyforge-alpha/src/alpha/core.py" in text, text


def test_prove_rows_main_reds_an_unpinned_hunk_and_cannot_judge_without_origin_main(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    from pyforge.steward import bootstrap
    from pyforge.steward.cli import main

    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-m-3",))
    for environment in ("pyforge-alpha", "pyforge-guild"):
        _write(fix.path, f".pixi/envs/{environment}/conda-meta/pixi", "")
    _write(fix.path, ".gitignore", ".pixi/\n.steward/\n")
    fix.commit("ignore the environments")
    fix.put(
        {
            f"{_ALPHA}/core.py": _blocks(
                "def answer():\n    return 2", "def other():\n    return 'changed'", "UNUSED = 1"
            )
        }
    )
    fix.close("DW-m-3", "test_answer")
    fix.commit("fix, with a hunk no test pins")
    monkeypatch.setattr(bootstrap, "repo_root", lambda: fix.path)
    monkeypatch.setattr(prove_row, "PosixProcess", _PixiStandIn)
    monkeypatch.delenv("PYFORGE_PREFLIGHT_RUN_ID", raising=False)

    red = main(["preflight", "prove-rows", "--per-hunk", "--json"])
    out, err = capsys.readouterr()
    assert red != _EXIT_CRASH, f"crash: {_exception_line(err)}"
    assert red == 1 and json.loads(out)["rows"][0]["failed_half"] == "hunk", out
    whole = main(["preflight", "prove-row", "DW-m-3", "--station", "alpha", "--json"])
    out, err = capsys.readouterr()
    assert whole != _EXIT_CRASH, f"crash: {_exception_line(err)}"
    assert whole == 0 and json.loads(out)["per_hunk"] is False, out
    _git(fix.path, "update-ref", "-d", "refs/remotes/origin/main")
    none = main(["preflight", "prove-rows", "--json"])
    out, err = capsys.readouterr()
    assert none != _EXIT_CRASH, f"crash: {_exception_line(err)}"
    assert none == 2 and "origin/main" in json.loads(out)["message"], out
    single = main(["preflight", "prove-row", "DW-m-3", "--station", "alpha", "--json"])
    out, err = capsys.readouterr()
    assert single != _EXIT_CRASH, f"crash: {_exception_line(err)}"
    assert single == 2 and "does not resolve" in json.loads(out)["message"], out


def test_a_node_is_resolved_in_the_fix_commits_tree(tmp_path: Path) -> None:
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": "def test_nothing():\n    pass\n"},
               ("DW-r-1", "DW-r-2"))  # fmt: skip
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1"),
             f"{_PKG}/tests/test_core.py": _TEST_ANSWER,
             f"{_PKG}/tests/test_again.py": "def test_other():\n    pass\n"})  # fmt: skip
    fix.status["DW-r-1"] = "resolved"
    fix.rows["DW-r-1"].append(f"2026-12-01 — fixed: `{_ALPHA}/core.py:3`; `test_answer`")
    fix.status["DW-r-2"] = "resolved"
    fix.rows["DW-r-2"].append(f"2026-12-01 — fixed: `{_ALPHA}/core.py:3`; `{_ROOT_TEST}::test_root_answer`")
    fix.commit("fix; one row names a bare test, one a root test that does not exist yet")
    # After the fix: a second file defines the bare name, and the root test arrives.
    fix.put({f"{_PKG}/tests/test_again.py": "def test_other():\n    pass\n\n\n" + _TEST_ANSWER,
             _ROOT_TEST: "from alpha.core import answer\n\n\ndef test_root_answer():\n    assert answer() == 2\n"})  # fmt: skip
    fix.commit("later tests")

    bare = fix.prove("DW-r-1", per_hunk=False)
    root = fix.prove("DW-r-2", per_hunk=False)

    assert bare.exit_code == prove_row.EXIT_PROVED, bare.message
    assert root.exit_code == prove_row.EXIT_UNJUDGED and "is not one of" in root.message, root.message
