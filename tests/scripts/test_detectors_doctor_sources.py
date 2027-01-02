"""Tests for ``scripts/detectors.py``'s Doctor-source integration.

Two groups:

1. ``_doctor_sources()`` (Story 6.2) -- the ``--list``-only diagnostic
   catalog view. Two branches, mirroring the spec's I/O & Edge-Case Matrix:
   ``pyforge.doctor`` importable -- ``(True, rows)``, one row per
   ``sources.REGISTRY`` entry; NOT importable -- ``(False, [])``, never a
   crash, never a registry finding.
2. ``_run_doctor_sources()`` / ``main()`` (Story 6.9) -- the REAL run path.
   Unlike group 1, an unimportable ``pyforge.doctor`` here is NOT a benign
   absence: post-retirement, the ten origin ``scripts/*_check.py`` files are
   gone, so this is the ONLY place those ten verdicts are measured. Pins the
   "unknown, never green" regression the story's own precondition names --
   confirmed to fail against the pre-fix code (this file's own git history:
   `_run_doctor_sources` reverted, the new test below went red -- a silent
   `exit_code == 0` over a post-retirement fixture with zero scanned
   detectors, exactly the false green the precondition describes).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

# `pyforge.doctor` isn't installed in every env this test might run under
# (e.g. the fat `local-recipes` env doesn't carry the dedicated
# `pyforge-doctor` conda package) -- import it straight from source so the
# "importable" branch below is a real exercise of the merge, not a skip.
_DOCTOR_SRC = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-doctor" / "src"
if str(_DOCTOR_SRC) not in sys.path:
    sys.path.insert(0, str(_DOCTOR_SRC))

# `scripts/` has no `__init__.py` -- reach detectors.py the same way
# `scripts/fleet_scan.py` reaches its own scripts/ siblings.
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import detectors  # noqa: E402  (sys.path must be set up first)


def test_doctor_sources_returns_one_row_per_registry_entry_when_importable():
    from pyforge.doctor.sources import REGISTRY

    available, rows = detectors._doctor_sources()

    assert available is True
    assert len(rows) == len(REGISTRY)
    for row, registration in zip(rows, REGISTRY):
        assert row == registration.to_json_dict()


def test_doctor_sources_degrades_to_empty_list_when_package_not_importable(
    monkeypatch,
):
    # A name mapped to None in sys.modules makes the next
    # `from <name> import ...` raise ImportError, without actually
    # uninstalling anything -- the exact branch `_doctor_sources()` must
    # catch rather than let propagate.
    monkeypatch.setitem(sys.modules, "pyforge.doctor.sources", None)

    assert detectors._doctor_sources() == (False, [])


def test_list_json_includes_availability_flag_and_matching_source_rows():
    from pyforge.doctor.sources import REGISTRY

    proc = subprocess.run(
        [sys.executable, str(_SCRIPTS_DIR / "detectors.py"), "--list", "--json"],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=60,
        env={**os.environ, "PYTHONPATH": str(_DOCTOR_SRC)},
    )
    assert proc.returncode in (0, 1)  # 1 is a pre-existing registry finding, not this test's concern
    payload = json.loads(proc.stdout)
    assert payload["doctor_sources_available"] is True
    assert len(payload["doctor_sources"]) == len(REGISTRY)


def test_list_human_readable_reports_doctor_sources_section():
    proc = subprocess.run(
        [sys.executable, str(_SCRIPTS_DIR / "detectors.py"), "--list"],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=60,
        env={**os.environ, "PYTHONPATH": str(_DOCTOR_SRC)},
    )
    assert "doctor sources (declared, not scanned):" in proc.stdout
    assert "marshal-durability" in proc.stdout
    assert "subject=marshal" in proc.stdout
    assert "owner=doctor" in proc.stdout


# --- _run_doctor_sources() / main() real run path (Story 6.9) -----------------


def _post_retirement_fixture(tmp_path: Path) -> None:
    """A repo tree shaped like the state AFTER this story's Commit 2:
    ``scripts/`` and ``docs/dashboard/`` exist but hold none of the ten
    retired ``*_check.py`` files -- ``discover()`` must find ZERO scanned
    detectors here, so the only way this fixture reports anything is via
    ``_run_doctor_sources``. Mirrors the story's own "post-retirement
    fixture" wording in its Code Map."""
    (tmp_path / "scripts").mkdir()
    (tmp_path / "docs" / "dashboard").mkdir(parents=True)
    (tmp_path / "pixi.toml").write_text("", encoding="utf-8")


def test_run_doctor_sources_returns_ten_unknown_rows_when_unimportable(monkeypatch):
    monkeypatch.setitem(sys.modules, "pyforge.doctor.sources", None)

    rows = detectors._run_doctor_sources("all")

    assert len(rows) == len(detectors._DOCTOR_SOURCE_TASKS)
    assert all(row["status"] == "unknown" for row in rows)
    assert all(row["rc"] == 2 for row in rows)
    assert all("pyforge.doctor is not importable" in row["summary"] for row in rows)


def test_run_doctor_sources_filters_by_scope_like_a_scanned_detector(monkeypatch):
    """Scope filtering and row building, judged against stub gathers (doctor Story 47.1). The real gathers walk the
    live tree: when this test called them twice it spent 684.59 s of the 691.89 s that the two-file
    `pyforge-doctor-aggregate-scripts-test` task (59 tests) took, and ran the Detectors `scripts-suite` job past its
    timeout. `detectors-ci` in the `detectors` job already runs every one of them for real. Every
    `_DOCTOR_SOURCE_TASKS` name gets a stub, so a gather that ran anyway would read `unknown` (KeyError), not `pass`.
    Isolated from the live parked `story-status` switch so gather order stays independent of skip listing."""
    _doctor_dispatch()
    _enable_every_doctor_source(monkeypatch)
    from pyforge.doctor import sources
    from pyforge.doctor.models import Source

    names = [name for name, _task in detectors._DOCTOR_SOURCE_TASKS]
    monkeypatch.setattr(
        "pyforge.doctor.sources.__main__.DISPATCH", {name: (lambda root: []) for name in names}
    )

    # Steward 30.2: dashboard-drift is repo-scope (reintroduction gate).
    repo_rows = detectors._run_doctor_sources("repo")
    all_rows = detectors._run_doctor_sources("all")

    assert len(all_rows) == len(detectors._DOCTOR_SOURCE_TASKS)
    assert len(repo_rows) == len(detectors._DOCTOR_SOURCE_TASKS)
    assert "dashboard-drift" in {row["name"] for row in repo_rows}
    assert "dashboard-drift" in {row["name"] for row in all_rows}

    # Row building: one row per task, in order, scoped by `scope_for`, each a clean pass.
    tasks = dict(detectors._DOCTOR_SOURCE_TASKS)
    assert [row["name"] for row in all_rows] == names
    for row in all_rows:
        assert row["task"] == tasks[row["name"]]
        assert row["scope"] == sources.scope_for(Source(row["name"]))
        assert (row["status"], row["rc"], row["summary"]) == ("pass", 0, "no findings"), row
    # A real runtime-scope source, if one is ever registered, is not in the repo rows.
    assert {row["name"] for row in repo_rows} == {
        name for name in names if sources.scope_for(Source(name)) == "repo"
    }

    # A repo-scope call skips a runtime-scope source. Every registered source is repo-scope today, so mark one
    # runtime through `scope_for`, which `_run_doctor_sources` reads at call time.
    runtime_name = next(name for name in names if name != "dashboard-drift")
    real_scope_for = sources.scope_for
    monkeypatch.setattr(
        sources,
        "scope_for",
        lambda source: "runtime" if source.value == runtime_name else real_scope_for(source),
    )

    repo_rows = detectors._run_doctor_sources("repo")
    all_rows = detectors._run_doctor_sources("all")
    runtime_rows = detectors._run_doctor_sources("runtime")

    assert runtime_name not in {row["name"] for row in repo_rows}
    assert len(repo_rows) == len(detectors._DOCTOR_SOURCE_TASKS) - 1
    assert "dashboard-drift" in {row["name"] for row in repo_rows}
    assert len(all_rows) == len(detectors._DOCTOR_SOURCE_TASKS)
    assert {row["name"]: row["scope"] for row in all_rows}[runtime_name] == "runtime"
    assert [(row["name"], row["scope"]) for row in runtime_rows] == [(runtime_name, "runtime")]


