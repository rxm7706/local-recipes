"""Dispatch independent verification (Story 22.3, CAP-3), read against the repository.

Story 116.1 (MARSHL-CAP-305): the one ``test_dispatch_verification.py`` test that reads the tracked
tree moved here, marked ``live_tree``; it fails, never skips, when the story specs it reads are absent.

Story 116.2 (MARSHL-CAP-305): every test that hands this checkout's root to the verification
(``evaluate_dispatch_verification`` and its gates load the root's ``scripts/commit_msg_hook.py``, its flags file and
harness-profile overlays) moved here too, with the pinned command literals and the fake processes only they use.
The root is found when a test runs, never at import. Every other dispatch-verification test stays in
``test_dispatch_verification.py``, which keeps the fakes both files use.
"""

from __future__ import annotations

import subprocess
import sys
import tomllib
from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.core.process import ProcessResult
from test_dispatch_verification import (
    _DEFAULT_CROSS_STATION_META,
    DOCTOR_CROSS_STATION_META,
    MARSHAL_COVERAGE_GATE,
    STEWARD_CROSS_STATION_META,
    FakeVcs,
    _CommittingFakeVcs,
    _fake_git_log_empty,
    _IntakeScriptProcess,
)

from pyforge.marshal.adapters.harness_bmadloop import _SURFACE_RECONCILE_COMMAND
from pyforge.marshal.core import gate, policy, spec_binding
from pyforge.marshal.core.dispatch_verification import (
    COMMIT_ATTRIBUTION_GATE_CODE,
    PRE_EXISTING_GATE_CODE,
    DispatchVerificationInput,
    DispatchVerificationVerdict,
    judge_dispatch_verification,
    primary_gate_failure,
    would_land_on_self_report_only,
)
from pyforge.marshal.core.identity import normalize
from pyforge.marshal.dispatch_verify import (
    _CROSS_STATION_META_TESTS,
    PRE_VERIFICATION_DEFERRED_WORK_INTAKE_CODE,
    _verify_commands_with_surface_guard,
    check_branch_commit_attribution,
    evaluate_dispatch_verification,
)

pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    # tests/unit -> tests -> pyforge-marshal -> packages -> shared -> src -> this checkout's root, found when a
    # test runs (it was the nearest ancestor holding scripts/commit_msg_hook.py, which is the same directory)
    return Path(__file__).resolve().parents[6]


def test_every_tracked_story_spec_binds_the_same_with_lint_types_widened() -> None:
    """Story 79.2, AC4, against the live tree: for every tracked story spec
    of every station, widening the policy's commands with the derived
    ``lint-types`` lane adds no ``MRS-GATE-010``/``MRS-GATE-011`` finding the
    pre-79.2 widening (station commands + the S-13.7 guard) did not already
    report -- ``gate.check_spec_binding`` is one-directional.

    Story 83.2: extends to include the new whole-tree check commands.

    Green-fix g7 (BMAD v7 move): a story spec is now the build's plan,
    ``<initiative folder>/tickets/**/*-plan.md``, and the station's policy sits
    in the initiative folder (the v6 ``projects/*/planning-artifacts/specs/``
    folders are gone). The rule it guards is the same."""
    repo_root = Path(__file__).resolve().parents[6]
    plans: list[tuple[str, Path, Path]] = []
    for station in planning_store.initiatives():
        initiative = repo_root / planning_store.initiative_dir(Path(), station)
        plans += [(f"pyforge-{station}", initiative, path) for path in sorted(initiative.glob("tickets/**/*-plan.md"))]
    assert plans, f"no tracked story plans in this checkout: {repo_root}"
    effective_by_slug: dict[str, policy.EffectivePolicy] = {}
    checked = 0
    for slug, initiative, spec_path in plans:
        if slug not in effective_by_slug:
            policy_path = initiative / "marshal-policy.toml"
            project = tomllib.loads(policy_path.read_text(encoding="utf-8")) if policy_path.is_file() else {}
            effective_by_slug[slug], _ = policy.compose(project_slug=slug, project=dict(project), flags={})
        effective = effective_by_slug[slug]
        declared = spec_binding.parse_success_signal(spec_path.read_text(encoding="utf-8"))
        before = (*effective.verify_commands.value, _SURFACE_RECONCILE_COMMAND)
        widened = _verify_commands_with_surface_guard(effective)
        assert LINT_TYPES in widened
        assert PYFORGE_CORE_TEST in widened
        assert DEFERRED_WORK_CHECK in widened
        before_messages = {f.message for f in gate.check_spec_binding(declared, before)}
        after_messages = {f.message for f in gate.check_spec_binding(declared, widened)}
        assert after_messages <= before_messages, (spec_path.name, after_messages - before_messages)
        checked += 1
    assert checked == len(plans)


# Story 79.2 (spec-79-2): the derived hygiene lane, pinned as a literal (not
# imported from `dispatch_verify`) so deleting or renaming the derivation fails
# these tests rather than silently updating them.
LINT_TYPES = "pixi run --frozen -e pyforge-guild lint-types"


# Story 83.2 (spec-83-2): the derived whole-tree check commands, pinned as
# literals so deleting or renaming the derivation fails these tests.
PYFORGE_CORE_TEST = "pixi run --frozen -e pyforge-core pyforge-core-test"


DEFERRED_WORK_CHECK = "pixi run --frozen -e pyforge-guild deferred-work-check"


def _expected_derived_commands(
    *station_commands: str,
    coverage_gates: tuple[str, ...] = (MARSHAL_COVERAGE_GATE,),
    cross_station_meta: tuple[str, ...] = _DEFAULT_CROSS_STATION_META,
) -> list[str]:
    return [
        *station_commands,
        _SURFACE_RECONCILE_COMMAND,
        LINT_TYPES,
        PYFORGE_CORE_TEST,
        DEFERRED_WORK_CHECK,
        *coverage_gates,
        *cross_station_meta,
    ]


class FakeProcess:
    def run(self, tokens, *, cwd: Path):
        git_log = _fake_git_log_empty(list(tokens))
        if git_log is not None:
            return git_log
        if tokens and tokens[0] == "false":
            return ProcessResult(returncode=1, stdout="", stderr="fail")
        return ProcessResult(returncode=0, stdout="ok", stderr="")


def test_evaluate_dispatch_verification_runs_gates_not_self_report(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["false", "true"]},
        flags={},
    )
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(),
    )
    inp = DispatchVerificationInput(findings=envelope.findings)
    assert judge_dispatch_verification(inp) == DispatchVerificationVerdict.REFUSED
    assert any(f.code == "MRS-GATE-001" for f in envelope.findings)
    # Story 28.14, CAP-16: zero declared epic_surfaces for epic 22, and the
    # changed file sits under pyforge-marshal's OWN package tree -- the
    # auto-derived default must suppress MRS-GATE-007 here, not just for
    # cli/gate.py's own copy of this fallback.
    assert not any(f.code == "MRS-GATE-007" for f in envelope.findings)
    assert would_land_on_self_report_only(
        DispatchVerificationInput(findings=envelope.findings, harness_self_report_shipped=True)
    )


