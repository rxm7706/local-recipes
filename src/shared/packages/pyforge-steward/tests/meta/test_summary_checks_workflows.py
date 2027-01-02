"""Story 241.1: each of the six path-filtered workflows reports one summary check on every pull request."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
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


_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)


def _git_env() -> dict[str, str]:
    env = {key: value for key, value in os.environ.items() if key not in _LEAKY_GIT_VARS and not key.startswith("GIT_")}
    env.pop("PYTHONPATH", None)
    return env


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True, env=_git_env()).stdout


def _summary_run(workflow: str) -> str:
    jobs = _load(workflow)["jobs"]
    summary = jobs[SUMMARY_CHECKS[workflow]]
    runs = [str(step.get("run", "")) for step in summary.get("steps") or [] if step.get("run")]
    assert runs, f"{workflow} summary has no run step"
    return runs[-1]


@pytest.mark.parametrize("workflow", sorted(SUMMARY_CHECKS))
def test_each_summary_job_reads_the_summary_checks_switch(workflow: str) -> None:
    """Story 245.1: the live summary job consults summary_checks from origin/main."""
    jobs = _load(workflow)["jobs"]
    summary = jobs[SUMMARY_CHECKS[workflow]]
    steps = summary.get("steps") or []
    uses = [str(step.get("uses", "")) for step in steps]
    assert any(item.startswith("actions/checkout") for item in uses), f"{workflow} summary does not check out"
    checkout = next(step for step in steps if str(step.get("uses", "")).startswith("actions/checkout"))
    assert (checkout.get("with") or {}).get("fetch-depth") == 2
    assert any("setup-estate-python" in item for item in uses), f"{workflow} summary has no estate Python"
    run_text = "\n".join(str(step.get("run", "")) for step in steps)
    assert "summary_checks" in run_text, f"{workflow} summary never consults summary_checks"


def test_the_live_station_tests_summary_step_skips_when_the_switch_is_off(tmp_path: Path) -> None:
    """Off on main must skip the CI summary gate, record the skip, and exit 0."""
    repo = tmp_path / "repo"
    scripts = repo / "scripts"
    scripts.mkdir(parents=True)
    shutil.copy(REPO_ROOT / "scripts" / "gate_flags.toml", scripts / "gate_flags.toml")
    consult = REPO_ROOT / "scripts" / "summary_checks_consult.py"
    if consult.is_file():
        shutil.copy(consult, scripts / "summary_checks_consult.py")
    core_src = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-core" / "src" / "pyforge" / "core"
    target = repo / "src" / "shared" / "packages" / "pyforge-core" / "src" / "pyforge" / "core"
    target.mkdir(parents=True)
    shutil.copy(core_src / "__init__.py", target / "__init__.py")
    switch = core_src / "gate_switch.py"
    if switch.is_file():
        shutil.copy(switch, target / "gate_switch.py")
    flags = repo / "src" / "platform" / "config" / "flags.json"
    flags.parent.mkdir(parents=True)
    flags.write_text(
        json.dumps(
            {
                "flags": {
                    "pyforge.steward.gate_flags": {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": "on",
                    },
                    "pyforge.steward.gate.summary_checks": {
                        "state": "ENABLED",
                        "variants": {"on": True, "off": False},
                        "defaultVariant": "off",
                    },
                }
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "steward-test@example.com")
    _git(repo, "config", "user.name", "Steward Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "main holds summary_checks off")
    sha = _git(repo, "rev-parse", "HEAD").strip()
    _git(repo, "update-ref", "refs/remotes/origin/main", sha)
    env = _git_env()
    env["SUMMARY_RESULT_CHANGES"] = "failure"
    proc = subprocess.run(
        ["bash", "-c", _summary_run("pyforge-station-tests.yml")],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
        env=env,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "skipped summary_checks: switch off" in proc.stdout
