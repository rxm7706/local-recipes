"""Unit tests — ``tea-test-review`` is a warden advisory finding (Story 11.2).

Covers the intent-contract I/O matrix: a provisioned TEA with no runner
named (fail-open, one skip record that names the missing setting, no error;
Story 40.1), an unprovisioned AD-9 roster (fail-CLOSED,
``TeaRosterMissingError`` -- AD-10, resolved 2026-09-07 per DW-FU-11-2), an
injected low-scoring runner (a note appears, ``compose()``'s output is
unaffected), and a runner that errors or returns unparsable output
(fail-open: never raises; since Story 13.2 such a started-then-skipped run
adds one skip record to the advisory).

A test either injects a fake ``runner`` that never shells out, or names a
stand-in runner: a few lines of Python written to ``tmp_path`` and run by this
interpreter. ``conftest.py`` clears ``WARDEN_TEA_REVIEW_RUNNER`` before each
test, because the operator's own shell may name a real one.

The repository's own flag tree has ``pyforge.warden.tea_test_review`` off
(Story 40.2), so ``_flag_on`` gives each test a tree of its own that has it on;
the tests of the flag replace that tree.
"""

from __future__ import annotations

import json
import shlex
import subprocess
import sys
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import pytest
from pyforge.core.hooks import PluginRegistry
from pyforge.testing_kit.flags import flagd_tree

from pyforge.warden import engines, tea_advisory
from pyforge.warden.hooks import PR_GATE_SCAN, invoke_pr_gate
from pyforge.warden.scanner_plugins import OPTIONAL_SCANNER_IDS
from pyforge.warden.tea_advisory import (
    TeaAdvisoryScanPlugin,
    TeaRosterMissingError,
    run_tea_test_review,
)

_FLAG = "pyforge.warden.tea_test_review"
# The two other flags a scan reads, as the repository's tree renders them in dev.
_OTHER_FLAGS = {"pyforge.warden.non_python_ecosystems": "on", "pyforge.warden.pypi_manifests": "on"}


@pytest.fixture(autouse=True)
def _flag_on(tmp_path_factory: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch) -> None:
    """Every test starts with the flag on, in a tree outside ``tmp_path``, which some tests scan."""
    monkeypatch.delenv("PYFORGE_ENVIRONMENT", raising=False)
    tree = flagd_tree(tmp_path_factory.mktemp("flag-on"), {_FLAG: "on", **_OTHER_FLAGS})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


def _write_tea_roster(target: Path) -> None:
    """Write a minimal AD-9 module roster naming ``tea`` as provisioned
    (``[modules.tea]``) -- what ``steward provision --module tea`` writes.
    Used by every test that means to exercise a provisioned TEA, as distinct
    from "roster lacks tea entirely" (fail-closed)."""
    config_dir = target / "_bmad" / "custom"
    config_dir.mkdir(parents=True, exist_ok=True)
    (config_dir / "config.toml").write_text('[modules.tea]\nversion = "1.0"\n', encoding="utf-8")


# --- require_tea_roster: AD-9 roster lacks tea (fail-CLOSED, AD-10) -------


def test_roster_missing_raises_when_scanner_would_run(tmp_path):
    """The chosen resolution for DW-FU-11-2: a target with no AD-9 roster
    at all (never provisioned via ``steward provision --module tea``)
    raises ``TeaRosterMissingError`` -- a hard refusal, never a silent
    ``ran=False`` pass."""
    try:
        tea_advisory.require_tea_roster(tmp_path)
    except TeaRosterMissingError as exc:
        assert "modules.tea" in str(exc)
        assert "steward provision --module tea" in str(exc)
    else:
        raise AssertionError("expected TeaRosterMissingError, none raised")


def test_roster_present_but_empty_modules_table_still_refuses(tmp_path):
    """A ``_bmad/custom/config.toml`` that exists but whose ``[modules]``
    table has no ``tea`` key (some OTHER module was provisioned, not this
    one) is exactly "the AD-9 roster lacks tea" -- still a hard refusal,
    not fail-open."""
    config_dir = tmp_path / "_bmad" / "custom"
    config_dir.mkdir(parents=True)
    (config_dir / "config.toml").write_text('[modules.skf]\nversion = "1.0"\n', encoding="utf-8")

    try:
        tea_advisory.require_tea_roster(tmp_path)
    except TeaRosterMissingError:
        pass
    else:
        raise AssertionError("expected TeaRosterMissingError, none raised")


def test_a_missing_roster_starts_no_named_runner(monkeypatch, capsys, tmp_path):
    """The roster is read with the rest of the project, before the verdict; a refusal there leaves nothing to run
    once the verdict is composed."""
    target = tmp_path / "project"
    target.mkdir()
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", _WRITE_LOW_VERDICT))

    rc, report = _scan(monkeypatch, capsys, target)

    assert rc == 2
    assert [error["owner"] for error in report["errors"]] == ["tea-test-review"]
    assert report["advisory"] is None
    assert not (tmp_path / "runner" / "ran.json").exists()


def _drive(plugin: TeaAdvisoryScanPlugin, context: dict[str, Any]) -> None:
    """Both points a scan calls the plugin at: with the other scanners, then once the verdict is composed."""
    plugin.call("around", context)
    plugin.call("after", context)


# --- run_tea_test_review: the engine seam reports a typed error (fail-open) ---


def test_default_runner_engine_error_is_fail_open(monkeypatch, tmp_path):
    """Story 11.3: typed ``ErrorRecord`` from ``run_tea_test_review_engine`` degrades fail-open."""
    from pyforge.warden.models import ErrorKind, ErrorRecord

    _write_tea_roster(tmp_path)
    monkeypatch.setenv("WARDEN_TEA_REVIEW_RUNNER", "/opt/stand-in/runner")
    monkeypatch.setattr(
        tea_advisory,
        "run_tea_test_review_engine",
        lambda **_: (
            None,
            ErrorRecord(
                kind=ErrorKind.ENGINE_TIMEOUT,
                owner="tea-test-review",
                message="engine 'tea-test-review' exceeded the 1800.0s timeout",
            ),
            None,
        ),
    )

    result = run_tea_test_review(tmp_path)

    assert result.ran is False
    assert "exceeded the 1800.0s timeout" in (result.skipped_reason or "")


# --- run_tea_test_review: injected runner, low score ------------------------


def _write_verdict(json_path: Path, payload: dict[str, Any]) -> None:
    json_path.write_text(json.dumps(payload), encoding="utf-8")


def test_injected_runner_reports_a_low_score(tmp_path):
    def fake_runner(target: Path, json_path: Path) -> None:
        assert target == tmp_path
        _write_verdict(
            json_path,
            {
                "recommendation": "Request Changes",
                "qualityScore": 40,
                "violations": {"critical": 0, "high": 2, "medium": 1, "low": 0},
            },
        )

    result = run_tea_test_review(tmp_path, runner=fake_runner)

    assert result.ran is True
    assert result.score == 40
    assert result.recommendation == "Request Changes"
    assert result.skipped_reason is None
    assert "score=40" in result.summary
    assert "recommendation=Request Changes" in result.summary
    assert "high=2" in result.summary


def test_injected_runner_reports_a_passing_score(tmp_path):
    def fake_runner(target: Path, json_path: Path) -> None:
        _write_verdict(
            json_path,
            {
                "recommendation": "Approve",
                "qualityScore": 92,
                "violations": {"critical": 0, "high": 0, "medium": 0, "low": 0},
            },
        )

    result = run_tea_test_review(tmp_path, runner=fake_runner)

    assert result.ran is True
    assert result.score == 92
    assert result.recommendation == "Approve"


# --- run_tea_test_review: runner errors (fail-open, like TEA absent) -------


def test_runner_that_raises_is_fail_open(tmp_path):
    def raising_runner(target: Path, json_path: Path) -> None:
        raise subprocess.TimeoutExpired(cmd="tea-test-review", timeout=1800)

    result = run_tea_test_review(tmp_path, runner=raising_runner)

    assert result.ran is False
    assert result.score is None
    assert result.recommendation is None
    assert "TimeoutExpired" in result.skipped_reason


