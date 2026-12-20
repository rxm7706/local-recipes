"""Doctor Story 78.1 (DOCTOR-CAP-29 and DOCTOR-CAP-102, amended 2026-11-30; row
DW-doctor-cursor-pilot-2026-11-30-1): a resolution line a branch writes cites only what exists.

``hunk-survival`` resolves each citation of each ``resolution:`` line its range wrote that still stands on a row
resolved at head (ruling D69) --
a path among head's tracked files with its line or symbol, a test node's file and its ``def``, a bare test name some
tracked ``*.py`` file defines, a SHA that is an ancestor of head -- and fails a ``fixed:`` line written by a commit
that changes only planning files unless it names a commit that changed code. A line dated, and written by a commit
dated, before ``RESOLUTION_EVIDENCE_CUTOFF`` is grandfathered and counted. The codes: ``hunk-survival-citation`` and
``hunk-survival-unbacked-fix``.

Two kinds of case. The in-process cases call the parser and the resolving helpers directly, each importing its new
name inside its own body, so on the unchanged source each fails alone. The row nodes (``test_row_*``) run the source
as a subprocess through ``doctor_source_child.run_source_child``, which asserts first that the child did not crash
(rulings D45, D49 and D54), on a real git repository built under ``tmp_path`` with pinned commit dates. This module
reads nothing of the repository it lives in, so it runs in the package half of the doctor suite.
"""

from __future__ import annotations

import ast
import json
import os
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

import pytest
from doctor_source_child import ROW_NODE_MODULES, run_source_child

from pyforge.doctor.sources import hunk_survival, store

#: ``RESOLUTION_EVIDENCE_CUTOFF``, written out: a row node never imports the name, so a fixture is dated by text.
_ON_CUTOFF = "2026-12-01"
_BEFORE_CUTOFF = "2026-11-20"

_CITATION = "hunk-survival-citation"
_UNBACKED = "hunk-survival-unbacked-fix"

# `cli_bridge.run_git` reads os.environ at call time, so an inherited GIT_DIR must not decide what a gather sees.
_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)


@pytest.fixture(autouse=True)
def _isolate_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


# Tracked paths are spelled as joins (steward's trigger-map scan reads a bare tracked-path literal as a read of the
# live tree, and this module reads none).
#: Doctor Story 83.7: the row's ledger is doctor's initiative ledger, where the store adapter puts it.
_LEDGER = store.deferred_work_ledger_rel("doctor")
_CODE = "/".join(("src", "app", "core.py"))
_TESTS = "/".join(("tests", "test_core.py"))
#: A tracked directory whose name is shaped like a host name (78.1 review, L3).
_RECIPE = "/".join(("recipes", "jaraco.classes", "recipe.yaml"))


def _git(repo: Path, *args: str, day: str | None = None) -> str:
    env = dict(os.environ)
    if day is not None:
        stamp = f"{day}T12:00:00+00:00"
        env.update(GIT_AUTHOR_DATE=stamp, GIT_COMMITTER_DATE=stamp)
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True, env=env).stdout


