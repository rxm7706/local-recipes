"""Story 241.1: the summary step passes skipped suite jobs and fails failed or cancelled ones."""

from __future__ import annotations

import pytest

from pyforge.steward.summary_checks import judge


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