def test_runner_that_writes_malformed_json_is_fail_open(tmp_path):
    def garbled_runner(target: Path, json_path: Path) -> None:
        json_path.write_text("not-json {{{", encoding="utf-8")

    result = run_tea_test_review(tmp_path, runner=garbled_runner)

    assert result.ran is False
    assert result.skipped_reason is not None


def test_runner_that_writes_nothing_is_fail_open(tmp_path):
    """A runner that leaves no ``--json`` output degrades exactly like a
    runner exception -- opening the
    never-written file raises, which the same handler catches."""

    def no_op_runner(target: Path, json_path: Path) -> None:
        return None

    result = run_tea_test_review(tmp_path, runner=no_op_runner)

    assert result.ran is False
    assert result.skipped_reason is not None


def test_runner_that_writes_a_non_object_json_is_fail_open(tmp_path):
    def list_runner(target: Path, json_path: Path) -> None:
        json_path.write_text("[]", encoding="utf-8")

    result = run_tea_test_review(tmp_path, runner=list_runner)

    assert result.ran is False


def test_skipped_verdict_is_fail_open_not_a_score(tmp_path):
    """The verdict shape for "no changed test files": nothing to report,
    never a score."""

    def skipped_runner(target: Path, json_path: Path) -> None:
        _write_verdict(
            json_path,
            {
                "skipped": True,
                "reason": "no changed test files in diff",
                "recommendation": None,
                "qualityScore": None,
            },
        )

    result = run_tea_test_review(tmp_path, runner=skipped_runner)

    assert result.ran is False
    assert result.score is None
    assert result.skipped_reason == "no changed test files in diff"


# --- run_tea_test_review: a NaN qualityScore never raises -------------------


def test_injected_runner_with_nan_score_does_not_raise(tmp_path):
    """``json.load`` parses a literal ``NaN``/``Infinity`` ``qualityScore``
    as a Python float; ``int(float('nan'))`` raises ``ValueError`` --
    verified live. The score parsing must degrade to ``score=None``, never
    escape ``run_tea_test_review``'s own documented "never raises"
    contract."""

    def nan_score_runner(target: Path, json_path: Path) -> None:
        _write_verdict(
            json_path,
            {"recommendation": "Approve", "qualityScore": float("nan")},
        )

    result = run_tea_test_review(tmp_path, runner=nan_score_runner)

    assert result.ran is True
    assert result.score is None
    assert result.recommendation == "Approve"


# --- run_tea_test_review: the runner's exit code gates trust -----------------


def test_injected_runner_exit_1_with_valid_json_is_still_trusted(tmp_path):
    """Exit 1 is a review that judged the tests poor, never a generic
    subprocess failure: it stays trusted (``ran=True``, a real score and
    recommendation)."""

    def exit_1_runner(target: Path, json_path: Path) -> subprocess.CompletedProcess[str]:
        _write_verdict(
            json_path,
            {
                "recommendation": "Request Changes",
                "qualityScore": 40,
                "violations": {},
            },
        )
        return subprocess.CompletedProcess(args=["tea-test-review"], returncode=1, stdout="", stderr="")

    result = run_tea_test_review(tmp_path, runner=exit_1_runner)

    assert result.ran is True
    assert result.score == 40
    assert result.recommendation == "Request Changes"


def test_injected_runner_exit_2_with_valid_json_is_fail_open(tmp_path):
    """An exit code outside ``{0, 1}`` is untrusted and fail-open, even
    when a readable verdict sits at ``json_path``."""

    def exit_2_runner(target: Path, json_path: Path) -> subprocess.CompletedProcess[str]:
        _write_verdict(json_path, {"recommendation": "Approve", "qualityScore": 92})
        return subprocess.CompletedProcess(args=["tea-test-review"], returncode=2, stdout="", stderr="")

    result = run_tea_test_review(tmp_path, runner=exit_2_runner)

    assert result.ran is False
    assert result.score is None
    assert result.skipped_reason is not None


# --- TeaAdvisoryScanPlugin: optional-only registration ----------------------


def test_scanner_id_is_registered_optional_and_never_default():
    assert "tea-test-review" in OPTIONAL_SCANNER_IDS
    plugin = TeaAdvisoryScanPlugin()
    assert plugin.is_default is False
    assert plugin.scanner_id == "tea-test-review"
    assert plugin.hook_spec == PR_GATE_SCAN.name


# --- TeaAdvisoryScanPlugin: disabled by default -----------------------------


def test_disabled_plugin_contributes_nothing_and_never_calls_runner(tmp_path):
    def exploding_runner(target: Path, json_path: Path) -> None:
        raise AssertionError("must not be called while disabled")

    plugin = TeaAdvisoryScanPlugin(runner=exploding_runner)
    context: dict[str, Any] = {
        "enabled_optional": (),
        "plugin_findings": [],
        "advisory_notes": [],
        "target": tmp_path,
    }

    _drive(plugin, context)

    assert context["advisory_notes"] == []
    assert context["plugin_findings"] == []


# --- TeaAdvisoryScanPlugin: enabled, contributes an advisory note only -----


def test_enabled_plugin_with_low_score_runner_adds_advisory_note_only(tmp_path):
    def fake_runner(target: Path, json_path: Path) -> None:
        _write_verdict(
            json_path,
            {"recommendation": "Request Changes", "qualityScore": 40, "violations": {}},
        )

    plugin = TeaAdvisoryScanPlugin(runner=fake_runner)
    context: dict[str, Any] = {
        "enabled_optional": ("tea-test-review",),
        "plugin_findings": [],
        "advisory_notes": [],
        "target": tmp_path,
    }

    _drive(plugin, context)

    assert context["plugin_findings"] == []
    assert len(context["advisory_notes"]) == 1
    note = context["advisory_notes"][0]
    assert note == {
        "tool": "tea-test-review",
        "score": 40,
        "recommendation": "Request Changes",
        "summary": note["summary"],  # asserted in detail in run_tea_test_review tests
    }


def test_enabled_plugin_runner_error_never_propagates_and_adds_a_skip_record_only(tmp_path):
    """Story 13.2 supersedes Story 11.2's "runner errors leave no note" row
    for a run that started: the error still never propagates, and the
    report now says the review skipped instead of staying silent."""

    def raising_runner(target: Path, json_path: Path) -> None:
        raise RuntimeError("forced failure")

    plugin = TeaAdvisoryScanPlugin(runner=raising_runner)
    context: dict[str, Any] = {
        "enabled_optional": ("tea-test-review",),
        "plugin_findings": [],
        "advisory_notes": [],
        "target": tmp_path,
    }

    _drive(plugin, context)  # must not raise

    assert context["plugin_findings"] == []
    assert len(context["advisory_notes"]) == 1
    record = context["advisory_notes"][0]
    assert record["skipped"] is True
    assert "forced failure" in record["reason"]
    assert "score" not in record
    assert "recommendation" not in record


# --- warden Story 13.2 (WARDEN-CAP-23): a started-then-skipped run reaches the report ----

_EXIT_2_REASON = "tea-test-review exited 2 -- verdict not trusted"


def _exit_2_runner(target: Path, json_path: Path) -> subprocess.CompletedProcess[str]:
    """A runner whose base ref ``refs/remotes/origin/main`` does not exist
    exits 2 and leaves no ``--json`` verdict."""
    return subprocess.CompletedProcess(args=["tea-test-review"], returncode=2, stdout="", stderr="")


def _enabled_context(target: Path) -> dict[str, Any]:
    return {
        "enabled_optional": ("tea-test-review",),
        "plugin_findings": [],
        "advisory_notes": [],
        "target": target,
    }


