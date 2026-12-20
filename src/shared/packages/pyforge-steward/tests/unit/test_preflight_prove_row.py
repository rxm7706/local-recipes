"""steward Story 156.1 (STEWRD-CAP-186): ``steward preflight prove-row <DW-id>`` proves a fixed row's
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
# Story 165.5: a station's deferred-work ledger sits in its initiative of the program store.
_LEDGER = "/".join(
    ("_bmad-output", "program-pyforge", "tickets", "initiative-pyforge-alpha", "deferred-work-ledger.md")
)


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
    other = "/".join(
        ("_bmad-output", "program-pyforge", "tickets", "initiative-pyforge-beta", "deferred-work-ledger.md")
    )
    _write(repo, other, "# Deferred work\n\n## DW-a-good: another station's row\n- status: open\n")
    _commit(repo, "another station's ledger repeats the id")
    before = _state(repo)

    taken = prove_row.prove_row(_deps(repo, tmp_path), "DW-a-good")  # the one row with a fixed line
    named = prove_row.prove_row(_deps(repo, tmp_path), "DW-a-good", station="beta")

    assert taken.exit_code == prove_row.EXIT_PROVED and taken.station == "pyforge-alpha", taken
    assert named.exit_code == prove_row.EXIT_UNJUDGED and "no `fixed` resolution line" in named.message
    assert _state(repo) == before


# ---------------------------------------------------------------------------------------------------------------------
# Story 157.1, commit A (STEWRD-CAP-186, amended 2026-11-30; row DW-steward-cursor-pilot-2026-11-30-1):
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
# Story 157.1, rules 3 to 6, landed with Story 157.2 (STEWRD-CAP-186): the fix's own tree, a failure of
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

    def prove(
        self,
        ident: str,
        *,
        per_hunk: bool = True,
        runner: Callable[[Path, str, str], int] = _fake_runner,
        ready: Callable[[str], bool] = lambda _e: True,
    ) -> prove_row.Report:
        deps = prove_row.ProveRowDeps(
            root=self.path, run_node=runner, env_ready=ready, scratch_parent=self.tmp_path / "scratch"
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


# ---------------------------------------------------------------------------------------------------------------------
# Story 157.2's review follow-up (review-157-2: H1, H3, H4, M1, M3), re-citing row DW-steward-cursor-pilot-2026-11-30-2.
# ---------------------------------------------------------------------------------------------------------------------


def test_a_parametrized_function_named_without_an_id_fails_when_any_of_its_cases_fails(tmp_path: Path) -> None:
    """H1: a node that names a parametrized function without an ``[id]`` reads every case of it -- it fails when any
    case fails and passes when all pass -- as doctor's citation check accepts it."""
    tests = (
        "import pytest\n\nfrom alpha import core\n\n\n"
        "@pytest.mark.parametrize('floor', [1, 2])\ndef test_param(floor):\n    assert core.answer() >= floor\n"
    )
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": tests}, ("DW-x-1",))
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1")})
    fix.close("DW-x-1", "test_param")
    fix.commit("fix the answer; the row names a parametrized function")

    report = fix.prove("DW-x-1")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert report.halves == {"without-fix": "fails", "with-fix": "passes", "origin-main": "fails"}, report
    assert [v for _f, v, _w in _hunk_verdicts(report)] == ["pinned"], report.hunks


def test_with_every_node_run_a_node_that_fails_with_the_fix_is_not_proved(tmp_path: Path) -> None:
    """H3: under ``--per-hunk`` the with-fix half runs every node; one that does not pass at the fixed tree is exit 1
    (``with-fix``), named, so it can never pin a hunk."""
    tests = _TEST_ANSWER + "\n\ndef test_broken():\n    assert False\n"
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": tests}, ("DW-x-2",))
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'changed'",
                                         "UNUSED = 1")})  # fmt: skip
    fix.close("DW-x-2", "test_answer", "test_broken")
    fix.commit("fix, with a second change only a broken node would pin")

    report = fix.prove("DW-x-2")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED and report.failed_half == "with-fix", report.message
    assert "tests/test_core.py::test_broken" in report.message and report.hunks == [], report.message
    whole = fix.prove("DW-x-2", per_hunk=False)
    assert whole.exit_code == prove_row.EXIT_PROVED, whole.message


def test_a_row_whose_nodes_span_two_environments_runs_each_node_in_its_own(tmp_path: Path) -> None:
    """M3: a row naming a station node and a node under the root's ``tests/`` runs each group in its environment and
    working directory (rule 2, per node), and each environment must be able to run."""
    root = "from alpha.core import answer\n\n\ndef test_root_answer():\n    assert answer() == 2\n"
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-x-3",))
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1"),
             _ROOT_TEST: root})  # fmt: skip
    fix.close("DW-x-3", "test_answer")
    fix.rows["DW-x-3"][-1] += f"; `{_ROOT_TEST}::test_root_answer`"
    fix.commit("fix, proved by a station node and a root node")

    report = fix.prove("DW-x-3", runner=_root_aware_runner)

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert report.nodes == ["tests/test_core.py::test_answer", f"{_ROOT_TEST}::test_root_answer"], report.nodes
    pinned = [h for h in report.hunks if h["verdict"] == "pinned"]
    assert len(pinned) == 1
    assert {r["node"]: r["result"] for r in pinned[0]["results"]} == {  # type: ignore[union-attr]
        "tests/test_core.py::test_answer": "fails",
        f"{_ROOT_TEST}::test_root_answer": "fails",
    }
    unready = fix.prove("DW-x-3", runner=_root_aware_runner, ready=lambda env: env != "pyforge-guild")
    assert unready.exit_code == prove_row.EXIT_UNJUDGED and "pyforge-guild" in unready.message, unready.message


def test_a_window_commit_that_is_not_a_pure_add_but_adds_a_name_the_fix_uses_is_judged(tmp_path: Path) -> None:
    """H4 (rule 6, F4): a preparatory commit outside ``location:`` that adds a binding the fix's hunks use is judged
    whether its hunk is a pure add or not; its registration reads ``unpinned``."""
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-x-4",))
    fix.put({f"{_ALPHA}/extra.py": "REGISTRY = {}\n\n\ndef compute():\n    return 2\n\n\nREGISTRY['x'] = compute\n"})
    prepared = fix.commit("prepare: the behaviour and its registration, outside location:")
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    from alpha import extra\n\n    return extra.compute()",
                                         "def other():\n    return 'o'", "UNUSED = 1")})  # fmt: skip
    fix.close("DW-x-4", "test_answer")
    fix.commit("fix: only the call site")

    report = fix.prove("DW-x-4")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED and report.failed_half == "hunk", report.message
    assert report.window["commits"] == [prepared], report.window
    assert ("extra.py", "unpinned", "preparatory, not a pure add") in _hunk_verdicts(report)


def test_a_window_commit_on_the_file_of_a_covered_name_error_hunk_is_judged(tmp_path: Path) -> None:
    """M1 (rule 6, G4): a covered ``name-error`` hunk is a judged hunk, so a window commit on its file, outside
    ``location:``, is judged; its change of behaviour reads ``unpinned``."""
    util = _blocks("def base():\n    return 1", "UNUSED = 1")
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_ALPHA}/util.py": util,
                          f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-x-5",))  # fmt: skip
    fix.put({f"{_ALPHA}/util.py": _blocks("def base():\n    return 2", "UNUSED = 1")})
    between = fix.commit("the behaviour, in a file outside location:")
    fix.put({f"{_ALPHA}/util.py": _blocks("def base():\n    return 2", "UNUSED = 1", "def helper():\n    return base()"),
             f"{_ALPHA}/core.py": _blocks("def answer():\n    from alpha import util\n\n    return util.helper()",
                                          "def other():\n    return 'o'", "UNUSED = 1")})  # fmt: skip
    fix.close("DW-x-5", "test_answer")
    fix.commit("fix through a new helper in that file")

    report = fix.prove("DW-x-5")

    verdicts = _hunk_verdicts(report)
    assert ("util.py", "not-judged", "name-error") in verdicts and ("core.py", "pinned", None) in verdicts, verdicts
    assert report.window["commits"] == [between], report.window
    assert report.exit_code == prove_row.EXIT_NOT_PROVED, report.message
    assert ("util.py", "unpinned", "preparatory, not a pure add") in verdicts