def test_evaluate_dispatch_verification_appends_surface_guard_after_declared_commands(
    tmp_path: Path,
) -> None:
    """Story 53.1 (spec-53-1, CAP-261a): a dispatch session's own declared
    ``verify_commands`` run first, then the S-13.7 guard -- the SAME order
    ``harness_bmadloop.render_policy_toml`` appends it in for a loop home,
    via the SAME constant (``_SURFACE_RECONCILE_COMMAND``)."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(),
    )
    reports = envelope.data["commands"]
    assert [report["command"] for report in reports] == _expected_derived_commands("true")


class FakeProcessGuardFails:
    """Every command succeeds EXCEPT the S-13.7 guard itself -- isolates a
    guard failure from the station's own declared commands, which the
    existing ``FakeProcess`` (fails on ``false``) cannot express since the
    guard is a fixed ``python ...`` invocation, never a station's choice."""

    def run(self, tokens, *, cwd: Path):
        git_log = _fake_git_log_empty(list(tokens))
        if git_log is not None:
            return git_log
        if (
            len(tokens) >= 2
            and tokens[0] == sys.executable
            and tokens[1] == "/".join(("scripts", "spec_surface_reconcile.py"))
        ):
            return ProcessResult(returncode=1, stdout="", stderr="found drift")
        return ProcessResult(returncode=0, stdout="ok", stderr="")


def test_evaluate_dispatch_verification_surface_guard_failure_refuses(
    tmp_path: Path,
) -> None:
    """Story 53.1: a session that lands green on its own declared commands
    but leaves the S-13.7 guard's findings unaddressed is REFUSED exactly
    like a failure in any other verify command -- the guard is not merely
    advisory."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcessGuardFails(),
        vcs=FakeVcs(),
    )
    inp = DispatchVerificationInput(findings=envelope.findings)
    assert judge_dispatch_verification(inp) == DispatchVerificationVerdict.REFUSED
    guard_findings = [
        f for f in envelope.findings if f.code == "MRS-GATE-001" and _SURFACE_RECONCILE_COMMAND in f.message
    ]
    assert guard_findings, envelope.findings


def test_evaluate_dispatch_verification_spec_binding_stays_clean_with_derived_guard(
    tmp_path: Path,
) -> None:
    """Story 53.1, Edge-Case Matrix row 4: a tracked spec's own
    ``## Verification`` declares only the station's own commands -- it never
    names the S-13.7 guard, and the end-to-end ``spec_binding`` result must
    stay clean anyway, not just the isolated ``core/gate.py`` unit
    (``test_gate.py::test_check_spec_binding_derived_surface_guard_stays_implicit``
    covers that unit; this proves the wiring through
    ``evaluate_dispatch_verification`` too)."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["false", "true"]},
        flags={},
    )
    spec_text = "## Verification\n\n**Commands:**\n- `false` -- expected: exit 0\n- `true` -- expected: exit 0\n"
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=spec_text,
        process=FakeProcess(),
        vcs=FakeVcs(),
    )
    assert envelope.data["spec_binding"]["violations"] == 0


def test_evaluate_dispatch_verification_dedupes_an_already_declared_guard(
    tmp_path: Path,
) -> None:
    """Story 53.1: an operator who already (wrongly -- see the guard
    constant's own "derive, don't declare" docstring) declared the guard in
    a station's ``verify_commands`` must not see it run, or bind, twice."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true", _SURFACE_RECONCILE_COMMAND]},
        flags={},
    )
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(),
    )
    reports = envelope.data["commands"]
    assert [report["command"] for report in reports] == _expected_derived_commands("true")


def test_evaluate_dispatch_verification_dedupes_a_guard_declared_with_different_spacing(
    tmp_path: Path,
) -> None:
    """Story 53.1 review finding: the dedup collapses whitespace the same
    way ``gate.check_spec_binding`` does, so a station that declared the
    guard with different internal spacing still runs it exactly once,
    matching ``check_spec_binding``'s own normalization instead of an exact
    string comparison that would miss this case."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    respaced_guard = _SURFACE_RECONCILE_COMMAND.replace(" ", "  ", 1)
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true", respaced_guard]},
        flags={},
    )
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(),
    )
    reports = envelope.data["commands"]
    assert [report["command"] for report in reports] == _expected_derived_commands("true")


_STORY_22_3 = "22-3-verification-is-the-product-no-landing-on-a-self-report"


class FakeProcessLintFails:
    """Every command succeeds EXCEPT ``lint-types`` -- isolates a lint failure
    from the station's own commands and the S-13.7 guard. ``output`` is the
    lane's captured stdout; the default carries no file path at all."""

    def __init__(self, output: str = "") -> None:
        self._output = output

    def run(self, tokens, *, cwd: Path):
        git_log = _fake_git_log_empty(list(tokens))
        if git_log is not None:
            return git_log
        if tokens and tokens[-1] == "lint-types":
            return ProcessResult(returncode=1, stdout=self._output, stderr="")
        return ProcessResult(returncode=0, stdout="ok", stderr="")


class FakeProcessCoreTestFails:
    """Every command succeeds EXCEPT ``pyforge-core-test`` -- isolates a
    core test failure from other commands."""

    def run(self, tokens, *, cwd: Path):
        git_log = _fake_git_log_empty(list(tokens))
        if git_log is not None:
            return git_log
        if tokens and tokens[-1] == "pyforge-core-test":
            return ProcessResult(returncode=1, stdout="", stderr="core test failed")
        return ProcessResult(returncode=0, stdout="ok", stderr="")


class FakeProcessDeferredWorkFails:
    """Every command succeeds EXCEPT ``deferred-work-check`` -- isolates a
    deferred work check failure from other commands."""

    def run(self, tokens, *, cwd: Path):
        git_log = _fake_git_log_empty(list(tokens))
        if git_log is not None:
            return git_log
        if tokens and tokens[-1] == "deferred-work-check":
            return ProcessResult(returncode=1, stdout="", stderr="found uncited verified lines")
        return ProcessResult(returncode=0, stdout="ok", stderr="")


def _verify_with(
    tmp_path: Path,
    *,
    verify_commands: list[str],
    process,
    spec_text: str | None = None,
    slug: str = "pyforge-marshal",
    vcs: FakeVcs | None = None,
):
    worktree = tmp_path / "wt"
    worktree.mkdir(parents=True, exist_ok=True)
    effective, _ = policy.compose(
        project_slug=slug,
        project={"verify_commands": verify_commands},
        flags={},
    )
    return evaluate_dispatch_verification(
        project_slug=slug,
        story_key=normalize(_STORY_22_3),
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=spec_text,
        process=process,
        vcs=vcs or FakeVcs(),
    )


def test_evaluate_dispatch_verification_runs_lint_types_once_after_the_station_commands(
    tmp_path: Path,
) -> None:
    """Story 79.2, AC1: whatever a station's own ``verify_commands`` say, the
    hygiene lane runs exactly once, after them."""
    envelope = _verify_with(tmp_path, verify_commands=["true", "echo ok"], process=FakeProcess())
    commands = [report["command"] for report in envelope.data["commands"]]
    assert commands == _expected_derived_commands("true", "echo ok")
    assert commands.count(LINT_TYPES) == 1
    assert envelope.findings == ()