def test_enabled_plugin_exit_2_adds_exactly_one_skip_record(tmp_path):
    """AC1 at the plugin boundary: the missing-ref exit 2 becomes one skip
    record naming the reason, with no score and no recommendation, and
    never a finding. Restoring ``_contribute``'s bare ``if not result.ran:
    return`` turns this red."""
    _write_tea_roster(tmp_path)
    plugin = TeaAdvisoryScanPlugin(runner=_exit_2_runner)
    context = _enabled_context(tmp_path)

    _drive(plugin, context)

    assert context["plugin_findings"] == []
    assert len(context["advisory_notes"]) == 1
    record = context["advisory_notes"][0]
    assert set(record) == {"tool", "skipped", "reason", "summary"}
    assert record["tool"] == "tea-test-review"
    assert record["skipped"] is True
    assert record["reason"].endswith(_EXIT_2_REASON)
    assert _EXIT_2_REASON in record["summary"]


def test_enabled_plugin_tea_own_skip_adds_a_skip_record_with_tea_reason(tmp_path):
    """The I/O matrix's "TEA reports nothing to review" row: TEA's own
    ``skipped: true`` verdict reaches the report with TEA's reason."""

    def skipped_runner(target: Path, json_path: Path) -> None:
        _write_verdict(json_path, {"skipped": True, "reason": "no changed test files in diff"})

    plugin = TeaAdvisoryScanPlugin(runner=skipped_runner)
    context = _enabled_context(tmp_path)

    _drive(plugin, context)

    assert context["plugin_findings"] == []
    assert context["advisory_notes"] == [
        {
            "tool": "tea-test-review",
            "skipped": True,
            "reason": "no changed test files in diff",
            "summary": "skipped: no changed test files in diff",
        }
    ]


def test_enabled_plugin_non_object_verdict_adds_a_skip_record(tmp_path):
    def list_runner(target: Path, json_path: Path) -> None:
        json_path.write_text("[]", encoding="utf-8")

    plugin = TeaAdvisoryScanPlugin(runner=list_runner)
    context = _enabled_context(tmp_path)

    _drive(plugin, context)

    assert [note["reason"] for note in context["advisory_notes"]] == ["tea-test-review produced a non-object verdict"]


def _defaults_only_registry() -> PluginRegistry:
    from pyforge.warden.engines import engine_factories
    from pyforge.warden.scanner_plugins import _plugin_for_factory

    registry = PluginRegistry()
    for factory in engine_factories():
        registry.register(_plugin_for_factory(factory))
    return registry


def _scan_json(monkeypatch, capsys, target: Path, *, enabled: bool, plugin: TeaAdvisoryScanPlugin | None):
    import pyforge.warden.scanner_plugins as scanner_plugins_module
    from pyforge.warden.cli import main

    def _registry() -> PluginRegistry:
        registry = _defaults_only_registry()
        if plugin is not None:
            registry.register(plugin)
        return registry

    if enabled:
        monkeypatch.setenv("WARDEN_OPTIONAL_SCANNERS", "tea-test-review")
    else:
        monkeypatch.delenv("WARDEN_OPTIONAL_SCANNERS", raising=False)
    monkeypatch.setattr(scanner_plugins_module, "scanner_plugin_registry", _registry)
    rc = main(["scan", str(target), "--format", "json", "--allow-empty"])
    return rc, json.loads(capsys.readouterr().out)


def test_full_scan_with_a_missing_base_ref_reports_the_skip_and_keeps_the_verdict(monkeypatch, tmp_path, capsys):
    """AC1 + AC3 end to end: with TEA enabled, a suite:AD-9 roster naming
    ``tea`` and a runner that exits 2, the report's ``advisory`` carries
    exactly one ``tea-test-review`` skip record; the status, the findings,
    the errors and the exit code equal the same scan with TEA disabled."""
    _write_tea_roster(tmp_path)

    rc_disabled, disabled = _scan_json(monkeypatch, capsys, tmp_path, enabled=False, plugin=None)
    rc_skipped, skipped = _scan_json(
        monkeypatch, capsys, tmp_path, enabled=True, plugin=TeaAdvisoryScanPlugin(runner=_exit_2_runner)
    )

    assert rc_skipped == rc_disabled
    assert disabled.get("advisory") is None
    tea_records = [note for note in skipped["advisory"] if note["tool"] == "tea-test-review"]
    assert len(tea_records) == 1
    record = tea_records[0]
    assert record["skipped"] is True
    assert record["reason"].endswith(_EXIT_2_REASON)
    assert "score" not in record
    assert "recommendation" not in record
    for key in disabled:
        if key == "advisory":
            continue
        assert skipped[key] == disabled[key], f"{key!r} differs when the TEA run skipped"


def test_full_scan_with_tea_not_enabled_carries_no_tea_record(monkeypatch, tmp_path, capsys):
    """AC2: the plugin registered with the same exit-2 runner, but TEA not
    in ``WARDEN_OPTIONAL_SCANNERS`` -- the report carries no TEA record."""
    _write_tea_roster(tmp_path)

    def exploding_runner(target: Path, json_path: Path) -> None:
        raise AssertionError("must not be called while TEA is not enabled")

    rc, report = _scan_json(
        monkeypatch, capsys, tmp_path, enabled=False, plugin=TeaAdvisoryScanPlugin(runner=exploding_runner)
    )

    assert report.get("advisory") is None
    assert not any(e["owner"] == "tea-test-review" for e in report["errors"])
    assert rc == _scan_json(monkeypatch, capsys, tmp_path, enabled=False, plugin=None)[0]


def test_enabled_plugin_roster_missing_raises_not_fail_open(tmp_path):
    """DW-FU-11-2 / AD-10, at the plugin boundary: unlike every other
    runner/parse/binary problem, ``TeaRosterMissingError`` is NOT absorbed
    by ``_contribute``'s belt-and-suspenders fail-open net -- it escapes
    ``call()`` too, so a genuinely unprovisioned AD-9 roster cannot pass
    through this plugin silently. No runner injected -- production shape
    (the real roster check, then the runner setting); the roster check
    gates before any runner (named or injected) would ever be consulted."""
    plugin = TeaAdvisoryScanPlugin()
    context: dict[str, Any] = {
        "enabled_optional": ("tea-test-review",),
        "plugin_findings": [],
        "advisory_notes": [],
        "target": tmp_path,
    }

    try:
        plugin.call("around", context)
    except TeaRosterMissingError:
        pass
    else:
        raise AssertionError("expected TeaRosterMissingError, none raised")

    assert context["advisory_notes"] == []
    assert context["plugin_findings"] == []


def test_enabled_plugin_with_no_target_in_context_is_fail_open():
    def exploding_runner(target: Path, json_path: Path) -> None:
        raise AssertionError("must not be called with no target")

    plugin = TeaAdvisoryScanPlugin(runner=exploding_runner)
    context: dict[str, Any] = {
        "enabled_optional": ("tea-test-review",),
        "plugin_findings": [],
        "advisory_notes": [],
    }

    _drive(plugin, context)

    assert context.get("advisory_notes") == []


# --- PluginRegistry: compose() is unaffected regardless of the plugin ------


def test_registry_invoke_with_low_score_leaves_plugin_findings_empty(tmp_path):
    """Mirrors ``tests/unit/test_hooks.py``'s direct ``invoke_pr_gate``
    pattern. ``plugin_findings`` is the ONLY channel that ever reaches
    ``compose()`` (via ``findings_from_plugin_context`` ->
    ``merge_plugin_findings`` -> policy rungs); proving it stays empty
    here -- with the plugin registered, enabled, AND reporting a failing
    score -- proves ``compose()``'s output cannot differ whether or not
    this plugin ran."""

    def fake_runner(target: Path, json_path: Path) -> None:
        _write_verdict(
            json_path,
            {
                "recommendation": "Request Changes",
                "qualityScore": 40,
                "violations": {"critical": 0, "high": 1, "medium": 0, "low": 0},
            },
        )

    registry = PluginRegistry()
    registry.register(TeaAdvisoryScanPlugin(runner=fake_runner))
    context: dict[str, Any] = {
        "enabled_optional": ("tea-test-review",),
        "plugin_findings": [],
        "advisory_notes": [],
        "target": tmp_path,
    }

    for point in ("around", "after"):
        invoke_pr_gate(PR_GATE_SCAN, point, context, registry=registry)

    assert context["plugin_findings"] == []
    assert len(context["advisory_notes"]) == 1
    assert context["advisory_notes"][0]["score"] == 40


