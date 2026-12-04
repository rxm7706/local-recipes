"""Stories 117.6 and 117.8 (spec-pyforge-steward CAP-175, operator ruling D1 of 2026-10-27): the image builds and the
CFE regression net never run on a pull_request.

The registry (``docs/governance/ci-surfaces.yaml``) says so with ``trigger: main`` on each row; this test reads those rows
and proves three things against the live tree: each job's ``if:`` keeps it off a pull_request, the nightly canary's
matrix (``scripts/ci_canary.py``) builds every high-cost one, and the pull-request lane that replaces the CFE net
(``cfe-meta``) runs only on a pull_request. A row that gains ``trigger: main`` without the workflow following, or a job
that quietly returns to the PR path, reds here.

Steward Story 117.48 (CAP-159, amended 2026-12-04): the mark is held to the workflows both ways. ``preflight_ci``'s
``main_only_jobs`` reads every job that can run on the push to main and never on a pull request from the workflow files
alone, and the registry's ``trigger: main`` rows must be exactly that set: a job that leaves the pull-request path
(``pages.deploy``, the ``kedro-viz-publish`` jobs) is seen whatever its row says.
"""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

import pytest
import yaml

from pyforge.steward import preflight_ci

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
REGISTRY = REPO_ROOT / "docs" / "governance" / "ci-surfaces.yaml"
CANARY = REPO_ROOT / "scripts" / "ci_canary.py"


def _rows() -> list[dict]:
    data = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
    return [r for r in data["surfaces"] if isinstance(r, dict)]


#: The test's own reading, independent of ``preflight_ci``: an ``if:`` atom that keeps a job off a pull request.
_OFF_PR = re.compile(r"github\.event_name\s*!=\s*'pull_request'|github\.event_name\s*==\s*'push'")


def _oracle_off_pr(doc: dict, job_id: str) -> bool:
    """The job never runs on a pull request: its workflow has no pull_request trigger, its ``if:`` carries an
    off-PR atom, or it needs a job that never does."""
    triggers = doc.get("on", doc.get(True))
    if "pull_request" not in (triggers if isinstance(triggers, (dict, list)) else [triggers]):
        return True
    job = doc["jobs"][job_id]
    if _OFF_PR.search(" ".join(str(job.get("if", "")).split())):
        return True
    needs = job.get("needs") or []
    return any(_oracle_off_pr(doc, dep) for dep in ([needs] if isinstance(needs, str) else needs))


def _oracle_on_main_push(doc: dict) -> bool:
    """The workflow starts on a push to main (its ``on.push.branches`` names main)."""
    triggers = doc.get("on", doc.get(True))
    push = triggers.get("push") if isinstance(triggers, dict) else None
    return isinstance(push, dict) and "main" in (push.get("branches") or [])


def _job_if(row: dict) -> str:
    doc = yaml.safe_load((REPO_ROOT / row["workflow"]).read_text(encoding="utf-8"))
    job = doc["jobs"][row["job"]]
    return " ".join(str(job.get("if", "")).split())


def _main_rows() -> list[dict]:
    rows = [r for r in _rows() if r.get("trigger") == "main"]
    assert rows, "no registry row carries trigger: main"
    return rows


def test_the_d1_surfaces_carry_trigger_main() -> None:
    ids = {r["id"] for r in _main_rows()}
    assert {
        "station-tests.guild-container",
        "platform-ci.container",
        "platform-ci.container-dbgpt",
        "platform-ci.golden-path-promotion",
        "cfe-regression-net.cfe-regression-net",
    } <= ids


@pytest.mark.parametrize("row", _main_rows(), ids=lambda r: r["id"])
def test_a_trigger_main_job_never_runs_on_a_pull_request(row: dict) -> None:
    """Read by the test's own oracle, not by ``preflight_ci`` (Story 117.48's review)."""
    doc = yaml.safe_load((REPO_ROOT / row["workflow"]).read_text(encoding="utf-8"))
    assert _oracle_off_pr(doc, row["job"]), f"{row['id']}: {_job_if(row)!r} does not keep the job off a pull_request"
    assert _oracle_on_main_push(doc), f"{row['id']}: its workflow never runs on the push to main"


def marks_out_of_step(registry: dict, workflows: list[preflight_ci.Workflow]) -> list[str]:
    """One line per ``kind: ci-job`` job whose ``trigger: main`` mark disagrees with the workflow (Story 117.48)."""
    derived = preflight_ci.main_only_jobs(workflows)
    rows = {
        (Path(str(r.get("workflow") or "")).name, str(r.get("job") or "")): r
        for r in registry["surfaces"]
        if isinstance(r, dict) and r.get("kind") == "ci-job"
    }
    problems = [
        f"{row['id']}: says trigger: main, but its job can run on a pull request or never on the push to main"
        for key, row in rows.items()
        if row.get("trigger") == "main" and key not in derived
    ]
    for key in sorted(derived):
        row = rows.get(key)
        if row is None:
            problems.append(f"{key[0]} job {key[1]!r}: runs only on main and has no kind: ci-job row")
        elif row.get("trigger") != "main":
            problems.append(
                f"{row['id']}: its job runs on the push to main and never on a pull request; mark it trigger: main"
            )
    return problems


def test_the_registry_marks_exactly_the_jobs_that_run_only_on_main() -> None:
    registry = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
    assert marks_out_of_step(registry, preflight_ci.load_workflows(REPO_ROOT)) == []


def test_an_unmarked_main_only_job_and_a_stray_mark_each_fail_by_name() -> None:
    """Mutation: drop ``pages.deploy``'s mark and mark ``cfe-meta`` -- each is named."""
    registry = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
    for row in registry["surfaces"]:
        if isinstance(row, dict) and row.get("id") == "pages.deploy":
            row.pop("trigger")
        if isinstance(row, dict) and row.get("id") == "cfe-regression-net.cfe-meta":
            row["trigger"] = "main"
    problems = marks_out_of_step(registry, preflight_ci.load_workflows(REPO_ROOT))
    assert sorted(p.split(":", 1)[0] for p in problems) == ["cfe-regression-net.cfe-meta", "pages.deploy"]


def test_the_nightly_canary_builds_every_high_cost_trigger_main_surface() -> None:
    spec = importlib.util.spec_from_file_location("ci_canary_live", CANARY)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    registry = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
    built = {entry["id"] for entry in json.loads(module.matrix_json(registry))["include"]}
    expected = {r["id"] for r in _main_rows() if r.get("cost") == "high"}
    assert expected <= built, sorted(expected - built)


def test_the_canary_runs_nightly() -> None:
    doc = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "ci-canary.yml").read_text(encoding="utf-8"))
    crons = (
        [entry["cron"] for entry in doc[True]["schedule"]]
        if True in doc
        else [entry["cron"] for entry in doc["on"]["schedule"]]
    )
    assert crons == ["0 4 * * *"], crons


def test_the_cfe_meta_lane_runs_only_on_a_pull_request() -> None:
    row = next(r for r in _rows() if r["id"] == "cfe-regression-net.cfe-meta")
    condition = _job_if(row)
    assert "github.event_name == 'pull_request'" in condition, condition
    doc = yaml.safe_load((REPO_ROOT / row["workflow"]).read_text(encoding="utf-8"))
    runs = " ".join(str(s.get("run", "")) for s in doc["jobs"]["cfe-meta"]["steps"])
    assert "test-ci-meta" in runs