def test_a_generated_docs_page_another_commit_regenerates_between_two_fix_commits_is_never_reverted(
    tmp_path: Path,
) -> None:
    """H2, ruling D74: a page ``docs/map.yaml`` marks ``kind: generated``, and the map itself, are planning files for
    prove-row, so a commit that regenerates its lines between a row's two fix-writing commits never stops the union."""
    # Built from parts, as _PKG is: the station-tests trigger map reads a whole path literal as a read of the tree.
    docs_map, roadmap = "/".join(("docs", "map.yaml")), "/".join(("docs", "reference", "roadmap.md"))
    docs = {docs_map: "pages:\n  - path: reference/roadmap.md\n    kind: generated\n",
            roadmap: "# Roadmap\n\nrow: open\n"}  # fmt: skip
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER, **docs},
               ("DW-x-6",))  # fmt: skip
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 1 + 0", "def other():\n    return 'o'", "UNUSED = 1"),
             roadmap: "# Roadmap\n\nrow: in-progress\n"})  # fmt: skip
    fix.close("DW-x-6", "test_answer")
    first = fix.commit("a first attempt, the roadmap regenerated")
    fix.put({roadmap: "# Roadmap\n\nrow: in-review\n"})
    fix.commit("another Story regenerates the same roadmap line")
    fix.put(
        {f"{_ALPHA}/core.py": _blocks("def answer():\n    return 1 + 1", "def other():\n    return 'o'", "UNUSED = 1")}
    )
    fix.close("DW-x-6", "test_answer")
    fix.rows["DW-x-6"][-1] += " (the review's follow-up)"
    second = fix.commit("the review's follow-up")

    report = fix.prove("DW-x-6")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert report.fix_commits == [first, second], report.fix_commits
    assert all(not str(h["file"]).startswith("docs/") for h in report.hunks), report.hunks


class _CountingProcess(prove_row.PosixProcess):
    """A ``PosixProcess`` that records every ``git show <rev>:<path>`` it runs."""

    shows: list[str] = []

    def run(self, argv, **kwargs):  # type: ignore[no-untyped-def,override]
        if list(argv[:2]) == ["git", "show"] and ":" in str(argv[2]):
            _CountingProcess.shows.append(str(argv[2]))
        return super().run(argv, **kwargs)


def test_a_rows_fix_writing_commits_are_read_only_off_origin_main(tmp_path: Path) -> None:
    """M4: a fix that is not on ``origin/main`` reads the ledger's history only off it -- its earlier writers must be
    off ``origin/main`` and its later ones descend from it -- so a long ledger history on ``origin/main`` costs nothing."""
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-x-7",))
    for n in range(12):
        fix.rows[f"DW-old-{n}"] = []
        fix.status[f"DW-old-{n}"] = "open"
        fix.commit(f"main grows its ledger ({n})")
    _git(fix.path, "update-ref", "refs/remotes/origin/main", "HEAD")
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1")})
    fix.close("DW-x-7", "test_answer")
    fix.commit("fix")
    _CountingProcess.shows = []
    deps = prove_row.ProveRowDeps(
        root=fix.path, process=_CountingProcess(), run_node=_fake_runner, env_ready=lambda _e: True,
        scratch_parent=tmp_path / "scratch",
    )  # fmt: skip

    report = prove_row.prove_row(deps, "DW-x-7", per_hunk=False)

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    ledger_reads = [show for show in _CountingProcess.shows if show.endswith(f":{_LEDGER}")]
    assert len(ledger_reads) < 12, ledger_reads


def test_prove_rows_finds_the_branch_rows_fixes_once_for_every_row(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """M4: ``prove-rows --per-hunk`` finds every branch row's fix-writing commits once and hands them to each row's
    window, never once per row."""
    tests = _TEST_ANSWER + "\n\ndef test_other():\n    assert core.other() == 'p'\n"
    fix = _Fix(
        tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-x-8", "DW-x-9")
    )
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1")})
    fix.close("DW-x-8", "test_answer")
    fix.commit("fix one row")
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'p'", "UNUSED = 1"),
             f"{_PKG}/tests/test_core.py": tests})  # fmt: skip
    fix.close("DW-x-9", "test_other")
    fix.commit("fix the other row")
    calls: list[int] = []
    real = prove_row._row_fixes
    monkeypatch.setattr(prove_row, "_row_fixes", lambda git, rows=None: calls.append(1) or real(git, rows))
    deps = prove_row.ProveRowDeps(
        root=fix.path, run_node=_fake_runner, env_ready=lambda _e: True, scratch_parent=tmp_path / "scratch"
    )

    report = prove_row.prove_rows(deps, per_hunk=True)

    assert report["exit_code"] == prove_row.EXIT_PROVED, report
    assert len(report["rows"]) == 2 and len(calls) == 1, (calls, report["message"])  # type: ignore[arg-type]


class _CountingPattern:
    """``_ENTRY_RE`` with a count of its ``finditer`` calls (re-review M5)."""

    def __init__(self, pattern: object) -> None:
        self.pattern = pattern
        self.calls = 0

    def finditer(self, text: str):  # type: ignore[no-untyped-def]
        self.calls += 1
        return self.pattern.finditer(text)  # type: ignore[attr-defined]


def test_the_branch_rows_scan_each_ledger_once_not_once_per_row(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Re-review M5: reading the branch's fixed rows indexes each ledger text once (head and merge-base), never
    once per row id, so a long ledger costs a scan, not the square of its rows."""
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER},
               tuple(f"DW-y-{n}" for n in range(40)))  # fmt: skip
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1")})
    fix.close("DW-y-7", "test_answer")
    fix.commit("fix one row of forty")
    counting = _CountingPattern(prove_row._ENTRY_RE)
    monkeypatch.setattr(prove_row, "_ENTRY_RE", counting)

    _base, rows = prove_row._branch_rows(prove_row._Git(prove_row.ProveRowDeps(root=fix.path)))

    assert rows == [("DW-y-7", "pyforge-alpha")], rows
    assert counting.calls <= 2, counting.calls


def test_prove_rows_reads_the_branch_rows_once_a_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Re-review M5: ``prove-rows --per-hunk`` reads the branch's fixed rows once and hands them to every row's
    window."""
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-y-a",))
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1")})
    fix.close("DW-y-a", "test_answer")
    fix.commit("fix")
    calls: list[int] = []
    real = prove_row._branch_rows
    monkeypatch.setattr(prove_row, "_branch_rows", lambda git: calls.append(1) or real(git))
    deps = prove_row.ProveRowDeps(
        root=fix.path, run_node=_fake_runner, env_ready=lambda _e: True, scratch_parent=tmp_path / "scratch"
    )

    report = prove_row.prove_rows(deps, per_hunk=True)

    assert report["exit_code"] == prove_row.EXIT_PROVED, report
    assert len(calls) == 1, calls


def test_a_commit_between_two_fix_writing_commits_that_changes_only_their_context_never_stops_the_union(
    tmp_path: Path,
) -> None:
    """Rule 3 (D66): a commit between a row's fix-writing commits that changes a line in the first one's hunk context,
    not the hunk's own lines, leaves the row provable: the revert is three-way, as ``git revert`` is (an integration
    merge between a fix and its review follow-up, PR #2469). A change on the very next line still conflicts, as in
    ``git revert``."""
    conf = f"{_PKG}/alpha.conf"
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER,
                          conf: "a = 1\nb = 1\nc = 1\nd = 1\n"}, ("DW-z-1",))  # fmt: skip
    fix.put({f"{_ALPHA}/core.py": _blocks("def answer():\n    return 1 + 0", "def other():\n    return 'o'", "UNUSED = 1"),
             conf: "a = 1\nb = 1\nc = 2\nd = 1\n"})  # fmt: skip
    fix.close("DW-z-1", "test_answer")
    first = fix.commit("a first attempt, with a config line")
    fix.put({conf: "a = 9\nb = 1\nc = 2\nd = 1\n"})
    fix.commit("another change, in the hunk's context, one unchanged line away")
    fix.put(
        {f"{_ALPHA}/core.py": _blocks("def answer():\n    return 1 + 1", "def other():\n    return 'o'", "UNUSED = 1")}
    )
    fix.close("DW-z-1", "test_answer")
    fix.rows["DW-z-1"][-1] += " (the review's follow-up)"
    second = fix.commit("the review's follow-up")

    report = fix.prove("DW-z-1")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert report.fix_commits == [first, second], report.fix_commits


def test_a_fix_that_adds_a_new_module_reverts_to_its_absence(tmp_path: Path) -> None:
    """Rule 3: a fix-writing commit that adds a file is reverted by deleting it, and the union still reads (the
    revert updates the index, so the union is staged only for paths that remain; doctor row -3 of PR #2469)."""
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": _CORE_BASE, f"{_PKG}/tests/test_core.py": _TEST_ANSWER}, ("DW-z-2",))
    fix.put({f"{_ALPHA}/two.py": "def two():\n    return 2\n",
             f"{_ALPHA}/core.py": _blocks("def answer():\n    from alpha import two\n\n    return two.two()",
                                         "def other():\n    return 'o'", "UNUSED = 1")})  # fmt: skip
    fix.close("DW-z-2", "test_answer")
    fix.commit("fix through a new module")

    report = fix.prove("DW-z-2")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message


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