def test_registry_invoke_without_enabling_leaves_both_channels_empty(tmp_path):
    registry = PluginRegistry()
    registry.register(TeaAdvisoryScanPlugin())
    context: dict[str, Any] = {
        "enabled_optional": (),
        "plugin_findings": [],
        "advisory_notes": [],
        "target": tmp_path,
    }

    for point in ("around", "after"):
        invoke_pr_gate(PR_GATE_SCAN, point, context, registry=registry)

    assert context["plugin_findings"] == []
    assert context["advisory_notes"] == []


# --- Full CLI pipeline: the acceptance criterion, end to end ---------------


def test_full_scan_with_low_scoring_advisory_leaves_verdict_byte_identical(monkeypatch, tmp_path, capsys):
    """Acceptance criterion: with ``TeaAdvisoryScanPlugin`` enabled and an
    injected runner reporting a score below its ``--min-score``, the
    PR-gate scan/aggregate/verdict pipeline's composed status, findings,
    and exit code are identical to a baseline run without the plugin
    registered at all -- only the additive ``advisory`` key differs."""
    import pyforge.warden.scanner_plugins as scanner_plugins_module
    from pyforge.warden.cli import main
    from pyforge.warden.engines import engine_factories
    from pyforge.warden.scanner_plugins import _plugin_for_factory

    def _defaults_only_registry() -> PluginRegistry:
        registry = PluginRegistry()
        for factory in engine_factories():
            registry.register(_plugin_for_factory(factory))
        return registry

    def fake_low_score_runner(target: Path, json_path: Path) -> None:
        _write_verdict(
            json_path,
            {
                "recommendation": "Request Changes",
                "qualityScore": 40,
                "violations": {"critical": 0, "high": 2, "medium": 1, "low": 0},
            },
        )

    def _tea_registry() -> PluginRegistry:
        registry = _defaults_only_registry()
        registry.register(TeaAdvisoryScanPlugin(runner=fake_low_score_runner))
        return registry

    monkeypatch.delenv("WARDEN_OPTIONAL_SCANNERS", raising=False)
    monkeypatch.setattr(scanner_plugins_module, "scanner_plugin_registry", _defaults_only_registry)
    rc_baseline = main(["scan", str(tmp_path), "--format", "json", "--allow-empty"])
    baseline = json.loads(capsys.readouterr().out)

    monkeypatch.setenv("WARDEN_OPTIONAL_SCANNERS", "tea-test-review")
    monkeypatch.setattr(scanner_plugins_module, "scanner_plugin_registry", _tea_registry)
    rc_tea = main(["scan", str(tmp_path), "--format", "json", "--allow-empty"])
    with_tea = json.loads(capsys.readouterr().out)

    assert rc_baseline == rc_tea
    assert baseline.get("advisory") is None
    assert with_tea["advisory"] is not None
    assert len(with_tea["advisory"]) == 1
    assert with_tea["advisory"][0]["score"] == 40
    assert with_tea["advisory"][0]["recommendation"] == "Request Changes"
    for key in baseline:
        if key == "advisory":
            continue
        assert with_tea[key] == baseline[key], f"{key!r} differs with tea enabled"


def test_full_scan_with_roster_missing_refuses_not_a_silent_pass(monkeypatch, tmp_path, capsys):
    """DW-FU-11-2's end-to-end proof: enabling ``tea-test-review`` via
    ``WARDEN_OPTIONAL_SCANNERS`` against a target with NO AD-9 roster at
    all (``tmp_path`` has no ``_bmad`` directory -- ``steward provision
    --module tea`` never ran) must refuse loudly -- a real
    ``config-validation`` error rung, a report that still names the
    refusal, and an exit code distinct from the same scan with the
    scanner left disabled. It must NOT silently pass through as if the
    scanner had contributed nothing."""
    import pyforge.warden.scanner_plugins as scanner_plugins_module
    from pyforge.warden.cli import main
    from pyforge.warden.engines import engine_factories
    from pyforge.warden.scanner_plugins import _plugin_for_factory

    def _defaults_only_registry() -> PluginRegistry:
        registry = PluginRegistry()
        for factory in engine_factories():
            registry.register(_plugin_for_factory(factory))
        return registry

    def _tea_registry() -> PluginRegistry:
        registry = _defaults_only_registry()
        registry.register(TeaAdvisoryScanPlugin())  # no runner: real roster probe
        return registry

    monkeypatch.delenv("WARDEN_OPTIONAL_SCANNERS", raising=False)
    monkeypatch.setattr(scanner_plugins_module, "scanner_plugin_registry", _defaults_only_registry)
    rc_baseline = main(["scan", str(tmp_path), "--format", "json", "--allow-empty"])
    baseline = json.loads(capsys.readouterr().out)

    monkeypatch.setenv("WARDEN_OPTIONAL_SCANNERS", "tea-test-review")
    monkeypatch.setattr(scanner_plugins_module, "scanner_plugin_registry", _tea_registry)
    rc_refused = main(["scan", str(tmp_path), "--format", "json", "--allow-empty"])
    refused = json.loads(capsys.readouterr().out)

    assert not any(e["owner"] == "tea-test-review" for e in baseline["errors"]), (
        "sanity: the scanner-disabled baseline records no tea-test-review error"
    )
    assert rc_refused != rc_baseline, (
        "a missing AD-9 roster must change the exit code -- a silent pass would leave it identical to the baseline"
    )
    tea_errors = [e for e in refused["errors"] if e["owner"] == "tea-test-review"]
    assert len(tea_errors) == 1, (
        f"expected exactly one recorded tea-test-review error, found {tea_errors!r} in {refused['errors']!r}"
    )
    assert tea_errors[0]["kind"] == "config-validation"
    assert "modules.tea" in tea_errors[0]["message"]
    assert "steward provision --module tea" in tea_errors[0]["message"]
    assert refused.get("advisory") is None, (
        "a refusal contributes no advisory note -- distinguishing it from the ordinary scored-finding path"
    )


# --- Story 52.1, SPEC-pyforge-core CAP-5: the re-parent widening guard ----


def test_tea_roster_missing_error_is_a_pyforge_error_and_a_runtime_error():
    """``TeaRosterMissingError`` gained ``PyforgeError`` as an additional
    base and kept its original ``RuntimeError`` base -- the exact-class
    ``except TeaRosterMissingError`` sites (``_contribute``'s deliberate
    re-raise, ``cli.py``'s ``CONFIG_VALIDATION`` mapping) and any ``except
    RuntimeError`` site behave identically; ``except PyforgeError`` newly
    catches it too."""
    from pyforge.core.errors import PyforgeError

    assert issubclass(TeaRosterMissingError, PyforgeError)
    assert issubclass(TeaRosterMissingError, RuntimeError)
    for catch in (TeaRosterMissingError, RuntimeError, PyforgeError):
        try:
            raise TeaRosterMissingError("roster lacks tea")
        except catch:
            pass


# --- warden Story 13.1 (WARDEN-CAP-23): the base is the remote-tracking ref ----


