"""Story 241.1: the summary step passes skipped suite jobs and fails failed or cancelled ones."""

from __future__ import annotations

import pytest

from pyforge.steward.summary_checks import enabled, judge, main, results_from_environ


@pytest.mark.parametrize(
    "results",
    [
        {"cfe-meta": "skipped"},
        {"build": "skipped", "deploy": "skipped"},
        {"pip-install": "success"},
        {"changes": "success", "cfe-meta": "skipped"},
        {"test": "success", "checks": "skipped"},
    ],
)
def test_untouched_or_successful_suite_jobs_pass(results: dict[str, str]) -> None:
    verdict = judge(results)
    assert verdict.ok is True
    assert verdict.exit_code == 0


@pytest.mark.parametrize("result", ["failure", "cancelled"])
def test_a_failed_or_cancelled_suite_job_fails_the_summary(result: str) -> None:
    verdict = judge({"cfe-meta": result, "changes": "success"})
    assert verdict.ok is False
    assert verdict.exit_code == 1
    assert result in verdict.reason


def test_judge_reads_the_flag_when_flag_on_is_omitted(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.steward.summary_checks.enabled", lambda: False)
    verdict = judge({"cfe-meta": "failure"})
    assert verdict.ok is True
    assert "flag off" in verdict.reason


def test_enabled_reads_the_flag_tree(monkeypatch: pytest.MonkeyPatch) -> None:
    seen: dict[str, object] = {}

    def fake_gate_on(
        name: str, key: str, *, flags_path: object = None, default: bool = True, repo: object = None
    ) -> bool:
        seen["name"] = name
        seen["key"] = key
        seen["default"] = default
        seen["flags_path"] = flags_path
        return False

    monkeypatch.setattr("pyforge.core.gate_flags.gate_on", fake_gate_on)
    assert enabled() is False
    assert seen == {
        "name": "summary_checks",
        "key": "pyforge.steward.gate.summary_checks",
        "default": True,
        "flags_path": None,
    }
    assert enabled(flags_path="flags.json") is False
    assert seen["flags_path"] == "flags.json"


def test_results_from_environ_keeps_summary_result_keys() -> None:
    found = results_from_environ(
        {"SUMMARY_RESULT_CHANGES": "success", "SUMMARY_RESULT_BUILD": "skipped", "PATH": "/bin"}
    )
    assert found == {"changes": "success", "build": "skipped"}


def test_main_exits_zero_when_suite_jobs_succeed_or_skip(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(
        "pyforge.steward.summary_checks.results_from_environ",
        lambda: {"changes": "success", "build": "skipped"},
    )
    assert main() == 0
    assert "succeeded or skipped" in capsys.readouterr().out


def test_main_exits_one_when_a_suite_job_fails(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(
        "pyforge.steward.summary_checks.results_from_environ",
        lambda: {"changes": "success", "build": "failure"},
    )
    assert main() == 1
    err = capsys.readouterr().err
    assert "failure" in err
