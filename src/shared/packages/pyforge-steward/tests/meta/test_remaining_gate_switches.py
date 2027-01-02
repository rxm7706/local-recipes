"""Story 245.1 and 245.2 (STEWRD-CAP-222): remaining live gates have registry rows and switches.

Reads the live flag tree, overlays, gate registry, parked-loop checks and
``PAUSE_*`` workflow variables. Story 245.2 also asserts the eleven named
protected gates stay marked ``protected = true``.
"""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

_KEY = re.compile(r"^pyforge\.[a-z][a-z0-9_]*\.gate\.[a-z][a-z0-9_]*$")

NAMED_KEYS = (
    "pyforge.herald.gate.roadmap",
    "pyforge.mason.gate.cfe_seam",
    "pyforge.scribe.gate.bmad_estate",
    "pyforge.scribe.gate.instruction_parity",
    "pyforge.scribe.gate.team_memory",
    "pyforge.steward.gate.summary_checks",
    "pyforge.steward.gate.detectors_sweep",
    "pyforge.steward.gate.pre_push",
    "pyforge.steward.gate_flags",
)

REMAINING_GATES = {
    "roadmap": "pyforge.herald.gate.roadmap",
    "cfe_seam": "pyforge.mason.gate.cfe_seam",
    "bmad_estate": "pyforge.scribe.gate.bmad_estate",
    "instruction_parity": "pyforge.scribe.gate.instruction_parity",
    "team_memory": "pyforge.scribe.gate.team_memory",
    "summary_checks": "pyforge.steward.gate.summary_checks",
    "detectors_sweep": "pyforge.steward.gate.detectors_sweep",
    "pre_push": "pyforge.steward.gate.pre_push",
    "flag_gate_check": "pyforge.guild.gate.flag_gate",
    "ledger-regression": "pyforge.guild.gate.ledger_regression",
    "writer-lock": "pyforge.doctor.gate.writer_lock",
    "record_loss_check": "pyforge.guild.gate.record_loss_check",
    "secret_scans": "pyforge.guild.gate.secret_scans",
    "lint-types": "pyforge.guild.gate.lint_types",
    "station_suites": "pyforge.guild.gate.station_suites",
    "marshal_verification": "pyforge.marshal.gate.verification",
    "marshal_failed_review": "pyforge.marshal.gate.failed_review",
    "marshal_red_ci": "pyforge.marshal.gate.red_ci",
    "session_denials": "pyforge.guild.gate.session_denials",
    "prove_rows": "pyforge.steward.gate.prove_rows",
}

PARKED = {
    "story-status": "pyforge.marshal.gate.story_status",
    "loop_stall_check": "pyforge.marshal.gate.loop_stall_check",
    "index_freshness_check": "pyforge.marshal.gate.index_freshness_check",
    "missing_preserve_check": "pyforge.marshal.gate.missing_preserve_check",
    "bmad_loop_baseline_drift_check": "pyforge.marshal.gate.bmad_loop_baseline_drift_check",
}

PROTECTED_NAMED = (
    "flag_gate_check",
    "ledger-regression",
    "writer-lock",
    "record_loss_check",
    "secret_scans",
    "lint-types",
    "station_suites",
    "marshal_verification",
    "marshal_failed_review",
    "marshal_red_ci",
    "session_denials",
)

PARKED_PATHS = {
    "story-status": Path("src") / "shared" / "packages" / "pyforge-doctor",
    "loop_stall_check": Path("scripts") / "loop_stall_check.py",
    "index_freshness_check": Path("scripts") / "index_freshness_check.py",
    "missing_preserve_check": Path("scripts") / "missing_preserve_check.py",
    "bmad_loop_baseline_drift_check": Path("scripts") / "bmad_loop_baseline_drift_check.py",
}


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "AGENTS.md").is_file() and (parent / "scripts" / "gate_flags.toml").is_file():
            return parent
    raise AssertionError("repository root not found")


def _registry() -> dict[str, dict]:
    path = _repo_root() / "scripts" / "gate_flags.toml"
    payload = tomllib.loads(path.read_text(encoding="utf-8"))
    rows = payload.get("gate")
    assert isinstance(rows, list) and rows
    return {row["name"]: row for row in rows}