def test_doctor_source_tasks_include_ledger_direction_wiring():
    """Story 35.1 / DW-FU-18-1: ledger-direction stays wired in detectors-ci."""
    assert ("ledger-direction", "ledger-direction-check") in detectors._DOCTOR_SOURCE_TASKS


def test_doctor_source_tasks_include_capability_effect_beside_story_status():
    """Story 21.11: capability-effect must stay in the detectors sweep
    immediately after story-status so one run answers both questions."""
    tasks = dict(detectors._DOCTOR_SOURCE_TASKS)
    assert tasks["story-status"] == "story-status-check"
    assert tasks["capability-effect"] == "capability-effect-check"
    names = [name for name, _task in detectors._DOCTOR_SOURCE_TASKS]
    assert names.index("capability-effect") == names.index("story-status") + 1


def test_doctor_source_tasks_include_status_body_beside_capability_effect():
    """Story 21.16: status-body-consistency must stay in the detectors sweep
    immediately after capability-effect."""
    tasks = dict(detectors._DOCTOR_SOURCE_TASKS)
    assert tasks["status-body-consistency"] == "status-body-consistency-check"
    names = [name for name, _task in detectors._DOCTOR_SOURCE_TASKS]
    assert names.index("status-body-consistency") == names.index("capability-effect") + 1


def test_doctor_source_tasks_include_general_docs_beside_frozen_path():
    """Story 22.3: general-docs-consistency must stay in the detectors sweep
    immediately after frozen-path-changed, its neighbour since doctor Story 21.17
    retired pixi-currency-ledger."""
    tasks = dict(detectors._DOCTOR_SOURCE_TASKS)
    assert tasks["general-docs-consistency"] == "general-docs-consistency-check"
    names = [name for name, _task in detectors._DOCTOR_SOURCE_TASKS]
    assert "pixi-currency-ledger" not in names
    assert "pixi-currency-staleness-check" not in tasks.values()
    assert names.index("general-docs-consistency") == names.index("frozen-path-changed") + 1


def test_doctor_source_tasks_include_capability_ledger_beside_general_docs():
    """Story 55.2: capability-ledger must stay in the detectors sweep
    immediately after general-docs-consistency."""
    tasks = dict(detectors._DOCTOR_SOURCE_TASKS)
    assert tasks["capability-ledger"] == "capability-ledger-check"
    names = [name for name, _task in detectors._DOCTOR_SOURCE_TASKS]
    assert names.index("capability-ledger") == names.index("general-docs-consistency") + 1


def test_doctor_source_tasks_include_docs_shelf_occupancy():
    """Story 23.7: docs-shelf-occupancy must be in the detectors sweep,
    beside its repo-scope, offline, deterministic siblings."""
    tasks = dict(detectors._DOCTOR_SOURCE_TASKS)
    assert tasks["docs-shelf-occupancy"] == "docs-shelf-occupancy-check"


def test_doctor_source_tasks_include_writer_lock_as_a_repo_scope_row():
    """Story 56.5 (DOCTOR-CAP-100): `writer-lock`, the branch half of the chain-write guard
    (CUTOVR-CAP-8), is a repo-scope row, so `detectors.py --scope repo` (detectors-ci) runs
    it for every harness. Its `writer-lock-check` pixi task is steward Story 124.1's."""
    _doctor_dispatch()
    from pyforge.doctor.models import Source
    from pyforge.doctor.sources import scope_for

    assert ("writer-lock", "writer-lock-check") in detectors._DOCTOR_SOURCE_TASKS
    assert scope_for(Source.WRITER_LOCK) == "repo"


def test_doctor_source_tasks_include_hunk_survival_as_a_repo_scope_row_with_its_pixi_task():
    """doctor Story 77.2 (DOCTOR-CAP-102): `hunk-survival` is a repo-scope row with its own
    `hunk-survival-check` pixi task, so `detectors.py --scope repo` (detectors-ci) runs it on every branch, and steward
    Story 155.1's blocking step re-runs the same task."""
    _doctor_dispatch()
    from pyforge.doctor.models import Source
    from pyforge.doctor.sources import scope_for

    assert ("hunk-survival", "hunk-survival-check") in detectors._DOCTOR_SOURCE_TASKS
    assert scope_for(Source.HUNK_SURVIVAL) == "repo"
    pixi = (Path(__file__).resolve().parents[2] / "pixi.toml").read_text(encoding="utf-8")
    assert 'cmd = "python -m pyforge.doctor.sources hunk-survival"' in pixi


def test_doctor_source_tasks_include_burn_down_audit_as_a_repo_scope_row_with_its_pixi_task():
    """doctor Story 78.3 (DOCTOR-CAP-103): `burn-down-audit` is a repo-scope row with its own
    `burn-down-audit-check` pixi task, so `detectors.py --scope repo` (detectors-ci) runs it on every branch, and its
    own blocking Detectors step re-runs the source."""
    _doctor_dispatch()
    from pyforge.doctor.models import Source
    from pyforge.doctor.sources import scope_for

    assert ("burn-down-audit", "burn-down-audit-check") in detectors._DOCTOR_SOURCE_TASKS
    assert scope_for(Source.BURN_DOWN_AUDIT) == "repo"
    pixi = (Path(__file__).resolve().parents[2] / "pixi.toml").read_text(encoding="utf-8")
    assert 'cmd = "python -m pyforge.doctor.sources burn-down-audit"' in pixi


