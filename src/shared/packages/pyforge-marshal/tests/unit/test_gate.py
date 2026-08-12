"""Unit tests for ``pyforge.marshal.core.gate`` (Story 2.1, AD-4/AD-7) --
the pure per-command classification core, driven entirely by SYNTHETIC
``ProcessResult`` values (no real subprocess -- that lives in
``test_process_posix.py`` and the real end-to-end
``tests/unit/test_cli.py::gate evaluate`` cases).
"""

from __future__ import annotations

import pytest

from pyforge.marshal.core import findings, gate, policy, verdict
from pyforge.marshal.core.findings import UnregisteredFindingCodeError
from pyforge.marshal.core.model import Finding, Severity, Verdict
from pyforge.marshal.core.verdict import classify
from pyforge.marshal.ports.process import ProcessResult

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
        gate.classify_outcome(
            "cmd", None, failure_code="MRS-GATE-004", failure_reason="reason"
        )


def test_classify_outcome_rejects_an_unregistered_failure_code():
    """`classify()` raises for a code that is in no registry, so the same
    guard closes the unregistered-code hole too -- failing at the caller
    rather than downstream in `compute_verdict`."""
    with pytest.raises(UnregisteredFindingCodeError):
        gate.classify_outcome(
            "cmd", None, failure_code="MRS-NOPE-999", failure_reason="reason"
        )


def test_classify_outcome_still_accepts_the_two_documented_launch_failures():
    """The guard must not narrow the real contract: both codes `cli/gate.py`
    actually passes still classify normally."""
    for code in ("MRS-GATE-002", "MRS-GATE-003"):
        report, finding = gate.classify_outcome(
            "cmd", None, failure_code=code, failure_reason="reason"
        )
        assert report["resolvable"] is False
        assert finding is not None
        assert finding.code == code


# --- classify_doc_only_declaration (Story 2.4, I/O matrix truth table) -------


def test_classify_doc_only_declaration_declared_and_no_changes_passes():
    """Doc-only declared, no worktree changes: the exemption this function
    exists for -- passes with no finding."""
    report, finding = gate.classify_doc_only_declaration(
        declared_doc_only=True, has_uncommitted_changes=False
    )
    assert finding is None
    assert report == {"declared_doc_only": True, "has_uncommitted_changes": False}


def test_classify_doc_only_declaration_declared_and_has_changes_passes():
    """Doc-only declared, worktree HAS changes: nothing to suppress -- still
    passes with no finding."""
    report, finding = gate.classify_doc_only_declaration(
        declared_doc_only=True, has_uncommitted_changes=True
    )
    assert finding is None
    assert report == {"declared_doc_only": True, "has_uncommitted_changes": True}


def test_classify_doc_only_declaration_undeclared_and_no_changes_fails_mrs_gate_006():
    """NOT declared doc-only, no worktree changes: the one combination
    indistinguishable from a story that silently failed to do its work --
    the only failing branch, reporting the new MRS-GATE-006 finding."""
    report, finding = gate.classify_doc_only_declaration(
        declared_doc_only=False, has_uncommitted_changes=False
    )
    assert report == {"declared_doc_only": False, "has_uncommitted_changes": False}
    assert finding is not None
    assert finding.code == "MRS-GATE-006"
    assert finding.severity is Severity.ERROR
    assert "doc-only" in finding.message
    assert classify(finding.code) is Verdict.GATE_FAILED


def test_classify_doc_only_declaration_undeclared_and_has_changes_passes():
    """NOT declared doc-only, worktree HAS changes: an ordinary story --
    nothing to flag, passes with no finding."""
    report, finding = gate.classify_doc_only_declaration(
        declared_doc_only=False, has_uncommitted_changes=True
    )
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
    monkeypatch.setattr(
        findings, "REGISTERED_CODES", frozenset({synthetic_code})
    )
    monkeypatch.setattr(
        verdict, "_CLASSIFY_TABLE", {synthetic_code: Verdict.SCOPE_VIOLATION}
    )

    _, doc_only_finding = gate.classify_doc_only_declaration(
        declared_doc_only=True, has_uncommitted_changes=False
    )
    assert doc_only_finding is None

    scope_violation_finding = Finding(
        code=synthetic_code, severity=Severity.ERROR, message="frozen surface touched"
    )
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

    _, doc_only_finding = gate.classify_doc_only_declaration(
        declared_doc_only=False, has_uncommitted_changes=False
    )
    assert doc_only_finding is not None
    assert doc_only_finding.code == "MRS-GATE-006"

    scope_violation_finding = Finding(
        code=synthetic_code, severity=Severity.ERROR, message="frozen surface touched"
    )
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