def _flags() -> dict:
    path = _repo_root() / "src" / "platform" / "config" / "flags.json"
    return json.loads(path.read_text(encoding="utf-8"))["flags"]


def _overlays() -> dict:
    path = _repo_root() / "src" / "platform" / "config" / "flag-overlays.json"
    return json.loads(path.read_text(encoding="utf-8"))


def test_each_remaining_live_gate_has_one_well_formed_key() -> None:
    rows = _registry()
    for name, key in REMAINING_GATES.items():
        assert name in rows, f"remaining live gate {name} missing from the registry"
        assert rows[name]["key"] == key
        assert _KEY.fullmatch(key), f"{name}: {key!r} is not a well-formed gate key"


def test_each_named_protected_gate_is_marked() -> None:
    """STEWRD-CAP-222 protected: the live registry marks each named gate protected."""
    rows = _registry()
    missing: list[str] = []
    for name in PROTECTED_NAMED:
        row = rows.get(name)
        if row is None:
            missing.append(f"{name}: missing from the registry")
            continue
        if row.get("protected") is not True:
            missing.append(f"{name}: protected is {row.get('protected')!r}")
    assert missing == [], "named protected gates are not marked protected = true:\n" + "\n".join(missing)


def test_the_named_keys_are_present_in_the_flag_tree() -> None:
    flags = _flags()
    missing = [key for key in NAMED_KEYS if key not in flags]
    assert missing == [], f"named keys missing from the flag tree: {missing}"
    for key in NAMED_KEYS:
        variant = flags[key]["defaultVariant"]
        assert variant in {"on", "off"}, f"{key} holds {variant!r}"


def test_each_environment_overlay_holds_detectors_sweep_and_pre_push() -> None:
    overlays = _overlays()
    for environment in ("dev", "staging", "production"):
        named = overlays[environment]
        assert "pyforge.steward.gate.detectors_sweep" in named
        assert "pyforge.steward.gate.pre_push" in named
        assert named["pyforge.steward.gate.detectors_sweep"] in {"on", "off"}
        assert named["pyforge.steward.gate.pre_push"] in {"on", "off"}


def test_the_five_parked_loop_checks_stay_in_the_tree_with_switches_off() -> None:
    root = _repo_root()
    rows = _registry()
    flags = _flags()
    for name, key in PARKED.items():
        path = root / PARKED_PATHS[name]
        assert path.exists(), f"parked-loop check {name} left the tree"
        assert name in rows, f"parked-loop check {name} missing from the registry"
        assert rows[name]["key"] == key
        assert key in flags, f"parked-loop switch {key} missing from the flag tree"
        assert flags[key]["defaultVariant"] == "off", f"{key} is not off"


_STATION_SUITE_PACKAGES = (
    "pyforge-core",
    "pyforge-testing-kit",
    "pyforge-atlas",
    "pyforge-doctor",
    "pyforge-herald",
    "pyforge-marshal",
    "pyforge-mason",
    "pyforge-scribe",
    "pyforge-steward",
    "pyforge-warden",
)

_CORE_SUITE_TASKS = (
    "pyforge-core-test",
    "pyforge-core-package-test",
    "pyforge-core-live-test",
    "pyforge-testing-kit-package-test",
    "pyforge-testing-kit-live-test",
)


def test_preflight_maps_each_station_suite_lane_to_station_suites() -> None:
    """STEWRD-CAP-222 skip: preflight consults station_suites before a suite lane runs."""
    from pyforge.steward.preflight import _LANE_GATES

    pixi = tomllib.loads((_repo_root() / "pixi.toml").read_text(encoding="utf-8"))
    depends = pixi["feature"]["guild-tasks"]["tasks"]["pyforge-station-tests"]["depends-on"]
    tasks = [row["task"] if isinstance(row, dict) else row for row in depends]
    tasks.extend(_CORE_SUITE_TASKS)
    missing = [task for task in tasks if _LANE_GATES.get(task) != "station_suites"]
    assert missing == [], f"station-suite lanes not mapped to station_suites: {missing}"


