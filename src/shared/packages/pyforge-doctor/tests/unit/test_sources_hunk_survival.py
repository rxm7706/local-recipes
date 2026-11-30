"""Unit tests for ``pyforge.doctor.sources.hunk_survival`` (doctor Story 77.2, spec-pyforge-doctor:CAP-102): a
resolved row's fix survives the branch, and a test-only row touches only tests.

Every case drives a REAL git repository built under ``tmp_path`` (``test_sources_writer_lock.py``'s convention:
never a mocked subprocess call). ``refs/remotes/origin/main`` is a real remote-tracking ref set with ``git
update-ref``. The scenario repository walks one branch through every verdict the source gives: a surviving hunk, a
reverted hunk, an out-of-scope test-only row, a re-cited row (by a later fix and by a later line naming a commit), a
reopened row, a planning-only closure, and a row resolved before the range. This module reads nothing of the
repository it lives in, so it runs in the package half of the doctor suite.
"""

from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

import pytest

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from pyforge.doctor.sources import __main__ as dispatch
from pyforge.doctor.sources import hunk_survival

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


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def _init_repo(repo: Path) -> None:
    repo.mkdir(parents=True, exist_ok=True)
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")


def _commit_all(repo: Path, message: str) -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "--allow-empty", "-m", message)
    return _git(repo, "rev-parse", "HEAD").strip()