# --- 157.2 review M2: the Then-list cases the fixtures did not reach ---
#
# Story 157.1's Then-list (rules 3 to 6) and Story 157.2's lane fixtures that the cases above leave out (independent
# review of 35d9068c25, finding M2). Each case drives a `_Fix` repository through `prove_row.prove_row` or
# `prove_row.prove_rows` (the lane's verb, `--per-hunk`), or calls a pure helper; each expectation is the specs' own.

_CORE_PY = f"{_ALPHA}/core.py"
_UTIL_PY = f"{_ALPHA}/util.py"
_TESTS_PY = f"{_PKG}/tests/test_core.py"
_OTHER = "def other():\n    return 'o'"
_UTIL_COMPUTE = _blocks("def base():\n    return 1", "def compute():\n    return 2")
#: steward's entry-point shape: a crash prints its traceback on stderr and returns 70 (rule 4, D49).
_ENTRY = (
    "import traceback\n\n\ndef main():\n    try:\n        return answer()\n    except Exception:\n"
    "        traceback.print_exc()\n        return 70"
)
#: A node through `core.main()` that asserts first that it did not crash, with `crash: <the exception line>`, the first
#: column-0 line after the last traceback header of either form, a group's read inside its `  | ` margin (rule 4).
_CRASH_NODE = """from alpha import core

_HEADERS = ("Traceback (most recent call last):", "  + Exception Group Traceback (most recent call last):")


def _line(err):
    lines = err.splitlines()
    marks = [i for i, line in enumerate(lines) if line in _HEADERS]
    if not marks:
        return "(no traceback)"
    group = lines[marks[-1]] == _HEADERS[1]
    for line in lines[marks[-1] + 1 :]:
        if group and line.startswith("  | ") and not line[4:5].isspace():
            return line[4:]
        if not group and line and not line[0].isspace():
            return line
    return "(no exception line)"


def test_answer(capsys):
    code = core.main()
    err = capsys.readouterr().err
    assert code != 70, "crash: " + _line(err)
    assert code == 2
"""
_UTIL_TESTS = (
    "from alpha import core, util\n\n\ndef test_answer():\n    assert core.answer() == 2\n\n\n"
    "def test_base():\n    assert util.base() == 3\n"
)


def _recite(fix: _Fix, ident: str, *nodes: str, note: str) -> None:
    """A follow-up that re-cites ``ident``: a new ``fixed`` value naming ``nodes`` (rule 3, D64)."""
    fix.close(ident, *nodes)
    fix.rows[ident][-1] += f" ({note})"


def _lane(fix: _Fix) -> tuple[dict, dict[str, dict]]:
    """``prove-rows --per-hunk`` over ``fix``'s branch (Story 157.2's lane): the report, and its rows by id."""
    deps = prove_row.ProveRowDeps(
        root=fix.path, run_node=_fake_runner, env_ready=lambda _e: True, scratch_parent=fix.tmp_path / "scratch"
    )
    report = prove_row.prove_rows(deps, per_hunk=True)
    return report, {str(row["row"]): row for row in report["rows"]}  # type: ignore[attr-defined]


def _row_verdicts(row: dict) -> list[tuple[str, str, str | None]]:
    return [(PurePosixPath(str(h["file"])).name, str(h["verdict"]), h.get("why")) for h in row["hunks"]]


def _key(hunk: dict) -> dict[str, str]:
    return {"commit": hunk["commit"], "file": hunk["file"], "header": hunk["header"]}


def _merge(repo: Path, *args: str) -> None:
    """``git merge`` that may stop on a conflict (the caller resolves it and commits)."""
    subprocess.run(["git", "merge", "-q", *args], cwd=repo, capture_output=True, text=True, check=False)


# --- Rule 4: a failure of the node -------------------------------------------------------------------------------------


def test_a_crash_raised_from_a_name_error_on_a_removed_name_fails_the_node(tmp_path: Path) -> None:
    """Rule 4 (D49; the fourth look's Lows): a crash's exception line is the raised exception's own, so `X: ...`
    raised `from` a NameError on a name the reversal removes fails the node, and the row is proved."""
    answer = (
        "def answer():\n    try:\n        return helper()\n    except NameError as exc:\n"
        "        raise RuntimeError('answer failed') from exc"
    )
    fix = _Fix(tmp_path, {_CORE_PY: _blocks(_ENTRY, answer, _OTHER), _TESTS_PY: _CRASH_NODE}, ("DW-c-1",))
    fix.put({_CORE_PY: _blocks(_ENTRY, answer, _OTHER, "def helper():\n    return 2")})
    fix.close("DW-c-1", "test_answer")
    fix.commit("fix: the helper the answer reaches")

    report = fix.prove("DW-c-1", per_hunk=False)

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert report.halves == {"without-fix": "fails", "with-fix": "passes", "origin-main": "fails"}


def test_a_crash_whose_note_names_a_removed_name_fails_the_node(tmp_path: Path) -> None:
    """Rule 4 (the fourth look's Lows): an exception line is a failure message's first line, so a note `add_note`
    prints after it (`NameError: name 'helper' is not defined`, the JUnit message's second line) never counts."""
    answer = (
        "def answer():\n    try:\n        return helper()\n    except NameError as exc:\n"
        "        error = RuntimeError('answer failed')\n        error.add_note(f'NameError: {exc}')\n"
        "        raise error from None"
    )
    fix = _Fix(tmp_path, {_CORE_PY: _blocks(answer, _OTHER), _TESTS_PY: _TEST_ANSWER}, ("DW-c-2",))
    fix.put({_CORE_PY: _blocks(answer, _OTHER, "def helper():\n    return 2")})
    fix.close("DW-c-2", "test_answer")
    fix.commit("fix: the helper the answer reaches")

    report = fix.prove("DW-c-2", per_hunk=False)

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert report.halves["without-fix"] == "fails"


def test_an_exception_group_crash_reads_the_groups_own_line_and_is_proved(tmp_path: Path) -> None:
    """Rule 4 (the fifth look's Medium): Python 3.14 prints a group's header behind a two-space margin and its line as
    `  | ExceptionGroup: ...`; the group is never a missing name, so the node fails and its `crash` names the group."""
    answer = (
        "def answer():\n    try:\n        return helper()\n    except NameError as exc:\n"
        "        raise ExceptionGroup('answer failed', [exc])"
    )
    fix = _Fix(tmp_path, {_CORE_PY: _blocks(_ENTRY, answer, _OTHER), _TESTS_PY: _CRASH_NODE}, ("DW-c-3",))
    fix.put({_CORE_PY: _blocks(_ENTRY, answer, _OTHER, "def helper():\n    return 2")})
    fix.close("DW-c-3", "test_answer")
    fix.commit("fix: the helper the answer reaches")

    report = fix.prove("DW-c-3")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert report.halves["without-fix"] == "fails"
    (hunk,) = [h for h in report.hunks if h["verdict"] == "pinned"]
    assert hunk["results"][0]["crash"] == "ExceptionGroup: answer failed (1 sub-exception)", hunk  # type: ignore[index]


def test_a_hunk_result_carries_its_crash_line_and_none_when_an_assertion_failed(tmp_path: Path) -> None:
    """Rule 5's report (the fourth look's Then: "a result whose node failed on its crash assertion carries that line
    in `crash`"): one hunk pinned by a crash, one by an assertion, told apart by `crash`."""
    seed = _blocks(_ENTRY, "def answer():\n    return base() + 0", "def base():\n    return None")
    fix = _Fix(tmp_path, {_CORE_PY: seed, _TESTS_PY: _CRASH_NODE}, ("DW-c-4",))
    fix.put({_CORE_PY: _blocks(_ENTRY, "def answer():\n    return base() + 1", "def base():\n    return 1")})
    fix.close("DW-c-4", "test_answer")
    fix.commit("fix: the base and the sum")

    report = fix.prove("DW-c-4")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    crashes = [h["results"][0]["crash"] for h in report.hunks if h["verdict"] == "pinned"]  # type: ignore[index]
    assert crashes == [None, "TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'"], report.hunks


def test_a_setup_error_on_a_type_error_fails_the_node_and_the_row_is_proved(tmp_path: Path) -> None:
    """Rule 4 (the fourth look's Then): a fixture that errors on a `TypeError` is a failure read inside pytest's
    `failed on setup with "..."` wrapper, never a missing name: the row is proved, not exit 2."""
    node = (
        "import pytest\n\nfrom alpha import core\n\n\n@pytest.fixture\ndef ready():\n    return core.answer() + 1\n\n\n"
        "def test_answer(ready):\n    assert ready == 3\n"
    )
    fix = _Fix(tmp_path, {_CORE_PY: _blocks("def answer():\n    return None", _OTHER), _TESTS_PY: node}, ("DW-c-5",))
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER)})
    fix.close("DW-c-5", "test_answer")
    fix.commit("fix: the answer is a number")

    report = fix.prove("DW-c-5", per_hunk=False)

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert report.halves["without-fix"] == "fails"


