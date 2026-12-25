"""Unit tests for ``pyforge.marshal.core.gate`` (Story 2.1, AD-4/AD-7) --
the pure per-command classification core, driven entirely by SYNTHETIC
``ProcessResult`` values (no real subprocess -- that lives in
``pyforge-core``'s ``tests/unit/test_process.py`` and the real end-to-end
``tests/unit/test_cli.py::gate evaluate`` cases).
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.core.process import ProcessResult

from pyforge.marshal.core import findings, gate, policy, verdict
from pyforge.marshal.core.findings import UnregisteredFindingCodeError
from pyforge.marshal.core.model import Finding, Severity, Verdict
from pyforge.marshal.core.verdict import classify

# Story 116.2 (MARSHL-CAP-305): a path literal that names a tracked file is joined from its
# segments, so steward's trigger-map derivation does not read it as a file this suite opens -- each is a
# fixture path or a value the code under test names, never a read of the tracked tree.

# --- classify_outcome: a passing command --------------------------------------


def test_classify_outcome_passing_command_has_no_finding():
    result = ProcessResult(returncode=0, stdout="ok\n", stderr="")
    report, finding = gate.classify_outcome("pytest -q", result)
    assert finding is None
    assert report == {
        "command": "pytest -q",
        "resolvable": True,
        "returncode": 0,
        "stdout": "ok\n",
        "stderr": "",
    }


# --- classify_outcome: a failing command (I/O matrix: "one command fails") ---


def test_classify_outcome_failing_command_reports_mrs_gate_001():
    result = ProcessResult(returncode=1, stdout="", stderr="boom\n")
    report, finding = gate.classify_outcome("pytest -q", result)
    assert report == {
        "command": "pytest -q",
        "resolvable": True,
        "returncode": 1,
        "stdout": "",
        "stderr": "boom\n",
    }
    assert finding is not None
    assert finding.code == "MRS-GATE-001"
    assert finding.severity is Severity.ERROR
    assert "pytest -q" in finding.message
    assert "1" in finding.message
    assert classify(finding.code) is Verdict.GATE_FAILED


def test_classify_outcome_failing_command_captures_the_real_exit_code():
    result = ProcessResult(returncode=127, stdout="", stderr="")
    _, finding = gate.classify_outcome("some-command", result)
    assert "127" in finding.message


def test_classify_outcome_signal_termination_is_not_reported_as_an_exit_code():
    """Review finding: ``subprocess`` reports a signal-terminated child as a
    NEGATIVE returncode, so the message read "exited -9" -- an exit status no
    process can return, telling an operator their check FAILED when the OOM
    killer or a CI SIGTERM ended it before it produced any result.

    The classification deliberately stays MRS-GATE-001/GATE_FAILED: the
    command really did run and really did not pass, and re-routing it to
    UNEVALUABLE would move the verdict TOWARD green on an ambiguity."""
    result = ProcessResult(returncode=-9, stdout="", stderr="")
    report, finding = gate.classify_outcome("pytest -q", result)
    assert report["returncode"] == -9
    assert "signal 9" in finding.message
    assert "exited -9" not in finding.message
    assert finding.code == "MRS-GATE-001"
    assert classify(finding.code) is Verdict.GATE_FAILED


# --- classify_outcome: result=None, a command that never ran -----------------
# (I/O matrix: "command not resolvable" -> MRS-GATE-002; "malformed command
# string" -> MRS-GATE-003 -- both share the same result=None shape, only the
# failure_code differs, since only the CLI boundary -- which caught the
# specific exception -- knows which one applies.)


def test_classify_outcome_unresolvable_command_reports_mrs_gate_002():
    report, finding = gate.classify_outcome(
        "nonexistent-bin",
        None,
        failure_code="MRS-GATE-002",
        failure_reason="executable not found",
    )
    assert report == {"command": "nonexistent-bin", "resolvable": False, "returncode": None}
    assert finding.code == "MRS-GATE-002"
    assert finding.severity is Severity.ERROR
    assert finding.message == "executable not found"
    assert classify(finding.code) is Verdict.UNEVALUABLE


def test_classify_outcome_malformed_command_reports_mrs_gate_003_no_spawn_shape():
    report, finding = gate.classify_outcome(
        "'unterminated",
        None,
        failure_code="MRS-GATE-003",
        failure_reason="cannot parse: No closing quotation",
    )
    # "no spawn attempted" (I/O matrix): the report carries no returncode/
    # stdout/stderr from a process that was never launched.
    assert report == {"command": "'unterminated", "resolvable": False, "returncode": None}
    assert "stdout" not in report
    assert "stderr" not in report
    assert finding.code == "MRS-GATE-003"
    assert classify(finding.code) is Verdict.UNEVALUABLE


def test_classify_outcome_requires_failure_code_and_reason_when_result_is_none():
    """A caller bug (result=None with no explanation) must fail loud, not
    silently default to some code -- this module has no way to guess WHY the
    command never ran."""
    with pytest.raises(ValueError):
        gate.classify_outcome("cmd", None)
    with pytest.raises(ValueError):
        gate.classify_outcome("cmd", None, failure_code="MRS-GATE-002")
    with pytest.raises(ValueError):
        gate.classify_outcome("cmd", None, failure_reason="whatever")


def test_classify_outcome_rejects_a_result_alongside_a_declared_failure():
    """Review finding: the under-specified direction failed loud, but the
    OVER-specified one was silent -- a caller passing both a ProcessResult
    and a declared failure got a passing report and no finding, silently
    DROPPING the failure. That is the one direction this function must never
    fail quietly in, so it now fails loud symmetrically."""
    result = ProcessResult(returncode=0, stdout="", stderr="")
    with pytest.raises(ValueError):
        gate.classify_outcome("cmd", result, failure_code="MRS-GATE-002")
    with pytest.raises(ValueError):
        gate.classify_outcome("cmd", result, failure_reason="never ran")


# --- no_commands_configured_finding (I/O matrix: "zero verify commands") -----


def test_no_commands_configured_finding_is_mrs_gate_004_warn():
    finding = gate.no_commands_configured_finding()
    assert isinstance(finding, Finding)
    assert finding.code == "MRS-GATE-004"
    assert finding.severity is Severity.WARN
    assert classify(finding.code) is Verdict.WARN


def test_no_commands_configured_finding_never_silently_clean():
    """The I/O matrix's own wording: 'never silently clean' -- proven by
    asserting the finding always classifies to a non-CLEAN verdict."""
    finding = gate.no_commands_configured_finding()
    assert classify(finding.code) is not Verdict.CLEAN


def test_classify_outcome_rejects_a_failure_code_whose_status_is_ok():
    """The last silent direction in `classify_outcome`. The finding it
    builds is stamped `Severity.ERROR` unconditionally, but AD-39 forbids an
    ok-status envelope from carrying an error-severity finding -- so a
    WARN-classified `failure_code` returned a perfectly ordinary-looking
    report here and then crashed `build_envelope` with a `ValueError`
    `main()` does not catch, several frames from the caller that erred.
    Verified live before the fix (`MRS-GATE-004` -> verdict `warn` ->
    "status 'ok' but at least one finding has severity 'error'")."""
    with pytest.raises(ValueError, match="classifies to 'warn'"):
        gate.classify_outcome("cmd", None, failure_code="MRS-GATE-004", failure_reason="reason")


def test_classify_outcome_rejects_an_unregistered_failure_code():
    """`classify()` raises for a code that is in no registry, so the same
    guard closes the unregistered-code hole too -- failing at the caller
    rather than downstream in `compute_verdict`."""
    with pytest.raises(UnregisteredFindingCodeError):
        gate.classify_outcome("cmd", None, failure_code="MRS-NOPE-999", failure_reason="reason")


def test_classify_outcome_still_accepts_the_two_documented_launch_failures():
    """The guard must not narrow the real contract: both codes `cli/gate.py`
    actually passes still classify normally."""
    for code in ("MRS-GATE-002", "MRS-GATE-003"):
        report, finding = gate.classify_outcome("cmd", None, failure_code=code, failure_reason="reason")
        assert report["resolvable"] is False
        assert finding is not None
        assert finding.code == code


# --- classify_doc_only_declaration (Story 2.4, I/O matrix truth table) -------


def test_classify_doc_only_declaration_declared_and_no_changes_passes():
    """Doc-only declared, no worktree changes: the exemption this function
    exists for -- passes with no finding."""
    report, finding = gate.classify_doc_only_declaration(declared_doc_only=True, has_uncommitted_changes=False)
    assert finding is None
    assert report == {"declared_doc_only": True, "has_uncommitted_changes": False}


def test_classify_doc_only_declaration_declared_and_has_changes_passes():
    """Doc-only declared, worktree HAS changes: nothing to suppress -- still
    passes with no finding."""
    report, finding = gate.classify_doc_only_declaration(declared_doc_only=True, has_uncommitted_changes=True)
    assert finding is None
    assert report == {"declared_doc_only": True, "has_uncommitted_changes": True}


def test_classify_doc_only_declaration_undeclared_and_no_changes_fails_mrs_gate_006():
    """NOT declared doc-only, no worktree changes: the one combination
    indistinguishable from a story that silently failed to do its work --
    the only failing branch, reporting the new MRS-GATE-006 finding."""
    report, finding = gate.classify_doc_only_declaration(declared_doc_only=False, has_uncommitted_changes=False)
    assert report == {"declared_doc_only": False, "has_uncommitted_changes": False}
    assert finding is not None
    assert finding.code == "MRS-GATE-006"
    assert finding.severity is Severity.ERROR
    assert "doc-only" in finding.message
    assert classify(finding.code) is Verdict.GATE_FAILED


def test_classify_doc_only_declaration_undeclared_and_has_changes_passes():
    """NOT declared doc-only, worktree HAS changes: an ordinary story --
    nothing to flag, passes with no finding."""
    report, finding = gate.classify_doc_only_declaration(declared_doc_only=False, has_uncommitted_changes=True)
    assert finding is None
    assert report == {"declared_doc_only": False, "has_uncommitted_changes": True}


def test_classify_doc_only_declaration_pass_never_suppresses_an_independent_scope_violation(
    monkeypatch: pytest.MonkeyPatch,
):
    """AC4's independence property: a doc-only PASS must never suppress a
    co-occurring, independently-emitted scope-violation-shaped finding.

    No real code classifies to ``Verdict.SCOPE_VIOLATION`` yet (Story 2.3's
    scope check is not built) -- mirrors ``test_verdict.py``'s own
    ``synthetic_registry`` fixture idiom: monkeypatch a synthetic code onto
    ``findings.REGISTERED_CODES`` and ``verdict._CLASSIFY_TABLE`` so the
    proof does not depend on Story 2.3 existing.
    """
    synthetic_code = "MRS-TST-201"
    monkeypatch.setattr(findings, "REGISTERED_CODES", frozenset({synthetic_code}))
    monkeypatch.setattr(verdict, "_CLASSIFY_TABLE", {synthetic_code: Verdict.SCOPE_VIOLATION})

    _, doc_only_finding = gate.classify_doc_only_declaration(declared_doc_only=True, has_uncommitted_changes=False)
    assert doc_only_finding is None

    scope_violation_finding = Finding(code=synthetic_code, severity=Severity.ERROR, message="frozen surface touched")
    result = verdict.compute_verdict([scope_violation_finding])
    assert result is Verdict.SCOPE_VIOLATION


def test_classify_doc_only_declaration_failure_and_an_independent_scope_violation_fold_to_the_stronger_verdict(
    monkeypatch: pytest.MonkeyPatch,
):
    """Complementary to the PASS-side independence test above: when
    ``classify_doc_only_declaration`` itself FAILS (``MRS-GATE-006``,
    ``Verdict.GATE_FAILED``) alongside an independent scope-violation-shaped
    finding, the aggregate verdict is ``GATE_FAILED`` -- the stronger of the
    two per ``LATTICE_ORDER`` (``error > gate-failed > scope-violation >
    ...``). Proves the two findings fold together correctly rather than one
    silently dominating for the wrong reason (review finding: the PASS-side
    test above only proved the passing case never suppresses a scope
    violation; the failing case was unexercised).

    Extends (rather than replaces) the real registry/classify-table so the
    real ``MRS-GATE-006`` entry stays valid alongside the synthetic code.
    """
    synthetic_code = "MRS-TST-202"
    monkeypatch.setattr(
        findings,
        "REGISTERED_CODES",
        findings.REGISTERED_CODES | frozenset({synthetic_code}),
    )
    monkeypatch.setattr(
        verdict,
        "_CLASSIFY_TABLE",
        {**verdict._CLASSIFY_TABLE, synthetic_code: Verdict.SCOPE_VIOLATION},
    )

    _, doc_only_finding = gate.classify_doc_only_declaration(declared_doc_only=False, has_uncommitted_changes=False)
    assert doc_only_finding is not None
    assert doc_only_finding.code == "MRS-GATE-006"

    scope_violation_finding = Finding(code=synthetic_code, severity=Severity.ERROR, message="frozen surface touched")
    result = verdict.compute_verdict([doc_only_finding, scope_violation_finding])
    assert result is Verdict.GATE_FAILED


# --- describe_gate_mode (Story 2.5, FR-24, I/O matrix's first 3 rows) --------


def test_describe_gate_mode_per_story_spec_approval_is_l2():
    report = gate.describe_gate_mode("per-story-spec-approval")
    assert report == {
        "gate_mode": "per-story-spec-approval",
        "autonomy_label": policy.GATE_MODE_AUTONOMY_LABELS["per-story-spec-approval"],
    }
    assert report["autonomy_label"]["level"] == "L2"


def test_describe_gate_mode_per_epic_is_l3():
    report = gate.describe_gate_mode("per-epic")
    assert report["gate_mode"] == "per-epic"
    assert report["autonomy_label"]["level"] == "L3"
    assert report["autonomy_label"]["name"] == "Conditional / Context Gates"


def test_describe_gate_mode_none_is_l4():
    report = gate.describe_gate_mode("none")
    assert report["gate_mode"] == "none"
    assert report["autonomy_label"]["level"] == "L4"
    assert report["autonomy_label"]["name"] == "Approver"


def test_describe_gate_mode_returns_a_fresh_dict_not_an_alias():
    """Mutating the returned report must never mutate the module-level
    `GATE_MODE_AUTONOMY_LABELS` constant it was shaped from."""
    report = gate.describe_gate_mode("per-epic")
    report["autonomy_label"]["level"] = "TAMPERED"
    assert policy.GATE_MODE_AUTONOMY_LABELS["per-epic"]["level"] == "L3"


def test_describe_gate_mode_rejects_out_of_vocabulary_mode():
    """Defensive: unreachable via the real caller since `compose()` already
    restricts `gate_mode` to the 3-value vocabulary -- an out-of-vocabulary
    call is a programmer error, so this raises `ValueError` naming the
    invalid value, never a silent default and never a `Finding` (mirrors
    `core/verdict.py::classify()`'s own precedent)."""
    with pytest.raises(ValueError, match="bogus"):
        gate.describe_gate_mode("bogus")


# --- Story 2.7: check_spec_binding (AD-4/AD-31/AD-49) -----------------------


def test_check_spec_binding_declared_commands_none_reports_mrs_gate_010():
    findings = gate.check_spec_binding(None, ("pytest",))
    assert len(findings) == 1
    assert findings[0].code == "MRS-GATE-010"
    assert findings[0].severity is Severity.ERROR
    assert classify(findings[0].code) is Verdict.SCOPE_VIOLATION


def test_check_spec_binding_none_ignores_policy_commands_entirely():
    # Whatever policy_commands says, a None declared_commands ALWAYS reports
    # the single missing-binding finding -- never zero, never more than one.
    findings = gate.check_spec_binding(None, ())
    assert len(findings) == 1
    assert findings[0].code == "MRS-GATE-010"


def test_check_spec_binding_declared_subset_of_policy_no_findings():
    findings = gate.check_spec_binding(("pytest", "lint"), ("pytest", "lint", "extra"))
    assert findings == ()


def test_check_spec_binding_declared_equal_to_policy_no_findings():
    findings = gate.check_spec_binding(("pytest", "lint"), ("pytest", "lint"))
    assert findings == ()


def test_check_spec_binding_missing_declared_command_reports_mrs_gate_011():
    findings = gate.check_spec_binding(("pytest", "lint"), ("pytest",))
    assert len(findings) == 1
    assert findings[0].code == "MRS-GATE-011"
    assert findings[0].severity is Severity.ERROR
    assert "lint" in findings[0].message
    assert classify(findings[0].code) is Verdict.SCOPE_VIOLATION


def test_check_spec_binding_one_finding_per_missing_command():
    findings = gate.check_spec_binding(("a", "b", "c"), ())
    assert {finding.code for finding in findings} == {"MRS-GATE-011"}
    assert len(findings) == 3
    messages = " ".join(finding.message for finding in findings)
    assert "'a'" in messages
    assert "'b'" in messages
    assert "'c'" in messages


def test_check_spec_binding_is_one_directional_extra_policy_commands_are_not_a_finding():
    # policy_commands running MORE than declared_commands named is NOT
    # itself a finding -- the spec's promise is a floor, not a ceiling.
    findings = gate.check_spec_binding(("pytest",), ("pytest", "lint", "extra-check"))
    assert findings == ()


def test_check_spec_binding_derived_surface_guard_stays_implicit():
    # Story 53.1 (spec-53-1, CAP-261a), Edge-Case Matrix row 4: a
    # pre-authored tracked spec declares only the station's own two verify
    # commands -- it never names the S-13.7 guard, and it must not have to.
    # `dispatch_verify.py` binds against `policy_commands` widened with the
    # SAME command `harness_bmadloop.render_policy_toml` appends for a loop
    # session; this proves that widening produces zero new findings for an
    # existing spec, via the real constant rather than a stand-in string.
    from pyforge.marshal.adapters.harness_bmadloop import _SURFACE_RECONCILE_COMMAND

    declared = ("pyforge-marshal-test", "pyforge-deps-test")
    policy_commands = (*declared, _SURFACE_RECONCILE_COMMAND)
    findings = gate.check_spec_binding(declared, policy_commands)
    assert findings == ()


def test_check_spec_binding_empty_declared_commands_reports_nothing():
    # A spec whose own Success signal declares zero commands (its
    # `## Verification` section exists but has no `**Commands:**` bullets)
    # has nothing to miss.
    findings = gate.check_spec_binding((), ("pytest",))
    assert findings == ()


def test_check_spec_binding_repeated_declared_command_reports_one_finding():
    # Review finding (P2): a spec that accidentally repeats the same
    # missing command in two bullets must report exactly ONE MRS-GATE-011
    # for it, not one per repetition -- the same missing command is one
    # fact, not several.
    findings = gate.check_spec_binding(("missing", "missing"), ("pytest",))
    assert len(findings) == 1
    assert findings[0].code == "MRS-GATE-011"
    assert "missing" in findings[0].message


def test_check_spec_binding_incidental_whitespace_difference_is_not_a_finding():
    # Review finding (P6): a declared command and a policy command that
    # differ only by incidental whitespace (a double space here) are the
    # same command in effect and must not be reported as narrowed/removed.
    findings = gate.check_spec_binding(
        ("pixi run  --frozen -e pyforge-marshal pyforge-marshal-test",),
        ("pixi run --frozen -e pyforge-marshal pyforge-marshal-test",),
    )
    assert findings == ()


def test_check_spec_binding_never_classifies_warn():
    """AD-49/AD-31: a binding mismatch must affect the verdict, never a
    warning folded into an otherwise-green result."""
    missing_binding = gate.check_spec_binding(None, ())
    narrowed = gate.check_spec_binding(("x",), ())
    for finding in (*missing_binding, *narrowed):
        assert classify(finding.code) is not Verdict.WARN
        assert classify(finding.code) is not Verdict.CLEAN


# --- Story 2.8: classify_review_tier / resolve_review_cycles (FR-185, ------
# I/O & Edge-Case Matrix's own truth table) -----------------------------------


def test_classify_review_tier_low_risk_and_small_diff_is_low():
    """Marshal Story 139.9 (MARSHL-CAP-310): the classifier reads the plan's ``risk``, which a build before
    BMAD v7.3.0 wrote, in place of the v6 declaration."""
    report = gate.classify_review_tier(risk="low", changed_files=("a.py", "b.py"))
    assert report == {
        "tier": "low",
        "risk": "low",
        "changed_files": ("a.py", "b.py"),
    }


def test_classify_review_tier_low_risk_and_wide_diff_is_standard():
    """A plan that reads low risk on a wide diff is not evidence of low risk --
    the AND-gate's own asymmetry from `classify_doc_only_declaration`'s
    OR-gate."""
    report = gate.classify_review_tier(risk="low", changed_files=tuple(f"f{i}.py" for i in range(10)))
    assert report["tier"] == "standard"


@pytest.mark.parametrize("risk", ["medium", "high", None, "", "LOW ", "unknown"])
def test_classify_review_tier_any_other_risk_and_small_diff_is_standard(risk):
    """An accidental small diff is not auto-tiered down -- the plan must read
    ``risk: low`` too; a medium, high, unset or unknown risk is standard."""
    report = gate.classify_review_tier(risk=risk, changed_files=("a.py",))
    assert report["tier"] == "standard"
    assert report["risk"] == risk


def test_classify_review_tier_high_risk_and_wide_diff_is_standard():
    report = gate.classify_review_tier(risk="high", changed_files=tuple(f"f{i}.py" for i in range(10)))
    assert report["tier"] == "standard"


def test_classify_review_tier_boundary_at_exactly_three_changed_files_is_low():
    """The AND-gate's own `<= 3` boundary: exactly 3 changed files, low
    risk, still tiers `"low"` -- the spec's own `_LOW_RISK_MAX_CHANGED_
    FILES` threshold is inclusive, not exclusive."""
    report = gate.classify_review_tier(risk="low", changed_files=("a.py", "b.py", "c.py"))
    assert report["tier"] == "low"


def test_classify_review_tier_boundary_at_four_changed_files_is_standard():
    """One past the `<= 3` boundary tiers `"standard"` -- guards the exact
    threshold against an off-by-one mutation (e.g. `<= 3` becoming `<= 4`)."""
    report = gate.classify_review_tier(risk="low", changed_files=("a.py", "b.py", "c.py", "d.py"))
    assert report["tier"] == "standard"


def test_classify_review_tier_low_risk_and_empty_diff_is_low():
    """The natural low-risk shape this story's own motivation cites: a
    doc-only-style story with zero changed files, low risk."""
    report = gate.classify_review_tier(risk="low", changed_files=())
    assert report["tier"] == "low"


def test_classify_review_tier_rejects_non_tuple_changed_files():
    """`changed_files` is type-checked exactly like `check_scope`'s own
    identically-shaped parameter (`test_scope.py::
    test_check_scope_rejects_non_tuple_changed_files`)."""
    with pytest.raises(TypeError):
        gate.classify_review_tier(risk="low", changed_files=["a.py"])  # type: ignore[arg-type]


def test_resolve_review_cycles_low_tier_returns_one():
    assert gate.resolve_review_cycles("low", default_max_review_cycles=3) == 1


def test_resolve_review_cycles_standard_tier_returns_default_unchanged():
    """AC3: a higher-risk or unclassified story is never granted a smaller
    allowance than today's flat ceiling."""
    assert gate.resolve_review_cycles("standard", default_max_review_cycles=3) == 3


def test_resolve_review_cycles_floors_at_one_for_both_tiers_against_a_zero_default():
    """AC2's unconditional floor: `default_max_review_cycles <= 0`
    (`core/policy.py::_valid_attempt_count` permits `0`) never yields a
    review-skipping `0` cycle allowance, for either tier."""
    assert gate.resolve_review_cycles("low", default_max_review_cycles=0) == 1
    assert gate.resolve_review_cycles("standard", default_max_review_cycles=0) == 1


def test_resolve_review_cycles_floors_at_one_for_both_tiers_against_a_negative_default():
    assert gate.resolve_review_cycles("low", default_max_review_cycles=-3) == 1
    assert gate.resolve_review_cycles("standard", default_max_review_cycles=-3) == 1


def test_resolve_review_cycles_rejects_out_of_vocabulary_tier():
    """Mirrors `describe_gate_mode`'s own precedent (Story 2.5) for a
    closed-vocabulary input: `ValueError` naming the invalid value, never a
    `Finding`."""
    with pytest.raises(ValueError, match="bogus"):
        gate.resolve_review_cycles("bogus", default_max_review_cycles=3)


# --- Story 22.14: cross-surface rule table ------------------------------------


def test_cross_surface_rules_table_pins_all_three_rules() -> None:
    """Mutation guard: removing a rule from ``CROSS_SURFACE_RULES`` fails here."""
    assert len(gate.CROSS_SURFACE_RULES) == 4
    assert [rule.rule_id for rule in gate.CROSS_SURFACE_RULES] == [
        "platform",
        "bmad-estate",
        "flag-gate",
        "environment-yaml",
    ]


def test_cross_surface_rules_for_changed_files_skill_only() -> None:
    """Story 139.21: a skill's file is named under the real tree, `.agents/skills/` (git names no path below a
    harness folder's link), so a change there fires the estate rule; the old prefix fails this case."""
    changed = ("/".join((".agents", "skills", "pyforge-mason", "0.1.0", "pyforge-mason", "SKILL.md")),)
    rules = gate.cross_surface_rules_for_changed_files(changed)
    assert len(rules) == 1
    assert rules[0].rule_id == "bmad-estate"


def test_cross_surface_rules_for_changed_files_flags_and_platform() -> None:
    changed = ("/".join(("src", "platform", "config", "flags.json")), "src/platform/host/urls.py")
    rules = gate.cross_surface_rules_for_changed_files(changed)
    assert [rule.rule_id for rule in rules] == ["platform", "flag-gate"]


_ATLAS_TICKETS = (planning_store.initiative_dir(Path(), "atlas") / "tickets" / "epic-x" / "tickets").as_posix()


@pytest.mark.parametrize(
    "path",
    [f"{_ATLAS_TICKETS}/story-the-x-plan.md", f"{_ATLAS_TICKETS}/story-the-x.md", f"{_ATLAS_TICKETS}/bug-the-y.md"],
    ids=["plan", "story-file", "bug-file"],
)
def test_cross_surface_rules_for_changed_files_a_ticket_plan_or_story_file(path: str) -> None:
    """Steward Story 165.9: the flag gate judges the ticket tree's plans and story files (doctor Story 83.6), so a
    changed one runs it; a v6 story spec, which it no longer reads, does not."""
    rules = gate.cross_surface_rules_for_changed_files((path,))
    assert [rule.rule_id for rule in rules] == ["flag-gate"]


def test_cross_surface_rules_for_changed_files_a_breakdown_or_a_v6_spec_runs_no_flag_gate() -> None:
    changed = (
        f"{_ATLAS_TICKETS}/tickets.toml",
        "/".join(("_bmad-output", "projects", "pyforge-atlas", "planning-artifacts", "specs", "spec-25-2-x.md")),
    )
    assert gate.cross_surface_rules_for_changed_files(changed) == ()


def test_text_renders_the_spec_binding_fields():
    from pyforge.marshal.cli.gate import _render_text

    text = _render_text(
        {
            "slug": "acme",
            "root": "/tmp/acme",
            "policy_source": None,
            "scope": "policy-seed-only",
            "scope_note": "mid-run freezes not visible",
            "spec_binding": {
                "story": "2.3",
                "violations": 0,
                "has_binding": True,
                "declared_commands": ["pytest -q"],
            },
        },
        (),
    )
    assert "has_binding: True" in text
    assert "pytest -q" in text


def test_text_renders_the_sections_that_were_read_and_each_row_of_a_proof_table():
    """Marshal Story 142.4 (MARSHL-REQ-270)."""
    from pyforge.marshal.cli.gate import _render_text

    text = _render_text(
        {
            "slug": "acme",
            "root": "/tmp/acme",
            "policy_source": None,
            "scope": "policy-seed-only",
            "scope_note": "mid-run freezes not visible",
            "spec_binding": {
                "story": "2.3",
                "violations": 0,
                "has_binding": True,
                "sections": ["## Verification", "## Verification & AC Proof"],
                "declared_commands": ["make check"],
                "proof_rows": [
                    {"id": "REQ-1", "command": "pytest -q", "verified": True},
                    {"id": "REQ-2", "command": "-", "verified": False},
                ],
            },
        },
        (),
    )
    lines = text.splitlines()
    assert "  sections: ## Verification, ## Verification & AC Proof" in lines
    assert "  REQ-1: pytest -q" in lines
    assert "  REQ-2: - (NOT VERIFIED)" in lines