def _write(repo: Path, rel: str, text: str) -> None:
    path = repo.joinpath(*rel.split("/"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


# Tracked paths are spelled as joins (steward's trigger-map scan reads a bare tracked-path literal as a read of the
# live tree, and this module reads none).
_LEDGER = "/".join(("_bmad-output", "projects", "proj", "planning-artifacts", "deferred-work-ledger.md"))
_CORE = "/".join(("src", "app", "core.py"))
_OTHER = "/".join(("src", "app", "other.py"))
_TEST = "/".join(("tests", "test_core.py"))
_BLOB = "/".join(("src", "app", "logo.bin"))


def _module(name: str, functions: dict[str, str]) -> str:
    """A module of ``def`` blocks, each far from the next so a hunk's context never reaches its neighbour."""
    body = [f'"""{name}."""', ""]
    for fn, value in functions.items():
        body += ["", f"def {fn}():", f"    return {value!r}", "", "", "# ---", "# padding", "# padding", "# padding"]
    return "\n".join(body) + "\n"


@dataclass
class _Row:
    location: str
    status: str = "open"
    resolutions: list[str] = field(default_factory=list)


def _ledger(rows: dict[str, _Row]) -> str:
    out = ["# Deferred work", ""]
    for ident, row in rows.items():
        out += [f"## {ident}: a finding", f"- location: `{row.location}`", f"  status: {row.status}"]
        out += [f"  resolution: {text}" for text in row.resolutions]
        out.append("")
    return "\n".join(out)


@dataclass
class _Scenario:
    repo: Path
    base: str
    head: str
    shas: dict[str, str]


def _scenario(tmp_path: Path) -> _Scenario:
    """The branch every verdict test reads: ``base`` is ``origin/main``, ``head`` the branch tip."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    core = {"a": "a0", "b": "b0", "c": "c0", "d": "d0", "pre": "pre-fixed"}
    other = {"x": "x0", "y": "y0", "z": "z0"}
    tests = {"test_a": "t0"}
    rows = {
        "DW-p-1": _Row(_CORE),
        "DW-p-2": _Row(_CORE),
        "DW-p-3": _Row(_TEST),
        "DW-p-4": _Row(_OTHER),
        "DW-p-5": _Row(_CORE),
        "DW-p-6": _Row(_CORE),
        "DW-p-7": _Row(_CORE, "closed", ["2026-11-01 — fixed: the pre-range fix; `tests/test_core.py::test_a`"]),
        "DW-p-8": _Row(_OTHER),
        "DW-p-9": _Row(_BLOB),
    }

    def put() -> None:
        _write(repo, _CORE, _module("core", core))
        _write(repo, _OTHER, _module("other", other))
        _write(repo, _TEST, _module("tests", tests))
        _write(repo, _LEDGER, _ledger(rows))

    put()
    (repo / "src" / "app").mkdir(parents=True, exist_ok=True)
    (repo / "src" / "app" / "logo.bin").write_bytes(b"\x00\x01binary-v0\xff")
    shas: dict[str, str] = {}
    base = _commit_all(repo, "seed")
    _git(repo, "update-ref", "refs/remotes/origin/main", base)
    _git(repo, "checkout", "-q", "-b", "burn-down")

    def fix(key: str, ident: str, text: str, *, status: str = "resolved") -> None:
        rows[ident].status = status
        rows[ident].resolutions.append(text)
        put()
        shas[key] = _commit_all(repo, key)

    core["a"] = "a1"
    fix("fix-1", "DW-p-1", "2026-11-30 — fixed: a survives; `tests/test_core.py::test_a`")
    core["b"] = "b1"
    fix("fix-2", "DW-p-2", "2026-11-30 — fixed: b is reverted later; `tests/test_core.py::test_a`")
    tests["test_a"] = "t1"
    other["z"] = "z1"  # a production edit under a row whose location names a test path only
    fix("fix-3", "DW-p-3", "2026-11-30 — fixed: the test pins it; `tests/test_core.py::test_a`")
    other["x"] = "x1"
    fix("fix-4", "DW-p-4", "2026-11-30 — fixed: x, first try; `tests/test_core.py::test_a`")
    core["c"] = "c1"
    fix("fix-5", "DW-p-5", "2026-11-30 — fixed: c; `tests/test_core.py::test_a`")
    fix("close-6", "DW-p-6", "2026-11-30 — already fixed: `src/app/core.py:3` (checked at the base)")
    other["y"] = "y1"
    fix("fix-8", "DW-p-8", "2026-11-30 — fixed: y, first try; `tests/test_core.py::test_a`")
    (repo / "src" / "app" / "logo.bin").write_bytes(b"\x00\x01binary-v1\xff")
    fix("fix-9", "DW-p-9", "2026-11-30 — fixed: the logo; `tests/test_core.py::test_a`")

    # The "clear the red lanes" commit: reverts b, x, c and the pre-range fix, and shifts core.py's lines (an
    # unrelated edit that a per-file reverse-apply with offsets must not read as a revert of a).
    core.update(b="b0", c="c0", pre="pre-broken")
    other["x"] = "x0"
    other["y"] = "y0"
    put()
    text = (repo / "src" / "app" / "core.py").read_text(encoding="utf-8")
    _write(repo, _CORE, "# an unrelated header line\n# and another\n" + text)
    shas["lanes"] = _commit_all(repo, "clear the red lanes")

    other["x"] = "x2"
    fix("refix-4", "DW-p-4", "2026-11-30 — fixed: x, second try; `tests/test_core.py::test_a`")
    other["y"] = "y2"
    _write(repo, _OTHER, _module("other", other))
    shas["refix-8"] = _commit_all(repo, "fix y again, no ledger change")
    fix(
        "recite-8",
        "DW-p-8",
        f"2026-11-30 — fixed: y, re-fixed in {shas['refix-8']}; `tests/test_core.py::test_a`",
    )
    fix("reopen-5", "DW-p-5", "2026-11-30 — reopened: the fix was reverted (`src/app/core.py:14`)", status="open")
    return _Scenario(repo=repo, base=base, head=shas["reopen-5"], shas=shas)


def _gather(scenario: _Scenario, **kwargs: str) -> tuple[Finding, ...]:
    return hunk_survival.gather(scenario.repo, **kwargs)


def _by_id(findings: tuple[Finding, ...], check: str) -> dict[str, Finding]:
    return {f.evidence["id"]: f for f in findings if f.check == check and f.status is DoctorStatus.FAIL}


def test_hunk_survival_a_reverted_fix_fails_naming_its_row_commit_and_file(tmp_path: Path) -> None:
    scenario = _scenario(tmp_path)

    gone = _by_id(_gather(scenario), "hunk-survival")

    assert "DW-p-2" in gone
    finding = gone["DW-p-2"]
    assert finding.source is Source.HUNK_SURVIVAL
    assert finding.evidence["commit"] == scenario.shas["fix-2"]
    assert finding.evidence["files"] == [_CORE]
    assert finding.evidence["project"] == "proj"
    assert "DW-p-2" in finding.message
    assert scenario.shas["fix-2"][:10] in finding.message


def test_hunk_survival_a_surviving_fix_passes_though_a_later_edit_moved_its_lines(tmp_path: Path) -> None:
    assert "DW-p-1" not in _by_id(_gather(_scenario(tmp_path)), "hunk-survival")


def test_hunk_survival_a_test_only_row_whose_commit_touches_production_fails_its_scope(tmp_path: Path) -> None:
    scenario = _scenario(tmp_path)

    findings = _gather(scenario)
    scope = _by_id(findings, "hunk-survival-scope")

    assert set(scope) == {"DW-p-3"}
    assert scope["DW-p-3"].evidence["commit"] == scenario.shas["fix-3"]
    assert scope["DW-p-3"].evidence["out_of_scope"] == [_OTHER]
    assert "DW-p-3" not in _by_id(findings, "hunk-survival")  # its hunks both survive


def test_hunk_survival_a_row_re_cited_by_a_later_fix_is_judged_by_that_fix(tmp_path: Path) -> None:
    assert "DW-p-4" not in _by_id(_gather(_scenario(tmp_path)), "hunk-survival")


def test_hunk_survival_a_later_line_naming_a_later_commit_re_cites_the_row(tmp_path: Path) -> None:
    assert "DW-p-8" not in _by_id(_gather(_scenario(tmp_path)), "hunk-survival")


def test_hunk_survival_a_reopened_row_is_not_judged(tmp_path: Path) -> None:
    findings = _gather(_scenario(tmp_path))

    assert "DW-p-5" not in _by_id(findings, "hunk-survival")
    assert "DW-p-5" not in _by_id(findings, "hunk-survival-scope")


def test_hunk_survival_a_planning_only_closure_is_never_failed_for_having_no_hunk(tmp_path: Path) -> None:
    findings = _gather(_scenario(tmp_path))

    assert "DW-p-6" not in _by_id(findings, "hunk-survival")
    assert "DW-p-6" not in _by_id(findings, "hunk-survival-scope")


def test_hunk_survival_a_row_resolved_before_the_range_is_never_judged(tmp_path: Path) -> None:
    assert "DW-p-7" not in _by_id(_gather(_scenario(tmp_path)), "hunk-survival")


def test_hunk_survival_a_binary_fix_survives_by_its_blob(tmp_path: Path) -> None:
    assert "DW-p-9" not in _by_id(_gather(_scenario(tmp_path)), "hunk-survival")


def test_hunk_survival_the_scenario_fails_exactly_the_reverted_and_the_out_of_scope_rows(tmp_path: Path) -> None:
    findings = _gather(_scenario(tmp_path))

    fails = sorted((f.check, f.evidence["id"]) for f in findings if f.status is DoctorStatus.FAIL)
    assert fails == [("hunk-survival", "DW-p-2"), ("hunk-survival-scope", "DW-p-3")]


def test_hunk_survival_the_range_before_the_revert_is_clean_and_counts_what_it_judged(tmp_path: Path) -> None:
    scenario = _scenario(tmp_path)

    findings = _gather(scenario, head=scenario.shas["fix-9"])

    assert [f.status for f in findings if f.check == "hunk-survival-scope"] == [DoctorStatus.FAIL]
    ok = [f for f in findings if f.check == "hunk-survival"]
    assert len(ok) == 1
    assert ok[0].status is DoctorStatus.OK
    assert ok[0].evidence["judged"] == 7  # rows 1, 2, 3, 4, 5, 8, 9 carry a fix commit; row 6 is planning-only
    assert ok[0].evidence["planning_only"] == 1


def test_hunk_survival_the_range_is_the_merge_base_of_base_and_head(tmp_path: Path) -> None:
    """``origin/main`` moving past the fork point does not put its commits in the range (``ledger.py``'s rule)."""
    scenario = _scenario(tmp_path)
    _git(scenario.repo, "checkout", "-q", "-b", "later-main", scenario.base)
    _write(scenario.repo, _CORE, "# main rewrote core.py\n")
    _git(scenario.repo, "update-ref", "refs/remotes/origin/main", _commit_all(scenario.repo, "main moves on"))
    _git(scenario.repo, "checkout", "-q", "burn-down")

    findings = _gather(scenario)

    fails = sorted((f.check, f.evidence["id"]) for f in findings if f.status is DoctorStatus.FAIL)
    assert fails == [("hunk-survival", "DW-p-2"), ("hunk-survival-scope", "DW-p-3")]
    assert findings[0].evidence["merge_base"] == scenario.base


def test_hunk_survival_base_equal_to_head_judges_head_s_own_commit(tmp_path: Path) -> None:
    """A push to ``main`` (``base`` and ``head`` the same commit) judges the pushed commit against its parent."""
    scenario = _scenario(tmp_path)
    head = scenario.shas["lanes"]

    findings = _gather(scenario, base=head, head=head)

    assert not [f for f in findings if f.status is DoctorStatus.FAIL]
    assert findings[0].evidence["merge_base"] == scenario.shas["fix-9"]


def test_hunk_survival_the_check_never_writes_the_checkout(tmp_path: Path) -> None:
    scenario = _scenario(tmp_path)
    before = _git(scenario.repo, "status", "--porcelain", "--untracked-files=all")
    index = (scenario.repo / ".git" / "index").read_bytes()

    _gather(scenario)

    assert _git(scenario.repo, "status", "--porcelain", "--untracked-files=all") == before
    assert (scenario.repo / ".git" / "index").read_bytes() == index


def test_hunk_survival_an_unresolvable_base_is_one_unevaluable_warn(tmp_path: Path) -> None:
    scenario = _scenario(tmp_path)

    findings = _gather(scenario, base="no-such-ref")

    assert len(findings) == 1
    assert findings[0].check == "hunk-survival-unevaluable"
    assert findings[0].status is DoctorStatus.WARN
    assert findings[0].evidence[UNEVALUABLE_EVIDENCE_KEY] is True


def test_hunk_survival_outside_a_repository_is_one_unevaluable_warn(tmp_path: Path) -> None:
    findings = hunk_survival.gather(tmp_path)

    assert [f.check for f in findings] == ["hunk-survival-unevaluable"]
    assert findings[0].evidence[UNEVALUABLE_EVIDENCE_KEY] is True


def test_hunk_survival_the_dispatcher_takes_base_and_head_and_exits_2_with_json(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    scenario = _scenario(tmp_path)
    monkeypatch.chdir(scenario.repo)

    code = dispatch.main(["hunk-survival", "--base", scenario.base, "--head", scenario.head, "--json"])

    payload = json.loads(capsys.readouterr().out)
    assert code == 2
    assert {row["evidence"]["id"] for row in payload if row["status"] == "fail"} == {"DW-p-2", "DW-p-3"}


# --- What counts as undone, calibrated on the real replays of PR #2460's ranges --------------------------------------
#
# The burn-down's commits batch many rows and later commits refine fixes in place, so a strict `git apply --check -R`
# reads most of them as gone. These cases pin the rule the source uses instead (sources/hunk_survival.py, `_undone`
# and `_owned`): a revert brings the old lines back and drops the new ones; a refinement does neither; a batch commit
# is split among its rows by their `location:` lines and, failing that, by station.

_STATION_PKG = "/".join(("src", "shared", "packages", "pyforge-alpha", "alpha.py"))
_ALPHA_LEDGER = "/".join(("_bmad-output", "projects", "pyforge-alpha", "planning-artifacts", "deferred-work-ledger.md"))


def _batch_scenario(tmp_path: Path) -> _Scenario:
    repo = tmp_path / "repo"
    _init_repo(repo)
    core = {"e": "e0", "f": "f0", "g": "f0", "h": "h0"}
    other = {"w": "w0", "u": "u0", "v": "v0"}
    alpha = {"k": "k0"}
    rows = {
        "DW-p-10": _Row(_CORE),
        "DW-p-11": _Row(_OTHER),
        "DW-p-12": _Row(_CORE),
        "DW-p-13": _Row(_OTHER),
        "DW-p-14": _Row(_CORE),
        "DW-p-15": _Row(_OTHER),
        "DW-p-16": _Row(_TEST),
        "DW-p-17": _Row(_OTHER),
    }
    alpha_rows = {"DW-alpha-1": _Row("")}
    tests = {"test_a": "t0"}
    import_line = ""

    def put() -> None:
        _write(repo, _CORE, _module("core", core))
        _write(repo, _OTHER, import_line + _module("other", other))
        _write(repo, _TEST, _module("tests", tests))
        _write(repo, _STATION_PKG, _module("alpha", alpha))
        _write(repo, _LEDGER, _ledger(rows))
        _write(repo, _ALPHA_LEDGER, _ledger(alpha_rows).replace("- location: ``\n", "- source_spec: `s.md`\n"))

    put()
    base = _commit_all(repo, "seed")
    _git(repo, "update-ref", "refs/remotes/origin/main", base)
    _git(repo, "checkout", "-q", "-b", "burn-down")
    shas: dict[str, str] = {}
    fixed = "2026-11-30 — fixed: it works; `tests/test_core.py::test_a`"

    def resolve(*idents: str, ledger_rows: dict[str, _Row] = rows, text: str = fixed) -> None:
        for ident in idents:
            ledger_rows[ident].status = "resolved"
            ledger_rows[ident].resolutions.append(text)

    core["e"] = "e1"
    resolve("DW-p-10")
    put()
    shas["fix-10"] = _commit_all(repo, "fix e")
    other["w"] = "w1"
    resolve("DW-p-11")
    put()
    shas["fix-11"] = _commit_all(repo, "fix w")
    core["f"] = "f1"
    resolve("DW-p-12")
    put()
    shas["fix-12"] = _commit_all(repo, "fix f, beside a look-alike g")
    import_line = "import os\n"
    other["v"] = "v1"
    resolve("DW-p-13")
    put()
    shas["fix-13"] = _commit_all(repo, "fix v, with an import")
    # One batch commit: two located rows, a test-only row, a closure that is not a fix, and a station row.
    core["h"] = "h1"
    other["u"] = "u1"
    tests["test_a"] = "t1"
    alpha["k"] = "k1"
    resolve("DW-p-14", "DW-p-15", "DW-p-16")
    resolve("DW-p-17", text="2026-11-30 — already fixed: `src/app/other.py:3`")
    resolve("DW-alpha-1", ledger_rows=alpha_rows)
    put()
    shas["batch"] = _commit_all(repo, "a batch of quick fixes")

    # Later: e refined in place, w reverted beside a new comment, f's context edited (its look-alike g keeps the old
    # line), the import dropped, and u reverted.
    core["e"] = "e1-refined"
    other["w"] = "w0"
    other["u"] = "u0"
    import_line = ""
    put()
    text = (repo / "src" / "app" / "other.py").read_text(encoding="utf-8")
    text = text.replace("def w():\n", "def w():\n    # the old value is back\n")
    _write(repo, _OTHER, text)
    text = (repo / "src" / "app" / "core.py").read_text(encoding="utf-8")
    _write(repo, _CORE, text.replace("def f():\n", "def f(unused=None):\n"))
    head = _commit_all(repo, "clear the red lanes, again")
    return _Scenario(repo=repo, base=base, head=head, shas=shas)


def _fails(findings: tuple[Finding, ...]) -> list[tuple[str, str]]:
    return sorted((f.check, f.evidence["id"]) for f in findings if f.status is DoctorStatus.FAIL)


def test_hunk_survival_a_fix_refined_in_place_still_stands(tmp_path: Path) -> None:
    assert ("hunk-survival", "DW-p-10") not in _fails(_gather(_batch_scenario(tmp_path)))


def test_hunk_survival_a_revert_that_adds_a_comment_is_still_a_revert(tmp_path: Path) -> None:
    assert ("hunk-survival", "DW-p-11") in _fails(_gather(_batch_scenario(tmp_path)))


def test_hunk_survival_a_look_alike_of_the_old_line_elsewhere_is_no_revert(tmp_path: Path) -> None:
    assert ("hunk-survival", "DW-p-12") not in _fails(_gather(_batch_scenario(tmp_path)))


def test_hunk_survival_dropping_an_import_the_fix_added_is_no_revert(tmp_path: Path) -> None:
    assert ("hunk-survival", "DW-p-13") not in _fails(_gather(_batch_scenario(tmp_path)))


def test_hunk_survival_a_batch_commit_is_split_among_its_rows_by_location(tmp_path: Path) -> None:
    scenario = _batch_scenario(tmp_path)
    findings = _gather(scenario)

    fails = _fails(findings)
    assert ("hunk-survival", "DW-p-15") in fails  # its file, other.py, lost u
    assert ("hunk-survival", "DW-p-14") not in fails  # its file, core.py, kept h
    gone = _by_id(findings, "hunk-survival")["DW-p-15"]
    assert gone.evidence["commit"] == scenario.shas["batch"]
    assert gone.evidence["files"] == [_OTHER]


def test_hunk_survival_a_row_naming_no_file_owns_its_own_station_s_unnamed_files(tmp_path: Path) -> None:
    """``DW-alpha-1`` names no file: it owns the batch's unnamed files under ``pyforge-alpha``, whose fix stands."""
    assert not [i for c, i in _fails(_gather(_batch_scenario(tmp_path))) if i == "DW-alpha-1"]


def test_hunk_survival_a_closure_that_is_not_fixed_owns_no_hunk(tmp_path: Path) -> None:
    """``DW-p-17`` is closed ``already fixed`` in the batch whose other.py hunk was reverted: it is not failed."""
    assert not [i for c, i in _fails(_gather(_batch_scenario(tmp_path))) if i == "DW-p-17"]


def test_hunk_survival_a_test_only_row_batched_with_production_fixes_fails_its_scope(tmp_path: Path) -> None:
    findings = _gather(_batch_scenario(tmp_path))

    scope = _by_id(findings, "hunk-survival-scope")
    assert set(scope) == {"DW-p-16"}
    assert scope["DW-p-16"].evidence["out_of_scope"] == [_CORE, _OTHER, _STATION_PKG]


def test_hunk_survival_the_batch_scenario_fails_exactly_its_revert_and_its_scope(tmp_path: Path) -> None:
    assert _fails(_gather(_batch_scenario(tmp_path))) == [
        ("hunk-survival", "DW-p-11"),
        ("hunk-survival", "DW-p-15"),
        ("hunk-survival-scope", "DW-p-16"),
    ]