def test_doctor_source_tasks_include_home_path_citations_as_a_repo_scope_row_with_its_pixi_task():
    """doctor Story 86.2 (DOCTOR-CAP-111): `home-path-citations` is a repo-scope row with its own
    `home-path-citations-check` pixi task, so `detectors.py --scope repo` (detectors-ci) runs it on every branch and
    a document that cites a file in a home directory or an agent's private memory fails the merge bar."""
    _doctor_dispatch()
    from pyforge.doctor.models import Source
    from pyforge.doctor.sources import scope_for

    assert ("home-path-citations", "home-path-citations-check") in detectors._DOCTOR_SOURCE_TASKS
    assert scope_for(Source.HOME_PATH_CITATIONS) == "repo"
    pixi = (Path(__file__).resolve().parents[2] / "pixi.toml").read_text(encoding="utf-8")
    assert 'cmd = "python -m pyforge.doctor.sources home-path-citations"' in pixi


def test_doctor_source_tasks_include_policy_enforcers_as_a_repo_scope_row_with_its_pixi_task():
    """doctor Story 86.3 (DOCTOR-CAP-112): `policy-enforcers` is a repo-scope row with its own
    `policy-enforcers-check` pixi task, so `detectors.py --scope repo` (detectors-ci) runs it on every branch and an
    AGENTS.md Policy bullet with no row in the map, or a row naming an enforcer that does not exist, fails the merge
    bar."""
    _doctor_dispatch()
    from pyforge.doctor.models import Source
    from pyforge.doctor.sources import scope_for

    assert ("policy-enforcers", "policy-enforcers-check") in detectors._DOCTOR_SOURCE_TASKS
    assert scope_for(Source.POLICY_ENFORCERS) == "repo"
    pixi = (Path(__file__).resolve().parents[2] / "pixi.toml").read_text(encoding="utf-8")
    assert 'cmd = "python -m pyforge.doctor.sources policy-enforcers"' in pixi


@pytest.mark.parametrize(
    ("name", "task", "member"),
    [("ticket-trace", "ticket-trace-check", "TICKET_TRACE"), ("spec-lint", "spec-lint-check", "SPEC_LINT")],
)
def test_doctor_source_tasks_include_the_two_gates_as_repo_scope_rows_that_are_not_advisory(
    name: str, task: str, member: str
):
    """doctor Stories 84.3 and 84.4 (DOCTOR-CAP-107, DOCTOR-REQ-40): `ticket-trace` and `spec-lint` are repo-scope
    rows with their own pixi tasks, so `detectors.py --scope repo` (detectors-ci) runs them on every branch, and
    neither is advisory: nothing is exempted or baselined once the count is zero (ruling (au); STEWRD-CAP-200)."""
    import tomllib

    _doctor_dispatch()
    from pyforge.doctor.models import Source
    from pyforge.doctor.sources import scope_for

    assert (name, task) in detectors._DOCTOR_SOURCE_TASKS
    assert scope_for(Source[member]) == "repo"
    assert name not in detectors._ADVISORY_SOURCES
    manifest = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    declared = manifest["feature"]["guild-tasks"]["tasks"][task]
    assert declared["cmd"] == f"python -m pyforge.doctor.sources {name}"
    assert "Advisory" not in declared["description"] and "Never a FAIL" not in declared["description"]


def test_doctor_source_tasks_include_id_mint_collision_as_a_repo_scope_row_that_is_not_advisory():
    """doctor Story 86.1 (DOCTOR-CAP-110): `id-mint-collision` is a repo-scope row with its own pixi task, so
    `detectors.py --list` shows it at repo scope and `detectors.py --scope repo` (detectors-ci) runs it on every branch,
    and it is not advisory: an id two branches mint with different text fails the merge bar. The Detectors job's
    blocking step re-runs it with `--fail-unevaluable` after it has fetched the remote's branch heads."""
    import tomllib

    _doctor_dispatch()
    from pyforge.doctor.models import Source
    from pyforge.doctor.sources import scope_for

    assert ("id-mint-collision", "id-mint-collision-check") in detectors._DOCTOR_SOURCE_TASKS
    assert scope_for(Source.ID_MINT_COLLISION) == "repo"
    assert "id-mint-collision" not in detectors._ADVISORY_SOURCES
    manifest = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    declared = manifest["feature"]["guild-tasks"]["tasks"]["id-mint-collision-check"]
    assert declared["cmd"] == "python -m pyforge.doctor.sources id-mint-collision"
    assert "Advisory" not in declared["description"] and "Never a FAIL" not in declared["description"]


def test_the_listing_shows_id_mint_collision_at_repo_scope():
    """doctor Story 86.1 (DOCTOR-CAP-110): `python scripts/detectors.py --list --json` names the source and its scope."""
    proc = subprocess.run(
        [sys.executable, str(_SCRIPTS_DIR / "detectors.py"), "--list", "--json"],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=60,
        env={**os.environ, "PYTHONPATH": str(_DOCTOR_SRC)},
    )
    assert proc.returncode in (0, 1)  # 1 is a pre-existing registry finding, not this test's concern
    rows = [row for row in json.loads(proc.stdout)["doctor_sources"] if row["source"] == "id-mint-collision"]
    assert [(row["scope"], row["owning_station"]) for row in rows] == [("repo", "doctor")]


def _detectors_job_steps() -> list[dict]:
    yaml = pytest.importorskip("yaml")
    workflow = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "detectors.yml").read_text(encoding="utf-8"))
    return workflow["jobs"]["detectors"]["steps"]


def test_the_detectors_job_fetches_the_branch_heads_before_the_id_mint_collision_step_blocks():
    """doctor Story 86.1 (DOCTOR-CAP-110): the Detectors job runs `id-mint-collision --fail-unevaluable` as a blocking
    step, after a step that fetches the remote's branch heads, which the source itself never does; the fetch must not
    shallow the job's clone (`fetch-depth: 0`), whose later reads need the history."""
    steps = _detectors_job_steps()
    runs = [str(step.get("run", "")).strip() for step in steps]
    gate = "-m pyforge.doctor.sources id-mint-collision --fail-unevaluable"
    gates = [i for i, run in enumerate(runs) if run.endswith(gate)]
    assert len(gates) == 1, runs
    fetches = [i for i, run in enumerate(runs) if run.startswith("git fetch") and "refs/remotes/origin/*" in run]
    assert len(fetches) == 1 and fetches[0] < gates[0], (fetches, gates)
    fetch = runs[fetches[0]]
    assert "+refs/heads/*:refs/remotes/origin/*" in fetch
    assert "--depth" not in fetch and "--shallow" not in fetch and "--unshallow" not in fetch
    step = steps[gates[0]]
    assert "DOCTOR-CAP-110" in step.get("name", "")
    assert "continue-on-error" not in step and "if" not in step and "|| true" not in runs[gates[0]]
    # Story 241.3: the receipt step is gone; the fetch and the gate still run, and prove-rows is last on a pull request.
    assert gates[0] < len(steps) - 1
    assert "python3 scripts/preflight_receipt_check.py" not in runs