def test_evaluate_dispatch_verification_lint_types_runs_for_a_station_with_no_commands(
    tmp_path: Path,
) -> None:
    """Story 79.2, AC1: a bare ``verify_commands = []`` station is gated on
    ``lint-types`` too -- it is derived, never read from the station's list."""
    envelope = _verify_with(tmp_path, verify_commands=[], process=FakeProcess())
    assert [report["command"] for report in envelope.data["commands"]] == _expected_derived_commands()


def test_evaluate_dispatch_verification_lint_types_failure_refuses_naming_the_lane(
    tmp_path: Path,
) -> None:
    """Story 79.2, AC2 / Edge-Case Matrix row 2: a change that is green on the
    station's own commands and the guard but red on ``lint-types`` is REFUSED,
    and the finding names ``lint-types`` (an ordinary MRS-GATE-001)."""
    envelope = _verify_with(tmp_path, verify_commands=["true"], process=FakeProcessLintFails())
    inp = DispatchVerificationInput(findings=envelope.findings)
    assert judge_dispatch_verification(inp) == DispatchVerificationVerdict.REFUSED
    lint_findings = [f for f in envelope.findings if f.code == "MRS-GATE-001" and "lint-types" in f.message]
    assert len(lint_findings) == 1, envelope.findings
    assert LINT_TYPES in lint_findings[0].message
    assert primary_gate_failure(envelope.findings) is not None


# The three real `lint-types` output shapes. `scripts/lint_types.py` runs ruff/mypy
# with cwd = the package dir, so every path is PACKAGE-relative -- it can never equal
# the story's repo-relative changed file below.
_SCRIBE_CHANGED = ("/".join(("src", "shared", "packages", "pyforge-scribe", "src", "pyforge", "scribe", "catalog.py")),)


_LINT_OUTPUTS = {
    "ruff-format": "Would reformat: src/pyforge/scribe/catalog.py\n1 file would be reformatted\n",
    "ruff-check": "src/pyforge/scribe/catalog.py:12:5: E501 Line too long (121 > 120)\nFound 1 error.\n",
    "mypy": "src/pyforge/scribe/catalog.py:12: error: Incompatible types in assignment  [assignment]\n",
}


@pytest.mark.parametrize("output", _LINT_OUTPUTS.values(), ids=_LINT_OUTPUTS.keys())
def test_evaluate_dispatch_verification_lint_types_red_on_the_story_own_file_is_never_pre_existing(
    tmp_path: Path, output: str
) -> None:
    """Story 79.2, AC2 (review finding): a lint-types red whose output names the
    story's OWN changed file -- as a package-relative path -- must refuse as
    MRS-GATE-001 and never be downgraded to MRS-GATE-014 by the 28.22
    pre-existing reclassifier, which cannot match package-relative paths against
    repo-relative changed files and would call every lint failure "outside the
    story's blast radius" (verdict ``verified``)."""
    envelope = _verify_with(
        tmp_path,
        slug="pyforge-scribe",
        verify_commands=["true"],
        process=FakeProcessLintFails(output),
        vcs=FakeVcs(changed=_SCRIBE_CHANGED),
    )
    assert judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings)) == (
        DispatchVerificationVerdict.REFUSED
    )
    lint_findings = [f for f in envelope.findings if f.code == "MRS-GATE-001" and "lint-types" in f.message]
    assert len(lint_findings) == 1, envelope.findings
    assert not any(f.code == PRE_EXISTING_GATE_CODE for f in envelope.findings), envelope.findings


def test_evaluate_dispatch_verification_core_test_red_on_the_story_own_file_is_never_pre_existing(
    tmp_path: Path,
) -> None:
    """Story 83.2, reclassification test: a pyforge-core-test failure must refuse as
    MRS-GATE-001 and never be downgraded to MRS-GATE-014 by the pre-existing reclassifier."""
    envelope = _verify_with(
        tmp_path,
        slug="pyforge-scribe",
        verify_commands=["true"],
        process=FakeProcessCoreTestFails(),
        vcs=FakeVcs(changed=_SCRIBE_CHANGED),
    )
    assert judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings)) == (
        DispatchVerificationVerdict.REFUSED
    )
    core_findings = [f for f in envelope.findings if f.code == "MRS-GATE-001" and "pyforge-core-test" in f.message]
    assert len(core_findings) == 1, envelope.findings
    assert not any(f.code == PRE_EXISTING_GATE_CODE for f in envelope.findings), envelope.findings


def test_evaluate_dispatch_verification_deferred_work_red_on_the_story_own_file_is_never_pre_existing(
    tmp_path: Path,
) -> None:
    """Story 83.2, reclassification test: a deferred-work-check failure must refuse as
    MRS-GATE-001 and never be downgraded to MRS-GATE-014 by the pre-existing reclassifier."""
    envelope = _verify_with(
        tmp_path,
        slug="pyforge-scribe",
        verify_commands=["true"],
        process=FakeProcessDeferredWorkFails(),
        vcs=FakeVcs(changed=_SCRIBE_CHANGED),
    )
    assert judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings)) == (
        DispatchVerificationVerdict.REFUSED
    )
    deferred_findings = [
        f for f in envelope.findings if f.code == "MRS-GATE-001" and "deferred-work-check" in f.message
    ]
    assert len(deferred_findings) == 1, envelope.findings
    assert not any(f.code == PRE_EXISTING_GATE_CODE for f in envelope.findings), envelope.findings


def test_evaluate_dispatch_verification_surface_guard_red_on_the_story_own_file_is_never_pre_existing(
    tmp_path: Path,
) -> None:
    """Story 83.2, reclassification test: a surface reconcile (S-13.7 guard) failure must
    refuse as MRS-GATE-001 and never be downgraded to MRS-GATE-014 by the pre-existing
    reclassifier -- the guard reads the whole tree and its failures must refuse."""
    envelope = _verify_with(
        tmp_path,
        slug="pyforge-scribe",
        verify_commands=["true"],
        process=FakeProcessGuardFails(),
        vcs=FakeVcs(changed=_SCRIBE_CHANGED),
    )
    assert judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings)) == (
        DispatchVerificationVerdict.REFUSED
    )
    guard_findings = [
        f for f in envelope.findings if f.code == "MRS-GATE-001" and "spec_surface_reconcile" in f.message
    ]
    assert len(guard_findings) == 1, envelope.findings
    assert not any(f.code == PRE_EXISTING_GATE_CODE for f in envelope.findings), envelope.findings


def test_evaluate_dispatch_verification_lint_types_green_is_not_a_finding(tmp_path: Path) -> None:
    """Story 79.2, Edge-Case Matrix row 1: a clean change verifies."""
    envelope = _verify_with(tmp_path, verify_commands=["true"], process=FakeProcess())
    assert judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings)) == (
        DispatchVerificationVerdict.VERIFIED
    )


