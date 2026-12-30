"""Story 241.1: each of the six path-filtered workflows reports one summary check on every pull request."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
WORKFLOWS = REPO_ROOT / ".github" / "workflows"

#: Workflow file -> the unique summary check name GitHub reports (the job's ``name:`` or its id).
SUMMARY_CHECKS = {
    "cfe-regression-net.yml": "cfe-regression-net-summary",
    "pages.yml": "pages-summary",
    "pyforge-pip-install.yml": "pyforge-pip-install-summary",
    "pyforge-station-tests.yml": "pyforge-station-tests-summary",
    "marshal-local-recipes-seed-oracle.yml": "marshal-local-recipes-seed-oracle-summary",
    "platform-ci.yml": "platform-ci-summary",
}

#: Jobs that do the workflow's suite work on a pull request (not changes, not the summary, not main-only).
SUITE_JOBS = {
    "cfe-regression-net.yml": ("cfe-meta",),
    "pages.yml": ("build",),
    "pyforge-pip-install.yml": ("pip-install",),
    "pyforge-station-tests.yml": ("core-test", "steward-test"),
    "marshal-local-recipes-seed-oracle.yml": ("oracle",),
    "platform-ci.yml": ("test", "checks"),
}


def _load(name: str) -> dict:
    return yaml.safe_load((WORKFLOWS / name).read_text(encoding="utf-8"))


def _triggers(document: dict) -> dict:
    return document.get("on", document.get(True))


def _check_name(job_id: str, job: dict) -> str:
    name = job.get("name")
    return str(name) if name else job_id


@pytest.mark.parametrize("workflow", sorted(SUMMARY_CHECKS))
def test_each_workflow_reports_its_summary_check_on_every_pull_request(workflow: str) -> None:
    document = _load(workflow)
    triggers = _triggers(document)
    pull_request = triggers["pull_request"]
    assert pull_request in (None, {}), f"{workflow} still filters pull_request: {pull_request!r}"
    jobs = document["jobs"]
    expected = SUMMARY_CHECKS[workflow]
    matches = [job_id for job_id, job in jobs.items() if _check_name(job_id, job) == expected]
    assert matches == [expected], f"{workflow} summary check {expected!r} is {matches}"
    summary = jobs[expected]
    condition = str(summary.get("if", ""))
    assert "always()" in condition
    needed = summary.get("needs")
    needed_ids = [needed] if isinstance(needed, str) else list(needed or [])
    for suite in SUITE_JOBS[workflow]:
        assert suite in needed_ids, f"{workflow} summary does not need {suite}"


@pytest.mark.parametrize("workflow", sorted(SUMMARY_CHECKS))
def test_suite_jobs_do_not_run_when_the_workflow_paths_are_untouched(workflow: str) -> None:
    document = _load(workflow)
    jobs = document["jobs"]
    assert "changes" in jobs, f"{workflow} has no changes job to carry the old path list"
    for suite in SUITE_JOBS[workflow]:
        job = jobs[suite]
        needed = job.get("needs")
        needed_ids = [needed] if isinstance(needed, str) else list(needed or [])
        assert "changes" in needed_ids, f"{workflow} {suite} does not need changes"
        condition = str(job.get("if", ""))
        assert "needs.changes.outputs." in condition, f"{workflow} {suite} is not gated on changes: {condition}"