def test_the_detectors_job_checks_out_the_full_history_the_id_mint_collision_reads_need():
    yaml = pytest.importorskip("yaml")
    workflow = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "detectors.yml").read_text(encoding="utf-8"))
    checkout = workflow["jobs"]["detectors"]["steps"][0]
    assert str(checkout["uses"]).startswith("actions/checkout@")
    assert checkout["with"]["fetch-depth"] == 0


def test_doctor_source_tasks_include_dreams_hygiene_beside_dream_chain():
    """Story 41.1 / DW-FU-21-6-2: dreams-hygiene runs warn-only in detectors-ci
    beside the other Doctor sources (CAP-43), not only via dream-chain --dreams."""
    assert ("dreams-hygiene", "dreams-hygiene-check") in detectors._DOCTOR_SOURCE_TASKS


def test_doctor_source_tasks_include_bmad_output_hygiene_and_a_matching_pixi_task():
    """Story 38.3 (DW-OPS-2026-10-01-1): the fleet hygiene sweep must be in the
    detectors sweep, backed by a declared `guild-tasks` pixi task that runs the
    same `python -m pyforge.doctor.sources <name>` the dispatcher serves."""
    import tomllib

    from pyforge.doctor.models import Source
    from pyforge.doctor.sources import scope_for

    tasks = dict(detectors._DOCTOR_SOURCE_TASKS)
    assert tasks["bmad-output-hygiene"] == "bmad-output-hygiene-check"
    # Repo scope, so `detectors.py --scope repo` (detectors-ci) runs it.
    assert scope_for(Source.BMAD_OUTPUT_HYGIENE) == "repo"

    manifest = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    declared = manifest["feature"]["guild-tasks"]["tasks"]["bmad-output-hygiene-check"]
    assert declared["cmd"] == "python -m pyforge.doctor.sources bmad-output-hygiene"


def _enable_every_doctor_source(monkeypatch) -> None:
    """Gather-order and row-building tests measure sources that ran, not skip listing. Story 245.1 parked `story-status`
    off on origin/main, and `_run_doctor_sources` lists a skipped source first, so a live-ROOT call prepends that row
    unless this stub turns every switch on. Same isolation `test_detectors_skipped_switch.py` uses."""
    monkeypatch.setattr(detectors, "_detector_enabled", lambda _name: True)


def _doctor_dispatch():
    """Doctor's dispatch table, or a skip naming what is missing. It imports every source module and Doctor's
    run-deps (`pyforge.core`, `jsonschema`, `yaml`). The Detectors `scripts-suite` job's first step runs this file in
    `pyforge-ci`, which is stdlib-only (steward Story 103.3; the definition is the comment above `pyforge-ci` in
    `pixi.toml`), so these tests skip there and name the library. `tests/scripts/conftest.py` puts `pyforge-core` on
    `sys.path`, and the file's other tests import only the stdlib, so they run there too. The job's
    `pyforge-doctor-aggregate-scripts-test` step, and `pr-preflight`, run the file again in `pyforge-doctor`, where
    Doctor's run-deps are declared (Story 39.1)."""
    pytest.importorskip("yaml")
    pytest.importorskip("jsonschema")
    return pytest.importorskip("pyforge.doctor.sources.__main__").DISPATCH


def test_every_doctor_source_task_name_is_a_dispatch_entry():
    """Every name in `_DOCTOR_SOURCE_TASKS` is a `DISPATCH` key -- the NAME half
    of the name -> pixi-task pairing (DW-FU-6-9-3) only. A name absent from
    `DISPATCH` reads `unknown` (KeyError in `_run_doctor_sources`), never green;
    this fails it at test time. The pixi-task half is pinned for every row by
    `test_every_doctor_source_task_is_a_pixi_task_running_its_own_source` below."""
    DISPATCH = _doctor_dispatch()

    assert {name for name, _task in detectors._DOCTOR_SOURCE_TASKS} <= set(DISPATCH)


#: `_DOCTOR_SOURCE_TASKS` rows whose pixi task is declared in a feature other than `guild-tasks`, each with the
#: feature it lives in. Pinned so the list can only shrink: it is empty since steward Story 159.4 moved
#: `dashboard-layout-check`, the headless-Chrome check, out of `local-recipes` into `guild-tasks`.
_TASK_OUTSIDE_GUILD_TASKS: dict[str, str] = {}


def test_every_doctor_source_task_is_a_pixi_task_running_its_own_source():
    """DW-FU-6-9-3: for EVERY `_DOCTOR_SOURCE_TASKS` entry the named pixi task exists in `pixi.toml` and its `cmd`
    is exactly `python -m pyforge.doctor.sources <name>` -- a task that is missing, or that runs a different source,
    reads green in the sweep while a human running the named task measures something else."""
    import tomllib

    manifest = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    features = manifest["feature"]
    guild_tasks = features["guild-tasks"]["tasks"]

    problems: list[str] = []
    for name, task in detectors._DOCTOR_SOURCE_TASKS:
        declared = guild_tasks.get(task)
        if declared is None:
            home = _TASK_OUTSIDE_GUILD_TASKS.get(task)
            declared = features.get(home, {}).get("tasks", {}).get(task) if home else None
            if declared is None:
                problems.append(f"{name}: pixi task {task!r} is not declared in guild-tasks")
                continue
        cmd = declared.get("cmd") if isinstance(declared, dict) else declared
        expected = f"python -m pyforge.doctor.sources {name}"
        if cmd != expected:
            problems.append(f"{name}: task {task!r} cmd is {cmd!r}, expected {expected!r}")
    assert problems == []


def test_a_task_outside_guild_tasks_is_pinned_and_not_also_in_guild_tasks():
    import tomllib

    manifest = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    guild_tasks = manifest["feature"]["guild-tasks"]["tasks"]
    task_names = {task for _name, task in detectors._DOCTOR_SOURCE_TASKS}

    for task, home in _TASK_OUTSIDE_GUILD_TASKS.items():
        assert task in task_names
        assert task not in guild_tasks, f"{task} moved into guild-tasks: drop it from _TASK_OUTSIDE_GUILD_TASKS"
        assert task in manifest["feature"][home]["tasks"]


def _hygiene_stub(status: str):
    from pyforge.doctor.models import DoctorStatus, Finding, Source

    return lambda _target: (
        Finding(
            source=Source.BMAD_OUTPUT_HYGIENE,
            check="orphan-file",
            status=DoctorStatus(status),
            message="acme: tickets/orphan-notes.md is unreferenced",
            evidence={"station": "acme"},
        ),
    )