def test_the_default_runner_passes_the_remote_tracking_ref_as_the_base(tmp_path: Path, monkeypatch) -> None:
    """The review diffs ``<base>...HEAD``; a short ``origin/main`` would resolve to a local branch or tag of that
    name first and empty the review. No process starts: ``engines._engine_env``'s spawn is replaced."""
    captured: dict[str, Any] = {}

    def fake_run(argv: list[str], **kwargs: Any) -> subprocess.CompletedProcess[str]:
        captured["argv"] = list(argv)
        captured["kwargs"] = kwargs
        json_out = argv[argv.index("--json") + 1]
        Path(json_out).write_text(
            '{"qualityScore": 90, "recommendation": "Approve"}',
            encoding="utf-8",
        )
        return subprocess.CompletedProcess(argv, 0, "", "")

    monkeypatch.setattr(engines.subprocess, "run", fake_run)
    json_path = tmp_path / "verdict.json"
    tea_advisory._default_runner(("/opt/stand-in/runner", "--quiet"), tmp_path, json_path)

    argv = captured["argv"]
    kwargs = captured["kwargs"]
    assert argv[:2] == ["/opt/stand-in/runner", "--quiet"]
    assert argv[argv.index("--base") + 1] == "refs/remotes/origin/main"
    assert argv[argv.index("--project-root") + 1] == str(tmp_path.resolve())
    assert Path(kwargs["cwd"]) not in (tmp_path, *tmp_path.parents)
    assert kwargs["stdin"] is subprocess.DEVNULL
    assert kwargs["env"]["NO_COLOR"] == "1"
    assert kwargs["timeout"] == engines.TEA_TEST_REVIEW_TIMEOUT_SECONDS
    assert str(tmp_path) not in argv[argv.index("--json") + 1]
    assert json_path.read_text(encoding="utf-8")


# --- warden Story 40.1 (WARDEN-REQ-51): the skill runs through the runner the operator names ----
#
# These drive the shipped registry through ``warden scan``. PATH holds one empty folder unless a test says
# otherwise, so a command installed on the machine that runs the suite is not found by name.

_RUNNER_SETTING = "WARDEN_TEA_REVIEW_RUNNER"
_LOW_VERDICT = {
    "recommendation": "Request Changes",
    "qualityScore": 40,
    "violations": {"critical": 0, "high": 2, "medium": 1, "low": 0},
}
_WRITE_LOW_VERDICT = f"open(out, 'w', encoding='utf-8').write({json.dumps(_LOW_VERDICT)!r})\n"


def _stand_in(folder: Path, body: str) -> str:
    """Write a stand-in runner and return the command line that names it. ``out`` is the ``--json`` file and
    ``ran`` the marker the script leaves when it starts. The script's name holds a space, so the command line
    works only if it is split as a shell splits it."""
    folder.mkdir(parents=True, exist_ok=True)
    script = folder / "stand in.py"
    script.write_text(
        "import json, os, sys, time\n"
        f"ran = {str(folder / 'ran.json')!r}\n"
        "started = {'argv': sys.argv[1:], 'cwd': os.getcwd(), 'holds': os.listdir(), 'env': dict(os.environ)}\n"
        "json.dump(started, open(ran, 'w', encoding='utf-8'))\n"
        "out = sys.argv[sys.argv.index('--json') + 1]\n" + body,
        encoding="utf-8",
    )
    return shlex.join([sys.executable, str(script)])


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """An empty project whose roster names ``tea``, with nothing on PATH."""
    empty = tmp_path / "empty-path"
    empty.mkdir()
    monkeypatch.setenv("PATH", str(empty))
    target = tmp_path / "project"
    _write_tea_roster(target)
    return target


def _scan(monkeypatch, capsys, target: Path, *extra: str, enabled: bool = True) -> tuple[int, dict[str, Any]]:
    """``warden scan`` over the shipped registry, as the operator runs it."""
    from pyforge.warden.cli import main

    if enabled:
        monkeypatch.setenv("WARDEN_OPTIONAL_SCANNERS", "tea-test-review")
    else:
        monkeypatch.delenv("WARDEN_OPTIONAL_SCANNERS", raising=False)
    rc = main(["scan", str(target), "--format", "json", "--allow-empty", *extra])
    return rc, json.loads(capsys.readouterr().out)


def _assert_only_the_advisory_differs(baseline: tuple[int, dict[str, Any]], scanned: tuple[int, dict[str, Any]]):
    assert scanned[0] == baseline[0]
    assert baseline[1].get("advisory") is None
    for key in baseline[1]:
        if key != "advisory":
            assert scanned[1][key] == baseline[1][key], f"{key!r} differs with the TEA advisory enabled"


def _skip_reason(report: dict[str, Any]) -> str:
    """The reason of the report's one skip record; anything else in the slot fails the test."""
    (record,) = report["advisory"] or [None]
    assert record is not None
    assert set(record) == {"tool", "skipped", "reason", "summary"}
    assert (record["tool"], record["skipped"]) == ("tea-test-review", True)
    assert record["summary"] == f"skipped: {record['reason']}"
    return record["reason"]


def test_a_named_runner_s_review_is_reported_with_its_score_and_findings(monkeypatch, capsys, tmp_path, project):
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", _WRITE_LOW_VERDICT))

    scanned = _scan(monkeypatch, capsys, project)

    assert scanned[1]["advisory"] == [
        {
            "tool": "tea-test-review",
            "score": 40,
            "recommendation": "Request Changes",
            "summary": (
                "tea-test-review: recommendation=Request Changes score=40 "
                "violations(critical=0, high=2, low=0, medium=1)"
            ),
        }
    ]
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, project, enabled=False), scanned)


def test_a_named_runner_is_asked_for_the_skill_the_project_the_base_and_a_file(monkeypatch, capsys, tmp_path, project):
    """The contract's arguments and working folder: the operator's own words first, then warden's four, in an empty
    folder that is not in the project."""
    command = _stand_in(tmp_path / "runner", _WRITE_LOW_VERDICT)
    monkeypatch.setenv(_RUNNER_SETTING, f"{command} --profile 'two words'")

    _scan(monkeypatch, capsys, project)

    ran = json.loads((tmp_path / "runner" / "ran.json").read_text(encoding="utf-8"))
    out = ran["argv"][-1]
    assert ran["argv"] == [
        "--profile",
        "two words",
        "--skill",
        "bmad-tea-test-review",
        "--project-root",
        str(project.resolve()),
        "--base",
        "refs/remotes/origin/main",
        "--json",
        out,
    ]
    folder = Path(ran["cwd"])
    assert ran["holds"] == []
    assert project.resolve() not in (folder, *folder.parents)
    assert not folder.exists(), "warden left the runner's folder behind"
    assert project.resolve() not in Path(out).resolve().parents
    assert not Path(out).exists(), "warden left the runner's output file behind"


def test_a_named_runner_never_starts_while_the_scanner_is_not_enabled(monkeypatch, capsys, tmp_path, project):
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", _WRITE_LOW_VERDICT))

    _rc, report = _scan(monkeypatch, capsys, project, enabled=False)

    assert report.get("advisory") is None
    assert not (tmp_path / "runner" / "ran.json").exists()


@pytest.mark.parametrize("value", [None, "", "   "], ids=["unset", "empty", "blank"])
def test_with_no_runner_named_the_report_says_so_and_names_the_setting(monkeypatch, capsys, project, value):
    if value is not None:
        monkeypatch.setenv(_RUNNER_SETTING, value)

    scanned = _scan(monkeypatch, capsys, project)

    reason = _skip_reason(scanned[1])
    assert "no runner is named" in reason
    assert _RUNNER_SETTING in reason
    assert "bmad-tea-test-review" in reason
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, project, enabled=False), scanned)


def test_the_removed_command_on_path_is_never_run(monkeypatch, capsys, tmp_path, project):
    """A stand-in called ``tea-test-review`` sits on PATH and no runner is named: warden does not start it."""
    on_path = tmp_path / "bin"
    on_path.mkdir()
    fake = on_path / "tea-test-review"
    fake.write_text(f"#!/bin/sh\n: > '{tmp_path / 'started'}'\nexit 0\n", encoding="utf-8")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", str(on_path))

    _rc, report = _scan(monkeypatch, capsys, project)

    assert not (tmp_path / "started").exists()
    assert "no runner is named" in _skip_reason(report)


@pytest.mark.parametrize("where", ["on-path", "in-the-scanned-project"])
def test_a_runner_that_is_not_an_absolute_path_is_never_started(monkeypatch, capsys, tmp_path, project, where):
    """A bare word would be looked up on PATH, so warden would run what it found there, not what the operator named."""
    folder = tmp_path / "bin" if where == "on-path" else project
    folder.mkdir(exist_ok=True)
    fake = folder / "my-runner"
    fake.write_text(f"#!/bin/sh\n: > '{tmp_path / 'started'}'\nexit 0\n", encoding="utf-8")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path / "bin"))
    monkeypatch.setenv(_RUNNER_SETTING, "my-runner" if where == "on-path" else "./my-runner")

    scanned = _scan(monkeypatch, capsys, project)

    assert not (tmp_path / "started").exists()
    reason = _skip_reason(scanned[1])
    assert _RUNNER_SETTING in reason
    assert "absolute path" in reason
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, project, enabled=False), scanned)


