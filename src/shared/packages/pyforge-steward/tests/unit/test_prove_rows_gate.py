"""Story 241.2 (STEWRD-CAP-218): CI's prove-rows step, the whole-fix proof, and the skip the switch records."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest
from pyforge.core.process import ProcessError
from test_preflight_prove_row import (
    _ALPHA,
    _PKG,
    _blocks,
    _fake_runner,
    _Fix,
    _git,
)

from pyforge.steward.prove_row import ProveRowDeps
from pyforge.steward.prove_rows_gate import (
    FLAG_KEY,
    enabled,
    main,
    prove_fixed_rows,
    run_ci_step,
    skip_preflight_lane,
    source_ref,
)

_FLAGS_REL = Path("src") / "platform" / "config" / "flags.json"
_OVERLAYS_REL = Path("src") / "platform" / "config" / "flag-overlays.json"
_CORE_BASE = _blocks("def answer():\n    return 1", "def other():\n    return 'o'", "UNUSED = 1")
_CORE_FIXED = _blocks("def answer():\n    return 2", "def other():\n    return 'o'", "UNUSED = 1")
_TEST_ANSWER = "from alpha import core\n\n\ndef test_answer():\n    assert core.answer() == 2\n"
_TEST_VACUOUS = "from alpha import core\n\n\ndef test_vacuous():\n    assert True\n"


def _flags_document(variant: object) -> str:
    return json.dumps(
        {
            "flags": {
                FLAG_KEY: {
                    "state": "ENABLED",
                    "variants": {"on": True, "off": False},
                    "defaultVariant": variant,
                }
            }
        }
    )


def _init_repo(path: Path) -> None:
    path.mkdir()
    _git(path, "init", "-q", "--initial-branch=main")
    for key, value in (("user.email", "t@example.com"), ("user.name", "T"), ("commit.gpgsign", "false")):
        _git(path, "config", key, value)
    _git(path, "config", "core.hooksPath", "/dev/null")


def _write(repo: Path, rel: Path | str, text: str) -> None:
    path = repo.joinpath(*Path(rel).parts)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _commit_origin_main(repo: Path, message: str = "seed") -> None:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)
    _git(repo, "update-ref", "refs/remotes/origin/main", _git(repo, "rev-parse", "HEAD").strip())
    _git(repo, "checkout", "-q", "-b", "work")


def _switch_repo(
    tmp_path: Path,
    *,
    variant: object = "on",
    flags_text: str | None = None,
    overlays: object | None = None,
    overlays_text: str | None = None,
    omit_flags: bool = False,
) -> Path:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write(repo, "README", "seed\n")
    if not omit_flags:
        _write(repo, _FLAGS_REL, flags_text if flags_text is not None else _flags_document(variant))
    if overlays_text is not None:
        _write(repo, _OVERLAYS_REL, overlays_text)
    elif overlays is not None:
        _write(repo, _OVERLAYS_REL, json.dumps(overlays))
    _commit_origin_main(repo)
    return repo


def _deps(fix: _Fix, tmp_path: Path) -> ProveRowDeps:
    return ProveRowDeps(
        root=fix.path, run_node=_fake_runner, env_ready=lambda _e: True, scratch_parent=tmp_path / "scratch"
    )


def _prove_from(deps: ProveRowDeps) -> Callable[[], int]:
    def prove() -> int:
        return int(prove_fixed_rows(deps)["exit_code"])

    return prove


def _seed_files(*, tests: str, variant: str = "on") -> dict[str, str]:
    return {
        f"{_ALPHA}/core.py": _CORE_BASE,
        f"{_PKG}/tests/test_core.py": tests,
        _FLAGS_REL.as_posix(): _flags_document(variant),
    }


def test_a_branch_with_no_resolved_row_passes_the_ci_step(tmp_path: Path) -> None:
    """STEWRD-CAP-218 none: a branch that resolves no fixed row passes the CI step."""
    fix = _Fix(tmp_path, _seed_files(tests=_TEST_ANSWER), ("DW-w-1",))
    deps = _deps(fix, tmp_path)
    report = prove_fixed_rows(deps)
    verdict = run_ci_step(prove=_prove_from(deps), repo=fix.path)
    assert report["exit_code"] == 0, report
    assert report["rows"] == []
    assert verdict.skipped is False
    assert verdict.exit_code == 0
    assert verdict.ok is True


def test_a_fixed_row_whose_test_passes_without_its_fix_fails_the_ci_step(tmp_path: Path) -> None:
    """STEWRD-CAP-218 fail: a vacuous named test still passes without the fix, so the step fails."""
    fix = _Fix(tmp_path, _seed_files(tests=_TEST_VACUOUS), ("DW-w-1",))
    fix.put({f"{_ALPHA}/core.py": _CORE_FIXED, f"{_PKG}/tests/test_core.py": _TEST_VACUOUS})
    fix.close("DW-w-1", "test_vacuous")
    fix.commit("close a row whose test ignores the fix")
    deps = _deps(fix, tmp_path)
    report = prove_fixed_rows(deps)
    verdict = run_ci_step(prove=_prove_from(deps), repo=fix.path)
    assert report["exit_code"] != 0, report
    row = report["rows"][0]
    assert row["halves"]["without-fix"] == "passes"
    assert verdict.ok is False
    assert verdict.exit_code != 0
    assert verdict.skipped is False


def test_the_prove_rows_switch_off_records_a_skip_and_exits_0(tmp_path: Path) -> None:
    fix = _Fix(tmp_path, _seed_files(tests=_TEST_ANSWER, variant="off"), ("DW-w-1",))
    called = {"n": 0}

    def prove() -> int:
        called["n"] += 1
        return 1

    verdict = run_ci_step(prove=prove, repo=fix.path)
    lane = skip_preflight_lane(repo=fix.path)
    assert enabled(repo=fix.path) is False
    assert called["n"] == 0
    assert verdict.skipped is True
    assert verdict.exit_code == 0
    assert verdict.ok is True
    assert "skip" in verdict.record.lower()
    assert lane.skipped is True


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


def test_the_origin_main_switch_on_reads_enabled(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    assert enabled(repo=repo) is True
    assert skip_preflight_lane(repo=repo).skipped is False


def test_the_origin_main_switch_off_reads_disabled(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="off")
    assert enabled(repo=repo) is False
    skipped = skip_preflight_lane(repo=repo)
    assert skipped.skipped is True
    assert skipped.exit_code == 0


def test_a_working_tree_switch_does_not_override_origin_main(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    _write(repo, _FLAGS_REL, _flags_document("off"))
    assert enabled(repo=repo) is True


def test_a_missing_switch_reads_on(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, omit_flags=True)
    assert enabled(repo=repo) is True


def test_a_flags_document_without_the_switch_reads_on(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, flags_text=json.dumps({"flags": {}}))
    assert enabled(repo=repo) is True


def test_an_unreadable_switch_reads_on(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, flags_text="{not json")
    assert enabled(repo=repo) is True


def test_a_flags_document_that_is_not_an_object_reads_on(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, flags_text="[]")
    assert enabled(repo=repo) is True


def test_a_switch_entry_that_is_not_a_mapping_reads_on(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, flags_text=json.dumps({"flags": {FLAG_KEY: "off"}}))
    assert enabled(repo=repo) is True


def test_an_overlay_can_turn_the_origin_main_switch_off(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PYFORGE_ENVIRONMENT", "dev")
    repo = _switch_repo(tmp_path, variant="on", overlays={"dev": {FLAG_KEY: "off"}})
    assert enabled(repo=repo) is False


def test_unreadable_overlays_leave_the_flags_document_in_force(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="off", overlays_text="{not json")
    assert enabled(repo=repo) is False


def test_overlays_that_are_not_an_object_leave_the_flags_document_in_force(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="on", overlays_text="[]")
    assert enabled(repo=repo) is True


def test_an_overlay_for_another_environment_leaves_the_switch_on(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("PYFORGE_ENVIRONMENT", "dev")
    repo = _switch_repo(tmp_path, variant="on", overlays={"production": {FLAG_KEY: "off"}})
    assert enabled(repo=repo) is True


def test_a_git_oserror_reads_the_switch_on(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _switch_repo(tmp_path, variant="off")

    def boom(*_a: object, **_k: object) -> None:
        raise ProcessError("git missing")

    monkeypatch.setattr("pyforge.steward.prove_rows_gate.PosixProcess.run", boom)
    assert enabled(repo=repo) is True


def test_enabled_finds_the_repository_from_the_working_directory(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = _switch_repo(tmp_path, variant="off")
    monkeypatch.chdir(repo)
    assert enabled() is False


def test_enabled_without_a_git_checkout_reads_on(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    assert enabled() is True


def test_source_ref_uses_the_pull_request_base_sha(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    sha = _git(repo, "rev-parse", "origin/main").strip()
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_BASE_SHA", sha)
    assert source_ref(repo) == sha
    assert enabled(repo=repo) is True


def test_source_ref_falls_back_to_the_pull_request_base_ref(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _switch_repo(tmp_path, variant="off")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_BASE_SHA", "0" * 40)
    monkeypatch.setenv("GITHUB_BASE_REF", "main")
    assert source_ref(repo) == "refs/remotes/origin/main"
    assert enabled(repo=repo) is False


def test_run_ci_step_without_prove_runs_the_whole_fix_proof(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    written: list[object] = []
    monkeypatch.setattr(
        "pyforge.steward.prove_rows_gate.prove_fixed_rows",
        lambda _deps: {"exit_code": 0, "rows": []},
    )
    monkeypatch.setattr(
        "pyforge.steward.prove_row.write_rows_report",
        lambda _root, report: written.append(report),
    )
    verdict = run_ci_step(repo=repo)
    assert verdict.ok is True
    assert verdict.exit_code == 0
    assert written and written[0]["exit_code"] == 0


def test_run_ci_step_reports_a_failed_proof(tmp_path: Path) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    verdict = run_ci_step(prove=lambda: 1, repo=repo)
    assert verdict.ok is False
    assert verdict.exit_code == 1
    assert "failed" in verdict.record


def test_main_prints_the_skip_and_exits_0(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _switch_repo(tmp_path, variant="off")
    monkeypatch.chdir(repo)
    code = main([])
    captured = capsys.readouterr()
    assert code == 0
    assert "skip" in captured.out.lower()


def test_main_prints_a_failed_proof_on_stderr(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _switch_repo(tmp_path, variant="on")
    monkeypatch.chdir(repo)
    monkeypatch.setattr(
        "pyforge.steward.prove_rows_gate.run_ci_step",
        lambda: type("V", (), {"ok": False, "exit_code": 1, "record": "prove-rows failed (exit 1)"})(),
    )
    code = main([])
    captured = capsys.readouterr()
    assert code == 1
    assert "failed" in captured.err