def test_a_warn_only_hygiene_source_reads_pass_and_leaves_the_exit_code(monkeypatch):
    """AC 3 (CAP-43): WARN findings never change the aggregate's verdict -- the
    row reads `pass`/rc 0. A FAIL stub is the control: the same path reads
    `FINDINGS`/rc 1, so the `pass` above is the WARN projection, not a path that
    cannot go red."""
    DISPATCH = _doctor_dispatch()

    only = (("bmad-output-hygiene", "bmad-output-hygiene-check"),)
    monkeypatch.setattr(detectors, "_DOCTOR_SOURCE_TASKS", only)

    monkeypatch.setitem(DISPATCH, "bmad-output-hygiene", _hygiene_stub("warn"))
    (warn_row,) = detectors._run_doctor_sources("repo")
    assert (warn_row["status"], warn_row["rc"]) == ("pass", 0)
    assert "orphan-file: warn" in warn_row["output"]

    monkeypatch.setitem(DISPATCH, "bmad-output-hygiene", _hygiene_stub("fail"))
    (fail_row,) = detectors._run_doctor_sources("repo")
    assert (fail_row["status"], fail_row["rc"]) == ("FINDINGS", 1)


# --- unmeasured: a row that measured nothing (Story 56.3, spec-pyforge-doctor:AD-15) ---


def _one_source_row(monkeypatch, gather) -> dict:
    """Run the aggregate over ONE Doctor source whose gather is ``gather``."""
    DISPATCH = _doctor_dispatch()
    monkeypatch.setattr(detectors, "_DOCTOR_SOURCE_TASKS", (("bmad-output-hygiene", "bmad-output-hygiene-check"),))
    monkeypatch.setitem(DISPATCH, "bmad-output-hygiene", gather)
    (row,) = detectors._run_doctor_sources("repo")
    return row


def _unevaluable_warn():
    from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source

    return Finding(
        source=Source.BMAD_OUTPUT_HYGIENE,
        check="bmad-output-hygiene-unevaluable",
        status=DoctorStatus.WARN,
        message="no _bmad-output/projects here -- nothing to sweep",
        evidence={"target": "/x", UNEVALUABLE_EVIDENCE_KEY: True},
    )


def test_an_unevaluable_warn_reads_unmeasured_with_rc_0(monkeypatch):
    row = _one_source_row(monkeypatch, lambda _target: (_unevaluable_warn(),))
    assert (row["status"], row["rc"]) == ("unmeasured", 0), row
    assert "bmad-output-hygiene-unevaluable: warn" in row["output"]


def test_a_degrade_on_exception_warn_reads_unmeasured(monkeypatch):
    _doctor_dispatch()  # skips, naming the library, where Doctor's run-deps are absent (pyforge-ci)
    from pyforge.doctor.models import Source
    from pyforge.doctor.sources import degrade_on_exception

    def raises():
        raise OSError("the subject is absent")

    # The real helper, so the row reads the shape `degrade_on_exception` actually leaves behind.
    row = _one_source_row(
        monkeypatch, lambda _target: degrade_on_exception(Source.BMAD_OUTPUT_HYGIENE, "bmad-output-hygiene", raises)
    )
    assert (row["status"], row["rc"]) == ("unmeasured", 0), row


def test_an_empty_result_reads_pass_not_unmeasured(monkeypatch):
    # A source returns () only after it measured: nothing found is a measurement.
    row = _one_source_row(monkeypatch, lambda _target: ())
    assert (row["status"], row["rc"], row["summary"]) == ("pass", 0, "no findings"), row


def test_a_warn_about_a_real_subject_reads_pass_not_unmeasured(monkeypatch):
    row = _one_source_row(monkeypatch, _hygiene_stub("warn"))
    assert (row["status"], row["rc"]) == ("pass", 0), row


def test_a_finding_beside_an_unevaluable_warn_reads_pass_not_unmeasured(monkeypatch):
    # "All gather failures": one real measurement beside the cannot-evaluate WARN is a measurement.
    row = _one_source_row(monkeypatch, lambda target: (_unevaluable_warn(), *_hygiene_stub("ok")(target)))
    assert (row["status"], row["rc"]) == ("pass", 0), row


def test_a_fail_beside_an_unevaluable_warn_reads_findings_not_unmeasured(monkeypatch):
    row = _one_source_row(monkeypatch, lambda target: (_unevaluable_warn(), *_hygiene_stub("fail")(target)))
    assert (row["status"], row["rc"]) == ("FINDINGS", 1), row


def test_main_over_pass_and_unmeasured_rows_exits_0_and_counts_the_unmeasured(
    monkeypatch, tmp_path: Path, capsys,
):
    """The exit codes are unchanged: `unmeasured` exits 0, a warning the merge bar does not fail on (operator ruling
    of 2026-11-10). The text table marks the row `○` and the summary line counts it."""
    DISPATCH = _doctor_dispatch()
    _post_retirement_fixture(tmp_path)
    monkeypatch.setattr(detectors, "ROOT", tmp_path)
    monkeypatch.setattr(
        detectors, "SEARCH",
        ((tmp_path / "scripts", "*_check.py"),
         (tmp_path / "docs" / "dashboard", "check_*.py")),
    )
    monkeypatch.setattr(
        detectors,
        "_DOCTOR_SOURCE_TASKS",
        (("bmad-output-hygiene", "bmad-output-hygiene-check"), ("dreams-hygiene", "dreams-hygiene-check")),
    )
    monkeypatch.setitem(DISPATCH, "bmad-output-hygiene", lambda _target: (_unevaluable_warn(),))
    monkeypatch.setitem(DISPATCH, "dreams-hygiene", lambda _target: ())
    monkeypatch.setattr(sys, "argv", ["detectors.py", "--scope", "repo"])

    exit_code = detectors.main()

    assert exit_code == 0
    out = capsys.readouterr().out
    rows = [ln.strip() for ln in out.splitlines() if ln.strip().startswith(("○", "✔"))]
    assert any(ln.startswith("○ bmad-output-hygiene") and "unmeasured" in ln for ln in rows), out
    assert any(ln.startswith("✔ dreams-hygiene") and "pass" in ln for ln in rows), out
    summary = [ln for ln in out.splitlines() if "measured nothing" in ln]
    assert len(summary) == 1, out
    assert "1 measured nothing" in summary[0] and "bmad-output-hygiene" in summary[0]
    assert "dreams-hygiene" not in summary[0]


# --- Operator ruling (ci) of 2026-12-17: chain-completeness ran advisory until its count was zero -----------------
#
# The count is zero (doctor Story 84.7, DOCTOR-CAP-108), so `_ADVISORY_SOURCES` is empty and chain-completeness fails
# a run again. The advisory mechanism stays in `detectors.py` for the next source ruled advisory, so the tests below
# put their own entry in the set with `monkeypatch.setitem`, the way a future entry would sit there.

_FLIP_TEXT = (
    "advisory until its count of FAIL findings is zero (operator ruling (ci) of 2026-12-17, extending (au)); "
    "the Story that brings the count to zero removes this entry"
)