def test_evaluate_dispatch_verification_dedupes_an_already_declared_lint_types(
    tmp_path: Path,
) -> None:
    """Story 79.2, AC3 / Edge-Case Matrix row 3: a station that already lists
    ``lint-types`` still runs it once -- moved after its own commands, never
    twice."""
    envelope = _verify_with(tmp_path, verify_commands=[LINT_TYPES, "true"], process=FakeProcess())
    commands = [report["command"] for report in envelope.data["commands"]]
    assert commands == _expected_derived_commands("true")


def test_evaluate_dispatch_verification_dedupes_a_lint_types_declared_with_different_spacing(
    tmp_path: Path,
) -> None:
    """Story 79.2, AC3: the dedupe collapses whitespace the way the surface
    guard's does (and ``gate.check_spec_binding`` does)."""
    respaced = LINT_TYPES.replace(" ", "  ", 1)
    envelope = _verify_with(tmp_path, verify_commands=["true", respaced], process=FakeProcess())
    commands = [report["command"] for report in envelope.data["commands"]]
    assert commands == _expected_derived_commands("true")


def test_evaluate_dispatch_verification_a_declared_lint_types_failure_still_refuses_once(
    tmp_path: Path,
) -> None:
    """Story 79.2, AC3 + AC2: the de-duplicated lane still refuses, with ONE
    finding, not one per spelling."""
    envelope = _verify_with(tmp_path, verify_commands=["true", LINT_TYPES], process=FakeProcessLintFails())
    lint_findings = [f for f in envelope.findings if f.code == "MRS-GATE-001" and "lint-types" in f.message]
    assert len(lint_findings) == 1, envelope.findings


def test_evaluate_dispatch_verification_spec_binding_unchanged_by_the_derived_lint_types(
    tmp_path: Path,
) -> None:
    """Story 79.2, AC4 / Edge-Case Matrix row 4: a spec that names only the
    station's own commands binds clean with ``lint-types`` widened in (an
    undeclared extra is never a finding), and a spec that DOES declare
    ``lint-types`` binds clean too. A genuinely removed command still reds."""
    station = ["false", "true"]
    own_only = "## Verification\n\n**Commands:**\n- `false` -- expected: exit 0\n- `true` -- expected: exit 0\n"
    with_lint = own_only + f"- `{LINT_TYPES}` -- expected: exit 0\n"
    removed = own_only + "- `echo gone` -- expected: exit 0\n"
    clean_own = _verify_with(tmp_path / "a", verify_commands=station, process=FakeProcess(), spec_text=own_only)
    clean_lint = _verify_with(tmp_path / "b", verify_commands=station, process=FakeProcess(), spec_text=with_lint)
    reds = _verify_with(tmp_path / "c", verify_commands=station, process=FakeProcess(), spec_text=removed)
    assert clean_own.data["spec_binding"]["violations"] == 0
    assert clean_lint.data["spec_binding"]["violations"] == 0
    assert reds.data["spec_binding"]["violations"] == 1
    assert not any(f.code == "MRS-GATE-011" for f in clean_own.findings + clean_lint.findings)


def test_evaluate_dispatch_verification_core_test_failure_refuses_naming_the_command(
    tmp_path: Path,
) -> None:
    """Story 83.2, AC1: a change that is green on the station's own commands
    but red on ``pyforge-core-test`` is REFUSED, and the finding names the
    command (an ordinary MRS-GATE-001)."""
    envelope = _verify_with(tmp_path, verify_commands=["true"], process=FakeProcessCoreTestFails())
    inp = DispatchVerificationInput(findings=envelope.findings)
    assert judge_dispatch_verification(inp) == DispatchVerificationVerdict.REFUSED
    core_findings = [f for f in envelope.findings if f.code == "MRS-GATE-001" and "pyforge-core-test" in f.message]
    assert len(core_findings) == 1, envelope.findings
    assert PYFORGE_CORE_TEST in core_findings[0].message
    assert primary_gate_failure(envelope.findings) is not None


def test_evaluate_dispatch_verification_deferred_work_failure_refuses_naming_the_command(
    tmp_path: Path,
) -> None:
    """Story 83.2, AC2: a change that is green on the station's own commands
    but red on ``deferred-work-check`` is REFUSED, and the finding names the
    command (an ordinary MRS-GATE-001)."""
    envelope = _verify_with(tmp_path, verify_commands=["true"], process=FakeProcessDeferredWorkFails())
    inp = DispatchVerificationInput(findings=envelope.findings)
    assert judge_dispatch_verification(inp) == DispatchVerificationVerdict.REFUSED
    deferred_findings = [
        f for f in envelope.findings if f.code == "MRS-GATE-001" and "deferred-work-check" in f.message
    ]
    assert len(deferred_findings) == 1, envelope.findings
    assert DEFERRED_WORK_CHECK in deferred_findings[0].message
    assert primary_gate_failure(envelope.findings) is not None


def test_evaluate_dispatch_verification_dedupes_already_declared_whole_tree_commands(
    tmp_path: Path,
) -> None:
    """Story 83.2: stations that already declare the whole-tree commands
    still run them once, de-duplicated like the other derived commands."""
    envelope = _verify_with(
        tmp_path, verify_commands=["true", PYFORGE_CORE_TEST, DEFERRED_WORK_CHECK], process=FakeProcess()
    )
    commands = [report["command"] for report in envelope.data["commands"]]
    assert commands == _expected_derived_commands("true")
    assert commands.count(PYFORGE_CORE_TEST) == 1
    assert commands.count(DEFERRED_WORK_CHECK) == 1


class FakeProcessCoverageGateFails:
    """Every command succeeds except a station ``*-coverage-gate`` task."""

    def __init__(self, *, stderr: str | None = None) -> None:
        self._stderr = stderr or ("src/shared/packages/pyforge-doctor/src/pyforge/doctor/unrelated.py below 80% floor")

    def run(self, tokens, *, cwd: Path):
        git_log = _fake_git_log_empty(list(tokens))
        if git_log is not None:
            return git_log
        if tokens and tokens[-1].endswith("-coverage-gate"):
            return ProcessResult(returncode=1, stdout="", stderr=self._stderr)
        return ProcessResult(returncode=0, stdout="ok", stderr="")


def test_evaluate_dispatch_verification_runs_marshal_coverage_gate_when_src_touched(
    tmp_path: Path,
) -> None:
    envelope = _verify_with(tmp_path, verify_commands=["true"], process=FakeProcess())
    commands = [report["command"] for report in envelope.data["commands"]]
    assert MARSHAL_COVERAGE_GATE in commands
    assert commands.count(MARSHAL_COVERAGE_GATE) == 1