# --- Rule 5: --per-hunk ------------------------------------------------------------------------------------------------


def _apply_fails_after(allowed: int) -> object:
    """A process whose ``git apply -R`` fails after ``allowed`` calls (the whole-commit revert's)."""
    from pyforge.core.process import BytesProcessResult, PosixProcess

    class _ApplyFails(PosixProcess):
        left = allowed

        def run_bytes(self, argv, **kwargs):  # type: ignore[no-untyped-def]
            if list(argv[:3]) == ["git", "apply", "-R"]:
                if _ApplyFails.left <= 0:
                    return BytesProcessResult(returncode=1, stdout=b"", stderr=b"error: patch does not apply")
                _ApplyFails.left -= 1
            return super().run_bytes(argv, **kwargs)

    return _ApplyFails()


def test_a_hunk_that_does_not_revert_alone_cannot_be_judged(tmp_path: Path) -> None:
    """Rule 5 (the Then-list: "a hunk that does not revert alone is exit 2"). Under D64 each hunk of the union
    reverse-applies at the last fix commit's tree by construction, so the process refuses every `git apply -R` after
    the whole-commit revert; the row is exit 2 and leaves no worktree or scratch behind."""
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: _TEST_ANSWER}, ("DW-r-1",))
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1")})
    fix.close("DW-r-1", "test_answer")
    fix.commit("fix")
    before = _state(fix.path)
    deps = prove_row.ProveRowDeps(
        root=fix.path,
        process=_apply_fails_after(1),  # type: ignore[arg-type]
        run_node=_fake_runner,
        env_ready=lambda _e: True,
        scratch_parent=tmp_path / "scratch",
    )

    report = prove_row.prove_row(deps, "DW-r-1", per_hunk=True)

    assert report.exit_code == prove_row.EXIT_UNJUDGED and "does not revert alone" in report.message, report.message
    assert _state(fix.path) == before and not any((tmp_path / "scratch").glob("*"))


def test_a_failing_node_pins_a_hunk_that_is_not_a_pure_add_whatever_another_node_reads(tmp_path: Path) -> None:
    """Rule 5 (the seventh look's M-c): a hunk that adds a name and changes behaviour, one node unjudged on its name
    and another failing by assertion, reads `pinned`."""
    tests = _TEST_ANSWER + "\n\ndef test_helper():\n    assert core.helper() == 3\n"
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: _TEST_ANSWER}, ("DW-r-2",))
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2\n\n\ndef helper():\n    return 3", _OTHER, "UNUSED = 1"),
             _TESTS_PY: tests})  # fmt: skip
    fix.close("DW-r-2", "test_answer", "test_helper")
    fix.commit("fix: the answer, and a helper in the same hunk")

    report = fix.prove("DW-r-2")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    (hunk,) = report.hunks
    results = {str(r["node"]).split("::")[-1]: r["result"] for r in hunk["results"]}  # type: ignore[union-attr]
    assert hunk["verdict"] == "pinned" and results == {"test_answer": "fails", "test_helper": "unjudged"}, hunk


def test_a_pure_add_only_another_name_error_hunk_uses_reads_unpinned_uncovered(tmp_path: Path) -> None:
    """Rule 5 (D55; the fourth look's Then): coverage never passes through another `name-error` hunk, so a pure add
    only a `name-error` hunk uses reads `unpinned` (`name-error, uncovered`), exit 1."""
    seed = _blocks("from alpha import util", "def answer():\n    return 1", _OTHER, "UNUSED = 1")
    fix = _Fix(tmp_path, {_CORE_PY: seed, _UTIL_PY: _blocks("def base():\n    return 1"), _TESTS_PY: _TEST_ANSWER},
               ("DW-r-3",))  # fmt: skip
    fix.put({_CORE_PY: _blocks("from alpha import util", "def answer():\n    return helper()", _OTHER, "UNUSED = 1",
                               "def helper():\n    return util.helper2()"),
             _UTIL_PY: _blocks("def base():\n    return 1", "def helper2():\n    return 2")})  # fmt: skip
    fix.close("DW-r-3", "test_answer")
    fix.commit("fix through a helper, through a second helper")

    report = fix.prove("DW-r-3")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED and report.failed_half == "hunk", report.message
    verdicts = _hunk_verdicts(report)
    assert ("core.py", "not-judged", "name-error") in verdicts, verdicts
    assert ("util.py", "unpinned", "name-error, uncovered") in verdicts, verdicts


def test_a_fix_hunk_that_only_adds_an_import_a_pinned_hunk_uses_reads_name_error(tmp_path: Path) -> None:
    """Rule 5 (the fifth look's G3, ruling D62): an import binding is a pure add like a function, so a fix-commit hunk
    that only adds one, every node unjudged on its name and a pinned hunk using it, reads `name-error`, exit 0."""
    seed = _blocks("from alpha.util import base", "def answer():\n    return 1", _OTHER, "UNUSED = 1")
    fix = _Fix(tmp_path, {_CORE_PY: seed, _UTIL_PY: _UTIL_COMPUTE, _TESTS_PY: _TEST_ANSWER}, ("DW-g-1",))
    fix.put({_CORE_PY: _blocks("from alpha.util import base, compute", "def answer():\n    return compute()", _OTHER,
                               "UNUSED = 1")})  # fmt: skip
    fix.close("DW-g-1", "test_answer")
    fix.commit("fix through an imported name")

    report = fix.prove("DW-g-1")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    (named,) = [h for h in report.hunks if h["why"] == "name-error"]
    (pinned,) = [h for h in report.hunks if h["verdict"] == "pinned"]
    assert named["used_by"] == [_key(pinned)]


def test_a_fix_hunk_that_only_adds_a_class_member_a_pinned_hunk_uses_reads_name_error(tmp_path: Path) -> None:
    """Rule 5 (the fifth look's G3, ruling D62): a class-body member is a pure add like a function, so a fix-commit
    hunk that only adds one, every node unjudged on its name and a pinned hunk using it, reads `name-error`, exit 0."""
    seed = _blocks("class Config:\n    limit = 1", "def answer():\n    return 1", _OTHER, "UNUSED = 1")
    fix = _Fix(tmp_path, {_CORE_PY: seed, _TESTS_PY: _TEST_ANSWER}, ("DW-g-2",))
    fix.put({_CORE_PY: _blocks("class Config:\n    limit = 1\n    extra = 2", "def answer():\n    return Config.extra",
                               _OTHER, "UNUSED = 1")})  # fmt: skip
    fix.close("DW-g-2", "test_answer")
    fix.commit("fix through a new member")

    report = fix.prove("DW-g-2")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    (named,) = [h for h in report.hunks if h["why"] == "name-error"]
    (pinned,) = [h for h in report.hunks if h["verdict"] == "pinned"]
    assert named["used_by"] == [_key(pinned)]


_INIT_SUBCLASS = (
    "class Plugin:\n    def __init_subclass__(cls, **kwargs):\n        super().__init_subclass__(**kwargs)\n"
)
_ROOT_INIT_SUBCLASS = (
    "class Root:\n    def __init_subclass__(cls, **kwargs):\n        super().__init_subclass__(**kwargs)\n\n\n"
    "class Plugin(Root):\n    pass\n"
)