def _chain_completeness_fails(*prefixes: str):
    """A chain-completeness gather with one INV-A FAIL per capability prefix, and one cannot-evaluate WARN beside
    them, which is printed and never counted."""
    from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source

    def gather(_target):
        fails = tuple(
            Finding(
                source=Source.CHAIN_COMPLETENESS,
                check="spec-not-decomposed",
                status=DoctorStatus.FAIL,
                message=f"pyforge-acme: 1 capability line(s) of {prefix} that no epic or entry covers: {prefix}-CAP-1",
                evidence={"inv": "INV-A", "project": "pyforge-acme", "subject": prefix, "ids": [f"{prefix}-CAP-1"]},
            )
            for prefix in prefixes
        )
        warn = Finding(
            source=Source.CHAIN_COMPLETENESS,
            check="chain-completeness-unevaluable",
            status=DoctorStatus.WARN,
            message="pyforge-other: could not be evaluated here",
            evidence={"project": "pyforge-other", UNEVALUABLE_EVIDENCE_KEY: True},
        )
        return (*fails, warn)

    return gather


def _main_over_chain_completeness(monkeypatch, tmp_path: Path, gather, *argv: str) -> int:
    """``detectors.main()`` over a tree whose one row is chain-completeness, gathered by ``gather``."""
    DISPATCH = _doctor_dispatch()
    _post_retirement_fixture(tmp_path)
    monkeypatch.setattr(detectors, "ROOT", tmp_path)
    monkeypatch.setattr(
        detectors, "SEARCH",
        ((tmp_path / "scripts", "*_check.py"),
         (tmp_path / "docs" / "dashboard", "check_*.py")),
    )
    monkeypatch.setattr(detectors, "_DOCTOR_SOURCE_TASKS", (("chain-completeness", "chain-completeness-check"),))
    monkeypatch.setitem(DISPATCH, "chain-completeness", gather)
    monkeypatch.setattr(sys, "argv", ["detectors.py", "--scope", "repo", *argv])
    return detectors.main()


def test_an_advisory_source_s_fails_print_with_their_count_and_leave_the_exit_code_0(
    monkeypatch, tmp_path: Path, capsys,
):
    """Ruling (ci), 'Advisory until Epic 84 (Recommended)', extending ruling (au) to chain-completeness: the check
    merges advisory with its count recorded. Its row reads `advisory` (`△`) with its count of FAIL findings, the
    summary line records the count, every finding is printed, and the run exits 0."""
    monkeypatch.setitem(detectors._ADVISORY_SOURCES, "chain-completeness", _FLIP_TEXT)

    exit_code = _main_over_chain_completeness(monkeypatch, tmp_path, _chain_completeness_fails("ACME", "BETA"))

    out = capsys.readouterr().out
    assert exit_code == 0, out
    rows = [ln.strip() for ln in out.splitlines() if ln.strip().startswith("△ chain-completeness")]
    assert len(rows) == 1 and "advisory" in rows[0] and "2 FAIL finding(s) counted" in rows[0], out
    summary = [ln.strip() for ln in out.splitlines() if "advisory (FAIL findings counted, exit unchanged)" in ln]
    assert summary == ["△ 1 advisory (FAIL findings counted, exit unchanged): chain-completeness 2"], out
    for line in (
        "[chain-completeness] spec-not-decomposed: fail -- pyforge-acme: 1 capability line(s) of ACME",
        "[chain-completeness] spec-not-decomposed: fail -- pyforge-acme: 1 capability line(s) of BETA",
        "[chain-completeness] chain-completeness-unevaluable: warn -- pyforge-other",
    ):
        assert line in out, out


def test_with_no_advisory_entry_the_same_fails_fail_the_run(monkeypatch, tmp_path: Path, capsys):
    """The control: the same gather with no entry for chain-completeness in `_ADVISORY_SOURCES`, as doctor Story 84.7
    left it when it brought the count to zero, reads `FINDINGS` and exits 1."""
    assert "chain-completeness" not in detectors._ADVISORY_SOURCES

    exit_code = _main_over_chain_completeness(monkeypatch, tmp_path, _chain_completeness_fails("ACME"))

    out = capsys.readouterr().out
    assert exit_code == 1, out
    assert any(ln.strip().startswith("✗ chain-completeness") and "FINDINGS" in ln for ln in out.splitlines()), out
    assert "advisory" not in out, out


def test_the_json_row_of_an_advisory_source_records_its_count_and_its_flip_condition(
    monkeypatch, tmp_path: Path, capsys,
):
    monkeypatch.setitem(detectors._ADVISORY_SOURCES, "chain-completeness", _FLIP_TEXT)

    exit_code = _main_over_chain_completeness(
        monkeypatch, tmp_path, _chain_completeness_fails("ACME", "BETA", "GAMMA"), "--json"
    )

    assert exit_code == 0
    (row,) = json.loads(capsys.readouterr().out)["results"]
    assert (row["name"], row["status"], row["rc"], row["count"]) == ("chain-completeness", "advisory", 0, 3), row
    assert row["advisory"] == _FLIP_TEXT


@pytest.mark.parametrize(
    ("gather", "status", "expected_exit"),
    [
        (lambda _target: (), "pass", 0),
        (lambda _target: (_ for _ in ()).throw(RuntimeError("a defect in the source")), "unknown", 2),
    ],
    ids=["no-findings-reads-pass", "a-raise-reads-unknown"],
)
def test_advisory_softens_a_fail_only(monkeypatch, tmp_path: Path, capsys, gather, status, expected_exit):
    """An advisory source with nothing to count reads `pass`, and one that cannot run reads `unknown` and exits 2:
    advisory is never a way for a broken source to read green."""
    monkeypatch.setitem(detectors._ADVISORY_SOURCES, "chain-completeness", _FLIP_TEXT)

    exit_code = _main_over_chain_completeness(monkeypatch, tmp_path, gather, "--json")

    (row,) = json.loads(capsys.readouterr().out)["results"]
    assert (row["status"], exit_code) == (status, expected_exit), row
    assert "count" not in row and "advisory" not in row, row


def test_no_source_is_advisory_now_that_chain_completeness_s_count_is_zero():
    """Ruling (ci): chain-completeness was advisory until its count was zero, and doctor Story 84.7 brought it to
    zero and emptied the set. A source goes back in only by a ruling that names it, and the
    `chain-completeness-check` task's description no longer calls the source advisory."""
    import tomllib

    assert detectors._ADVISORY_SOURCES == {}
    tasks = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))["feature"]["guild-tasks"]["tasks"]
    description = tasks["chain-completeness-check"]["description"]
    assert "Advisory in detectors-ci" not in description and "fail no detectors run" not in description, description
    assert "A FAIL fails detectors-ci" in description and "ruling (ci)" in description, description