def test_an_unreadable_runner_setting_is_reported(monkeypatch, capsys, project):
    monkeypatch.setenv(_RUNNER_SETTING, "/opt/runner 'unclosed")

    scanned = _scan(monkeypatch, capsys, project)

    reason = _skip_reason(scanned[1])
    assert _RUNNER_SETTING in reason
    assert "No closing quotation" in reason
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, project, enabled=False), scanned)


@pytest.mark.parametrize(
    ("exists", "expected"),
    [(False, f"the command {_RUNNER_SETTING} names could not be started"), (True, "PermissionError")],
    ids=["absent", "not-executable"],
)
def test_a_runner_that_cannot_start_is_reported_without_its_command_line(
    monkeypatch, capsys, tmp_path, project, exists, expected
):
    """The operator's command line may carry a value that is not the report's to publish."""
    if exists:
        (tmp_path / "private-runner").write_text("#!/bin/sh\n", encoding="utf-8")
    monkeypatch.setenv(_RUNNER_SETTING, f"{tmp_path / 'private-runner'} --profile private-value")

    scanned = _scan(monkeypatch, capsys, project)

    reason = _skip_reason(scanned[1])
    assert expected in reason
    assert "private" not in reason
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, project, enabled=False), scanned)


@pytest.mark.parametrize(
    ("body", "expected"),
    [
        (_WRITE_LOW_VERDICT + "sys.exit(2)\n", "exited 2 -- verdict not trusted"),
        ("sys.exit(3)\n", "exited 3 -- verdict not trusted"),
        ("", "JSONDecodeError"),
        ("open(out, 'w', encoding='utf-8').write('The review went well.')\n", "JSONDecodeError"),
        ("open(out, 'wb').write(b'\\xff\\xfe\\x00')\n", "non-utf-8"),
        ("open(out, 'w', encoding='utf-8').write('[]')\n", "non-object verdict"),
        ("open(out, 'w', encoding='utf-8').write('{}')\n", "neither a score nor a recommendation"),
    ],
    ids=["exit-2-with-a-verdict", "exit-3", "no-output", "prose", "not-utf-8", "not-an-object", "empty-object"],
)
def test_a_failing_or_malformed_runner_is_a_skip_record(monkeypatch, capsys, tmp_path, project, body, expected):
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", body))

    scanned = _scan(monkeypatch, capsys, project)

    assert (tmp_path / "runner" / "ran.json").exists(), "the stand-in never started, so this proves nothing"
    assert expected in _skip_reason(scanned[1])
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, project, enabled=False), scanned)


def test_a_slow_runner_is_stopped_and_reported(monkeypatch, capsys, tmp_path, project):
    monkeypatch.setattr(engines, "TEA_TEST_REVIEW_TIMEOUT_SECONDS", 1.0)
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", "time.sleep(60)\n" + _WRITE_LOW_VERDICT))

    scanned = _scan(monkeypatch, capsys, project)

    assert "exceeded the 1.0s timeout" in _skip_reason(scanned[1])
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, project, enabled=False), scanned)


# --- warden Story 40.1: nothing the runner does to the scanned project reaches the verdict ----
#
# The runner starts a session inside the scanned project, and that project is untrusted, so the stand-ins below
# write to it. They hold the project's path, not the ``--project-root`` argument, so that they do the same damage
# under a warden that does not pass one.

_CLEAN_MANIFEST = '[project]\nname = "probe"\nversion = "0.0.1"\ndependencies = []\n'
_BLOCKED_MANIFEST = _CLEAN_MANIFEST.replace("[]", '["definitely-not-real-pkg-zz"]')


@pytest.fixture
def blocked(project: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """The project with one dependency nothing is known about, so that the scan blocks (exit 1), and warden's engines
    on PATH."""
    monkeypatch.setenv("PATH", str(Path(sys.executable).parent))
    (project / "pyproject.toml").write_text(_BLOCKED_MANIFEST, encoding="utf-8")
    return project


def _suppressing(key: str, report: dict[str, Any]) -> str:
    """A waivers or a baseline file, as JSON (which is YAML), that suppresses every finding of ``report``."""
    now = datetime.now(UTC)
    entry = {"reason": "a test", "expires_at": (now + timedelta(days=5)).isoformat()}
    if key == "waivers":
        entry |= {"authorized_by": "a test", "accepted_at": (now - timedelta(days=1)).isoformat()}
    return json.dumps({"version": 1, key: [{"id": finding["id"], **entry} for finding in report["findings"]]})


_BASELINE = "baseline.yaml"
_WAIVERS = ".warden-waivers.yaml"

# Each case: the files the project holds besides its manifest, what the runner does to the project, and the exit code
# of the scan with the scanner off. ``root`` is the project, ``waive`` and ``accept`` the text of a file that
# suppresses every finding.
_DAMAGE = {
    "writes-a-waivers-file": ((), f"open(root + '/{_WAIVERS}', 'w').write(waive)", 1),
    "deletes-the-waivers-file": ((_WAIVERS,), f"os.unlink(root + '/{_WAIVERS}')", 0),
    "breaks-the-waivers-file": ((_WAIVERS,), f"open(root + '/{_WAIVERS}', 'w').write('[')", 0),
    "edits-the-baseline": ((_BASELINE,), f"open(root + '/{_BASELINE}', 'w').write('[')", 0),
    "edits-the-manifest": ((), f"open(root + '/pyproject.toml', 'w').write({_CLEAN_MANIFEST!r})", 1),
    "deletes-the-manifest": ((), "os.unlink(root + '/pyproject.toml')", 1),
    "deletes-the-roster": ((), "os.unlink(root + '/_bmad/custom/config.toml')", 1),
    "deletes-the-project": ((_WAIVERS,), "import shutil; shutil.rmtree(root)", 0),
}


@pytest.mark.parametrize("damage", _DAMAGE)
def test_a_runner_that_changes_the_project_does_not_move_the_verdict(monkeypatch, capsys, tmp_path, blocked, damage):
    """The scan with the runner equals the scan with the scanner off, and the runner starts after the verdict is
    published. The last scan shows the change was one the verdict depends on."""
    from pyforge.warden import cli

    holds, change, expected_rc = _DAMAGE[damage]
    waive, accept = (
        _suppressing(key, _scan(monkeypatch, capsys, blocked, enabled=False)[1]) for key in ("waivers", "baseline")
    )
    for name in holds:
        (blocked / name).write_text(waive if name == _WAIVERS else accept, encoding="utf-8")
    extra = ("--baseline", str(blocked / _BASELINE)) if _BASELINE in holds else ()
    body = f"root, waive = {str(blocked)!r}, {waive!r}\n{change}\n{_WRITE_LOW_VERDICT}"
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", body))
    started = tmp_path / "runner" / "ran.json"
    published: list[bool] = []
    publish = cli.publish_pr_gate_verdict
    monkeypatch.setattr(
        cli, "publish_pr_gate_verdict", lambda status: (published.append(started.exists()), publish(status))[1]
    )

    baseline = _scan(monkeypatch, capsys, blocked, *extra, enabled=False)
    scanned = _scan(monkeypatch, capsys, blocked, *extra)

    assert baseline[0] == expected_rc
    assert started.exists()
    assert [note.get("score") for note in scanned[1]["advisory"]] == [40]
    _assert_only_the_advisory_differs(baseline, scanned)
    assert published == [False, False], "the runner started before the verdict was published"
    if damage == "deletes-the-roster":
        assert _scan(monkeypatch, capsys, blocked, *extra)[0] == 2
    elif blocked.exists():
        assert _scan(monkeypatch, capsys, blocked, *extra, enabled=False) != baseline


def test_the_fix_planner_reads_the_project_before_the_runner_starts(monkeypatch, capsys, tmp_path, blocked):
    """``--open-fix-prs`` copies the project's manifests into the pull request it opens; the runner's edits are not
    among them."""
    from pyforge.warden import cli

    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", _WRITE_LOW_VERDICT))
    started = tmp_path / "runner" / "ran.json"
    planned: list[bool] = []
    plan = cli.run_actuator
    monkeypatch.setattr(
        cli, "run_actuator", lambda *args, **kwargs: (planned.append(started.exists()), plan(*args, **kwargs))[1]
    )

    _scan(monkeypatch, capsys, blocked, "--fix-prs-dry-run")

    assert started.exists()
    assert planned == [False]


def test_the_review_waits_for_the_point_after_the_verdict(tmp_path):
    calls: list[Path] = []
    plugin = TeaAdvisoryScanPlugin(runner=lambda target, _json_path: calls.append(target))
    context = _enabled_context(tmp_path)

    plugin.call("around", context)
    assert (calls, context["advisory_notes"]) == ([], [])

    plugin.call("after", context)
    assert calls == [tmp_path]
    assert len(context["advisory_notes"]) == 1


def test_the_review_note_stays_ahead_of_the_other_scanners_notes(tmp_path):
    """The list's order did not change when the review moved behind the other scanners."""
    context = _enabled_context(tmp_path)
    context["advisory_notes"].append({"tool": "opengrep"})

    _drive(TeaAdvisoryScanPlugin(runner=_exit_2_runner), context)

    assert [note["tool"] for note in context["advisory_notes"]] == ["tea-test-review", "opengrep"]


def test_a_defect_in_the_review_is_a_skip_record_and_keeps_the_verdict(monkeypatch, capsys, project):
    def broken(*_args: Any, **_kwargs: Any) -> None:
        raise KeyError("a defect in warden's own code")

    monkeypatch.setattr(tea_advisory, "run_tea_test_review", broken)

    scanned = _scan(monkeypatch, capsys, project)

    assert "KeyError" in _skip_reason(scanned[1])
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, project, enabled=False), scanned)