@pytest.mark.parametrize(
    ("before", "after", "modules", "pure"),
    [
        pytest.param(
            "from dataclasses import dataclass\n\n\n@dataclass\nclass P:\n    x: int = 0\n",
            "from dataclasses import dataclass\n\n\n@dataclass\nclass P:\n    x: int = 0\n    y: int = 0\n",
            {},
            False,
            id="a-field-of-a-dataclass",
        ),
        pytest.param(
            _INIT_SUBCLASS,
            _INIT_SUBCLASS + "\n\nclass K(Plugin):\n    pass\n",
            {},
            False,
            id="a-class-on-an-init-subclass-base",
        ),
        pytest.param(
            _INIT_SUBCLASS + "\n\nclass K(Plugin):\n    a = 1\n",
            _INIT_SUBCLASS + "\n\nclass K(Plugin):\n    a = 1\n\n    def size(self):\n        return 1\n",
            {},
            False,
            id="a-member-of-a-class-on-an-init-subclass-base",
        ),
        pytest.param(
            "from alpha.base import Plugin\n",
            "from alpha.base import Plugin\n\n\nclass K(Plugin):\n    pass\n",
            {"alpha.base": _ROOT_INIT_SUBCLASS},
            False,
            id="a-class-on-a-repository-base-whose-own-base-has-init-subclass",
        ),
        pytest.param(
            "import typing\n\n\nclass C:\n    a = 1\n",
            "import typing\n\n\nclass C:\n    a = 1\n\n    @typing.override\n    def size(self):\n        return 1\n",
            {},
            False,
            id="a-typing-override-method",
        ),
        pytest.param(
            "from typing import override\n\n\nclass C:\n    a = 1\n",
            "from typing import override\n\n\nclass C:\n    a = 1\n\n    @override\n    def size(self):\n        return 1\n",
            {},
            False,
            id="an-override-method-imported-bare",
        ),
        pytest.param(
            "import abc\n\n\nclass A(abc.ABC):\n    def run(self):\n        return 1\n",
            "import abc\n\n\nclass A(abc.ABC):\n    def run(self):\n        return 1\n\n"
            "    @abc.abstractmethod\n    def size(self):\n        ...\n",
            {},
            False,
            id="an-abstract-method-on-an-existing-abc-subclass",
        ),
        pytest.param(
            "from abc import ABC, abstractmethod\n\n\nclass A(ABC):\n    a = 1\n",
            "from abc import ABC, abstractmethod\n\n\nclass A(ABC):\n    a = 1\n\n    @abstractmethod\n    def size(self):\n"
            "        ...\n",
            {},
            False,
            id="a-bare-abstractmethod-on-an-existing-abc-subclass",
        ),
        pytest.param(
            "class C:\n    a = 1\n",
            "class C:\n    a = 1\n\n    @staticmethod\n    def size():\n        return 1\n",
            {},
            True,
            id="control-a-staticmethod-member",
        ),
        pytest.param(
            "from abc import ABC\n\n\nclass A(ABC):\n    a = 1\n",
            "from abc import ABC\n\n\nclass A(ABC):\n    a = 1\n\n    def size(self):\n        return 1\n",
            {},
            True,
            id="control-an-undecorated-method-on-an-existing-abc-subclass",
        ),
        pytest.param(
            "from alpha.base import Plain\n\n\nclass K(Plain):\n    a = 1\n",
            "from alpha.base import Plain\n\n\nclass K(Plain):\n    a = 1\n\n    def size(self):\n        return 1\n",
            {"alpha.base": "class Plain:\n    pass\n"},
            True,
            id="control-a-member-of-a-class-on-a-plain-repository-base",
        ),
        pytest.param(
            "from alpha.base import Plain\n",
            "from alpha.base import Plain\n\n\nclass K(Plain):\n    pass\n",
            {"alpha.base": "class Plain:\n    pass\n"},
            True,
            id="control-a-class-on-a-plain-repository-base",
        ),
        pytest.param(
            "from abc import ABC, abstractmethod\n",
            "from abc import ABC, abstractmethod\n\n\nclass A(ABC):\n    @abstractmethod\n    def size(self):\n        ...\n",
            {},
            True,
            id="control-an-abstractmethod-in-an-added-class",
        ),
    ],
)
def test_a_registering_base_a_decorated_class_and_a_decorator_off_the_list_are_not_pure_adds(
    before: str, after: str, modules: dict[str, str], pure: bool
) -> None:
    """Rule 5's pure-add set (N3; the seventh look's M-a): a `@dataclass` field, a class or member on a base the
    repository defines with `__init_subclass__` (directly or through its own base), an `@typing.override` method and
    an `@abstractmethod` added to an existing `abc.ABC` subclass are not pure adds; the controls are."""
    paths = {module: f"{_PKG}/src/{module.replace('.', '/')}.py" for module in modules}
    texts = {paths[module]: text for module, text in modules.items()}

    result = prove_row._pure_add(after, before, "alpha.core", texts.get, paths)

    assert (result is not None) is pure, result


# --- D66: another row's commit between two fix-writing commits -------------------------------------------------------

_D66_TESTS = (
    "from alpha import core\n\n\ndef test_answer():\n    assert core.answer() >= 2\n\n\n"
    "def test_three():\n    assert core.answer() == 3\n\n\ndef test_other():\n    assert core.other() == 'p'\n"
)


def test_another_rows_fix_between_two_fix_writing_commits_that_leaves_their_lines_alone_is_proved(
    tmp_path: Path,
) -> None:
    """Rule 3 (D64, D66; the seventh look's Then): another row's fix commit between this row's two fix-writing
    commits on one file, leaving the first one's lines alone, neither stops the union's revert nor sits in the
    window: the row is proved."""
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: _D66_TESTS}, ("DW-d-1", "DW-d-2"))
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1")})
    fix.close("DW-d-1", "test_answer")
    first = fix.commit("row d-1's fix")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", "def other():\n    return 'p'", "UNUSED = 1")})
    fix.close("DW-d-2", "test_other")
    fix.commit("row d-2's fix, another line of the same file")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 1 + 1", "def other():\n    return 'p'", "UNUSED = 1")})
    _recite(fix, "DW-d-1", "test_answer", note="the review's follow-up")
    follow = fix.commit("row d-1's follow-up re-cites it")

    report = fix.prove("DW-d-1")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert report.fix_commits == [first, follow] and report.window["commits"] == []


def test_another_rows_fix_that_rewrites_the_first_fix_writing_commits_lines_is_exit_2_naming_the_file(
    tmp_path: Path,
) -> None:
    """Rule 3 (D66; the seventh look's Then): another row's fix commit between this row's two fix-writing commits that
    rewrites the first one's lines stops the union's revert: exit 2, naming the file."""
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: _D66_TESTS}, ("DW-d-3", "DW-d-4"))
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1")})
    fix.close("DW-d-3", "test_answer")
    fix.commit("row d-3's fix")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 3", _OTHER, "UNUSED = 1")})
    fix.close("DW-d-4", "test_three")
    fix.commit("row d-4's fix rewrites row d-3's line")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 1 + 2", _OTHER, "UNUSED = 1")})
    _recite(fix, "DW-d-3", "test_answer", note="a late follow-up")
    fix.commit("row d-3's late follow-up re-cites it")

    report = fix.prove("DW-d-3")

    assert report.exit_code == prove_row.EXIT_UNJUDGED, report.message
    assert "core.py" in report.message, report.message


def test_a_late_follow_up_that_re_cites_the_row_whose_fix_rewrote_the_lines_proves_both_rows(tmp_path: Path) -> None:
    """Rule 3 (D66; the seventh look's Then): the same late follow-up, re-citing the other row (the latest whose fix
    touched those lines) instead, joins that row's fix-writing commits, and both rows are proved."""
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: _D66_TESTS}, ("DW-d-5", "DW-d-6"))
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1")})
    fix.close("DW-d-5", "test_answer")
    first = fix.commit("row d-5's fix")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 3", _OTHER, "UNUSED = 1")})
    fix.close("DW-d-6", "test_three")
    other = fix.commit("row d-6's fix rewrites row d-5's line")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 1 + 2", _OTHER, "UNUSED = 1")})
    _recite(fix, "DW-d-6", "test_three", note="a late follow-up")
    follow = fix.commit("the late follow-up re-cites row d-6")

    report, rows = _lane(fix)

    assert report["exit_code"] == prove_row.EXIT_PROVED, report
    assert rows["DW-d-5"]["fix_commits"] == [first] and rows["DW-d-6"]["fix_commits"] == [other, follow]


# --- Rule 6: the preparatory commits -----------------------------------------------------------------------------------


def test_an_earlier_rows_preparatory_commit_in_a_later_rows_window_reads_prepares_there(tmp_path: Path) -> None:
    """Rule 6 (N2; the fifth look's Then; Story 157.2's lane): an earlier row's preparatory commit inside a later
    row's window reads `not-judged` (`prepares <station>:<DW-id>`) there and `prepared` in its own row's proof."""
    seed = _blocks("from alpha import util", "def answer():\n    return 1", _OTHER, "UNUSED = 1")
    files = {_CORE_PY: seed, _UTIL_PY: _blocks("def base():\n    return 1"), _TESTS_PY: _UTIL_TESTS}
    fix = _Fix(tmp_path, files, ("DW-q-1", "DW-q-2"))
    fix.put({_UTIL_PY: _blocks("def base():\n    return 1", "def helper():\n    return 2")})
    prep = fix.commit("prepare: row q-1's helper")
    fix.put(
        {_CORE_PY: _blocks("from alpha import util", "def answer():\n    return util.helper()", _OTHER, "UNUSED = 1")}
    )
    fix.close("DW-q-1", "test_answer")
    fix.commit("row q-1's fix through the helper")
    fix.put({_UTIL_PY: _blocks("def base():\n    return 3", "def helper():\n    return 2")})
    fix.close("DW-q-2", "test_base")
    fix.commit("row q-2's fix, in the helper's file")

    report, rows = _lane(fix)

    assert report["exit_code"] == prove_row.EXIT_PROVED, report
    assert ("util.py", "prepared", "prepared") in _row_verdicts(rows["DW-q-1"])
    assert ("util.py", "not-judged", "prepares alpha:DW-q-1") in _row_verdicts(rows["DW-q-2"])
    assert rows["DW-q-1"]["window"]["commits"] == [prep] and rows["DW-q-2"]["window"]["commits"] == [prep]