def test_evaluate_dispatch_verification_coverage_gate_failure_refuses_naming_the_command(
    tmp_path: Path,
) -> None:
    envelope = _verify_with(tmp_path, verify_commands=["true"], process=FakeProcessCoverageGateFails())
    inp = DispatchVerificationInput(findings=envelope.findings)
    assert judge_dispatch_verification(inp) == DispatchVerificationVerdict.REFUSED
    gate_findings = [f for f in envelope.findings if f.code == "MRS-GATE-001" and MARSHAL_COVERAGE_GATE in f.message]
    assert len(gate_findings) == 1, envelope.findings
    assert not any(f.code == PRE_EXISTING_GATE_CODE for f in envelope.findings)


def test_evaluate_dispatch_verification_coverage_gate_failure_not_reclassified_as_pre_existing(
    tmp_path: Path,
) -> None:
    """Mutation guard: stderr names a ``.py`` path outside the story diff; without
    excluding coverage-gate reports from the reclassifier this becomes MRS-GATE-014."""
    envelope = _verify_with(tmp_path, verify_commands=["true"], process=FakeProcessCoverageGateFails())
    assert not any(f.code == PRE_EXISTING_GATE_CODE for f in envelope.findings)
    gate_001 = [f for f in envelope.findings if f.code == "MRS-GATE-001" and MARSHAL_COVERAGE_GATE in f.message]
    assert len(gate_001) == 1


def test_evaluate_dispatch_verification_no_coverage_gate_for_planning_only_diff(
    tmp_path: Path,
) -> None:
    envelope = _verify_with(
        tmp_path,
        verify_commands=["true"],
        process=FakeProcess(),
        vcs=FakeVcs(changed=("_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/tickets.toml",)),
    )
    commands = [report["command"] for report in envelope.data["commands"]]
    assert MARSHAL_COVERAGE_GATE not in commands
    assert commands == _expected_derived_commands("true", coverage_gates=(), cross_station_meta=())


def test_cross_station_meta_test_paths_exist() -> None:
    """AC: every path in the constant exists on disk."""
    for _env, rel in _CROSS_STATION_META_TESTS:
        path = _repo_root() / rel
        assert path.is_file(), rel


class FakeProcessCrossStationMetaFails:
    """Fails steward cross-station meta-test with stderr outside the story diff."""

    def __init__(self, *, stderr: str | None = None) -> None:
        self._stderr = stderr or (
            "src/shared/packages/pyforge-herald/src/pyforge/herald/unrelated.py: names local-recipes env"
        )

    def run(self, tokens, *, cwd: Path):
        git_log = _fake_git_log_empty(list(tokens))
        if git_log is not None:
            return git_log
        joined = " ".join(tokens)
        if "test_no_station_assumes_local_recipes" in joined:
            return ProcessResult(returncode=1, stdout="", stderr=self._stderr)
        return ProcessResult(returncode=0, stdout="ok", stderr="")


class FakeProcessDoctorCrossStationMetaFails:
    def run(self, tokens, *, cwd: Path):
        git_log = _fake_git_log_empty(list(tokens))
        if git_log is not None:
            return git_log
        joined = " ".join(tokens)
        if "test_coverage_gate_stays_outside_every_station" in joined:
            return ProcessResult(
                returncode=1,
                stdout="",
                stderr="src/shared/packages/pyforge-scribe/src/pyforge/scribe/coverage_gate.py",
            )
        return ProcessResult(returncode=0, stdout="ok", stderr="")


_ATLAS_27_3_CHANGED = (
    "/".join(("src", "shared", "packages", "pyforge-atlas", "src", "pyforge", "atlas", "dashboard", "scan_submit.py")),
)


def test_evaluate_dispatch_verification_atlas_27_3_replay_derives_steward_meta_and_refuses(
    tmp_path: Path,
) -> None:
    """AC1: atlas ``src/`` change that breaks steward's meta-test refuses (27.3 replay)."""
    envelope = _verify_with(
        tmp_path,
        slug="pyforge-atlas",
        verify_commands=["true"],
        process=FakeProcessCrossStationMetaFails(
            stderr=(
                "src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/scan_submit.py: "
                "pixi run -e local-recipes"
            )
        ),
        vcs=FakeVcs(changed=_ATLAS_27_3_CHANGED),
    )
    commands = [report["command"] for report in envelope.data["commands"]]
    assert STEWARD_CROSS_STATION_META in commands
    assert judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings)) == (
        DispatchVerificationVerdict.REFUSED
    )
    steward_findings = [
        f for f in envelope.findings if f.code == "MRS-GATE-001" and STEWARD_CROSS_STATION_META in f.message
    ]
    assert len(steward_findings) == 1, envelope.findings
    assert not any(f.code == PRE_EXISTING_GATE_CODE for f in envelope.findings)


def test_evaluate_dispatch_verification_doctor_cross_station_meta_failure_refuses(
    tmp_path: Path,
) -> None:
    """AC2: a ``coverage_gate.py`` under a station ``src/`` fails doctor meta-test and refuses."""
    changed = ("src/shared/packages/pyforge-scribe/src/pyforge/scribe/coverage_gate.py",)
    envelope = _verify_with(
        tmp_path,
        slug="pyforge-scribe",
        verify_commands=["true"],
        process=FakeProcessDoctorCrossStationMetaFails(),
        vcs=FakeVcs(changed=changed),
    )
    assert DOCTOR_CROSS_STATION_META in [r["command"] for r in envelope.data["commands"]]
    assert judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings)) == (
        DispatchVerificationVerdict.REFUSED
    )
    assert not any(f.code == PRE_EXISTING_GATE_CODE for f in envelope.findings)


def test_evaluate_dispatch_verification_cross_station_meta_failure_not_reclassified(
    tmp_path: Path,
) -> None:
    """AC: cross-station meta-test failure outside blast radius stays MRS-GATE-001."""
    envelope = _verify_with(
        tmp_path,
        verify_commands=["true"],
        process=FakeProcessCrossStationMetaFails(),
    )
    assert not any(f.code == PRE_EXISTING_GATE_CODE for f in envelope.findings)
    assert any(f.code == "MRS-GATE-001" and STEWARD_CROSS_STATION_META in f.message for f in envelope.findings)


def test_evaluate_dispatch_verification_dedupes_declared_cross_station_meta_command(
    tmp_path: Path,
) -> None:
    envelope = _verify_with(
        tmp_path,
        verify_commands=["true", STEWARD_CROSS_STATION_META],
        process=FakeProcess(),
    )
    commands = [report["command"] for report in envelope.data["commands"]]
    assert commands.count(STEWARD_CROSS_STATION_META) == 1
    assert commands == _expected_derived_commands("true")


def test_evaluate_dispatch_verification_runs_pre_verification_intake_when_committing_vcs_set(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls: list[str] = []
    monkeypatch.setattr(
        "pyforge.marshal.dispatch_verify.run_pre_verification_deferred_work_intake",
        lambda **kwargs: calls.append("intake") or None,
    )
    worktree = tmp_path / "wt"
    worktree.mkdir()
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=normalize("22-3-verification-is-the-product-no-landing-on-a-self-report"),
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(),
        committing_vcs=_CommittingFakeVcs(),
    )
    assert calls == ["intake"]