def test_the_real_hygiene_gather_runs_through_the_aggregate_and_reads_pass(monkeypatch, tmp_path: Path):
    """AC 2 + AC 3 + the DISPATCH mutation: NO stub, so deleting the
    `DISPATCH` row turns this row `unknown` (KeyError), not `pass`. The
    throwaway repo carries exactly one orphan-file WARN. The sweep reads the
    v7 ticket tree since doctor Story 83.8 (a tree with no planning store is
    its cannot-evaluate WARN, `unmeasured`), so the repo is a one-initiative
    store built by the testing kit with the orphan in the initiative folder."""
    _doctor_dispatch()
    kit = pytest.importorskip("pyforge.testing_kit.ticket_store")
    for var in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
                "GIT_CEILING_DIRECTORIES", "GIT_COMMON_DIR"):
        monkeypatch.delenv(var, raising=False)

    def git(*args: str) -> None:
        subprocess.run(["git", *args], cwd=tmp_path, capture_output=True, text=True, check=True)

    git("init", "-q", "--initial-branch=main")
    git("config", "user.email", "doctor-test@example.com")
    git("config", "user.name", "Doctor Test")
    git("config", "commit.gpgsign", "false")
    git("config", "core.hooksPath", "/dev/null")
    done = kit.Epic(1, "Done epic", entries=(kit.Entry(1, "Foo", story={}, plan=kit.Plan(status="done")),))
    built = kit.build_store(tmp_path, (kit.Initiative("mason", epics=(done,)),))
    folder = built.initiatives["mason"]
    (folder / "README.md").write_text("mason is a real initiative with real prose.\n", encoding="utf-8")
    (folder / "orphan-notes.md").write_text("never linked from anywhere.\n", encoding="utf-8")
    git("add", "-A")
    git("commit", "-q", "-m", "seed one orphan candidate")

    monkeypatch.setattr(detectors, "ROOT", tmp_path)
    monkeypatch.setattr(
        detectors, "_DOCTOR_SOURCE_TASKS", (("bmad-output-hygiene", "bmad-output-hygiene-check"),)
    )

    (row,) = detectors._run_doctor_sources("repo")

    assert row["name"] == "bmad-output-hygiene"
    assert row["task"] == "bmad-output-hygiene-check"
    assert row["scope"] == "repo"
    assert (row["status"], row["rc"]) == ("pass", 0), row["output"]
    assert "orphan-file: warn" in row["output"]


def test_no_detectors_ci_row_is_empty_on_an_empty_tree(monkeypatch, tmp_path: Path):
    """Story 56.4 (DOCTOR-CAP-93): the real registry over an empty `git init` tree, NO stub. Every
    `_DOCTOR_SOURCE_TASKS` name gathers at least one finding; only the two reintroduction gates read `pass`, the
    two sources that FAIL on a missing input read `FINDINGS`, and every other row says it measured nothing.
    The package half pins the same partition source by source (pyforge-doctor's test_sources_unmeasured.py)."""
    _doctor_dispatch()
    for var in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
                "GIT_CEILING_DIRECTORIES", "GIT_COMMON_DIR"):
        monkeypatch.delenv(var, raising=False)
    subprocess.run(["git", "init", "-q", "--initial-branch=main"], cwd=tmp_path, capture_output=True, check=True)
    monkeypatch.setattr(detectors, "ROOT", tmp_path)

    rows = detectors._run_doctor_sources("all")

    assert [r["name"] for r in rows] == [name for name, _task in detectors._DOCTOR_SOURCE_TASKS]
    assert [r["name"] for r in rows if r["summary"] == "no findings"] == []
    by_status: dict[str, set[str]] = {}
    for row in rows:
        by_status.setdefault(row["status"], set()).add(row["name"])
    assert by_status.pop("pass") == {"dashboard-drift", "check-layout"}, rows
    assert by_status.pop("FINDINGS") == {"spec-surface", "docs-map-hygiene"}, rows
    assert set(by_status) == {"unmeasured"}, by_status
    assert all(r["rc"] == 0 for r in rows if r["status"] == "unmeasured")


def test_main_scope_repo_reports_unknown_rows_and_never_exits_zero_when_unimportable(
    monkeypatch, tmp_path: Path, capsys,
):
    """The regression this story's own precondition names: with
    ``pyforge.doctor`` unimportable and NOTHING left for ``discover()`` to
    scan (the post-retirement shape), ``detectors.py --scope repo`` must
    report ten ``unknown`` rows and exit non-zero -- never 0 with a
    silently empty registry. Confirmed to fail against the pre-fix code by
    temporarily reverting ``_run_doctor_sources``/its call in ``main()``:
    without it, ``results`` is `[]`, `registry_findings` is `[]`, and
    ``main()`` returns the exact false-green ``0`` this test pins."""
    _post_retirement_fixture(tmp_path)
    monkeypatch.setattr(detectors, "ROOT", tmp_path)
    # SEARCH is a module-level constant DERIVED from ROOT at import time
    # (`ROOT / "scripts"`, `ROOT / "docs" / "dashboard"`) -- patching ROOT
    # alone does not retroactively move it, so discover() would otherwise
    # keep scanning THIS checkout's real scripts/ regardless of the fixture.
    monkeypatch.setattr(
        detectors, "SEARCH",
        ((tmp_path / "scripts", "*_check.py"),
         (tmp_path / "docs" / "dashboard", "check_*.py")),
    )
    monkeypatch.setitem(sys.modules, "pyforge.doctor.sources", None)
    monkeypatch.setattr(sys, "argv", ["detectors.py", "--scope", "repo"])

    exit_code = detectors.main()

    assert exit_code != 0, "unknown, never a silent 0 (the story's own precondition)"
    assert exit_code == 2
    out = capsys.readouterr().out
    unknown_lines = [ln for ln in out.splitlines() if "unknown" in ln and ln.strip().startswith("?")]
    assert len(unknown_lines) == len(detectors._DOCTOR_SOURCE_TASKS), out


def test_discover_reports_zero_registry_findings_against_the_real_scripts_tree():
    """Regression pin for the gap review pass 2 found: nothing exercised
    ``discover()`` against this checkout's OWN live ``scripts/``/
    ``docs/dashboard/`` tree, so ``spec_surface_check.py``/
    ``bmad_drift_check.py`` matching the ``*_check.py`` glob with no
    ``DETECTOR`` marker (Story 6.9 review pass 1 reduced both to
    mutation-only residuals) went undetected as a permanent registry red
    until an adversarial pass caught it live. The synthetic fixture above
    can't catch this class of gap by construction -- it never has any
    matching file on disk."""
    _detectors, registry_findings = detectors.discover()

    assert registry_findings == [], (
        "a *_check.py-named file with no DETECTOR marker must explicitly "
        "opt out via `DETECTOR = None`, not silently trip the registry gap"
    )


