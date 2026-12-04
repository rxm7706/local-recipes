"""Steward Story 117.48 (spec-pyforge-steward CAP-159, amended 2026-12-04): which CI jobs run on main and never on a
pull request, read from the workflow alone.

``preflight_ci.main_only_jobs`` is the set the registry's ``trigger: main`` marks are held to (the live comparison is
``tests/meta/test_pull_request_exempt_surfaces.py``); these fixtures pin how it reads a trigger, a job's ``if:`` and its
``needs``. Every workflow here is built in the test; nothing reads the live tree.
"""

from __future__ import annotations

from typing import Any

import pytest

from pyforge.steward import preflight_ci

PAUSES = "vars.PAUSE_ALL_CI != 'true' && vars.PAUSE_X != 'true'"
BOTH = {"pull_request": {"paths": ["a/**"]}, "push": {"branches": ["main"], "paths": ["a/**"]}}


def _workflow(on: Any, jobs: dict[str, dict[str, Any]], name: str = "w.yml") -> preflight_ci.Workflow:
    # PyYAML reads the bare `on:` key as True; the fixtures use the same key the loader sees.
    return preflight_ci.Workflow(file=name, data={True: on, "jobs": jobs})


def _runs(workflow: preflight_ci.Workflow, job: str) -> tuple[bool, bool]:
    return (
        preflight_ci.job_can_run(workflow, job, preflight_ci.PULL_REQUEST_EVENT),
        preflight_ci.job_can_run(workflow, job, preflight_ci.PUSH_EVENT),
    )


@pytest.mark.parametrize(
    ("condition", "expected"),
    [
        # the full CFE net's shape: a pause gate, then off the pull request
        (
            f"${{{{ github.event_name == 'workflow_dispatch' || ({PAUSES} && (github.event_name != 'pull_request')) }}}}",
            (False, True),
        ),
        # the container builds' shape: only a push (or a dispatch) runs it
        (
            f"${{{{ github.event_name == 'workflow_dispatch' || ({PAUSES} && (github.event_name == 'push')) }}}}",
            (False, True),
        ),
        # pages.deploy's shape: off the pull request and on main's own ref
        (
            f"${{{{ ({PAUSES}) && (github.event_name != 'pull_request' && github.ref == 'refs/heads/main') }}}}",
            (False, True),
        ),
        # a pause gate alone: both events run it, a pause is a switch and not what the job is
        (f"${{{{ github.event_name == 'workflow_dispatch' || ({PAUSES}) }}}}", (True, True)),
        # an opt-in variable: either value is possible, so both events can run it
        ("${{ github.event_name != 'workflow_dispatch' && vars.ENABLE_X == 'true' }}", (True, True)),
        # the pull-request lane that replaces the CFE net
        (
            f"${{{{ github.event_name == 'workflow_dispatch' || ({PAUSES} && (github.event_name == 'pull_request')) }}}}",
            (True, False),
        ),
        # a dispatch-only job runs on neither
        ("${{ github.event_name == 'workflow_dispatch' && inputs.jobs == 'all' }}", (False, False)),
        # a ref naming a pull request's merge ref cannot be judged, so it can run there
        ("${{ github.ref != 'refs/pull/1/merge' }}", (True, True)),
    ],
    ids=["cfe-net", "push-only-if", "ref-main", "pauses-only", "opt-in", "pr-lane", "dispatch-only", "pull-ref"],
)
def test_a_job_s_if_decides_which_event_can_run_it(condition: str, expected: tuple[bool, bool]) -> None:
    workflow = _workflow(BOTH, {"job": {"if": condition}})
    assert _runs(workflow, "job") == expected


def test_a_workflow_with_no_pull_request_trigger_runs_its_jobs_only_on_main() -> None:
    """kedro-viz-publish's shape: push to main, schedule and dispatch, no pull_request."""
    workflow = _workflow(
        {
            "push": {"branches": ["main"], "paths": ["a/**"]},
            "schedule": [{"cron": "0 0 * * 1"}],
            "workflow_dispatch": None,
        },
        {"changes": {"if": f"${{{{ {PAUSES} }}}}"}, "publish": {"needs": "changes"}},
    )
    assert preflight_ci.main_only_jobs([workflow]) == frozenset({("w.yml", "changes"), ("w.yml", "publish")})


def test_a_push_on_another_branch_is_not_main() -> None:
    workflow = _workflow({"push": {"branches": ["release/**"]}}, {"job": {}})
    assert _runs(workflow, "job") == (False, False)
    assert preflight_ci.main_only_jobs([workflow]) == frozenset()


def test_a_schedule_only_workflow_is_not_main_only() -> None:
    """The nightly canary runs on main's tree but no merge starts it: the push to main is the event judged."""
    workflow = _workflow({"schedule": [{"cron": "0 4 * * *"}], "workflow_dispatch": None}, {"build": {}})
    assert preflight_ci.main_only_jobs([workflow]) == frozenset()


def test_a_job_that_needs_a_main_only_job_runs_only_on_main() -> None:
    """golden-path-gate's shape: it needs ``container``, which never runs on a pull request, so it cannot either."""
    workflow = _workflow(
        BOTH,
        {
            "container": {"if": "${{ github.event_name == 'push' }}"},
            "gate": {"needs": ["container"]},
            "always": {"needs": ["container"], "if": "${{ always() }}"},
        },
    )
    assert _runs(workflow, "gate") == (False, True)
    assert _runs(workflow, "always") == (True, True)  # a status function runs it whatever its needs ended as
    assert preflight_ci.main_only_jobs([workflow]) == frozenset({("w.yml", "container"), ("w.yml", "gate")})


def test_a_job_the_workflow_does_not_hold_cannot_run() -> None:
    workflow = _workflow(BOTH, {"job": {"needs": "missing"}})
    assert _runs(workflow, "job") == (False, False)
    assert _runs(workflow, "nowhere") == (False, False)


def test_a_bare_push_trigger_takes_main() -> None:
    workflow = _workflow({"push": None}, {"job": {}})
    assert _runs(workflow, "job") == (False, True)
