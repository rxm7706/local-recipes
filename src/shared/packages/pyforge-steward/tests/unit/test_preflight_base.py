"""Steward Story 71.15 (STEWRD-CAP-159, operator ruling (co)): the branch a preflight reads its diff against.

``PYFORGE_PREFLIGHT_BASE`` names it, read in one place (``preflight_ci.base_branch``); unset it is ``main``. A run
against another branch is judged as a pull request into it: the workflows' branch filters and ``github.base_ref`` read
for it, and a main-only twin judged as the push to it that the merge makes. Every workflow here is built in the test;
nothing reads the live tree (the selection over the real workflows is ``test_preflight_selection.py``'s).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
from pyforge.core.errors import PyforgeError
from pyforge.core.process import PosixProcess

from pyforge.steward import preflight_ci

EXECUTION = "bmad-v7-execution-2026-12-11"


@pytest.mark.parametrize(
    ("environ", "expected"),
    [
        ({}, "main"),
        ({"PYFORGE_PREFLIGHT_BASE": ""}, "main"),
        ({"PYFORGE_PREFLIGHT_BASE": "  "}, "main"),
        ({"PYFORGE_PREFLIGHT_BASE": EXECUTION}, EXECUTION),
        ({"PYFORGE_PREFLIGHT_BASE": f" {EXECUTION}\n"}, EXECUTION),
        ({"PYFORGE_PREFLIGHT_BASE": "release/1.2"}, "release/1.2"),
        ({"PYFORGE_PREFLIGHT_BASE": "main"}, "main"),
    ],
)
def test_the_base_is_the_variable_or_main(environ: dict[str, str], expected: str) -> None:
    assert preflight_ci.base_branch(environ) == expected
    assert preflight_ci.base_ref(expected) == f"refs/remotes/origin/{expected}"


@pytest.mark.parametrize(
    "value",
    ["origin/main~2", "refs/heads/x", "../main", "a..b", "-x", "a b", "x.lock", "a//b", "/x", "x/", "main^", "a:b"],
)
def test_a_base_that_is_not_a_branch_name_is_refused_never_read_as_main(value: str) -> None:
    with pytest.raises(preflight_ci.PreflightBaseError, match=r"^PYFORGE_PREFLIGHT_BASE=") as caught:
        preflight_ci.base_branch({"PYFORGE_PREFLIGHT_BASE": value})
    assert isinstance(caught.value, PyforgeError)


@pytest.mark.parametrize("value", sorted(preflight_ci.GIT_SPECIAL_NAMES))
def test_a_name_git_treats_specially_is_refused_as_a_base(value: str) -> None:
    """Steward 71.15's review: `HEAD` resolved `refs/remotes/origin/HEAD` (the remote's default branch) and a run
    posted a `:HEAD` receipt; a pseudo-ref name is no branch a pull request targets."""
    with pytest.raises(preflight_ci.PreflightBaseError, match=r"^PYFORGE_PREFLIGHT_BASE=.*git treats it specially"):
        preflight_ci.base_branch({"PYFORGE_PREFLIGHT_BASE": value})


def test_the_special_names_include_head() -> None:
    assert {"HEAD", "FETCH_HEAD", "ORIG_HEAD", "MERGE_HEAD"} <= preflight_ci.GIT_SPECIAL_NAMES


def test_the_base_is_read_from_the_process_environment_by_default(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PYFORGE_PREFLIGHT_BASE", EXECUTION)
    assert preflight_ci.base_branch() == EXECUTION
    monkeypatch.delenv("PYFORGE_PREFLIGHT_BASE")
    assert preflight_ci.base_branch() == "main"


def _workflow(on: Any, jobs: dict[str, dict[str, Any]], name: str = "w.yml") -> preflight_ci.Workflow:
    return preflight_ci.Workflow(file=name, data={True: on, "jobs": jobs})


class _Lane:
    task = "lane"
    environment = "pyforge-guild"


def _state(tmp_path: Path, workflow: preflight_ci.Workflow, base: str) -> preflight_ci._State:
    return preflight_ci._State(tmp_path, PosixProcess(), [workflow], {}, ("a/x.py",), {}, tmp_path, base=base)


@pytest.mark.parametrize(("base", "outcome"), [("main", "run"), (EXECUTION, "skip")])
def test_a_main_only_twin_is_judged_as_the_push_to_the_base(tmp_path: Path, base: str, outcome: str) -> None:
    """The merge of a pull request into the execution branch pushes to it, not to main, so a job that runs only on
    the push to main does not run, and its twin is not selected."""
    job = {"if": "${{ github.event_name == 'push' }}", "steps": []}
    workflow = _workflow({"push": {"branches": ["main"], "paths": ["a/**"]}}, {"twin": job})
    push = workflow.push
    assert push is not None

    site = _state(tmp_path, workflow, base)._site(
        _Lane(),
        workflow,
        "twin",
        job,
        None,
        push,
        preflight_ci._push_fires,
        twin="w.twin",
        event=preflight_ci.PUSH_EVENT,
    )

    assert site.outcome == outcome, site
    if outcome == "skip":
        assert site.rule == f"on.push.branches ['main'] excludes {EXECUTION}"
    else:
        assert site.rule.endswith("fires on the push to main after the merge; its local twin in "
                                  "docs/governance/ci-surfaces.yaml (row w.twin)")  # fmt: skip


@pytest.mark.parametrize(("base", "outcome"), [("main", "skip"), (EXECUTION, "run")])
def test_a_job_that_reads_the_ref_is_judged_on_the_base_s_ref(tmp_path: Path, base: str, outcome: str) -> None:
    job = {"if": f"${{{{ github.ref == 'refs/heads/{EXECUTION}' }}}}", "steps": []}
    workflow = _workflow({"push": {"paths": ["a/**"]}}, {"twin": job})
    push = workflow.push
    assert push is not None

    site = _state(tmp_path, workflow, base)._site(
        _Lane(),
        workflow,
        "twin",
        job,
        None,
        push,
        preflight_ci._push_fires,
        twin="w.twin",
        event=preflight_ci.PUSH_EVENT,
    )

    assert site.outcome == outcome, site


@pytest.mark.parametrize(("base", "fires"), [("main", False), (EXECUTION, True)])
def test_a_pull_request_branch_filter_is_read_for_the_base(base: str, fires: bool) -> None:
    config = {"branches": [EXECUTION], "paths": ["a/**"]}

    assert preflight_ci._pull_request_fires(config, ["a/x.py"], base=base)[0] is fires


def test_the_changes_job_context_names_the_base(tmp_path: Path) -> None:
    workflow = _workflow({"pull_request": {}}, {})
    assert _state(tmp_path, workflow, EXECUTION)._context()["github.base_ref"] == EXECUTION
    assert _state(tmp_path, workflow, "main")._context()["github.base_ref"] == "main"


def test_a_lane_never_inherits_the_run_s_base(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The base is the run's: a lane's own tests build repositories with their own bases (the hook exports the variable
    for a branch bound for the execution branch, and steward's suites run as lanes of that run)."""
    from pyforge.steward import preflight

    monkeypatch.setenv("PYFORGE_PREFLIGHT_BASE", EXECUTION)
    monkeypatch.setenv("PYFORGE_SOME_SETTING", "kept")

    env = preflight._lane_scratch_env(tmp_path / "lane")  # noqa: SLF001

    assert "PYFORGE_PREFLIGHT_BASE" not in env
    assert env["PYFORGE_SOME_SETTING"] == "kept"