def test_a_preparatory_pure_add_only_an_older_fix_of_another_row_uses_reds_the_lane_through_this_row(
    tmp_path: Path,
) -> None:
    """Rule 6's descent check (the sixth look's N2; Story 157.2's lane fixture, the seventh look's Low): a pure add
    that only an OLDER fix commit of another row uses is never that row's preparation, so it reads `unpinned`
    (`preparatory, uncovered`) in this row, never `prepares`, while the other row proves alone."""
    seed = _blocks("from alpha import util", "def answer():\n    return 1", _OTHER, "UNUSED = 1")
    files = {_CORE_PY: seed, _UTIL_PY: _blocks("def base():\n    return 1"), _TESTS_PY: _UTIL_TESTS}
    fix = _Fix(tmp_path, files, ("DW-q-3", "DW-q-4"))
    fix.put({_CORE_PY: _blocks("from alpha import util", "def answer():\n    return 2\n\n\ndef later():\n"
                               "    return util.helper()", _OTHER, "UNUSED = 1")})  # fmt: skip
    fix.close("DW-q-3", "test_answer")
    fix.commit("row q-3's fix names a helper no commit has yet")
    fix.put({_UTIL_PY: _blocks("def base():\n    return 1", "def helper():\n    return 2")})
    fix.commit("the helper, after row q-3's fix")
    fix.put({_UTIL_PY: _blocks("def base():\n    return 3", "def helper():\n    return 2")})
    fix.close("DW-q-4", "test_base")
    fix.commit("row q-4's fix, in the helper's file")

    report, rows = _lane(fix)

    assert report["exit_code"] == prove_row.EXIT_NOT_PROVED, report
    assert rows["DW-q-3"]["exit_code"] == prove_row.EXIT_PROVED, rows["DW-q-3"]["message"]
    verdicts = _row_verdicts(rows["DW-q-4"])
    assert ("util.py", "unpinned", "preparatory, uncovered") in verdicts, verdicts
    assert not [v for v in verdicts if str(v[2]).startswith("prepares")], verdicts


def test_a_merge_whose_remerge_diff_adds_a_registry_row_is_judged_and_reads_unpinned(tmp_path: Path) -> None:
    """Rule 6 (the fifth look's Medium on merges): a merge in the window is read by `git show --remerge-diff`, so an
    evil merge that adds a `REGISTRY` row reads `unpinned`; the merged side's own commit is not judged."""
    seed = _CORE_BASE + "REGISTRY = {}\n"
    fix = _Fix(tmp_path, {_CORE_PY: seed, _TESTS_PY: _TEST_ANSWER}, ("DW-w-1",))
    _git(fix.path, "checkout", "-q", "-b", "side")
    fix.put({f"{_ALPHA}/side.py": "def side():\n    return 1\n"})
    fix.commit("side work")
    _git(fix.path, "checkout", "-q", "burn-down")
    _git(fix.path, "merge", "-q", "--no-ff", "--no-commit", "side")
    fix.put({_CORE_PY: seed + "REGISTRY['answer'] = 2\n"})
    merge = fix.commit("merge side, adding a registry row in the merge")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1")
             + "REGISTRY = {}\nREGISTRY['answer'] = 2\n"})  # fmt: skip
    fix.close("DW-w-1", "test_answer")
    fix.commit("fix")

    report = fix.prove("DW-w-1")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED and report.failed_half == "hunk", report.message
    assert report.window["commits"] == [merge], report.window
    merged = [(h["verdict"], h["why"]) for h in report.hunks if h["commit"] == merge]
    assert merged == [("unpinned", "preparatory, not a pure add")], report.hunks


def test_a_conflict_resolving_merge_reds_a_later_fix_window_and_sits_outside_an_earlier_one(tmp_path: Path) -> None:
    """Rule 6 (the sixth look's Low): a merge of `origin/main` that resolves a conflict in a `.py` file a later fix
    commit touches reads `unpinned` in that row's window, while the same merge after a row's fix commit is outside
    that row's window."""
    tests = _TEST_ANSWER + "\n\ndef test_other():\n    assert core.other() == 'p'\n"
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: tests}, ("DW-x-0", "DW-x-1"))
    ours = _blocks("def answer():\n    return 1", "def other():\n    return 'p'", "UNUSED = 1")
    fix.put({_CORE_PY: ours})
    fix.close("DW-x-0", "test_other")
    fix.commit("row x-0's fix, before the merge")
    _git(fix.path, "checkout", "-q", "main")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 1", "def other():\n    return 'q'", "UNUSED = 1")})
    _git(fix.path, "update-ref", "refs/remotes/origin/main", _commit(fix.path, "origin/main changes the same line"))
    _git(fix.path, "checkout", "-q", "burn-down")
    _merge(fix.path, "--no-edit", "refs/remotes/origin/main")
    fix.put({_CORE_PY: ours})
    merge = fix.commit("merge origin/main, keeping this branch's line")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", "def other():\n    return 'p'", "UNUSED = 1")})
    fix.close("DW-x-1", "test_answer")
    fix.commit("row x-1's fix, after the merge")

    later = fix.prove("DW-x-1")
    earlier = fix.prove("DW-x-0")

    assert later.exit_code == prove_row.EXIT_NOT_PROVED and merge in later.window["commits"], later.window  # type: ignore[operator]
    assert ("unpinned", "preparatory, not a pure add") in [(h["verdict"], h["why"]) for h in later.hunks
                                                            if h["commit"] == merge]  # fmt: skip
    assert earlier.exit_code == prove_row.EXIT_PROVED, earlier.message
    assert merge not in earlier.window.get("commits", []), earlier.window  # type: ignore[operator]


def test_a_location_directory_names_a_file_under_it(tmp_path: Path) -> None:
    """Rule 6 (the fifth look's Medium on `location:`, doctor's matcher): a `location:` naming a directory names every
    file under it, so a window commit that only adds a file there is judged, its `REGISTRY` row `unpinned`."""
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: _TEST_ANSWER}, ("DW-l-1",), location="sub/")
    fix.put({f"{_ALPHA}/sub/registry.py": "REGISTRY = {}\nREGISTRY['answer'] = 2\n"})
    prep = fix.commit("a registry under the row's location directory")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1")})
    fix.close("DW-l-1", "test_answer")
    fix.commit("fix")

    report = fix.prove("DW-l-1")

    assert report.window["commits"] == [prep], report.window
    assert report.exit_code == prove_row.EXIT_NOT_PROVED, report.message
    assert ("registry.py", "unpinned", "preparatory, not a pure add") in _hunk_verdicts(report)


def test_a_commit_that_touched_a_renamed_file_under_its_earlier_name_is_judged(tmp_path: Path) -> None:
    """Rule 6 (the fifth look's Medium on `location:`: "renames followed (`--find-renames`, so a commit that touched
    a file under its earlier name counts)"): the row's `location:` names `new.py`; a window commit that touched it as
    `old.py`, before a later commit renamed it, is judged."""
    old, new = f"{_ALPHA}/old.py", f"{_ALPHA}/new.py"
    files = {_CORE_PY: _CORE_BASE, old: "REGISTRY = {}\n", _TESTS_PY: _TEST_ANSWER}
    fix = _Fix(tmp_path, files, ("DW-l-2",), location="new.py")
    fix.put({old: "REGISTRY = {}\nREGISTRY['answer'] = 2\n"})
    touched = fix.commit("a registry row, under the file's earlier name")
    fix.put({old: None, new: "REGISTRY = {}\nREGISTRY['answer'] = 2\n"})
    fix.commit("rename old.py to new.py")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1")})
    fix.close("DW-l-2", "test_answer")
    fix.commit("fix")

    report = fix.prove("DW-l-2")

    assert touched in report.window["commits"], report.window  # type: ignore[operator]


def test_a_commit_outside_location_that_touches_the_fixs_judged_file_is_judged_and_reds_the_lane(
    tmp_path: Path,
) -> None:
    """Rule 6 (the fifth look's G4; Story 157.2's Then): a window commit outside `location:` that touches a `.py`
    file a judged hunk of the fix touches is judged; its `REGISTRY` row reads `unpinned` and the lane is red."""
    seed = _CORE_BASE + "REGISTRY = {}\n"
    fix = _Fix(tmp_path, {_CORE_PY: seed, _TESTS_PY: _TEST_ANSWER}, ("DW-l-3",), location="elsewhere.py")
    fix.put({_CORE_PY: seed + "REGISTRY['answer'] = 2\n"})
    wiring = fix.commit("wiring in the fix's own file, outside location:")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1")
             + "REGISTRY = {}\nREGISTRY['answer'] = 2\n"})  # fmt: skip
    fix.close("DW-l-3", "test_answer")
    fix.commit("fix")

    report, rows = _lane(fix)

    assert report["exit_code"] == prove_row.EXIT_NOT_PROVED, report
    assert rows["DW-l-3"]["window"]["commits"] == [wiring], rows["DW-l-3"]["window"]
    assert ("core.py", "unpinned", "preparatory, not a pure add") in _row_verdicts(rows["DW-l-3"])