def test_declared_scope_treats_detector_none_as_an_explicit_opt_out(tmp_path: Path):
    opt_out = tmp_path / "residual_check.py"
    opt_out.write_text("DETECTOR = None\n", encoding="utf-8")
    missing = tmp_path / "forgotten_check.py"
    missing.write_text("X = 1\n", encoding="utf-8")

    assert detectors._declared_scope(opt_out) is detectors._NOT_A_DETECTOR
    assert detectors._declared_scope(missing) is None


def test_discover_skips_detector_none_files_without_a_registry_finding(monkeypatch, tmp_path: Path):
    (tmp_path / "scripts").mkdir()
    (tmp_path / "docs" / "dashboard").mkdir(parents=True)
    (tmp_path / "pixi.toml").write_text("", encoding="utf-8")
    (tmp_path / "scripts" / "residual_check.py").write_text("DETECTOR = None\n", encoding="utf-8")
    monkeypatch.setattr(detectors, "ROOT", tmp_path)
    monkeypatch.setattr(
        detectors, "SEARCH",
        ((tmp_path / "scripts", "*_check.py"),
         (tmp_path / "docs" / "dashboard", "check_*.py")),
    )

    found, registry_findings = detectors.discover()

    assert found == []
    assert registry_findings == []


# --- Story 66.1: under --jobs above one, each source is gathered in a worker process ---------


def _repo_scope_source_names() -> list[str]:
    """The repo-scope sources, or the skip ``_doctor_dispatch`` gives where Doctor's run-deps are absent."""
    _doctor_dispatch()
    from pyforge.doctor import models, sources

    return [
        name for name, _task in detectors._DOCTOR_SOURCE_TASKS if sources.scope_for(models.Source(name)) == "repo"
    ]


def test_sources_gathered_by_workers_keep_every_row_in_order_and_a_failed_worker_reads_unknown(monkeypatch):
    """The caller's pool gathers each source; whatever a worker does, its source keeps its row and its place.
    Isolated from the live parked `story-status` switch so gather order stays independent of skip listing."""
    from concurrent.futures import Future

    _enable_every_doctor_source(monkeypatch)
    names = _repo_scope_source_names()
    assert len(names) >= 3
    submitted: list[str] = []

    def submit(fn, name, task, source_scope):
        assert fn is detectors._doctor_source_row
        submitted.append(name)
        future: Future = Future()
        if name == names[1]:
            future.set_exception(RuntimeError("worker died"))
        else:
            future.set_result(
                {
                    "path": f"pyforge.doctor.sources:{name}",
                    "name": name,
                    "scope": source_scope,
                    "task": task,
                    "rc": detectors.EXIT_PASS,
                    "status": "pass",
                    "secs": 0.0,
                    "summary": "no findings",
                    "output": "",
                }
            )
        return future

    rows = detectors._run_doctor_sources("repo", jobs=4, submit=submit)

    assert [row["name"] for row in rows] == names == submitted
    failed = rows[1]
    assert failed["status"] == "unknown"
    assert failed["rc"] == detectors.EXIT_COULD_NOT_RUN
    assert "worker died" in failed["summary"]
    assert [row["status"] for index, row in enumerate(rows) if index != 1] == ["pass"] * (len(names) - 1)


def test_jobs_one_gathers_in_this_process_and_asks_no_pool(monkeypatch):
    """Isolated from the live parked `story-status` switch so gather order stays independent of skip listing."""
    _enable_every_doctor_source(monkeypatch)
    names = _repo_scope_source_names()
    gathered: list[str] = []

    def row(name, task, source_scope):
        gathered.append(name)
        return {"name": name, "task": task, "scope": source_scope, "rc": 0, "status": "pass", "secs": 0.0}

    monkeypatch.setattr(detectors, "_doctor_source_row", row)

    def no_pool(*_args):
        raise AssertionError("--jobs 1 must not submit to a pool")

    rows = detectors._run_doctor_sources("repo", jobs=1, submit=no_pool)

    assert [r["name"] for r in rows] == names == gathered


def test_a_disabled_story_status_source_is_listed_as_skipped(monkeypatch):
    """Story 245.1 parked `story-status` off. `_run_doctor_sources` still returns its row, with status `skipped` and
    summary `switch off`. Gather-order tests stub `_detector_enabled`; this one drives the live parked switch and the
    real skip path. Dropping skip handling would gather `story-status` and this test would fail."""
    _doctor_dispatch()
    names = [name for name, _task in detectors._DOCTOR_SOURCE_TASKS]
    monkeypatch.setattr(
        "pyforge.doctor.sources.__main__.DISPATCH", {name: (lambda root: []) for name in names}
    )
    assert detectors._detector_enabled("story-status") is False

    rows = detectors._run_doctor_sources("all")

    skipped = [row for row in rows if row["name"] == "story-status"]
    assert len(skipped) == 1, rows
    assert skipped[0]["status"] == "skipped"
    assert skipped[0]["summary"] == "switch off"
    assert skipped[0]["rc"] == 0


def test_a_source_row_gathered_in_a_worker_process_equals_the_row_gathered_here():
    """The row function is what a worker runs: it must cross a process boundary and return the same verdict."""
    from concurrent.futures import ProcessPoolExecutor

    names = _repo_scope_source_names()
    name = "check-layout" if "check-layout" in names else names[0]
    task = dict(detectors._DOCTOR_SOURCE_TASKS)[name]
    here = detectors._doctor_source_row(name, task, "repo")
    with ProcessPoolExecutor(max_workers=1) as pool:
        there = pool.submit(detectors._doctor_source_row, name, task, "repo").result()

    assert {k: v for k, v in there.items() if k != "secs"} == {k: v for k, v in here.items() if k != "secs"}
    assert here["status"] in {"pass", "FINDINGS", "unmeasured"}


def test_real_sources_gathered_through_a_pool_equal_the_serial_rows(monkeypatch):
    """Story 66.1 AC1 where Doctor imports: the same sources, gathered in turn and through a process pool, give the
    same rows in the same order. Three sources keep it short; the pool path is the one ``--jobs`` above one takes."""
    from concurrent.futures import ProcessPoolExecutor

    names = _repo_scope_source_names()
    chosen = [name for name in ("check-layout", "dreams-hygiene", "chain-sprawl") if name in names] or names[:3]
    tasks = [(name, task) for name, task in detectors._DOCTOR_SOURCE_TASKS if name in chosen]
    monkeypatch.setattr(detectors, "_DOCTOR_SOURCE_TASKS", tuple(tasks))

    serial = detectors._run_doctor_sources("repo", jobs=1)
    with ProcessPoolExecutor(max_workers=2) as pool:
        pooled = detectors._run_doctor_sources("repo", jobs=2, submit=pool.submit)

    def strip(rows):
        return [{k: v for k, v in row.items() if k != "secs"} for row in rows]

    assert [row["name"] for row in serial] == [name for name, _task in tasks]
    assert strip(pooled) == strip(serial)
    assert all(row["status"] != "unknown" for row in serial), serial
