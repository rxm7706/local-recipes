"""Story 153.2 (spec-pyforge-steward CAP-159, amended 2026-11-29): every pull-request CI job with a local twin has a lane.

``docs/governance/ci-surfaces.yaml`` names a CI job's local twin in its row's ``local_twin`` (the first word is the
pixi task). ``pr-preflight`` runs a registered twin exactly when CI's own rules would run its job
(``preflight_ci.twin_jobs``), so a twin that no lane of ``pr-preflight-lanes`` runs is a CI job the preflight can never
answer for: herald's PR #2458 passed a full preflight and then went red on Platform CI, whose twin
(``platform-ci-local --test``) no lane ran.

The guard: every ``kind: ci-job`` row whose workflow fires on ``pull_request`` and that names a ``local_twin`` must have
that twin's task in the ``depends-on`` closure of ``pr-preflight-lanes``. The not-covered list (the container and
guild-container jobs, which need Docker or podman; atlas's Chromium/DuckDB/WASM; herald's browser check; scribe's
Postgres) is declared where the registry already declares it: the rows this guard skips say ``trigger: main`` -- the
job runs on the push to main, never on a pull request (steward Stories 117.6 / 117.8, ruling D1; the nightly canary
builds the high-cost ones, ``scripts/ci_canary.py`` reading the same key) -- and the guard below answers for those.

Steward Story 117.48 (CAP-159, amended 2026-12-04): a ``trigger: main`` job is not exempt from being answered for. It
runs on the push to main after the merge, so a green preflight that never ran it says nothing about what main will run
(the full CFE net's ``TestReadPixiConfig`` failure sat on main through five pushes, PR #2471). Each such row names a
``local_twin`` whose task is in the ``depends-on`` closure of ``pr-preflight-lanes`` -- the full net's ``test-ci`` --
or a ``local_twin_waived`` reason no lane can run it (a container engine it needs, or something it publishes). Which
jobs those are is held to the workflows by ``tests/meta/test_pull_request_exempt_surfaces.py``.
"""

from __future__ import annotations

import copy
import re
import tomllib
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import pytest
import yaml

from pyforge.steward import preflight_ci

# This module reads the live tree outside its package (the registry, the workflows, pixi.toml), so it runs in the
# station's live-tree half (pyforge-steward-live-test) and fires on what it reads (Story 117.4).
pytestmark = pytest.mark.live_tree

ROOT = Path(__file__).resolve().parents[6]
REGISTRY = ROOT / "docs" / "governance" / "ci-surfaces.yaml"
LANES_ROOT = "pr-preflight-lanes"
#: The registry's own mark for a job that never runs on a pull request (``scripts/ci_canary.py``, ``pause-ci.md``).
MAIN_ONLY = "main"


def _registry() -> dict[str, Any]:
    return yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))


def _pixi() -> dict[str, Any]:
    return tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))


def _pull_request_workflows() -> frozenset[str]:
    return frozenset(w.file for w in preflight_ci.load_workflows(ROOT) if w.pull_request is not None)


def uncovered_twins(
    registry: Mapping[str, Any], pull_request_workflows: frozenset[str], pixi: Mapping[str, Any]
) -> list[str]:
    """One line per pull-request ``kind: ci-job`` row whose ``local_twin`` no ``pr-preflight-lanes`` lane runs."""
    lanes = preflight_ci._closure(pixi, LANES_ROOT)
    problems: list[str] = []
    for row in registry.get("surfaces") or []:
        if not isinstance(row, dict) or str(row.get("kind") or "") != "ci-job":
            continue
        twin = str(row.get("local_twin") or "").split()[:1]
        if not twin or str(row.get("trigger") or "") == MAIN_ONLY:
            continue
        if Path(str(row.get("workflow") or "")).name not in pull_request_workflows:
            continue
        if twin[0] not in lanes:
            problems.append(
                f"{row.get('id')}: its local twin `{twin[0]}` is in no lane of {LANES_ROOT} "
                f"({row.get('workflow')} job {row.get('job')!r} runs on a pull request)"
            )
    return problems


def unanswered_main_only_jobs(registry: Mapping[str, Any], pixi: Mapping[str, Any]) -> list[str]:
    """One line per ``trigger: main`` ``kind: ci-job`` row that no ``pr-preflight-lanes`` lane answers for and whose row
    gives no ``local_twin_waived`` reason (Story 117.48)."""
    lanes = preflight_ci._closure(pixi, LANES_ROOT)
    problems: list[str] = []
    for row in registry.get("surfaces") or []:
        if not isinstance(row, dict) or str(row.get("kind") or "") != "ci-job":
            continue
        if str(row.get("trigger") or "") != MAIN_ONLY:
            continue
        words = str(row.get("local_twin") or "").split()
        # A lane is a pixi task run with no arguments, so only a bare-task twin can be a lane: `platform-ci-local`
        # never answers for `platform-ci-local --images --container` (Story 117.48's review).
        if len(words) == 1 and words[0] in lanes:
            continue
        if str(row.get("local_twin_waived") or "").strip():
            continue
        if len(words) > 1:
            named = f"its local twin `{' '.join(words)}` takes arguments no lane of {LANES_ROOT} passes"
        elif words:
            named = f"its local twin `{words[0]}` is in no lane of {LANES_ROOT}"
        else:
            named = "it names no local twin"
        problems.append(
            f"{row.get('id')}: runs only on main, {named}, and its row gives no local_twin_waived reason "
            f"({row.get('workflow')} job {row.get('job')!r})"
        )
    return problems


