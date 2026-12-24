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
"""

from __future__ import annotations

import json
import shlex
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest
from pyforge.core.hooks import PluginRegistry

from pyforge.warden import engines, tea_advisory
from pyforge.warden.hooks import PR_GATE_SCAN, invoke_pr_gate
from pyforge.warden.scanner_plugins import OPTIONAL_SCANNER_IDS
from pyforge.warden.tea_advisory import (
    TeaAdvisoryScanPlugin,
    TeaRosterMissingError,
    run_tea_test_review,
)


def _write_tea_roster(target: Path) -> None:
    """Write a minimal AD-9 module roster naming ``tea`` as provisioned
    (``[modules.tea]``) -- what ``steward provision --module tea`` writes.
    Used by every test that means to exercise a provisioned TEA, as distinct
    from "roster lacks tea entirely" (fail-closed)."""
    config_dir = target / "_bmad" / "custom"
    config_dir.mkdir(parents=True, exist_ok=True)
    (config_dir / "config.toml").write_text('[modules.tea]\nversion = "1.0"\n', encoding="utf-8")


# --- run_tea_test_review: AD-9 roster lacks tea (fail-CLOSED, AD-10) -------


def test_roster_missing_raises_when_scanner_would_run(tmp_path):
    """The chosen resolution for DW-FU-11-2: a target with no AD-9 roster
    at all (never provisioned via ``steward provision --module tea``)
    raises ``TeaRosterMissingError`` -- a hard refusal, never a silent
    ``ran=False`` pass -- before the runner setting is read."""
    try:
        run_tea_test_review(tmp_path)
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
        run_tea_test_review(tmp_path)
    except TeaRosterMissingError:
        pass
    else:
        raise AssertionError("expected TeaRosterMissingError, none raised")


def test_roster_missing_never_calls_runner(tmp_path):
    """The roster check happens BEFORE any runner would be consulted: the
    default (``runner=None``) path raises before it reads the runner setting."""
    try:
        run_tea_test_review(tmp_path, runner=None)
    except TeaRosterMissingError:
        pass
    else:
        raise AssertionError("expected TeaRosterMissingError, none raised")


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

    plugin.call("around", context)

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

    plugin.call("around", context)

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

    plugin.call("around", context)  # must not raise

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

    plugin.call("around", context)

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

    plugin.call("around", context)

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

    plugin.call("around", context)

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

    plugin.call("around", context)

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

    invoke_pr_gate(PR_GATE_SCAN, "around", context, registry=registry)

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

    invoke_pr_gate(PR_GATE_SCAN, "around", context, registry=registry)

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
    assert kwargs["cwd"] == str(tmp_path)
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
        "json.dump({'argv': sys.argv[1:], 'cwd': os.getcwd()}, open(ran, 'w', encoding='utf-8'))\n"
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


def _scan(monkeypatch, capsys, target: Path, *, enabled: bool = True) -> tuple[int, dict[str, Any]]:
    """``warden scan`` over the shipped registry, as the operator runs it."""
    from pyforge.warden.cli import main

    if enabled:
        monkeypatch.setenv("WARDEN_OPTIONAL_SCANNERS", "tea-test-review")
    else:
        monkeypatch.delenv("WARDEN_OPTIONAL_SCANNERS", raising=False)
    rc = main(["scan", str(target), "--format", "json", "--allow-empty"])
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


def test_a_named_runner_is_asked_for_the_skill_the_base_and_a_file(monkeypatch, capsys, tmp_path, project):
    """The contract's arguments and working folder: the operator's own words first, then warden's three."""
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
        "--base",
        "refs/remotes/origin/main",
        "--json",
        out,
    ]
    assert Path(ran["cwd"]) == project.resolve()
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
    """A bare word would be looked up on PATH and a relative path in the scanned project, so warden would run what it
    found there, not what the operator named."""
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