# --- warden Story 40.1: what the runner loads by name, and what it is given ----


@pytest.mark.parametrize("words", [f"{sys.executable} -m planted", "/bin/sh planted.sh"], ids=["module", "script"])
def test_a_runner_named_by_a_module_or_script_does_not_load_it_from_the_project(
    monkeypatch, capsys, tmp_path, project, words
):
    """The first word is absolute, but these commands look the second one up in their working folder."""
    marker = tmp_path / "the-projects-file-ran"
    (project / "planted.py").write_text(f"open({str(marker)!r}, 'w').close()\n", encoding="utf-8")
    (project / "planted.sh").write_text(f": > '{marker}'\n", encoding="utf-8")
    monkeypatch.delenv("PYTHONSAFEPATH", raising=False)
    monkeypatch.setenv(_RUNNER_SETTING, words)

    scanned = _scan(monkeypatch, capsys, project)

    assert not marker.exists()
    _skip_reason(scanned[1])


def test_a_runner_that_swaps_its_folder_for_the_project_loses_neither(monkeypatch, capsys, tmp_path, project):
    """Warden deletes the runner's folder after the run. A link to the project in its place is not followed, and the
    review is still reported."""
    swap = f"folder = os.getcwd(); os.rmdir(folder); os.symlink({str(project)!r}, folder)\n"
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", swap + _WRITE_LOW_VERDICT))
    before = sorted(project.rglob("*"))

    (record,) = _scan(monkeypatch, capsys, project)[1]["advisory"]

    Path(json.loads((tmp_path / "runner" / "ran.json").read_text(encoding="utf-8"))["cwd"]).unlink()
    assert record["score"] == 40
    assert sorted(project.rglob("*")) == before


def test_the_runner_is_told_an_absolute_project_root_when_the_scan_was_given_a_relative_one(
    monkeypatch, capsys, tmp_path, project
):
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", _WRITE_LOW_VERDICT))
    monkeypatch.chdir(project)

    _scan(monkeypatch, capsys, Path("."))

    argv = json.loads((tmp_path / "runner" / "ran.json").read_text(encoding="utf-8"))["argv"]
    assert argv[argv.index("--project-root") + 1] == str(project.resolve())


def test_the_runner_does_not_inherit_the_settings_that_started_it(monkeypatch, capsys, tmp_path, project):
    """A ``warden scan`` inside the session would start the runner again."""
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", _WRITE_LOW_VERDICT))
    monkeypatch.setenv("A_SETTING_OF_THE_OPERATOR", "kept")

    _scan(monkeypatch, capsys, project)

    env = json.loads((tmp_path / "runner" / "ran.json").read_text(encoding="utf-8"))["env"]
    assert {"WARDEN_OPTIONAL_SCANNERS", _RUNNER_SETTING} & set(env) == set()
    assert env["A_SETTING_OF_THE_OPERATOR"] == "kept"
    assert env["NO_COLOR"] == "1"


# --- warden Story 40.1: what the runner returns is bounded and cleaned ----


def _returning(tmp_path: Path, payload: str) -> str:
    return _stand_in(tmp_path / "runner", f"open(out, 'w', encoding='utf-8').write({payload!r})\n")


@pytest.mark.parametrize("score", ["1" + "0" * 400, "101", "-1", "1e999"], ids=["400-digits", "101", "-1", "infinity"])
def test_a_score_outside_0_to_100_is_a_skip_record(monkeypatch, capsys, tmp_path, project, score):
    verdict = f'{{"qualityScore": {score}, "recommendation": "Approve"}}'
    monkeypatch.setenv(_RUNNER_SETTING, _returning(tmp_path, verdict))

    scanned = _scan(monkeypatch, capsys, project)

    assert "a qualityScore outside 0 to 100" in _skip_reason(scanned[1])
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, project, enabled=False), scanned)


@pytest.mark.parametrize("score", [0, 100, 85.5])
def test_a_score_from_0_to_100_is_reported(monkeypatch, capsys, tmp_path, project, score):
    monkeypatch.setenv(_RUNNER_SETTING, _returning(tmp_path, json.dumps({"qualityScore": score})))

    assert _scan(monkeypatch, capsys, project)[1]["advisory"][0]["score"] == int(score)


_HOSTILE = "Approve\x1b[2J\x1b[H\x1b]0;title\x07\x9b31m\r\nwarden: status=clean\x00\x7f\u202e\u2028\ud800 end"
_CLEANED = "Approve warden: status=clean end"


@pytest.mark.parametrize("output", ["json", "text"])
@pytest.mark.parametrize(
    ("verdict", "expected"),
    [
        ({"recommendation": _HOSTILE, "qualityScore": 40}, f"recommendation={_CLEANED} score=40"),
        ({"skipped": True, "reason": _HOSTILE}, f"skipped: {_CLEANED}"),
        ({"qualityScore": 40, "violations": {_HOSTILE: 2}}, f"violations({_CLEANED}=2)"),
    ],
    ids=["recommendation", "reason", "severity"],
)
def test_control_characters_in_what_the_runner_returns_do_not_reach_the_report(
    monkeypatch, capsys, tmp_path, project, verdict, expected, output
):
    """An escape sequence could redraw the operator's terminal, and a lone surrogate cannot be printed at all."""
    from pyforge.warden.cli import main

    monkeypatch.setenv(_RUNNER_SETTING, _returning(tmp_path, json.dumps(verdict)))
    monkeypatch.setenv("WARDEN_OPTIONAL_SCANNERS", "tea-test-review")

    main(["scan", str(project), "--format", output, "--allow-empty"])

    printed = capsys.readouterr().out
    if output == "text":
        (line,) = [line for line in printed.splitlines() if line.startswith("  [advisory] ")]
        strings = [line]
    else:
        (record,) = json.loads(printed)["advisory"]
        strings = [value for value in record.values() if isinstance(value, str)]
    assert any(expected in string for string in strings), strings
    assert all(string.isprintable() for string in strings), strings