def test_a_preparatory_commit_before_another_rows_closure_is_judged_for_its_row_and_the_closure_is_not(
    tmp_path: Path,
) -> None:
    """Rule 6 (the fifth look's Medium on the bound): the window starts at the merge-base, never at the previous
    closure, so a preparatory commit before another row's closure is judged for its own row (`prepared`), the closure
    is not, and in the other row the commit reads `prepares <station>:<DW-id>`."""
    tests = _TEST_ANSWER + "\n\ndef test_other():\n    assert core.other() == 'p'\n"
    helper = "def helper():\n    return 2"
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: tests}, ("DW-b-1", "DW-b-2"))
    fix.put({_CORE_PY: _blocks("def answer():\n    return 1", _OTHER, "UNUSED = 1", helper)})
    prep = fix.commit("prepare: row b-2's helper")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 1", "def other():\n    return 'p'", "UNUSED = 1", helper)})
    fix.close("DW-b-1", "test_other")
    closure = fix.commit("row b-1's fix, between the preparation and its fix")
    fix.put({_CORE_PY: _blocks("def answer():\n    return helper()", "def other():\n    return 'p'", "UNUSED = 1",
                               helper)})  # fmt: skip
    fix.close("DW-b-2", "test_answer")
    fix.commit("row b-2's fix through the prepared helper")

    report, rows = _lane(fix)

    assert report["exit_code"] == prove_row.EXIT_PROVED, report
    later, earlier = rows["DW-b-2"], rows["DW-b-1"]
    assert later["window"]["commits"] == [prep] and closure not in later["window"]["commits"], later["window"]
    assert ("core.py", "prepared", "prepared") in _row_verdicts(later)
    assert ("core.py", "not-judged", "prepares alpha:DW-b-2") in _row_verdicts(earlier)


def test_a_preparatory_function_no_pinned_hunk_uses_reads_unpinned_uncovered(tmp_path: Path) -> None:
    """Rule 6 (the fourth look's Then; the seventh look's Low on its `why`): a preparatory pure add no pinned hunk of
    the fix uses, and no other row claims, reads `unpinned` (`preparatory, uncovered`), exit 1."""
    extra = "def extra():\n    return 3"
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: _TEST_ANSWER}, ("DW-u-1",))
    fix.put({_CORE_PY: _blocks("def answer():\n    return 1", _OTHER, "UNUSED = 1", extra)})
    fix.commit("prepare: a function nothing uses")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1", extra)})
    fix.close("DW-u-1", "test_answer")
    fix.commit("fix")

    report = fix.prove("DW-u-1")

    assert report.exit_code == prove_row.EXIT_NOT_PROVED and report.failed_half == "hunk", report.message
    assert ("core.py", "unpinned", "preparatory, uncovered") in _hunk_verdicts(report)


def test_a_preparatory_class_member_a_pinned_hunk_uses_reads_prepared(tmp_path: Path) -> None:
    """Rule 6 (the fourth look's Then): a preparatory commit's added class-body member, used by a pinned hunk of the
    fix through its class, reads `prepared`, exit 0."""
    config = "class Config:\n    limit = 1\n    extra = 2"
    seed = _blocks("class Config:\n    limit = 1", "def answer():\n    return 1", _OTHER, "UNUSED = 1")
    fix = _Fix(tmp_path, {_CORE_PY: seed, _TESTS_PY: _TEST_ANSWER}, ("DW-u-2",))
    fix.put({_CORE_PY: _blocks(config, "def answer():\n    return 1", _OTHER, "UNUSED = 1")})
    fix.commit("prepare: a member")
    fix.put({_CORE_PY: _blocks(config, "def answer():\n    return Config.extra", _OTHER, "UNUSED = 1")})
    fix.close("DW-u-2", "test_answer")
    fix.commit("fix through the member")

    report = fix.prove("DW-u-2")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert ("core.py", "prepared", "prepared") in _hunk_verdicts(report)


def test_a_preparatory_import_a_pinned_hunk_uses_reads_prepared(tmp_path: Path) -> None:
    """Rule 6 (the fourth look's Then): a preparatory commit's added import binding, used by a pinned hunk of the fix
    through that binding, reads `prepared`, exit 0."""
    seed = _blocks("from alpha.util import base", "def answer():\n    return 1", _OTHER, "UNUSED = 1")
    fix = _Fix(tmp_path, {_CORE_PY: seed, _UTIL_PY: _UTIL_COMPUTE, _TESTS_PY: _TEST_ANSWER}, ("DW-u-3",))
    fix.put({_CORE_PY: _blocks("from alpha.util import base, compute", "def answer():\n    return 1", _OTHER,
                               "UNUSED = 1")})  # fmt: skip
    fix.commit("prepare: an import")
    fix.put({_CORE_PY: _blocks("from alpha.util import base, compute", "def answer():\n    return compute()", _OTHER,
                               "UNUSED = 1")})  # fmt: skip
    fix.close("DW-u-3", "test_answer")
    fix.commit("fix through the imported name")

    report = fix.prove("DW-u-3")

    assert report.exit_code == prove_row.EXIT_PROVED, report.message
    assert ("core.py", "prepared", "prepared") in _hunk_verdicts(report)


def test_a_row_merged_in_from_origin_main_is_not_judged(tmp_path: Path) -> None:
    """Story 157.2 (the verb's rows; the Then-list): a merge of `origin/main` brings no row, since the base holds it
    already, so only the row the branch itself resolves is judged."""
    tests = _TEST_ANSWER + "\n\ndef test_other():\n    assert core.other() == 'p'\n"
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: tests}, ("DW-o-1", "DW-o-2"))
    _git(fix.path, "checkout", "-q", "main")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 1", "def other():\n    return 'p'", "UNUSED = 1")})
    fix.close("DW-o-1", "test_other")
    _git(fix.path, "update-ref", "refs/remotes/origin/main", fix.commit("origin/main resolves row o-1"))
    _git(fix.path, "checkout", "-q", "burn-down")
    _git(fix.path, "merge", "-q", "--no-ff", "--no-edit", "refs/remotes/origin/main")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", "def other():\n    return 'p'", "UNUSED = 1")})
    fix.close("DW-o-2", "test_answer")
    fix.commit("the branch resolves row o-2")

    report, rows = _lane(fix)

    assert list(rows) == ["DW-o-2"], list(rows)
    assert report["exit_code"] == prove_row.EXIT_PROVED, report


# --- Story 157.2: the lane's fixtures (prove-rows --per-hunk) ----------------------------------------------------------


def test_the_lane_proves_a_pure_add_some_nodes_error_on_when_a_pinned_hunk_uses_it(tmp_path: Path) -> None:
    """Story 157.2 (D63, the sixth look's Q): a pure-add helper one node errors on while the other passes reads
    `name-error`, and the row is proved when a pinned hunk uses it."""
    tests = _TEST_ANSWER + "\n\ndef test_other():\n    assert core.other() == 'o'\n"
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: tests}, ("DW-n-1",))
    fix.put(
        {_CORE_PY: _blocks("def answer():\n    return helper()", _OTHER, "UNUSED = 1", "def helper():\n    return 2")}
    )
    fix.close("DW-n-1", "test_answer", "test_other")
    fix.commit("fix through a helper only one node reaches")

    report, rows = _lane(fix)

    assert report["exit_code"] == prove_row.EXIT_PROVED, report
    hunks = rows["DW-n-1"]["hunks"]
    (named,) = [h for h in hunks if h["why"] == "name-error"]
    (pinned,) = [h for h in hunks if h["verdict"] == "pinned"]
    results = {str(r["node"]).split("::")[-1]: r["result"] for r in named["results"]}
    assert results == {"test_answer": "unjudged", "test_other": "passes"} and named["used_by"] == [_key(pinned)]


def test_the_lane_reds_a_pure_add_some_nodes_error_on_when_no_pinned_hunk_uses_it(tmp_path: Path) -> None:
    """Story 157.2 (D63, D55): the same mixed pure add, used by no pinned hunk, reads `unpinned`
    (`name-error, uncovered`) and reds the lane."""
    tests = _TEST_ANSWER + "\n\ndef test_helper():\n    assert core.helper() == 3\n"
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: _TEST_ANSWER}, ("DW-n-2",))
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1", "def helper():\n    return 3"),
             _TESTS_PY: tests})  # fmt: skip
    fix.close("DW-n-2", "test_answer", "test_helper")
    fix.commit("fix, with a helper only a test reaches")

    report, rows = _lane(fix)

    assert report["exit_code"] == prove_row.EXIT_NOT_PROVED, report
    (named,) = [h for h in rows["DW-n-2"]["hunks"] if h["why"] == "name-error, uncovered"]
    results = {str(r["node"]).split("::")[-1]: r["result"] for r in named["results"]}
    assert results == {"test_answer": "passes", "test_helper": "unjudged"}, named