def _planted(row: dict[str, Any]) -> dict[str, Any]:
    registry = copy.deepcopy(_registry())
    registry["surfaces"].append(row)
    return registry


PLANTED = {
    "id": "planted.unrun-twin",
    "workflow": ".github/workflows/platform-ci.yml",
    "job": "checks",
    "kind": "ci-job",
    "local_twin": "no-lane-runs-this --stage",
}


def test_every_pull_request_job_with_a_local_twin_has_a_preflight_lane() -> None:
    assert uncovered_twins(_registry(), _pull_request_workflows(), _pixi()) == []


def test_the_platform_ci_jobs_name_their_twin_and_a_lane_runs_it() -> None:
    """The rows this story wired: Platform CI's ``checks`` and ``test`` jobs, twin ``platform-ci-local-test``."""
    rows = {row["id"]: row for row in _registry()["surfaces"] if isinstance(row, dict)}
    for row_id in ("platform-ci.checks", "platform-ci.test"):
        assert rows[row_id]["local_twin"] == "platform-ci-local-test"
    assert "platform-ci-local-test" in preflight_ci._closure(_pixi(), LANES_ROOT)


def test_a_planted_row_whose_twin_no_lane_runs_fails_by_name() -> None:
    problems = uncovered_twins(_planted(dict(PLANTED)), _pull_request_workflows(), _pixi())
    assert len(problems) == 1
    assert problems[0].startswith("planted.unrun-twin: its local twin `no-lane-runs-this`")


def test_dropping_the_platform_twin_from_the_lanes_fails_naming_both_rows() -> None:
    """Mutation: the lane leaves ``pr-preflight-lanes`` -- the guard names both Platform CI rows."""
    pixi = _pixi()
    aggregate = pixi["feature"]["guild-tasks"]["tasks"][LANES_ROOT]
    aggregate["depends-on"] = [dep for dep in aggregate["depends-on"] if dep != "platform-ci-local-test"]
    problems = uncovered_twins(_registry(), _pull_request_workflows(), pixi)
    assert sorted(p.split(":", 1)[0] for p in problems) == ["platform-ci.checks", "platform-ci.test"]


@pytest.mark.parametrize(
    "change",
    [
        {"trigger": MAIN_ONLY},  # the registry's not-covered mark: never a pull-request job
        {"workflow": ".github/workflows/no-such-workflow.yml"},  # no pull_request trigger to fire on
        {"kind": "workflow"},  # a workflow row names no job
        {"local_twin": "   "},  # no twin
    ],
    ids=["trigger-main", "no-pull-request-workflow", "not-a-ci-job", "blank-twin"],
)
def test_a_row_outside_the_guard_is_not_judged(change: dict[str, str]) -> None:
    assert uncovered_twins(_planted({**PLANTED, **change}), _pull_request_workflows(), _pixi()) == []


def test_the_registry_s_not_covered_rows_are_the_waived_main_only_jobs() -> None:
    """Story 117.48: the not-covered list is the rows that say ``local_twin_waived``, each a job that runs only on main
    (the image builds and the publishers); it grows only through this test's diff. The full CFE net is not among them:
    ``test-ci`` answers for it."""
    rows = [row for row in _registry()["surfaces"] if isinstance(row, dict)]
    waived = {row["id"] for row in rows if str(row.get("local_twin_waived") or "").strip()}
    assert waived == {
        "station-tests.guild-container",
        "platform-ci.container",
        "platform-ci.container-dbgpt",
        "platform-ci.golden-path-promotion",
        "platform-ci.golden-path-gate",
        "pages.deploy",
        "kedro-viz-publish.changes",
        "kedro-viz-publish.publish",
        "kedro-viz-publish.vizro",
    }
    assert all(row.get("trigger") == MAIN_ONLY for row in rows if row["id"] in waived)


# ---- Story 117.48: a job that runs only on main is answered for, or says why it cannot be ---------------------------

MAIN_ONLY_PLANTED = {
    "id": "planted.main-only",
    "workflow": ".github/workflows/cfe-regression-net.yml",
    "job": "cfe-regression-net",
    "kind": "ci-job",
    "trigger": MAIN_ONLY,
}


def test_every_main_only_job_has_a_lane_or_a_waiver() -> None:
    assert unanswered_main_only_jobs(_registry(), _pixi()) == []


def test_the_full_cfe_net_is_answered_by_the_test_ci_lane() -> None:
    row = next(row for row in _registry()["surfaces"] if row["id"] == "cfe-regression-net.cfe-regression-net")
    assert row["local_twin"] == "test-ci"
    assert "local_twin_waived" not in row
    assert "test-ci" in preflight_ci._closure(_pixi(), LANES_ROOT)