def _write(repo: Path, rel: str, text: str) -> None:
    path = repo.joinpath(*rel.split("/"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _code(version: str) -> str:
    """Thirty lines that define ``alpha`` and ``beta``; ``version`` changes one returned value."""
    lines = ['"""core."""', "", "", "def alpha():", f"    return {version!r}", "", "", "def beta():", "    return 2"]
    lines += [f"# line {n}" for n in range(len(lines) + 1, 31)]
    return "\n".join(lines) + "\n"


_TEST_MODULE = "def test_alpha():\n    assert True\n\n\ndef test_beta_case():\n    assert True\n"


@dataclass
class _Row:
    status: str = "open"
    resolutions: list[str] = field(default_factory=list)


def _ledger(rows: dict[str, _Row]) -> str:
    out = ["# Deferred work", ""]
    for ident, row in rows.items():
        out += [f"## {ident}: a finding", f"- location: `{_CODE}`", f"  status: {row.status}"]
        out += [f"  resolution: {text}" for text in row.resolutions]
        out.append("")
    return "\n".join(out)


class _Repo:
    """A fixture repository: ``origin/main`` at its seed, a branch on top, every commit dated by ``day``."""

    def __init__(self, tmp_path: Path, rows: dict[str, _Row], *, ledger: str = _LEDGER) -> None:
        self.path = tmp_path / "repo"
        self.path.mkdir(parents=True)
        self.rows = rows
        self.ledger = ledger
        self.preface = ""
        self.version = 0
        for args in (
            ("init", "-q", "--initial-branch=main"),
            ("config", "user.email", "doctor-test@example.com"),
            ("config", "user.name", "Doctor Test"),
            ("config", "commit.gpgsign", "false"),
            ("config", "core.hooksPath", "/dev/null"),
        ):
            _git(self.path, *args)
        _write(self.path, _CODE, _code("v0"))
        _write(self.path, _TESTS, _TEST_MODULE)
        _write(self.path, _RECIPE, "".join(f"line: {n}\n" for n in range(1, 11)))
        (self.path / "img").mkdir()
        (self.path / "img" / "logo.png").write_bytes(b"\x89PNG\r\n\x1a\n\xff\xfe\x00binary")
        _write(self.path, self.ledger, _ledger(rows))
        self.base = self.commit("seed", _BEFORE_CUTOFF)
        _git(self.path, "update-ref", "refs/remotes/origin/main", self.base)
        _git(self.path, "checkout", "-q", "-b", "burn-down")

    def commit(self, message: str, day: str, *, code: bool = False) -> str:
        if code:
            self.version += 1
            _write(self.path, _CODE, _code(f"v{self.version}"))
        _write(self.path, self.ledger, self.preface + _ledger(self.rows))
        _git(self.path, "add", "-A")
        _git(self.path, "commit", "-q", "--allow-empty", "-m", message, day=day)
        return _git(self.path, "rev-parse", "HEAD").strip()

    def merge_side(self, day: str) -> str:
        """A side branch with one code change, merged into the branch with ``--no-ff``; the merge's SHA."""
        _git(self.path, "checkout", "-q", "-b", "side")
        self.commit("a code change on the side", day, code=True)
        _git(self.path, "checkout", "-q", "burn-down")
        _git(self.path, "merge", "-q", "--no-ff", "-m", "merge the side", "side", day=day)
        return _git(self.path, "rev-parse", "HEAD").strip()

    def move_ledger(self, to: str, day: str, *, preface: str = "") -> str:
        """Move the ledger to ``to`` as the v7 conversion did: a rename, no line changed. With ``preface`` the same
        commit also puts that text above the rows, so the file is rewritten as well as moved. The commit's SHA."""
        (self.path / to).parent.mkdir(parents=True, exist_ok=True)
        _git(self.path, "mv", self.ledger, to)
        self.ledger = to
        if preface:
            self.preface = preface
            _write(self.path, to, preface + _ledger(self.rows))
            _git(self.path, "add", to)
        _git(self.path, "commit", "-q", "-m", "move the ledger", day=day)
        return _git(self.path, "rev-parse", "HEAD").strip()

    def resolve(self, ident: str, line: str) -> None:
        self.rows[ident].status = "resolved"
        self.rows[ident].resolutions.append(line)


def _row_findings(repo: _Repo) -> tuple[int, list[dict]]:
    """Run the source as a subprocess, through the crash guard, and return its exit code and JSON findings."""
    result = run_source_child(
        ["-m", "pyforge.doctor.sources", "hunk-survival", "--base", repo.base, "--head", "HEAD", "--json"],
        repo.path,
    )
    assert result.returncode in (0, 2), result.stdout[-2000:] + result.stderr[-2000:]
    return result.returncode, json.loads(result.stdout)


def _failed(findings: list[dict], check: str) -> dict[str, dict]:
    return {f["evidence"]["id"]: f for f in findings if f["check"] == check and f["status"] == "fail"}


def _ok(findings: list[dict], check: str) -> list[dict]:
    return [f for f in findings if f["check"] == check and f["status"] == "ok"]


# ---------------------------------------------------------------------------------------------------------------
# The row nodes: the source as a subprocess, judged on its exit code and JSON.
# ---------------------------------------------------------------------------------------------------------------

_GOOD = f"`{_CODE}:5`; `tests/test_core.py::test_alpha`"


def test_row_citation_pass_fails_each_line_whose_citation_does_not_exist(tmp_path: Path) -> None:
    rows = {f"DW-p-{n}": _Row() for n in range(1, 11)}
    repo = _Repo(tmp_path, rows)
    repo.resolve("DW-p-1", f"{_ON_CUTOFF} — fixed: {_GOOD}")
    repo.resolve("DW-p-2", f"{_ON_CUTOFF} — fixed: `src/app/missing.py:4`; `tests/test_core.py::test_alpha`")
    repo.resolve("DW-p-3", f"{_ON_CUTOFF} — fixed: `{_CODE}:999`; `tests/test_core.py::test_alpha`")
    repo.resolve("DW-p-4", f"{_ON_CUTOFF} — fixed: `{_CODE}::gamma`; `tests/test_core.py::test_alpha`")
    repo.resolve("DW-p-5", f"{_ON_CUTOFF} — fixed: `{_CODE}:5`; `tests/test_core.py::test_gone`")
    repo.resolve("DW-p-6", f"{_ON_CUTOFF} — fixed: `{_CODE}:5`; `test_nowhere_defined`")
    repo.resolve("DW-p-7", f"{_ON_CUTOFF} — already fixed: deadbeef12 holds it")
    # Backdated: the line says 2026-11-20, but the commit that writes it is dated on the cutoff.
    repo.resolve("DW-p-8", f"{_BEFORE_CUTOFF} — fixed: `src/app/also_missing.py:1`; `tests/test_core.py::test_alpha`")
    repo.resolve("DW-p-9", f"{_ON_CUTOFF} — fixed: `core.py:5` and `app/core.py::beta`; `test_beta*`")
    # The same bad text twice in one commit is one line to judge (the re-review's L1).
    repo.resolve("DW-p-10", f"{_ON_CUTOFF} — fixed: `src/app/twice.py:1`; `tests/test_core.py::test_alpha`")
    repo.rows["DW-p-10"].resolutions.append(repo.rows["DW-p-10"].resolutions[0])
    repo.commit("fix and close", _ON_CUTOFF, code=True)

    code, findings = _row_findings(repo)

    assert code == 2
    failed = _failed(findings, _CITATION)
    assert set(failed) == {"DW-p-2", "DW-p-3", "DW-p-4", "DW-p-5", "DW-p-6", "DW-p-7", "DW-p-8", "DW-p-10"}
    assert len([f for f in findings if f["check"] == _CITATION and f["evidence"].get("id") == "DW-p-10"]) == 1
    named = {ident: [c["citation"] for c in f["evidence"]["citations"]] for ident, f in failed.items()}
    assert named["DW-p-2"] == ["src/app/missing.py:4"]
    assert named["DW-p-3"] == [f"{_CODE}:999"]
    assert named["DW-p-4"] == [f"{_CODE}::gamma"]
    assert named["DW-p-5"] == ["tests/test_core.py::test_gone"]
    assert named["DW-p-6"] == ["test_nowhere_defined"]
    assert named["DW-p-7"] == ["deadbeef12"]
    assert named["DW-p-8"] == ["src/app/also_missing.py:1"]
    commit = _git(repo.path, "rev-parse", "HEAD").strip()
    assert all(f["evidence"]["commit"] == commit for f in failed.values())
    assert not _ok(findings, _CITATION)
    assert not _failed(findings, _UNBACKED)


def test_row_unbacked_fix_fails_a_planning_only_fixed_line_that_names_no_code_commit(tmp_path: Path) -> None:
    rows = {f"DW-u-{n}": _Row() for n in range(1, 4)}
    repo = _Repo(tmp_path, rows)
    code_commit = repo.commit("a code change", _ON_CUTOFF, code=True)
    repo.resolve("DW-u-1", f"{_ON_CUTOFF} — fixed: {_GOOD}")
    repo.resolve("DW-u-2", f"{_ON_CUTOFF} — fixed: {code_commit[:12]} at {_GOOD}")
    repo.resolve("DW-u-3", f"{_ON_CUTOFF} — already fixed: `{_CODE}:5`")
    planning = repo.commit("close three rows, ledger only", _ON_CUTOFF)

    code, findings = _row_findings(repo)

    assert code == 2
    unbacked = _failed(findings, _UNBACKED)
    assert set(unbacked) == {"DW-u-1"}, sorted(unbacked)
    assert unbacked["DW-u-1"]["evidence"]["commit"] == planning
    assert not _failed(findings, _CITATION)
    assert len(_ok(findings, _CITATION)) == 0


def test_row_citation_pass_reports_its_counts_and_leaves_urls_run_ids_hosts_and_modules_alone(
    tmp_path: Path,
) -> None:
    rows = {"DW-g-1": _Row(), "DW-g-2": _Row(), "DW-g-3": _Row()}
    repo = _Repo(tmp_path, rows)
    # Grandfathered: the line and the commit that writes it both predate the cutoff, so its bad citations are counted.
    repo.resolve("DW-g-1", f"{_BEFORE_CUTOFF} — fixed: `src/app/nowhere.py:1`; `test_nothing_here`")
    repo.commit("an old fix", _BEFORE_CUTOFF, code=True)
    repo.resolve(
        "DW-g-2",
        f"{_ON_CUTOFF} — fixed: `{_CODE}:5` (see https://example.com:8080/x, run 36851139248, "
        "ghcr.io/org/image:1, pyforge.doctor.sources.factory::gather); `tests/test_core.py::test_alpha`",
    )
    repo.resolve("DW-g-3", f"{_ON_CUTOFF} — obsolete: `{_CODE}::beta` is gone from the plan")
    repo.commit("a new fix", _ON_CUTOFF, code=True)

    code, findings = _row_findings(repo)

    assert code == 0, findings
    assert not _failed(findings, _CITATION)
    assert not _failed(findings, _UNBACKED)
    (ok,) = _ok(findings, _CITATION)
    assert ok["evidence"]["judged"] == 2
    assert sorted(ok["evidence"]["judged_rows"]) == ["DW-g-2", "DW-g-3"]
    assert ok["evidence"]["grandfathered"] == 1


def test_row_a_line_the_branch_corrected_is_judged_as_corrected(tmp_path: Path) -> None:
    rows = {"DW-c-1": _Row(), "DW-c-2": _Row()}
    repo = _Repo(tmp_path, rows)
    repo.resolve("DW-c-1", f"{_ON_CUTOFF} — fixed: `src/app/typo.py:2`; `tests/test_core.py::test_alpha`")
    repo.resolve("DW-c-2", f"{_ON_CUTOFF} — fixed: `src/app/typo.py:2`; `tests/test_core.py::test_alpha`")
    fix = repo.commit("fix, with a typo in two closure lines", _ON_CUTOFF, code=True)
    # Ruling D69: DW-c-1's line is corrected in place, so the bad text stands no more; DW-c-2 keeps its bad line beside
    # a new one. A ledger-only correction names the fix commit, as every planning-only `fixed:` line must.
    repo.rows["DW-c-1"].resolutions = [f"{_ON_CUTOFF} — fixed: {fix[:12]} at {_GOOD}"]
    repo.rows["DW-c-2"].resolutions.append(f"{_ON_CUTOFF} — fixed: {fix[:12]} at {_GOOD}")
    repo.commit("correct the closure lines", _ON_CUTOFF)

    code, findings = _row_findings(repo)

    assert code == 2
    assert not [f for f in findings if f["evidence"].get("id") == "DW-c-1" and f["status"] == "fail"], findings
    failed = _failed(findings, _CITATION)
    assert set(failed) == {"DW-c-2"}, sorted(failed)
    assert [f["check"] for f in findings if f["evidence"].get("id") == "DW-c-2" and f["status"] == "fail"] == [
        _CITATION
    ]
    assert "correct the line this branch wrote" in failed["DW-c-2"]["message"]


def test_row_a_citation_of_a_file_that_is_not_text_fails_only_its_line(tmp_path: Path) -> None:
    rows = {"DW-b-1": _Row(), "DW-b-2": _Row(), "DW-b-3": _Row()}
    repo = _Repo(tmp_path, rows)
    repo.resolve("DW-b-1", f"{_ON_CUTOFF} — fixed: `src/app/nonexistent.py:9999`; `tests/test_core.py::test_gone`")
    repo.resolve("DW-b-2", f"{_ON_CUTOFF} — fixed: `img/logo.png:1`; `tests/test_core.py::test_alpha`")
    repo.resolve("DW-b-3", f"{_ON_CUTOFF} — fixed: `{_CODE}:5`; `img/logo.png::test_alpha`")
    repo.commit("fix and close", _ON_CUTOFF, code=True)

    code, findings = _row_findings(repo)

    assert code == 2
    assert not [f for f in findings if f["check"] == "hunk-survival-unevaluable"]
    failed = _failed(findings, _CITATION)
    assert set(failed) == {"DW-b-1", "DW-b-2", "DW-b-3"}, sorted(failed)
    assert "cannot be read as text" in failed["DW-b-2"]["evidence"]["citations"][0]["reason"]
    assert failed["DW-b-3"]["evidence"]["citations"][0]["citation"] == "img/logo.png::test_alpha"


def test_row_a_planning_only_fixed_line_that_names_its_landing_merge_is_backed(tmp_path: Path) -> None:
    rows = {"DW-m-1": _Row()}
    repo = _Repo(tmp_path, rows)
    merge = repo.merge_side(_ON_CUTOFF)
    repo.resolve("DW-m-1", f"{_ON_CUTOFF} — fixed: landed in merge {merge[:12]}, {_GOOD}")
    repo.commit("close the row, ledger only", _ON_CUTOFF)

    code, findings = _row_findings(repo)

    assert code == 0, findings
    assert not _failed(findings, _UNBACKED)


def test_row_a_tail_path_under_a_host_shaped_directory_is_judged(tmp_path: Path) -> None:
    rows = {"DW-d-1": _Row(), "DW-d-2": _Row()}
    repo = _Repo(tmp_path, rows)
    repo.resolve("DW-d-1", f"{_ON_CUTOFF} — fixed: `jaraco.classes/recipe.yaml:99`; `tests/test_core.py::test_alpha`")
    repo.resolve("DW-d-2", f"{_ON_CUTOFF} — fixed: `jaraco.classes/recipe.yaml:10`; `tests/test_core.py::test_alpha`")
    repo.commit("fix and close", _ON_CUTOFF, code=True)

    code, findings = _row_findings(repo)

    assert code == 2
    failed = _failed(findings, _CITATION)
    assert set(failed) == {"DW-d-1"}, sorted(failed)
    assert failed["DW-d-1"]["evidence"]["citations"][0]["citation"] == "jaraco.classes/recipe.yaml:99"


# ---------------------------------------------------------------------------------------------------------------
# The in-process cases: the parser and the helpers, each new name imported inside the test body.
# ---------------------------------------------------------------------------------------------------------------


def test_a_line_dated_on_the_cutoff_is_judged_even_in_a_commit_dated_before_it(tmp_path: Path) -> None:
    repo = _Repo(tmp_path, {"DW-e-1": _Row()})
    repo.resolve("DW-e-1", f"{_ON_CUTOFF} — fixed: `src/app/missing.py:3`; `tests/test_core.py::test_alpha`")
    repo.commit("an early commit with a line dated on the cutoff", _BEFORE_CUTOFF, code=True)

    findings = hunk_survival.gather(repo.path, base=repo.base, head="HEAD")

    assert {f.evidence["id"] for f in findings if f.check == _CITATION and f.status.value == "fail"} == {"DW-e-1"}


def test_a_ledger_only_correction_that_names_no_code_commit_is_unbacked(tmp_path: Path) -> None:
    repo = _Repo(tmp_path, {"DW-t-1": _Row()})
    repo.resolve("DW-t-1", f"{_ON_CUTOFF} — fixed: `src/app/typo.py:2`; `tests/test_core.py::test_alpha`")
    repo.commit("fix, with a typo", _ON_CUTOFF, code=True)
    repo.rows["DW-t-1"].resolutions = [f"{_ON_CUTOFF} — fixed: {_GOOD}"]
    repo.commit("correct the line, ledger only, naming no SHA", _ON_CUTOFF)

    findings = hunk_survival.gather(repo.path, base=repo.base, head="HEAD")

    failed = {(f.check, f.evidence.get("id")) for f in findings if f.status.value == "fail"}
    assert failed == {(_UNBACKED, "DW-t-1")}, failed


def test_an_unreadable_committer_date_is_a_cannot_evaluate_warn(tmp_path: Path) -> None:
    repo, _code_commit, planning = _helper_repo(tmp_path)

    class _NoDate(hunk_survival._Repo):
        def git(self, *args: str) -> str | None:
            return "" if args[:2] == ("show", "-s") else super().git(*args)

    with pytest.raises(hunk_survival._Unevaluable):
        hunk_survival._commit_day(_NoDate(repo.target), planning)


def test_the_evidence_cutoff_is_the_day_the_rule_landed() -> None:
    from pyforge.doctor.sources.chain import RESOLUTION_EVIDENCE_CUTOFF

    assert RESOLUTION_EVIDENCE_CUTOFF == _ON_CUTOFF


@pytest.mark.parametrize(
    ("value", "paths", "nodes", "shas"),
    [
        pytest.param(
            "2026-12-01 — fixed: `a/b.py:3` and `c.toml:4-9`, `x/y.py::sym`; `tests/t.py::test_a` (9c3a1b2d4e)",
            ("a/b.py:3", "c.toml:4-9", "x/y.py::sym"),
            ("tests/t.py::test_a",),
            ("9c3a1b2d4e",),
            id="each-kind",
        ),
        pytest.param("fixed: see https://example.com:8080/a.py:3", (), (), (), id="url-with-port"),
        pytest.param("fixed: CI run 36851139248 went green", (), (), (), id="all-digit-run-id"),
        pytest.param("fixed: pulls ghcr.io/org/image:1 now", (), (), (), id="host-prefixed"),
        pytest.param("fixed: `pyforge.doctor.sources.factory::gather`", (), (), (), id="dotted-module"),
        pytest.param("fixed: `test_only_a_name`", (), ("test_only_a_name",), (), id="bare-test-name"),
        pytest.param("fixed: see //example.com/a.py:3", (), (), (), id="scheme-less-url"),
    ],
)
def test_resolution_line_citations_finds_paths_nodes_and_shas(
    value: str, paths: tuple[str, ...], nodes: tuple[str, ...], shas: tuple[str, ...]
) -> None:
    from pyforge.doctor.sources.chain import resolution_line_citations

    assert resolution_line_citations(value, frozenset({".py", ".toml", ".md"})) == (paths, nodes, shas)


def _helper_repo(tmp_path: Path) -> tuple[hunk_survival._Repo, str, str]:
    """A two-commit repository for the helpers: a code commit, then a ledger-only commit."""
    repo = _Repo(tmp_path, {"DW-h-1": _Row()})
    code_commit = repo.commit("a code change", _ON_CUTOFF, code=True)
    repo.resolve("DW-h-1", f"{_ON_CUTOFF} — already fixed: {code_commit[:12]}")
    planning = repo.commit("ledger only", _ON_CUTOFF)
    return hunk_survival._Repo(repo.path), code_commit, planning


@pytest.mark.parametrize(
    ("citation", "unresolved"),
    [
        pytest.param(f"{_CODE}:5", False, id="line-exists"),
        pytest.param("app/core.py:30", False, id="tail-path-last-line"),
        pytest.param("src/app/missing.py:4", True, id="no-such-path"),
        pytest.param(f"{_CODE}:31", True, id="past-the-last-line"),
        pytest.param(f"{_CODE}:5-40", True, id="range-past-the-last-line"),
        pytest.param(f"{_CODE}::beta", False, id="symbol-exists"),
        pytest.param(f"{_CODE}::gamma", True, id="missing-symbol"),
        pytest.param(f"{_CODE}::alph", True, id="symbol-is-a-whole-word"),
        pytest.param("core/app.py:1", True, id="directories-out-of-order"),
    ],
)
def test_a_path_citation_resolves_in_heads_tree(tmp_path: Path, citation: str, unresolved: bool) -> None:
    repo, _, head = _helper_repo(tmp_path)

    reason = hunk_survival._unresolved_path(repo, head, citation)

    assert (reason is not None) is unresolved, reason


@pytest.mark.parametrize(
    ("node", "unresolved"),
    [
        pytest.param("tests/test_core.py::test_alpha", False, id="node-exists"),
        pytest.param("pytest tests/test_core.py::test_alpha -q", False, id="node-in-a-command"),
        pytest.param("tests/test_core.py::test_alpha[case-1]", False, id="parametrize-id-dropped"),
        pytest.param("tests/test_core.py::test_beta*", False, id="star-is-a-prefix"),
        pytest.param("tests/test_core.py::test_gone", True, id="def-gone"),
        pytest.param("tests/missing.py::test_alpha", True, id="file-gone"),
        pytest.param("test_beta_case", False, id="bare-name-defined"),
        pytest.param("test_nowhere_defined", True, id="bare-name-undefined"),
        pytest.param("::test_alpha", False, id="pathless-node"),
    ],
)
def test_a_test_node_resolves_to_a_def_at_head(tmp_path: Path, node: str, unresolved: bool) -> None:
    repo, _, head = _helper_repo(tmp_path)

    reason = hunk_survival._unresolved_node(repo, head, node)

    assert (reason is not None) is unresolved, reason


def test_a_sha_resolves_only_to_an_ancestor_of_head(tmp_path: Path) -> None:
    repo, code_commit, head = _helper_repo(tmp_path)
    _git(repo.target, "checkout", "-q", "-b", "side", code_commit)
    _git(repo.target, "commit", "-q", "--allow-empty", "-m", "off the branch", day=_ON_CUTOFF)
    side = _git(repo.target, "rev-parse", "HEAD").strip()

    assert hunk_survival._unresolved_sha(repo, head, code_commit[:10]) is None
    assert hunk_survival._unresolved_sha(repo, head, "deadbeef12") is not None
    assert hunk_survival._unresolved_sha(repo, head, side[:12]) is not None


def test_a_named_commit_changes_code_only_outside_the_planning_files(tmp_path: Path) -> None:
    repo, code_commit, planning = _helper_repo(tmp_path)

    assert hunk_survival._changes_code(repo, code_commit[:12]) is True
    assert hunk_survival._changes_code(repo, planning) is False
    assert hunk_survival._changes_code(repo, "deadbeef12") is False


def test_a_commit_day_is_its_committer_date(tmp_path: Path) -> None:
    repo, _, planning = _helper_repo(tmp_path)

    assert hunk_survival._commit_day(repo, planning) == _ON_CUTOFF


def test_the_tracked_extensions_are_heads(tmp_path: Path) -> None:
    repo, _, head = _helper_repo(tmp_path)

    assert hunk_survival._tracked_extensions(repo, head) == frozenset({".py", ".md", ".yaml", ".png"})


# ---------------------------------------------------------------------------------------------------------------
# The crash guard's own cases (rulings D49 and D54; the fourth and fifth looks' Lows and Mediums).
# ---------------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("script", "line"),
    [
        pytest.param("raise ImportError('cannot import name x')", "ImportError: cannot import name x", id="import"),
        pytest.param(
            "e = RuntimeError('r'); e.add_note('a note'); raise e", "RuntimeError: r", id="a-note-is-never-read"
        ),
        pytest.param("raise RuntimeError('r') from NameError('n')", "RuntimeError: r", id="a-cause-is-never-read"),
        pytest.param(
            "raise ExceptionGroup('g', [ValueError('v')])", "ExceptionGroup: g (1 sub-exception)", id="a-group"
        ),
        pytest.param(
            "raise ExceptionGroup('g', [ValueError('v')]) from NameError('n')",
            "ExceptionGroup: g (1 sub-exception)",
            id="a-group-from-a-cause",
        ),
        pytest.param(
            "import json; print(json.dumps([{'check': 'x', 'status': 'warn', 'message': "
            "'x could not be evaluated here — ValueError: bad input', 'evidence': {'exception': 'ValueError'}}]))",
            "ValueError: bad input",
            id="a-gather-failure-warn",
        ),
    ],
)
def test_the_crash_guard_reads_the_final_exception_line(tmp_path: Path, script: str, line: str) -> None:
    with pytest.raises(AssertionError) as raised:
        run_source_child(["-c", script], tmp_path)

    assert str(raised.value) == f"crash: {line}"


def test_the_crash_guard_reads_a_coloured_traceback(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PYTHON_COLORS", "1")
    monkeypatch.setenv("FORCE_COLOR", "1")

    with pytest.raises(AssertionError) as raised:
        run_source_child(["-c", "raise ImportError('cannot import name x')"], tmp_path)

    assert str(raised.value) == "crash: ImportError: cannot import name x"


def test_the_crash_guard_lets_an_expected_line_and_a_clean_exit_through(tmp_path: Path) -> None:
    expected = run_source_child(["-c", "raise ValueError('on purpose')"], tmp_path, expect="ValueError: on purpose")
    clean = run_source_child(["-c", "print('[]')"], tmp_path)

    assert expected.returncode == 1
    assert clean.returncode == 0


def _starts_a_child(tree: ast.AST) -> list[int]:
    """Lines of a ``subprocess`` call whose arguments name ``sys.executable``."""
    starts: list[int] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        is_subprocess = (
            isinstance(func, ast.Attribute) and isinstance(func.value, ast.Name) and func.value.id == "subprocess"
        )
        if not is_subprocess:
            continue
        for arg in ast.walk(
            ast.Module(body=[ast.Expr(a) for a in [*node.args, *[k.value for k in node.keywords]]], type_ignores=[])
        ):
            if (
                isinstance(arg, ast.Attribute)
                and arg.attr == "executable"
                and isinstance(arg.value, ast.Name)
                and arg.value.id == "sys"
            ):
                starts.append(node.lineno)
                break
    return starts


def _names_sys_executable(tree: ast.AST) -> list[int]:
    """Lines that load ``sys.executable`` at all (78.1 review, L5: a child started through a list built first)."""
    return [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.Attribute)
        and node.attr == "executable"
        and isinstance(node.value, ast.Name)
        and node.value.id == "sys"
    ]


def test_every_row_node_module_starts_its_child_through_the_guard() -> None:
    here = Path(__file__).parent
    for name in ROW_NODE_MODULES:
        tree = ast.parse((here / name).read_text(encoding="utf-8"))
        assert not _starts_a_child(tree), f"{name} starts a doctor child outside run_source_child"
        assert not _names_sys_executable(tree), f"{name} names sys.executable outside run_source_child"


def test_the_ast_check_catches_a_child_started_through_a_list() -> None:
    tree = ast.parse("import subprocess, sys\ncmd = [sys.executable, '-m', 'x']\nsubprocess.run(cmd)\n")

    assert _names_sys_executable(tree) == [2]


def test_the_ast_check_catches_a_direct_child() -> None:
    tree = ast.parse("import subprocess, sys\nsubprocess.run([sys.executable, '-m', 'x'])\n")

    assert _starts_a_child(tree) == [2]


# ---------------------------------------------------------------------------------------------------------------
# Doctor Story 83.7: the ledger moved to its initiative's folder; a row closed before the move is history.
# ---------------------------------------------------------------------------------------------------------------

#: The ledger's path before the v7 conversion, and a story spec beside it the conversion retired.
_V6_LEDGER = "/".join(("_bmad-output", "projects", "pyforge-doctor", "planning-artifacts", "deferred-work-ledger.md"))
_V6_SPEC = "/".join(("_bmad-output", "projects", "pyforge-doctor", "planning-artifacts", "specs", "spec-1-1-x.md"))


def test_a_moved_ledgers_carried_lines_pass_and_its_new_line_is_judged(tmp_path: Path) -> None:
    """Then (doctor Story 83.7): a ledger the conversion moved carries its ``resolution:`` lines over unchanged, and
    CAP-102 judges a line once, when it is written; a line that cites a path under the old ``planning-artifacts/``
    passes, and a line written after the move, at the new home, is judged."""
    rows = {"DW-p-1": _Row(), "DW-p-2": _Row()}
    rows["DW-p-1"].status = "resolved"
    rows["DW-p-1"].resolutions.append(f"{_ON_CUTOFF} — fixed: `{_V6_SPEC}:3`; `tests/test_core.py::test_alpha`")
    repo = _Repo(tmp_path, rows, ledger=_V6_LEDGER)
    repo.move_ledger(_LEDGER, _ON_CUTOFF)
    repo.resolve("DW-p-2", f"{_ON_CUTOFF} — fixed: {_GOOD}")
    repo.commit("fix and close", _ON_CUTOFF, code=True)

    code, findings = _row_findings(repo)

    assert not _failed(findings, _CITATION), findings
    (ok,) = _ok(findings, _CITATION)
    assert ok["evidence"]["judged"] == 1
    assert ok["evidence"]["judged_rows"] == ["DW-p-2"]
    assert code == 0


def test_a_line_written_after_the_move_that_cites_the_old_planning_folder_fails(tmp_path: Path) -> None:
    """Then (doctor Story 83.7): a ``resolution:`` line added after the move that cites a path under the old
    ``planning-artifacts/`` FAILs ``hunk-survival-citation``."""
    repo = _Repo(tmp_path, {"DW-p-1": _Row()}, ledger=_V6_LEDGER)
    repo.move_ledger(_LEDGER, _ON_CUTOFF)
    repo.resolve("DW-p-1", f"{_ON_CUTOFF} — fixed: `{_V6_SPEC}:3`; `tests/test_core.py::test_alpha`")
    repo.commit("fix and close", _ON_CUTOFF, code=True)

    code, findings = _row_findings(repo)

    assert code == 2
    failed = _failed(findings, _CITATION)
    assert set(failed) == {"DW-p-1"}
    assert [c["citation"] for c in failed["DW-p-1"]["evidence"]["citations"]] == [f"{_V6_SPEC}:3"]


def test_a_closure_touching_only_the_initiative_folder_is_planning_only(tmp_path: Path) -> None:
    """Then (doctor Story 83.7): a commit that touches only files under the initiative folder (the ledger and a plan)
    is a planning-only closure, so its ``fixed:`` line must name the commit that changed code."""
    repo = _Repo(tmp_path, {"DW-p-1": _Row()})
    plan = "/".join((store.initiative_rel("doctor"), "tickets", "epic-x", "tickets", "story-y-plan.md"))
    _write(repo.path, plan, "---\nstatus: done\n---\n")
    repo.resolve("DW-p-1", f"{_ON_CUTOFF} — fixed: {_GOOD}")
    closing = repo.commit("close the row and its plan", _ON_CUTOFF)

    code, findings = _row_findings(repo)

    assert code == 2
    unbacked = _failed(findings, _UNBACKED)
    assert set(unbacked) == {"DW-p-1"}
    assert unbacked["DW-p-1"]["evidence"]["commit"] == closing


#: Text enough, put above a small ledger, to take the moved file under git's 50% similarity: the commit is read as
#: a deletion and an addition, not a rename.
_PREFACE = "".join(
    f"- note {n}: the conversion rewrote this ledger as it moved it, line {n} of a long preface\n" for n in range(300)
)


def test_a_ledger_moved_and_rewritten_past_git_rename_detection_still_carries_its_lines(tmp_path: Path) -> None:
    """Fix after the review of doctor Story 83.7 (DEFER 1): a commit that moves the ledger and rewrites more than
    half of it is no git rename, yet its rows are read against the v6 ledger at the parent, not as new rows: a row
    closed before the move passes, and a row closed after it that cites the old planning folder still FAILs."""
    rows = {"DW-p-1": _Row(), "DW-p-2": _Row()}
    rows["DW-p-1"].status = "resolved"
    rows["DW-p-1"].resolutions.append(f"{_ON_CUTOFF} — fixed: `{_V6_SPEC}:3`; `tests/test_core.py::test_alpha`")
    repo = _Repo(tmp_path, rows, ledger=_V6_LEDGER)
    moved = repo.move_ledger(_LEDGER, _ON_CUTOFF, preface=_PREFACE)
    listed = _git(repo.path, "diff-tree", "--no-commit-id", "-r", "--name-status", "-M", moved)
    assert not any(line.startswith("R") for line in listed.splitlines()), listed  # the plant: git sees no rename
    repo.resolve("DW-p-2", f"{_ON_CUTOFF} — fixed: `{_V6_SPEC}:3`; `tests/test_core.py::test_alpha`")
    repo.commit("fix and close", _ON_CUTOFF, code=True)

    code, findings = _row_findings(repo)

    failed = _failed(findings, _CITATION)
    assert set(failed) == {"DW-p-2"}, findings
    assert [c["citation"] for c in failed["DW-p-2"]["evidence"]["citations"]] == [f"{_V6_SPEC}:3"]
    assert code == 2


def test_a_project_folder_holding_several_ledgers_yields_no_v6_home(tmp_path: Path) -> None:
    """Doctor Story 84.5 (DW-doctor-83-7-7): the fallback names a v6 ledger only when the project's folder held exactly
    one ``deferred-work-ledger.md`` at the parent. With a second one there, the moved ledger has no v6 home, so its
    rows read as new rows: the one closed before the move is judged too, and FAILs on the old planning folder."""
    rows = {"DW-p-1": _Row(), "DW-p-2": _Row()}
    rows["DW-p-1"].status = "resolved"
    rows["DW-p-1"].resolutions.append(f"{_ON_CUTOFF} — fixed: `{_V6_SPEC}:3`; `tests/test_core.py::test_alpha`")
    repo = _Repo(tmp_path, rows, ledger=_V6_LEDGER)
    # Sorted after the real ledger, so a fallback that took the first of several would take the real one.
    second = "/".join(("_bmad-output", "projects", "pyforge-doctor", "x-copy", "deferred-work-ledger.md"))
    _write(repo.path, second, "# an archived copy\n")
    repo.commit("an archived copy beside the ledger", _ON_CUTOFF)
    repo.move_ledger(_LEDGER, _ON_CUTOFF, preface=_PREFACE)
    repo.resolve("DW-p-2", f"{_ON_CUTOFF} — fixed: `{_V6_SPEC}:3`; `tests/test_core.py::test_alpha`")
    repo.commit("fix and close", _ON_CUTOFF, code=True)

    code, findings = _row_findings(repo)

    assert set(_failed(findings, _CITATION)) == {"DW-p-1", "DW-p-2"}, findings
    assert code == 2
