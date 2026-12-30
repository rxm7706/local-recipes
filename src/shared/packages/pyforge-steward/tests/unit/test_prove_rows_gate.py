"""Story 241.2: CI's prove-rows step, the whole-fix proof, and the skip the switch records."""

from __future__ import annotations

from pathlib import Path

from test_preflight_prove_row import (
    _ALPHA,
    _PKG,
    _blocks,
    _fake_runner,
    _Fix,
    _git,
)

from pyforge.steward.prove_row import ProveRowDeps
from pyforge.steward.prove_rows_gate import prove_fixed_rows, run_ci_step


def test_a_branch_with_no_resolved_row_passes_the_ci_step(monkeypatch) -> None:
    monkeypatch.setattr("pyforge.steward.prove_rows_gate.enabled", lambda **_: True)
    verdict = run_ci_step(prove=lambda: 0)
    assert verdict.skipped is False
    assert verdict.exit_code == 0
    assert verdict.ok is True


def test_a_fixed_row_whose_test_passes_without_its_fix_fails_the_ci_step(monkeypatch) -> None:
    monkeypatch.setattr("pyforge.steward.prove_rows_gate.enabled", lambda **_: True)
    verdict = run_ci_step(prove=lambda: 1)
    assert verdict.ok is False
    assert verdict.exit_code != 0


def test_the_prove_rows_switch_off_records_a_skip_and_exits_0(monkeypatch) -> None:
    monkeypatch.setattr("pyforge.steward.prove_rows_gate.enabled", lambda **_: False)
    called = {"n": 0}

    def prove() -> int:
        called["n"] += 1
        return 1

    verdict = run_ci_step(prove=prove)
    assert called["n"] == 0
    assert verdict.skipped is True
    assert verdict.exit_code == 0
    assert verdict.ok is True
    assert "skip" in verdict.record.lower()


def test_a_fix_spread_over_several_hunks_of_one_file_is_reverted_as_one_proof(tmp_path: Path) -> None:
    """STEWRD-CAP-218 whole: one proof reverts every hunk of the fix, never one hunk at a time."""
    base = _blocks(
        "def answer():\n    return 1",
        "def other():\n    return 'o'",
        "UNUSED = 1",
    )
    fixed = _blocks(
        "def answer():\n    return 2",
        "def other():\n    return 'fixed'",
        "UNUSED = 1",
    )
    tests = (
        "from alpha import core\n\n\ndef test_answer():\n    assert core.answer() == 2 and core.other() == 'fixed'\n"
    )
    fix = _Fix(tmp_path, {f"{_ALPHA}/core.py": base, f"{_PKG}/tests/test_core.py": tests}, ("DW-w-1",))
    fix.put({f"{_ALPHA}/core.py": fixed, f"{_PKG}/tests/test_core.py": tests})
    fix.close("DW-w-1", "test_answer")
    fix.commit("fix two distant functions")

    diff = _git(fix.path, "diff", "origin/main", "--", f"{_ALPHA}/core.py")
    assert diff.count("@@") >= 4, diff  # two hunks, each with a header pair in unified form... git uses @@ -n

    deps = ProveRowDeps(
        root=fix.path, run_node=_fake_runner, env_ready=lambda _e: True, scratch_parent=tmp_path / "scratch"
    )
    report = prove_fixed_rows(deps)
    assert report["exit_code"] == 0, report
    row = report["rows"][0]
    assert row["hunks"] == []
    assert row["halves"]["without-fix"] == "fails"
    assert row["halves"]["with-fix"] == "passes"