@pytest.mark.parametrize(
    "extra",
    [{"local_twin": "no-lane-runs-this"}, {}, {"local_twin": "test-ci --with-flags"}],
    ids=["unrun-twin", "no-twin", "twin-with-arguments"],
)
def test_a_planted_main_only_row_with_no_lane_and_no_waiver_fails_by_name(extra: dict[str, str]) -> None:
    problems = unanswered_main_only_jobs(_planted({**MAIN_ONLY_PLANTED, **extra}), _pixi())
    assert len(problems) == 1
    assert problems[0].startswith("planted.main-only: runs only on main")


def test_a_waived_main_only_row_is_not_judged() -> None:
    planted = {**MAIN_ONLY_PLANTED, "local_twin_waived": "needs a container engine"}
    assert unanswered_main_only_jobs(_planted(planted), _pixi()) == []


def test_dropping_test_ci_from_the_lanes_fails_naming_the_full_net() -> None:
    """Mutation: the full net's twin leaves ``pr-preflight-lanes`` -- the guard names the full net's row."""
    pixi = _pixi()
    aggregate = pixi["feature"]["guild-tasks"]["tasks"][LANES_ROOT]
    aggregate["depends-on"] = [
        dep for dep in aggregate["depends-on"] if not (isinstance(dep, dict) and dep.get("task") == "test-ci")
    ]
    problems = unanswered_main_only_jobs(_registry(), pixi)
    assert [p.split(":", 1)[0] for p in problems] == ["cfe-regression-net.cfe-regression-net"]


# ---- the twin's environments: declared once on its rows, pinned to the script's own install lines --------------------

SCRIPT = ROOT / "scripts" / "platform-ci-local.sh"
SCRIPT_REL = "scripts/platform-ci-local.sh"


def script_stage_environments(text: str) -> tuple[tuple[str, ...], dict[str, tuple[str, ...]]]:
    """``_envs_for_stages`` as the script writes it: its install order and each stage's environments."""
    body = text[text.index("  _envs_for_stages() {") : text.index("  _stages_use_engine() {")]
    order = tuple(re.search(r"ordered=\(([^)]*)\)", body).group(1).split())  # type: ignore[union-attr]
    stages = {
        stage: tuple(envs.split()) for stage, envs in re.findall(r"^\s+(\w+)\) need\+=\(([^)]*)\) ;;", body, re.M)
    }
    return order, stages


def _task_stages(pixi: Mapping[str, Any], task: str) -> list[str] | None:
    """The stages a task passes the script, or ``None`` when its command does not run the script."""
    words = str((preflight_ci._task_def(pixi, task) or {}).get("cmd") or "").split()
    if SCRIPT_REL not in words:
        return None
    return [word.removeprefix("--") for word in words[words.index(SCRIPT_REL) + 1 :] if word.startswith("--")]


def environment_problems(registry: Mapping[str, Any], pixi: Mapping[str, Any], script_text: str) -> list[str]:
    """One line per preflight-lane twin row whose ``local_twin_environments`` is not what its script installs."""
    lanes = preflight_ci._closure(pixi, LANES_ROOT)
    order, by_stage = script_stage_environments(script_text)
    problems: list[str] = []
    for row in registry.get("surfaces") or []:
        if not isinstance(row, dict):
            continue
        twin = str(row.get("local_twin") or "").split()[:1]
        if not twin or twin[0] not in lanes:
            continue
        stages = _task_stages(pixi, twin[0])
        if stages is None:
            continue
        needed = {env for stage in (stages or list(by_stage)) for env in by_stage.get(stage, ())}
        expected = [env for env in order if env in needed]
        declared = list(row.get("local_twin_environments") or [])
        if declared != expected:
            problems.append(f"{row.get('id')}: local_twin_environments {declared} but {SCRIPT_REL} installs {expected}")
    return problems


def test_each_twin_row_declares_the_environments_its_script_installs() -> None:
    assert environment_problems(_registry(), _pixi(), SCRIPT.read_text(encoding="utf-8")) == []


def test_the_platform_twin_declares_the_test_stage_environments() -> None:
    rows = {row["id"]: row for row in _registry()["surfaces"] if isinstance(row, dict)}
    for row_id in ("platform-ci.checks", "platform-ci.test"):
        assert rows[row_id]["local_twin_environments"] == ["platform-ci-test", "platform-dev"]
    environments = _pixi()["environments"]
    assert {"platform-ci-test", "platform-dev"} <= environments.keys()


def test_a_script_that_installs_another_environment_fails_naming_the_rows() -> None:
    """Mutation: the script's test stage also installs pyforge-warden -- the declaration no longer matches."""
    text = SCRIPT.read_text(encoding="utf-8")
    drifted = text.replace(
        "test) need+=(platform-ci-test platform-dev) ;;",
        "test) need+=(platform-ci-test platform-dev pyforge-warden) ;;",
    )
    assert drifted != text
    problems = environment_problems(_registry(), _pixi(), drifted)
    assert sorted(p.split(":", 1)[0] for p in problems) == ["platform-ci.checks", "platform-ci.test"]