# --- Story 2.8: classify_review_tier (I/O matrix truth table) ---------------


def test_classify_review_tier_declared_and_small_diff_is_low():
    """Declared low-risk, small diff (2 files, under the 3-file ceiling):
    the AND-gate's only "low" combination -- both signals agree."""
    report = gate.classify_review_tier(
        declared_low_risk=True, changed_files=("a.py", "b.py")
    )
    assert report == {
        "declared_low_risk": True,
        "changed_file_count": 2,
        "tier": "low",
    }


def test_classify_review_tier_declared_and_wide_diff_is_standard():
    """Declared low-risk, wide diff (10 files): a self-report alone is not
    enough -- declaration with no diff-shape evidence does not earn 'low'."""
    report = gate.classify_review_tier(
        declared_low_risk=True, changed_files=tuple(f"f{i}.py" for i in range(10))
    )
    assert report == {
        "declared_low_risk": True,
        "changed_file_count": 10,
        "tier": "standard",
    }


def test_classify_review_tier_undeclared_and_small_diff_is_standard():
    """Undeclared, small diff (1 file): an accidentally small diff is not
    auto-tiered down -- it was never declared intentional."""
    report = gate.classify_review_tier(
        declared_low_risk=False, changed_files=("only.py",)
    )
    assert report == {
        "declared_low_risk": False,
        "changed_file_count": 1,
        "tier": "standard",
    }


def test_classify_review_tier_undeclared_and_wide_diff_is_standard():
    """Undeclared, wide diff (10 files): neither signal supports 'low'."""
    report = gate.classify_review_tier(
        declared_low_risk=False, changed_files=tuple(f"f{i}.py" for i in range(10))
    )
    assert report == {
        "declared_low_risk": False,
        "changed_file_count": 10,
        "tier": "standard",
    }


def test_classify_review_tier_exactly_at_the_file_ceiling_is_low():
    """Boundary: exactly 3 changed files (the ceiling itself, `<=` not `<`)
    with a declaration still classifies 'low'."""
    report = gate.classify_review_tier(
        declared_low_risk=True, changed_files=("a.py", "b.py", "c.py")
    )
    assert report["tier"] == "low"


def test_classify_review_tier_one_file_over_the_ceiling_is_standard():
    """Boundary: 4 changed files (one past the ceiling) with a declaration
    tips over to 'standard'."""
    report = gate.classify_review_tier(
        declared_low_risk=True, changed_files=("a.py", "b.py", "c.py", "d.py")
    )
    assert report["tier"] == "standard"


def test_classify_review_tier_rejects_a_non_tuple_changed_files():
    """Mirrors `check_scope`'s own identical type guard for its
    `changed_files` parameter."""
    with pytest.raises(TypeError):
        gate.classify_review_tier(declared_low_risk=True, changed_files=["a.py"])


def test_classify_review_tier_rejects_a_non_str_item_in_changed_files():
    with pytest.raises(TypeError):
        gate.classify_review_tier(declared_low_risk=True, changed_files=("a.py", 1))


# --- Story 2.8: resolve_review_cycles (I/O matrix truth table) --------------


def test_resolve_review_cycles_low_tier_is_capped_at_one():
    assert gate.resolve_review_cycles("low", default_max_review_cycles=3) == 1


def test_resolve_review_cycles_standard_tier_is_unchanged():
    """AC3: a higher-risk or unclassified story is never granted a smaller
    allowance than today's flat ceiling -- 'standard' passes the caller's
    own value through unchanged."""
    assert gate.resolve_review_cycles("standard", default_max_review_cycles=3) == 3


def test_resolve_review_cycles_floor_property_holds_for_zero_on_both_tiers():
    """AC2's unconditional floor: the independent reviewer is never
    skipped, even against a pathological default of 0."""
    assert gate.resolve_review_cycles("low", default_max_review_cycles=0) >= 1
    assert gate.resolve_review_cycles("standard", default_max_review_cycles=0) >= 1


def test_resolve_review_cycles_floor_property_holds_for_a_negative_default_on_both_tiers():
    assert gate.resolve_review_cycles("low", default_max_review_cycles=-5) >= 1
    assert gate.resolve_review_cycles("standard", default_max_review_cycles=-5) >= 1


def test_resolve_review_cycles_rejects_out_of_vocabulary_tier():
    """Mirrors `test_describe_gate_mode_rejects_out_of_vocabulary_mode`'s
    exact style: `ValueError` naming the invalid value, never a `Finding`."""
    with pytest.raises(ValueError, match="bogus"):
        gate.resolve_review_cycles("bogus", default_max_review_cycles=3)