def test_evaluate_dispatch_verification_intake_refusal_refuses_verification(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    (worktree / "scripts").mkdir()
    (worktree / "scripts" / "deferred_work_intake.py").write_text("# stub\n", encoding="utf-8")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=normalize("22-3-verification-is-the-product-no-landing-on-a-self-report"),
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=_IntakeScriptProcess(intake_exit=1),
        vcs=FakeVcs(),
        committing_vcs=_CommittingFakeVcs(),
    )
    assert any(f.code == PRE_VERIFICATION_DEFERRED_WORK_INTAKE_CODE for f in envelope.findings)
    assert (
        judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings))
        == DispatchVerificationVerdict.REFUSED
    )


def test_evaluate_dispatch_verification_unconfigured_epic_still_denies_outside_default(
    tmp_path: Path,
) -> None:
    """Story 28.14, CAP-16: dispatch_verify.py's own copy of the "declared
    wins, else fall back to the auto-derived default" resolver must deny a
    changed file OUTSIDE the auto-derived default exactly like
    cli/gate.py's copy does -- not just the fact that its file matched the
    default in the test above."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    # Story 28.15 (CAP-17): `hard` declared explicitly -- this test is about
    # Story 28.14's surface computation, not about enforcement mode, and the
    # default flipped to `warn` (MRS-GATE-012, not MRS-GATE-007) since this
    # test was written.
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"scope_violation_mode": "hard"},
        flags={},
    )

    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(changed=("recipes/anything/recipe.yaml",)),
    )
    assert any(f.code == "MRS-GATE-007" for f in envelope.findings)


def test_evaluate_dispatch_verification_declared_entry_wins_over_auto_derived_default(
    tmp_path: Path,
) -> None:
    """Story 28.14, CAP-16: a DECLARED `[epic_surfaces]` entry is used
    outright at the dispatch call site too -- the auto-derived default is
    never consulted or merged in, even for a path (here `pixi.toml`) the
    default would have permitted."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    # Story 28.15 (CAP-17): `hard` declared explicitly for the same reason
    # as the sibling test above -- this test is about Story 28.14's
    # declared-entry-wins resolution, not about enforcement mode.
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={
            "epic_surfaces": {"22": ["recipes/x/**"]},
            "scope_violation_mode": "hard",
        },
        flags={},
    )

    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(changed=("pixi.toml",)),
    )
    assert any(f.code == "MRS-GATE-007" for f in envelope.findings)


def test_evaluate_dispatch_verification_no_declared_mode_defaults_to_warn_and_verifies(
    tmp_path: Path,
) -> None:
    """AC1/CAP-17: a violation under the undeclared (warn) default lands as
    an MRS-GATE-012 advisory and independent verification still VERIFIES --
    exactly the "never permanently deadlocks an autonomous drain" property
    this story exists for."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    effective, _ = policy.compose(project_slug="pyforge-marshal", project={}, flags={})

    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(changed=("recipes/anything/recipe.yaml",)),
    )
    assert envelope.data["scope_check"]["mode"] == "warn"
    codes = [f.code for f in envelope.findings]
    assert "MRS-GATE-007" not in codes
    assert "MRS-GATE-012" in codes
    assert (
        judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings))
        == DispatchVerificationVerdict.VERIFIED
    )


def test_evaluate_dispatch_verification_off_mode_reports_zero_findings(
    tmp_path: Path,
) -> None:
    """AC3: off declared -- MRS-GATE-007 (and its warn-mode advisory) never
    appear at all."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"scope_violation_mode": "off"},
        flags={},
    )

    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(changed=("recipes/anything/recipe.yaml",)),
    )
    assert envelope.data["scope_check"]["mode"] == "off"
    assert envelope.data["scope_check"]["violations"] == 0
    codes = [f.code for f in envelope.findings]
    assert "MRS-GATE-007" not in codes
    assert "MRS-GATE-012" not in codes