def test_each_station_suite_pytest_session_consults_station_suites() -> None:
    """STEWRD-CAP-222 skip: pytest of each station suite consults station_suites."""
    root = _repo_root() / "src" / "shared" / "packages"
    missing: list[str] = []
    for name in _STATION_SUITE_PACKAGES:
        path = root / name / "tests" / "conftest.py"
        if not path.is_file():
            missing.append(f"{name}: no tests/conftest.py")
            continue
        text = path.read_text(encoding="utf-8")
        if "station_suites" not in text or "skip_script_if_off" not in text:
            missing.append(f"{name}: conftest does not consult station_suites")
    assert missing == [], "station suite pytest does not consult station_suites:\n" + "\n".join(missing)


def test_the_scripts_suite_pytest_session_consults_station_suites() -> None:
    """Detectors CI runs tests/scripts, which must skip when station_suites is off."""
    path = _repo_root() / "tests" / "scripts" / "conftest.py"
    text = path.read_text(encoding="utf-8")
    assert "station_suites" in text and "skip_script_if_off" in text


def test_each_coverage_upload_writes_a_stub_when_station_suites_skips() -> None:
    """A skipped suite writes no coverage JSON; upload-artifact error would red the job."""
    workflow = yaml.safe_load(
        (_repo_root() / ".github" / "workflows" / "pyforge-station-tests.yml").read_text(encoding="utf-8")
    )
    missing: list[str] = []
    for job_id, job in workflow["jobs"].items():
        if not isinstance(job, dict):
            continue
        steps = job.get("steps") or []
        uploads = [
            index
            for index, step in enumerate(steps)
            if str(step.get("uses", "")).startswith("actions/upload-artifact")
            and (step.get("with") or {}).get("if-no-files-found") == "error"
        ]
        if not uploads:
            continue
        runs = "\n".join(str(step.get("run", "")) for step in steps)
        if "station_suites_coverage_stub" not in runs:
            missing.append(job_id)
    assert missing == [], "coverage upload jobs do not stub a skipped station_suites report:\n" + "\n".join(missing)


def test_the_lint_types_job_checkout_keeps_the_base_parent() -> None:
    """A CI lint-types job at default depth 1 has no HEAD^1, so an off switch cannot skip."""
    workflow = yaml.safe_load((_repo_root() / ".github" / "workflows" / "lint-types.yml").read_text(encoding="utf-8"))
    steps = workflow["jobs"]["lint-types"]["steps"]
    checkout = next(step for step in steps if str(step.get("uses", "")).startswith("actions/checkout"))
    depth = (checkout.get("with") or {}).get("fetch-depth")
    assert depth == 2, f"lint-types job checkout fetch-depth is {depth!r}, not 2"


def test_the_core_and_testing_kit_job_checkouts_keep_the_base_parent() -> None:
    """Default depth 1 has no HEAD^1, so an off station_suites switch cannot skip."""
    workflow = yaml.safe_load(
        (_repo_root() / ".github" / "workflows" / "pyforge-station-tests.yml").read_text(encoding="utf-8")
    )
    jobs = ("core-test", "core-live-test", "testing-kit-test", "testing-kit-live-test")
    missing: list[str] = []
    for job_id in jobs:
        steps = workflow["jobs"][job_id]["steps"]
        checkout = next(step for step in steps if str(step.get("uses", "")).startswith("actions/checkout"))
        depth = (checkout.get("with") or {}).get("fetch-depth")
        if depth != 2:
            missing.append(f"{job_id}: fetch-depth is {depth!r}, not 2")
    assert missing == [], "core and testing-kit CI jobs do not keep the base parent:\n" + "\n".join(missing)


def test_pause_variables_still_pause_the_matching_workflow_job() -> None:
    workflow = yaml.safe_load((_repo_root() / ".github" / "workflows" / "lint-types.yml").read_text(encoding="utf-8"))
    jobs = workflow["jobs"]
    paused = [job for job in jobs.values() if isinstance(job, dict) and "PAUSE_LINT_TYPES" in str(job.get("if", ""))]
    assert paused, "lint-types workflow jobs no longer consult PAUSE_LINT_TYPES"
    text = (_repo_root() / ".github" / "workflows" / "detectors.yml").read_text(encoding="utf-8")
    assert "PAUSE_" in text