def test_the_lane_proves_a_row_fixed_in_two_commits_the_second_re_citing_it(tmp_path: Path) -> None:
    """Story 157.2 (D64): a row fixed in two commits, the second re-citing it, is one fix judged at the second's tree;
    the first is never its preparation (where its hunk, not a pure add, would read `unpinned`)."""
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: _TEST_ANSWER}, ("DW-n-3",))
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1")})
    fix.close("DW-n-3", "test_answer")
    first = fix.commit("a first fix")
    fix.put({_CORE_PY: _blocks("def answer():\n    return 1 + 1", _OTHER, "UNUSED = 1")})
    _recite(fix, "DW-n-3", "test_answer", note="the review's follow-up")
    second = fix.commit("the review's follow-up re-cites the row")

    report, rows = _lane(fix)

    assert report["exit_code"] == prove_row.EXIT_PROVED, report
    assert rows["DW-n-3"]["fix_commits"] == [first, second] and rows["DW-n-3"]["window"]["commits"] == []


def test_the_lane_proves_a_row_whose_test_only_follow_up_re_cites_it_with_a_new_node(tmp_path: Path) -> None:
    """Story 157.2 (the seventh look's M-b): a test-only follow-up that re-cites the row with a new node in an
    existing test file joins its fix, and its node runs at the follow-up's tree."""
    fix = _Fix(tmp_path, {_CORE_PY: _CORE_BASE, _TESTS_PY: "def test_nothing():\n    pass\n"}, ("DW-n-4",))
    fix.put({_CORE_PY: _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1")})
    fix.close("DW-n-4", "test_nothing")
    code = fix.commit("fix, with a vacuous test")
    fix.put({_TESTS_PY: "def test_nothing():\n    pass\n\n\n" + _TEST_ANSWER})
    fix.close("DW-n-4", "test_answer")
    follow = fix.commit("a test-only follow-up names a node of its own")

    report, rows = _lane(fix)

    assert report["exit_code"] == prove_row.EXIT_PROVED, report
    assert rows["DW-n-4"]["fix_commits"] == [code, follow] and rows["DW-n-4"]["nodes"] == [
        "tests/test_core.py::test_answer"
    ]


def test_the_lane_proves_a_row_whose_fix_hunk_only_adds_an_import_its_pinned_hunk_uses(tmp_path: Path) -> None:
    """Story 157.2 (G3, ruling D62): a branch whose fix commit's hunk only adds an import its pinned hunk uses passes
    the lane."""
    seed = _blocks("from alpha.util import base", "def answer():\n    return 1", _OTHER, "UNUSED = 1")
    fix = _Fix(tmp_path, {_CORE_PY: seed, _UTIL_PY: _UTIL_COMPUTE, _TESTS_PY: _TEST_ANSWER}, ("DW-n-5",))
    fix.put({_CORE_PY: _blocks("from alpha.util import base, compute", "def answer():\n    return compute()", _OTHER,
                               "UNUSED = 1")})  # fmt: skip
    fix.close("DW-n-5", "test_answer")
    fix.commit("fix through an imported name")

    report, rows = _lane(fix)

    assert report["exit_code"] == prove_row.EXIT_PROVED, report
    assert ("core.py", "not-judged", "name-error") in _row_verdicts(rows["DW-n-5"])


# --- The ledger move (steward Story 164.3's conversion) is not a fix ---
#
# The wave's full preflight (2026-12-17) read 372 rows as fixed in the range: the conversion moved every station's
# ledger into the program store, so the range's base held no ledger at the store's path and every fixed row read as
# new. A row is fixed in the range only when no ledger of its station at the base held that ``fixed`` value already.

#: A station's ledger before the program store: its v6 project's planning folder, the path the conversion moved.
_V6_LEDGER = "/".join(("_bmad-output", "projects", "pyforge-alpha", "planning-artifacts", "deferred-work-ledger.md"))
_CORE_FIXED = _blocks("def answer():\n    return 2", _OTHER, "UNUSED = 1")
_OTHER_FIXED = _blocks("def answer():\n    return 2", "def other():\n    return 'p'", "UNUSED = 1")
_TEST_OTHER = _TEST_ANSWER + "\n\ndef test_other():\n    assert core.other() == 'p'\n"


class _Moved(_Fix):
    """A ``_Fix`` whose ``origin/main`` holds the ledger at its v6 path with ``fixed_at_base`` rows fixed there, and
    whose branch ``move``s it into the program store as the conversion did, a file outside the planning files changed
    beside it (the real move changed the custom BMAD config)."""

    def __init__(self, tmp_path: Path, rows: tuple[str, ...], fixed_at_base: tuple[str, ...]) -> None:
        self.ledger_path = _V6_LEDGER
        super().__init__(tmp_path, {_CORE_PY: _CORE_FIXED, _TESTS_PY: _TEST_ANSWER}, rows)
        for ident in fixed_at_base:
            self.close(ident, "test_answer")
        self.base = self.commit("main closes its rows")
        _git(self.path, "update-ref", "refs/remotes/origin/main", self.base)

    def commit(self, message: str) -> str:
        _write(self.path, self.ledger_path, self.ledger())
        return _commit(self.path, message)

    def move(self) -> str:
        self.path.joinpath(*_LEDGER.split("/")).parent.mkdir(parents=True, exist_ok=True)
        _git(self.path, "mv", self.ledger_path, _LEDGER)
        self.ledger_path = _LEDGER
        _write(self.path, "settings/program.toml", "[core]\nmoved = true\n")
        return self.commit("convert the planning projects into the program store")


def test_prove_rows_never_judges_a_row_its_ledger_held_fixed_at_the_base_before_the_move(tmp_path: Path) -> None:
    """A planted move of already-fixed rows: the base's v6 ledger holds them fixed, so the range fixes none and the
    lane judges no row (and the preflight installs no environment for one)."""
    fix = _Moved(tmp_path, ("DW-v-held", "DW-v-open"), fixed_at_base=("DW-v-held",))
    fix.move()

    report, rows = _lane(fix)

    assert sorted(rows) == [] and report["exit_code"] == prove_row.EXIT_PROVED, report
    assert prove_row.branch_environments(fix.path) == []


def test_prove_rows_judges_a_row_the_range_fixes_after_its_ledger_moved(tmp_path: Path) -> None:
    """A row the base's v6 ledger held open and the range fixes in the store's ledger is still judged, and proved at
    its own fix commit; the moved row the base held fixed beside it is not."""
    fix = _Moved(tmp_path, ("DW-v-held", "DW-v-new"), fixed_at_base=("DW-v-held",))
    fix.move()
    fix.put({_CORE_PY: _OTHER_FIXED, _TESTS_PY: _TEST_OTHER})
    fix.close("DW-v-new", "test_other")
    fixed = fix.commit("fix the other row in the moved ledger")

    report, rows = _lane(fix)

    assert sorted(rows) == ["DW-v-new"], report["message"]
    assert report["exit_code"] == prove_row.EXIT_PROVED, rows["DW-v-new"]["message"]
    assert rows["DW-v-new"]["fix_commits"] == [fixed]


def test_prove_rows_judges_a_moved_row_whose_fixed_line_the_range_rewrites_by_its_new_line(tmp_path: Path) -> None:
    """A row the base's v6 ledger held fixed, moved, then re-fixed in the range with its ``fixed`` line rewritten to
    name a new node, is judged by the new line: its node, and its own fix commit alone (the move, which changed a
    file outside the planning files and carried the old line, is no fix-writing commit of the row)."""
    fix = _Moved(tmp_path, ("DW-v-held", "DW-v-refixed"), fixed_at_base=("DW-v-held", "DW-v-refixed"))
    fix.move()
    fix.put({_CORE_PY: _OTHER_FIXED, _TESTS_PY: _TEST_OTHER})
    fix.rows["DW-v-refixed"] = []
    fix.close("DW-v-refixed", "test_other")
    refix = fix.commit("re-fix the row and rewrite its fixed line")

    report, rows = _lane(fix)

    assert sorted(rows) == ["DW-v-refixed"], report["message"]
    row = rows["DW-v-refixed"]
    assert row["exit_code"] == prove_row.EXIT_PROVED, row["message"]
    assert row["nodes"] == ["tests/test_core.py::test_other"] and row["fix_commits"] == [refix], row