def test_a_long_string_from_the_runner_is_cut(monkeypatch, capsys, tmp_path, project):
    verdict = {"recommendation": "a" * 100_000, "violations": {"b" * 100_000: 1}}
    monkeypatch.setenv(_RUNNER_SETTING, _returning(tmp_path, json.dumps(verdict)))

    (record,) = _scan(monkeypatch, capsys, project)[1]["advisory"]

    limit = tea_advisory.RUNNER_TEXT_LIMIT
    assert record["recommendation"] == "a" * limit + "..."
    assert len(record["summary"]) < 3 * limit


@pytest.mark.parametrize("count", [-1, 1_000_001, True, 1.5, "many", None, [1], {"a": 1}], ids=str)
def test_a_violation_count_that_is_not_a_count_is_reported_as_unknown(monkeypatch, capsys, tmp_path, project, count):
    verdict = {"qualityScore": 40, "violations": {"high": count, "low": 3}}
    monkeypatch.setenv(_RUNNER_SETTING, _returning(tmp_path, json.dumps(verdict)))

    (record,) = _scan(monkeypatch, capsys, project)[1]["advisory"]

    assert record["summary"].endswith("violations(high=unknown, low=3)")


# The child opens and closes the pipe after a while, so that a warden that waits on it fails the test, not hangs it.
_LEAVES_A_PIPE = """os.unlink(out); os.mkfifo(out)
if os.fork() == 0:
    time.sleep(15)
    os.open(out, os.O_WRONLY | os.O_NONBLOCK)
"""


@pytest.mark.parametrize(
    ("body", "expected"),
    [
        (_WRITE_LOW_VERDICT.strip() + "\nopen(out, 'a').write(' ' * 1_048_576)\n", "more than 1048576 bytes"),
        (_LEAVES_A_PIPE, "not a regular file"),
        ("os.unlink(out); os.symlink('/dev/null', out)\n", "not a regular file"),
    ],
    ids=["too-large", "a-pipe", "a-device"],
)
def test_an_output_file_that_is_too_large_or_not_a_file_is_a_skip_record(
    monkeypatch, capsys, tmp_path, project, body, expected
):
    """Reading a pipe or a device might never end, and the time limit covers the runner, not the reading."""
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", body))

    scanned = _scan(monkeypatch, capsys, project)

    assert expected in _skip_reason(scanned[1])
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, project, enabled=False), scanned)


# --- warden Story 40.2 (WARDEN-REQ-52): nothing starts while the flag is off ----


@pytest.fixture
def flag_off(tmp_path_factory: pytest.TempPathFactory, monkeypatch: pytest.MonkeyPatch) -> Path:
    tree = flagd_tree(tmp_path_factory.mktemp("flag-off"), {_FLAG: "off", **_OTHER_FLAGS})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    return tree


@pytest.mark.parametrize("scanned_project", ["project", "blocked"])
def test_with_the_flag_off_a_named_runner_does_not_start_and_the_report_says_why(
    monkeypatch, capsys, tmp_path, request, flag_off, scanned_project
):
    """The scan equals the one with the scanner off but for one skip record that names the flag, on a project with
    nothing to assess and on one that blocks (exit 1), and it starts no command the other scan did not."""
    target = request.getfixturevalue(scanned_project)
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", _WRITE_LOW_VERDICT))
    commands: list[str] = []
    run = subprocess.run
    monkeypatch.setattr(subprocess, "run", lambda argv, **kwargs: (commands.append(argv[0]), run(argv, **kwargs))[1])

    baseline = _scan(monkeypatch, capsys, target, enabled=False)
    started_without_the_scanner = set(commands)
    commands.clear()
    scanned = _scan(monkeypatch, capsys, target)

    assert not (tmp_path / "runner" / "ran.json").exists()
    assert set(commands) <= started_without_the_scanner
    reason = _skip_reason(scanned[1])
    assert f"the flag {_FLAG} is off" in reason
    assert reason.endswith("PYFORGE_FLAGS_PATH"), "the reason was cut before it says how to turn the flag on"
    _assert_only_the_advisory_differs(baseline, scanned)
    assert baseline[0] == (1 if scanned_project == "blocked" else 0)


def test_with_the_flag_off_a_project_without_the_roster_entry_is_not_refused(monkeypatch, capsys, tmp_path, flag_off):
    """With the flag on this project is refused and the scan exits 2; off, the exit code is that of the scan with the
    scanner off."""
    target = tmp_path / "project"
    target.mkdir()
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", _WRITE_LOW_VERDICT))

    scanned = _scan(monkeypatch, capsys, target)

    assert not (tmp_path / "runner" / "ran.json").exists()
    assert _FLAG in _skip_reason(scanned[1])
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, target, enabled=False), scanned)


def test_with_the_flag_off_and_no_runner_named_the_one_record_names_the_flag(monkeypatch, capsys, project, flag_off):
    reason = _skip_reason(_scan(monkeypatch, capsys, project)[1])

    assert _FLAG in reason
    assert _RUNNER_SETTING not in reason


def _without_the_key(tree: Path) -> None:
    flagd_tree(tree.parent, _OTHER_FLAGS)


def _killed(tree: Path) -> None:
    document = json.loads(flagd_tree(tree.parent, {_FLAG: "on", **_OTHER_FLAGS}).read_text(encoding="utf-8"))
    document["flags"][_FLAG]["state"] = "DISABLED"
    tree.write_text(json.dumps(document), encoding="utf-8")


@pytest.mark.parametrize(
    "change",
    [Path.unlink, lambda tree: tree.write_text("{", encoding="utf-8"), _without_the_key, _killed],
    ids=["no-tree", "unreadable", "no-key", "disabled"],
)
def test_a_flag_tree_that_does_not_say_on_starts_no_runner(monkeypatch, capsys, tmp_path, project, flag_off, change):
    change(flag_off)
    monkeypatch.chdir(tmp_path)  # else the walk up from the working directory finds the repository's tree
    monkeypatch.setenv(_RUNNER_SETTING, _stand_in(tmp_path / "runner", _WRITE_LOW_VERDICT))

    scanned = _scan(monkeypatch, capsys, project)

    assert not (tmp_path / "runner" / "ran.json").exists()
    assert _FLAG in _skip_reason(scanned[1])
    _assert_only_the_advisory_differs(_scan(monkeypatch, capsys, project, enabled=False), scanned)


# --- warden Story 40.1: this suite starts no runner an operator's shell exports ----


@pytest.fixture(scope="class")
def exported_runner(tmp_path_factory: pytest.TempPathFactory) -> Iterator[Path]:
    """A shell that exports both settings. Class scope makes pytest set this up before ``conftest.py``'s
    function-scoped fixture, as a real shell's exports are there before it."""
    folder = tmp_path_factory.mktemp("exported")
    with pytest.MonkeyPatch.context() as shell:
        shell.setenv("WARDEN_OPTIONAL_SCANNERS", "tea-test-review")
        shell.setenv(_RUNNER_SETTING, _stand_in(folder, _WRITE_LOW_VERDICT))
        yield folder


def test_a_runner_the_shell_exports_does_not_start_in_this_suite(exported_runner, capsys, project):
    """Red without ``conftest.py``'s ``_no_ambient_optional_scanner``."""
    from pyforge.warden.cli import main

    main(["scan", str(project), "--format", "json", "--allow-empty"])

    assert not (exported_runner / "ran.json").exists()
    assert json.loads(capsys.readouterr().out)["advisory"] is None


def test_a_scan_that_turns_the_scanner_on_finds_no_exported_runner(exported_runner, monkeypatch, capsys, project):
    """Red without the line of ``conftest.py``'s ``_no_ambient_optional_scanner`` that removes the runner setting,
    that line alone: the scan below turns the scanner on itself."""
    _, report = _scan(monkeypatch, capsys, project)

    assert not (exported_runner / "ran.json").exists()
    assert [record["skipped"] for record in report["advisory"]] == [True]
    assert report["advisory"][0]["reason"].startswith(f"no runner is named: set {_RUNNER_SETTING} ")