def test_evaluate_dispatch_verification_two_stations_apply_their_own_mode_independently(
    tmp_path: Path,
) -> None:
    """AC5: one station's declared mode never changes another's."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    hard_effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"scope_violation_mode": "hard"},
        flags={},
    )
    warn_effective, _ = policy.compose(
        project_slug="pyforge-atlas",
        project={"scope_violation_mode": "warn"},
        flags={},
    )

    hard_envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=hard_effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(changed=("recipes/anything/recipe.yaml",)),
    )
    warn_envelope = evaluate_dispatch_verification(
        project_slug="pyforge-atlas",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=warn_effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(changed=("recipes/anything/recipe.yaml",)),
    )
    assert (
        judge_dispatch_verification(DispatchVerificationInput(findings=hard_envelope.findings))
        == DispatchVerificationVerdict.REFUSED
    )
    assert (
        judge_dispatch_verification(DispatchVerificationInput(findings=warn_envelope.findings))
        == DispatchVerificationVerdict.VERIFIED
    )


def test_evaluate_dispatch_verification_threads_the_real_project_slug_into_the_resolver(
    tmp_path: Path,
) -> None:
    """Review pass 2 (finding 5): every OTHER test in this file passes
    `project_slug="pyforge-marshal"` -- so a regression that hardcoded that
    literal at `dispatch_verify.py:181-183` instead of threading this
    function's own `project_slug` parameter through to
    `gate.resolve_policy_surface` would pass every one of them undetected
    (their slug happens to match the hardcoded value, and
    `data["scope_check"]` never exposes `policy_surface` to catch it via
    the payload either).

    Uses a DIFFERENT slug (``"acme"``) and a changed file inside ONLY
    acme's own auto-derived package-tree default
    (``src/shared/packages/acme/**``, Story 28.14/CAP-16's
    ``default_epic_surface``) -- deliberately NOT a bookkeeping path like
    ``pixi.toml`` (identical across every slug's default, so it cannot
    distinguish "real project_slug" from "hardcoded pyforge-marshal").
    This only stays green if the real parameter -- not a hardcoded literal
    -- drives the resolver."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-3-verification-is-the-product-no-landing-on-a-self-report")
    effective, _ = policy.compose(project_slug="acme", project={}, flags={})

    envelope = evaluate_dispatch_verification(
        project_slug="acme",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(changed=("src/shared/packages/acme/module.py",)),
    )
    assert not any(f.code == "MRS-GATE-007" for f in envelope.findings)


class PackagingFailProcess:
    def run(self, tokens, *, cwd: Path):
        argv = list(tokens)
        git_log = _fake_git_log_empty(argv)
        if git_log is not None:
            return git_log
        # Match a pixi task as an exact argv token, never as a substring of the joined argv.
        # Under pr-preflight a lane's scratch dir is named after the lane, so tmp_path sits
        # under ``.../pyforge-marshal-test/pytest-basetemp/...``; a substring match then
        # failed the commit-attribution ``git`` read, whose argv carries the worktree path,
        # and the verdict read ``refused`` (MRS-GATE-009) on every preflight run.
        if "pyforge-deps-test" in argv:
            return ProcessResult(
                returncode=1,
                stdout="",
                stderr=(
                    "ERROR collecting tests/packaging/test_deps_atlas.py\n"
                    "ModuleNotFoundError: No module named 'pandas'\n"
                ),
            )
        if "pyforge-marshal-test" in argv:
            return ProcessResult(
                returncode=1,
                stdout="",
                stderr=("tests/unit/test_dispatch_retry.py:10: AssertionError\n"),
            )
        return ProcessResult(returncode=0, stdout="ok", stderr="")


@pytest.mark.parametrize("worktree_parent", ["", "pyforge-marshal-test"])
def test_evaluate_dispatch_verification_pre_existing_packaging_gate_warns(
    tmp_path: Path,
    worktree_parent: str,
) -> None:
    # The second case puts the worktree under a directory named like the preflight lane, the
    # path every pr-preflight run gives tmp_path; the verdict must not depend on it.
    worktree = tmp_path / worktree_parent / "wt"
    worktree.mkdir(parents=True)
    story_key = normalize("28-22-verify-blast-radius-pre-existing-gate")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={
            "verify_commands": [
                "pixi run pyforge-deps-test",
                "true",
            ]
        },
        flags={},
    )
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=PackagingFailProcess(),
        vcs=FakeVcs(changed=("src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_retry.py",)),
    )
    codes = [finding.code for finding in envelope.findings]
    assert "MRS-GATE-001" not in codes
    assert PRE_EXISTING_GATE_CODE in codes
    assert (
        judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings))
        == DispatchVerificationVerdict.VERIFIED
    ), [(f.code, str(f.severity), f.message[:300]) for f in envelope.findings]


def test_evaluate_dispatch_verification_marshal_test_failure_still_refuses(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("28-22-verify-blast-radius-pre-existing-gate")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["pixi run pyforge-marshal-test", "true"]},
        flags={},
    )
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=PackagingFailProcess(),
        vcs=FakeVcs(changed=("src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_retry.py",)),
    )
    assert any(finding.code == "MRS-GATE-001" for finding in envelope.findings)
    assert (
        judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings))
        == DispatchVerificationVerdict.REFUSED
    )


class CrossSurfaceProcess:
    """Fake process that passes station verify but can fail cross-surface checks."""

    def __init__(
        self,
        *,
        platform_exit: int = 0,
        bmad_estate_exit: int = 0,
        flag_gate_exit: int = 0,
    ) -> None:
        self._platform_exit = platform_exit
        self._bmad_estate_exit = bmad_estate_exit
        self._flag_gate_exit = flag_gate_exit
        self.platform_invocations = 0
        self.bmad_estate_invocations = 0
        self.flag_gate_invocations = 0

    def run(self, tokens, *, cwd: Path):
        git_log = _fake_git_log_empty(list(tokens))
        if git_log is not None:
            return git_log
        # Story 120.1: match a command by its words. A substring of the joined line also matched the
        # interpreter's path when the worktree's name holds a command's name.
        words = set(tokens)
        if "platform-ci-local" in words:
            self.platform_invocations += 1
            return ProcessResult(
                returncode=self._platform_exit,
                stdout="",
                stderr="platform fail" if self._platform_exit else "",
            )
        if "bmad-estate-check" in words:
            self.bmad_estate_invocations += 1
            return ProcessResult(
                returncode=self._bmad_estate_exit,
                stdout="",
                stderr="bmad-estate fail" if self._bmad_estate_exit else "",
            )
        if "flag-gate-check" in words:
            self.flag_gate_invocations += 1
            return ProcessResult(
                returncode=self._flag_gate_exit,
                stdout="",
                stderr="flag-gate fail" if self._flag_gate_exit else "",
            )
        if tokens and tokens[0] == "false":
            return ProcessResult(returncode=1, stdout="", stderr="fail")
        return ProcessResult(returncode=0, stdout="ok", stderr="")


def test_evaluate_dispatch_verification_station_only_diff_skips_cross_surface(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize(
        "22-12-a-shared-surface-diff-also-clears-its-own-full-suite-not-just-the-station-s-bound-gate"
    )
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    process = CrossSurfaceProcess()
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=process,
        vcs=FakeVcs(changed=("src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_verify.py",)),
    )
    assert envelope.data["cross_surface_check"]["checked"] is False
    assert process.platform_invocations == 0
    assert "MRS-GATE-015" not in [f.code for f in envelope.findings]


def test_evaluate_dispatch_verification_platform_diff_runs_cross_surface_pass(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize(
        "22-12-a-shared-surface-diff-also-clears-its-own-full-suite-not-just-the-station-s-bound-gate"
    )
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    process = CrossSurfaceProcess(platform_exit=0)
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=process,
        vcs=FakeVcs(changed=("/".join(("src", "platform", "tests", "test_ws_events.py")),)),
    )
    assert envelope.data["cross_surface_check"]["checked"] is True
    assert process.platform_invocations == 1
    assert "MRS-GATE-015" not in [f.code for f in envelope.findings]
    assert (
        judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings))
        == DispatchVerificationVerdict.VERIFIED
    )


def test_evaluate_dispatch_verification_49_14_fixture_bound_green_platform_red(
    tmp_path: Path,
) -> None:
    """49.14 replay: station-bound gate green, full platform suite red -> REFUSED."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize(
        "22-12-a-shared-surface-diff-also-clears-its-own-full-suite-not-just-the-station-s-bound-gate"
    )
    effective, _ = policy.compose(
        project_slug="pyforge-steward",
        project={"verify_commands": ["true"]},
        flags={},
    )
    process = CrossSurfaceProcess(platform_exit=1)
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-steward",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=process,
        vcs=FakeVcs(changed=("src/platform/host/urls.py",)),
    )
    assert process.platform_invocations == 1
    assert any(f.code == "MRS-GATE-015" for f in envelope.findings)
    assert (
        judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings))
        == DispatchVerificationVerdict.REFUSED
    )


def test_evaluate_dispatch_verification_cross_station_same_cross_surface_bar(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize(
        "22-12-a-shared-surface-diff-also-clears-its-own-full-suite-not-just-the-station-s-bound-gate"
    )
    changed = ("src/platform/middleware.py",)
    for slug in ("pyforge-steward", "pyforge-atlas"):
        process = CrossSurfaceProcess(platform_exit=1)
        effective, _ = policy.compose(
            project_slug=slug,
            project={"verify_commands": ["true"]},
            flags={},
        )
        envelope = evaluate_dispatch_verification(
            project_slug=slug,
            story_key=story_key,
            worktree=worktree,
            repo_root=_repo_root(),
            effective=effective,
            spec_text=None,
            process=process,
            vcs=FakeVcs(changed=changed),
        )
        assert envelope.data["cross_surface_check"]["command"] == (gate.shared_surface_verify_command())
        assert any(f.code == "MRS-GATE-015" for f in envelope.findings)


def test_evaluate_dispatch_verification_skill_diff_runs_bmad_estate_only(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-14-the-cross-surface-gate-runs-each-touched-surface-s-own-check")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    process = CrossSurfaceProcess()
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=process,
        vcs=FakeVcs(
            changed=("/".join((".agents", "skills", "pyforge-mason", "0.1.0", "pyforge-mason", "SKILL.md")),),
        ),
    )
    assert process.bmad_estate_invocations == 1
    assert process.platform_invocations == 0
    assert process.flag_gate_invocations == 0
    assert envelope.data["cross_surface_check"]["checked"] is True
    assert "bmad-estate-check" in envelope.data["cross_surface_check"]["command"]


def test_evaluate_dispatch_verification_flags_json_runs_platform_and_flag_gate(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-14-the-cross-surface-gate-runs-each-touched-surface-s-own-check")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    process = CrossSurfaceProcess()
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=process,
        vcs=FakeVcs(changed=("/".join(("src", "platform", "config", "flags.json")),)),
    )
    assert process.platform_invocations == 1
    assert process.flag_gate_invocations == 1
    assert envelope.data["cross_surface_check"]["checked"] is True
    commands = envelope.data["cross_surface_check"]["commands"]
    assert len(commands) == 2
    assert any("platform-ci-local" in cmd for cmd in commands)
    assert any("flag-gate-check" in cmd for cmd in commands)


def test_evaluate_dispatch_verification_atlas_story_spec_runs_flag_gate(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-14-the-cross-surface-gate-runs-each-touched-surface-s-own-check")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    process = CrossSurfaceProcess()
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=process,
        vcs=FakeVcs(
            changed=((planning_store.initiative_dir(Path(), "atlas") / "tickets" / "story-25-2-x-plan.md").as_posix(),),
        ),
    )
    assert process.flag_gate_invocations == 1
    assert process.platform_invocations == 0
    assert envelope.data["cross_surface_check"]["checked"] is True


def test_evaluate_dispatch_verification_bmad_estate_fail_refuses_mrs_gate_015(
    tmp_path: Path,
) -> None:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("22-14-the-cross-surface-gate-runs-each-touched-surface-s-own-check")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )
    process = CrossSurfaceProcess(bmad_estate_exit=1)
    envelope = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=process,
        vcs=FakeVcs(changed=(".agents/skills/pyforge-mason/SKILL.md",)),
    )
    assert any(f.code == "MRS-GATE-015" for f in envelope.findings)
    assert (
        judge_dispatch_verification(DispatchVerificationInput(findings=envelope.findings))
        == DispatchVerificationVerdict.REFUSED
    )


def _init_story_worktree(tmp_path: Path) -> Path:
    worktree = tmp_path / "wt"
    worktree.mkdir()
    subprocess.run(["git", "init"], cwd=worktree, check=True, capture_output=True)
    subprocess.run(["git", "config", "user.email", "a@example.com"], cwd=worktree, check=True)
    subprocess.run(["git", "config", "user.name", "Test"], cwd=worktree, check=True)
    return worktree


def test_check_branch_commit_attribution_refuses_co_authored_commit(
    tmp_path: Path,
) -> None:
    """Story 83.17 AC1: a branch commit carrying Co-authored-by is refused."""
    from pyforge.core.process import PosixProcess

    from pyforge.marshal.core.refs import ORIGIN_MAIN

    worktree = _init_story_worktree(tmp_path)
    subprocess.run(
        ["git", "commit", "--allow-empty", "-m", "origin tip"], cwd=worktree, check=True, capture_output=True
    )
    subprocess.run(["git", "update-ref", ORIGIN_MAIN, "HEAD"], cwd=worktree, check=True, capture_output=True)
    (worktree / "f.txt").write_text("x\n", encoding="utf-8")
    subprocess.run(["git", "add", "f.txt"], cwd=worktree, check=True)
    subprocess.run(
        [
            "git",
            "commit",
            "-m",
            "Fix the widget\n\nCo-authored-by: Cursor <cursoragent@cursor.com>",
        ],
        cwd=worktree,
        check=True,
        capture_output=True,
    )
    findings, report = check_branch_commit_attribution(
        worktree=worktree,
        process=PosixProcess(),
        repo_root=_repo_root(),
        base=ORIGIN_MAIN,
    )
    assert report["checked"] is True
    assert len(findings) == 1
    assert findings[0].code == COMMIT_ATTRIBUTION_GATE_CODE


def test_check_branch_commit_attribution_passes_clean_commit(tmp_path: Path) -> None:
    from pyforge.core.process import PosixProcess

    from pyforge.marshal.core.refs import ORIGIN_MAIN

    worktree = _init_story_worktree(tmp_path)
    subprocess.run(
        ["git", "commit", "--allow-empty", "-m", "origin tip"], cwd=worktree, check=True, capture_output=True
    )
    subprocess.run(["git", "update-ref", ORIGIN_MAIN, "HEAD"], cwd=worktree, check=True, capture_output=True)
    (worktree / "f.txt").write_text("x\n", encoding="utf-8")
    subprocess.run(["git", "add", "f.txt"], cwd=worktree, check=True)
    subprocess.run(["git", "commit", "-m", "Fix the widget"], cwd=worktree, check=True, capture_output=True)
    findings, report = check_branch_commit_attribution(
        worktree=worktree,
        process=PosixProcess(),
        repo_root=_repo_root(),
        base=ORIGIN_MAIN,
    )
    assert report["checked"] is True
    assert findings == ()


def test_evaluate_dispatch_verification_commit_attribution_mutation_guard(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Story 83.17 AC3: removing the check lets a violating branch pass verify."""
    worktree = tmp_path / "wt"
    worktree.mkdir()
    story_key = normalize("83-17-dispatch-refuses-a-commit-that-carries-an-attribution-trailer")
    effective, _ = policy.compose(
        project_slug="pyforge-marshal",
        project={"verify_commands": ["true"]},
        flags={},
    )

    def _skip(*_args, **_kwargs):
        return ((), {"checked": False, "reason": "mutation: check removed"})

    monkeypatch.setattr(
        "pyforge.marshal.dispatch_verify.check_branch_commit_attribution",
        _skip,
    )
    envelope_without = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(),
    )
    assert envelope_without.data["commit_attribution_check"]["reason"] == "mutation: check removed"

    monkeypatch.undo()
    envelope_with = evaluate_dispatch_verification(
        project_slug="pyforge-marshal",
        story_key=story_key,
        worktree=worktree,
        repo_root=_repo_root(),
        effective=effective,
        spec_text=None,
        process=FakeProcess(),
        vcs=FakeVcs(),
    )
    assert envelope_with.data["commit_attribution_check"]["checked"] is True


def test_coverage_gate_slugs_match_the_script() -> None:
    import ast

    from pyforge.marshal.dispatch_verify import _COVERAGE_GATE_STATION_SLUGS

    tree = ast.parse((_repo_root() / "scripts" / "coverage_gate.py").read_text(encoding="utf-8"))
    stations = next(
        node.value
        for node in tree.body
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.target.id == "STATIONS"
    )
    names = [elt.value for elt in stations.elts if isinstance(elt, ast.Constant)]
    assert _COVERAGE_GATE_STATION_SLUGS == {f"pyforge-{name}" for name in names}
