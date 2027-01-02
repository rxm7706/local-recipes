"""``marshal land`` (Story 4.8, FR-60/AD-40) -- takes one project's wave from
"gates passed" to "merged, branch retired, loop home current" with no human in
the sequencing loop. A NEW top-level subcommand (``marshal land <slug>``,
sibling to ``deploy``/``gate``/``init`` -- NOT nested under ``deploy``,
per the story's own Code Map).

**Three already-shipped primitives, reused, never reimplemented, plus ONE
new one (plus two more, Story 4.12's own ``fetch``/``fast_forward`` -- see
``_resync_home_branch``'s own docstring below).** Wave discovery, the
hygiene preflight, and PR open/update+labels
are the SAME sequence ``cli/deploy.py::run_batch_pr`` already performs,
calling the SAME private helpers that function itself calls
(``_evaluate_hygiene``/``_gather_gate_verdicts``/``_batch_pr_title``/
``_batch_pr_body``/``_batch_pr_redact``/``_DeployRun``/``_deploy_writer_id``/
``_reconcile_open_intents``) -- ``run_land`` never calls ``run_batch_pr``
itself (that function ends by building AND PRINTING its own envelope; a
second in-process call would either print a spurious second envelope or
need a "don't print" flag threaded through ``_emit`` no other caller needs
-- see the story's own Design Notes). No feed is resynced: marshal Story 139.25
retired the resync step that reused ``deploy refresh-feed``'s core, with the
verb, so ``run_batch_pr`` stays the one deploy function ``run_land`` never calls
directly. The ONE new primitive is
``ForgePort.merge_pr`` (Story 4.8): merge and branch retirement fold into a
SINGLE ``gh pr merge --delete-branch`` call, atomically, rather than two
racing round-trips.

**Required-check satisfaction is a SEPARATE, NEW poll from the hygiene
preflight's own required_check gate.** ``_evaluate_hygiene`` (reused
verbatim for the PR-open/update gate, exactly as ``batch-pr`` already uses
it) treats ANY non-``"success"`` conclusion -- including a check that has
not concluded yet -- as an identical, ERROR-tier block. That is the right
shape for "should this PR even open" but the wrong shape for "should this
ALREADY-OPEN PR be merged": a still-pending check is not a failure, and
refusing to merge over one must stay re-entrant (re-run once it concludes),
never escalate to the same tier as a genuine red check. This module's own
``_evaluate_required_checks`` re-polls the SAME ``landing_rules`` against
the SAME pinned ``head_sha`` for exactly that purpose, one poll per
invocation (AD-22: this package's own detached-execution default -- a
``time.sleep`` wait loop would be the first blocking CLI handler in this
codebase, and needs a ``ClockPort`` primitive this story's Code Map does not
authorize).

**Unacknowledged WARN-tier findings block the merge**, reusing
``cli/init.py``'s already-shipped acknowledgement store (Story 1.7,
``_ack_state_path``/``_read_acknowledged``) rather than inventing a second
mechanism -- an operator acks once via ``marshal preflight --acknowledge
<key>``; every subsequent unattended ``marshal land`` run honors it. This
module never WRITES to that store (acknowledging stays ``marshal
preflight``'s own action). The acknowledgement key is
``_required_check_ack_key(rule_name, required_check, slug)`` -- SCOPED per
rule/check/project, carried on the Finding's own ``path`` field, never the
bare ``MRS-LAND-005`` finding code (code review, 2026-08-06, both reviewers
independently, the single most severe finding against this story: the
ORIGINAL version checked the bare code, so one acknowledgement
permanently disabled the pending-check gate for every project/rule/check,
forever).

Every import of ``cli/deploy.py``'s/``cli/init.py``'s private helpers is
LOCAL, inside ``run_land`` -- never module-level. ``cli/init.py`` imports
``cli/deploy.py`` (``from . import deploy``), so a module-level import of
either from here would risk a load-order-fragile cycle the moment either of
those modules ever imports ``cli/land.py`` back (mirrors
``run_land_story``'s/``run_batch_pr``'s own identical, already-documented
convention in ``cli/deploy.py``).

**A policy-true branch retirement is refused while this slug's own
bmad-loop run is still using the branch (Story 4.11, FR-172).** Before
honoring ``landing_branch_retirement``, ``run_land`` gathers the SAME
liveness facts ``marshal status`` gathers (``cli/status.py::
_gather_home_facts``) and checks them with ``core/status.py::is_run_live``
-- a live run downgrades ``delete_branch`` to ``False`` for THIS
invocation's ``merge_pr`` call only (never writing back to policy) and
raises ``MRS-LAND-008``, overridable with ``--retire-live-branch``. The
merge itself is never blocked by this gate -- only retirement is.

**A landing leaves the loop home current with `main` (Story 4.12, FR-173).**
``home`` shares the SAME ``.git`` as ``repo_root``, so a GitHub-side
``gh pr merge`` never updates any LOCAL ref there -- ``loop/<slug>`` goes
stale immediately, even between runs when nothing new lands. Gated by the
``landing_resync`` policy toggle (which marshal Story 139.25 kept for this alone), and
applicable ONLY when ``landing_merge_strategy == "merge"`` (a fast-forward
is impossible BY CONSTRUCTION under ``"squash"``/``"rebase"``, see
``_resync_home_branch``'s own docstring), ``_resync_home_branch`` runs
``VcsPort.fetch`` then ``VcsPort.fast_forward`` against ``origin/<base>``
from ALL THREE of this function's own wave-outcome exits -- the ``if not
wave_keys`` no-op (this story's own primary scenario: between-runs drift),
the already-landed shortcut, and the full-merge path -- setting
        ``data["home_current"]``. Any failure (a diverged branch, no network, a
        dirty tree, a held lock) is a new WARN finding (``MRS-LAND-009``), never
        escalated and never affecting this command's own exit.

    **A live run's home is neither retired nor resynced (Story 82.2).** The
    liveness verdict above counts a confirmed-alive engine as live even when
    its supervisor sidecar is dead (``is_run_live``; DW-5-8-1/DW-FU-4-11), and
    ``run_land`` shares that ONE lazily-gathered verdict (``home_run_live``)
    between the retirement gate and all three ``_resync_home_branch`` exits:
    while the run is live the resync neither fetches nor fast-forwards -- a
    live run's untouched tracked files must not be rewritten from outside it
    mid-turn (DW-FU-4-12) -- and reports one ``MRS-LAND-009`` WARN naming the
    run instead.

    **The plan's mark never writes the operator checkout (CAP-5, marshal Story 139.6).**
    ``_mark_wave_plans_done`` marks each landed ticket's plan ``done`` onto
    ``origin/main`` through ``dispatch_land.mark_plan_done_on_origin_main``
    (throwaway detached worktree + fast-forward push), the landing's one status
    write; ``land`` reads and writes no sprint ledger and no feed."""

from __future__ import annotations

import argparse
import json
from collections.abc import Mapping
from pathlib import Path
from typing import TYPE_CHECKING

from pyforge.core import planning_store, ticket_tree
from pyforge.core.process import PosixProcess, ProcessPort

from ..adapters.clock_system import SystemClock
from ..adapters.forge_gh import GhForge
from ..adapters.forge_root import forge_repo
from ..adapters.fs_local import FsError, LocalFs
from ..adapters.harness_bmadloop import resolve_loop_runner
from ..adapters.vcs_git import GitVcs, VcsCommandError
from ..core import deferred_work, identity, policy, promotion
from ..core.commit_vcs import CommittingVcs
from ..core.egress import to_redacted_text
from ..core.identity import StoryKey
from ..core.journal import Phase
from ..core.landing import rule_applies
from ..core.model import Finding, Severity, build_envelope
from ..core.refs import local_branch_ref, remote_tracking_ref
from ..core.status import is_run_live
from ..core.verdict import compute_verdict, exit_code_for
from ..dispatch_land import done_ticket_keys, mark_plan_done_on_origin_main
from ..ports.clock import ClockPort
from ..ports.forge import ForgeCommandError, ForgePort, ForgeRef
from ..ports.fs import FsPort
from ..ports.harness import HarnessPort
from ..ports.vcs import VcsPort
from .config import (
    PolicyIOError,
    _read_project_policy,
    _suppress_downstream_pipe_close,
    conventional_project_policy_path,
    repo_root,
)

if TYPE_CHECKING:
    from pyforge.marshal.cli.deploy import _DeployRun

    # Story 5.6 (FR-65/AD-50): `run_land`'s `context` parameter below is
    # type-only -- this module's own internal logic is NOT retrofitted to
    # CONSUME it in this pass (see cli/main.py's own module docstring and
    # the spec's Design Notes); a real (non-TYPE_CHECKING) import would add
    # a runtime dependency this module doesn't otherwise need.
    from ..core.context import MarshalContext

# Story 115.4 (CAP-208): the forge repository is the root of record's, read at
# each use through ``adapters/forge_root.py::forge_repo`` -- this module holds
# no repository slug.
_MERGE_BASE_BRANCH_FALLBACK = "main"

_MRS_LAND_001 = "MRS-LAND-001"
_MRS_LAND_002 = "MRS-LAND-002"
_MRS_LAND_003 = "MRS-LAND-003"
_MRS_LAND_004 = "MRS-LAND-004"
_MRS_LAND_005 = "MRS-LAND-005"
_MRS_LAND_006 = "MRS-LAND-006"
_MRS_LAND_007 = "MRS-LAND-007"
_MRS_LAND_008 = "MRS-LAND-008"
_MRS_LAND_009 = "MRS-LAND-009"
_MRS_LAND_010 = "MRS-LAND-010"
_MRS_LAND_012 = "MRS-LAND-012"
_MRS_LAND_013 = "MRS-LAND-013"

# This module's own journal kinds (AD-28: distinct writer namespaces, never
# conflated with `cli/deploy.py`'s `_LAND_MERGE_KIND`/`_BATCH_PR_WRITE_KIND`
# -- the story's own literal wording). The PR-open/update intent/outcome
# pair below reuses `_BATCH_PR_WRITE_KIND` itself (imported from deploy.py),
# not a fourth kind here: it is the SAME underlying create_pr/update_pr
# action `batch-pr` already tracks, and a crashed `batch-pr` run's open
# intent should reconcile against a subsequent `land` run's evidence (and
# vice versa) rather than living in two unrelated namespaces for the
# identical action.
_LAND_MERGE_PR_KIND = "land-merge-pr"
_LAND_OBSERVATION_KIND = "land-observation"
# Story 4.13's own journal kind -- distinct from `cli/deploy.py`'s own
# kinds (a different writer namespace entirely per this module's own
# "distinct writer namespaces" discipline above).
_LAND_DEFERRED_WORK_KIND = "land-deferred-work-promotion"
# Marshal Story 139.6 (AD-6): the wave's plan marks, one intent/outcome pair per ticket -- its own writer namespace,
# beside `cli/deploy.py`'s `deploy-reconcile-plan-mark` for the same write.
_LAND_PLAN_MARK_KIND = "land-plan-mark"
_EVIDENCE_PLAN_DONE = "the ticket's plan confirmed done"

# Story 4.13 (AD-42's own precedent, the five-second wait of the spec
# promotion marshal Story 139.25 retired): how long `_promote_deferred_work`
# waits for a concurrent writer to release the tracked ledger's advisory lock
# before refusing cleanly (MRS-LAND-010). Short -- a re-run converges
# cheaply, so a long wait here buys little over just refusing and letting the
# next `land` invocation retry.
_LAND_DEFERRED_WORK_LOCK_TIMEOUT_S = 5.0


def add_land_subparser(subparsers: argparse._SubParsersAction) -> None:
    """Register the ``land`` subcommand on ``main.py``'s subparser tree --
    a NEW top-level command, sibling to ``deploy``/``gate``/``init``, not
    nested under ``deploy`` (the story's own Code Map is explicit)."""
    parser = subparsers.add_parser(
        "land",
        help="Merge a wave's landed stories and retire its branch, under required checks (FR-60).",
        description=(
            "Discovers <slug>'s wave of durable story keys, opens/updates "
            "its batch PR under the hygiene preflight (reusing 'deploy "
            "batch-pr''s own machinery), polls every fired required_check "
            "landing rule exactly once, refuses on a red check or an "
            "unacknowledged advisory finding, and otherwise merges the PR "
            "-- retiring its branch and fast-forwarding the loop home in the same "
            "run -- with no human in the sequencing loop. A rebase merge "
            "omits the merge subject; a rebase commit carries none of ours."
        ),
    )
    parser.add_argument("slug", help="The BMAD project slug.")
    parser.add_argument(
        "--retire-live-branch",
        action="store_true",
        default=False,
        help=(
            "Override refusal (Story 4.11): retire (delete) the loop-home "
            "station branch even while this slug's bmad-loop run is still "
            "live -- a supervisor confirmed alive with the run not yet "
            "finished, or a run whose journal/state could not be read far "
            "enough to prove it is NOT live. Without this flag, a live "
            "run downgrades a policy-true landing_branch_retirement to "
            "False for this invocation only (never mutating policy) and "
            "reports MRS-LAND-008. The merge itself always proceeds either "
            "way -- this flag affects ONLY whether the branch is retired "
            "afterward, never whether the wave lands."
        ),
    )
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    parser.set_defaults(handler=run_land)


def _required_check_ack_key(rule_name: str, required_check: str, slug: str) -> str:
    """The acknowledgement key a still-pending required check must appear
    under in ``cli/init.py``'s shared ack store before ``land`` will merge
    over it. Code review (2026-08-06, both reviewers independently, the
    single most severe finding against this story): the ORIGINAL version
    checked the bare ``MRS-LAND-005`` finding CODE against the ack set --
    since that code never varies by rule/check/project, a single
    ``marshal preflight --acknowledge MRS-LAND-005`` permanently disabled
    the pending-check merge gate for EVERY project, rule, and check,
    forever, directly contradicting this module's own "re-entrant, never
    silently treated as passing" design. Scoped to ``slug``/``rule_name``/
    ``required_check`` so one acknowledgement only ever bypasses the ONE
    still-pending check it names."""
    return f"{_MRS_LAND_005}:{slug}:{rule_name}:{required_check}"


def _evaluate_required_checks(
    landing_rules: tuple,
    changed_paths: tuple[str, ...],
    forge: ForgePort,
    repo_ref: ForgeRef,
    head_sha: str,
    slug: str,
) -> tuple[list[dict[str, object]], list[Finding], list[Finding], tuple[str, ...]]:
    """Story 4.8's OWN required-check poll (see this module's own docstring
    for why it is a SEPARATE evaluation from ``_evaluate_hygiene``'s
    already-shipped one): one ``ForgePort.check_run_status`` call per fired
    ``required_check`` rule, never a wait loop. Evaluated over ALL of
    ``landing_rules`` carrying a ``required_check`` (code review, 2026-08-06,
    both reviewers independently: a rule declaring BOTH ``label`` and
    ``required_check`` -- ``core.landing.LandingRule`` explicitly permits
    this -- previously never reached this function at all when it was
    called only over the required-check subset for GATING and separately
    excluded from ``_evaluate_hygiene``'s label-only subset, so its label
    silently never fired even after the check passed; this function now
    ALSO returns ``fired_labels`` for exactly this case, folded into the
    caller's label set alongside ``_evaluate_hygiene``'s own).

    Returns ``(report, error_findings, warn_findings, fired_labels)`` --
    ``"success"`` is satisfied, produces no finding, and fires the rule's
    own ``label`` (if any); a real, non-``"success"`` conclusion (or a
    ``ForgeCommandError``, treated identically: this run could not
    positively confirm success either way) is ``MRS-LAND-004``
    (``Verdict.GATE_FAILED``); ``None`` (not yet concluded) is
    ``MRS-LAND-005`` (``Verdict.WARN``, re-entrant -- AD-8's "an
    unevaluable/pending signal is NOT-YET-SAFE-TO-ACT, never silently
    treated as passing"), scoped via ``Finding.path`` to
    ``_required_check_ack_key`` so an acknowledgement is
    rule/check/project-specific. A wave with zero applicable
    ``required_check`` rules makes zero ``check_run_status`` calls (Task
    4's own AC)."""
    report: list[dict[str, object]] = []
    error_findings: list[Finding] = []
    warn_findings: list[Finding] = []
    fired_labels: list[str] = []
    for rule in landing_rules:
        if rule.required_check is None or not rule_applies(rule, changed_paths):
            continue
        try:
            status = forge.check_run_status(repo_ref, ForgeRef(head_sha), ForgeRef(rule.required_check))
        except ForgeCommandError as exc:
            report.append({"rule": rule.name, "required_check": rule.required_check, "status": None})
            error_findings.append(
                Finding(
                    code=_MRS_LAND_004,
                    severity=Severity.ERROR,
                    message=(
                        f"cannot evaluate required_check {rule.required_check!r} "
                        f"(rule {rule.name!r}) on {head_sha!r} -- refusing to "
                        f"merge: {exc}"
                    ),
                )
            )
            continue
        report.append({"rule": rule.name, "required_check": rule.required_check, "status": status})
        if status == "success":
            if rule.label is not None:
                fired_labels.append(rule.label)
            continue
        if status is None:
            warn_findings.append(
                Finding(
                    code=_MRS_LAND_005,
                    severity=Severity.WARN,
                    message=(
                        f"required check {rule.required_check!r} (rule "
                        f"{rule.name!r}) has not yet concluded on {head_sha!r} "
                        "-- re-run 'marshal land' once it has, or "
                        "acknowledge "
                        f"{_required_check_ack_key(rule.name, rule.required_check, slug)!r} "
                        "via 'marshal preflight --acknowledge' to merge "
                        "anyway"
                    ),
                    path=_required_check_ack_key(rule.name, rule.required_check, slug),
                )
            )
        else:
            error_findings.append(
                Finding(
                    code=_MRS_LAND_004,
                    severity=Severity.ERROR,
                    message=(
                        f"required check {rule.required_check!r} (rule "
                        f"{rule.name!r}) is {status!r} (not 'success') on "
                        f"{head_sha!r} -- refusing to merge"
                    ),
                )
            )
    return report, error_findings, warn_findings, tuple(fired_labels)


def _downgrade_loop_head_branch_delete(head_branch: str, delete_branch: bool, findings: list[Finding]) -> bool:
    if delete_branch and head_branch.startswith("loop/"):
        findings.append(
            Finding(
                code=_MRS_LAND_012,
                severity=Severity.WARN,
                message=(
                    f"landing never deletes protected station branch "
                    f"{head_branch!r} (AD-47, amended 2026-10-04) -- the "
                    "merge proceeds without --delete-branch"
                ),
            )
        )
        return False
    return delete_branch


def _branch_retired_from_remote(
    vcs: VcsPort,
    git_repo_root: Path,
    head_branch: str,
    *,
    landing_branch_retirement: bool,
    merge_requested_delete: bool,
    findings: list[Finding],
) -> bool | None:
    if not landing_branch_retirement:
        return False
    try:
        still_on_remote = vcs.remote_branch_exists(git_repo_root, head_branch)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code=_MRS_LAND_003,
                severity=Severity.WARN,
                message=(
                    f"branch retirement for {head_branch!r} could not be confirmed from origin (git ls-remote): {exc}"
                ),
            )
        )
        return None
    if still_on_remote:
        if merge_requested_delete:
            findings.append(
                Finding(
                    code=_MRS_LAND_013,
                    severity=Severity.WARN,
                    message=(
                        f"{head_branch!r} is still listed on origin after "
                        "merge -- branch_retired recorded as false (AD-40)"
                    ),
                )
            )
        return False
    return True


def run_land(
    args: argparse.Namespace,
    *,
    vcs: CommittingVcs | None = None,
    fs: FsPort | None = None,
    forge: ForgePort | None = None,
    harness: HarnessPort | None = None,
    process: ProcessPort | None = None,
    clock: ClockPort | None = None,
    context: MarshalContext | None = None,
) -> int:
    # Story 5.6 (FR-65/AD-50): `context`, if `cli/main.py`'s dispatch
    # resolved one, is accepted but deliberately UNUSED here -- proving the
    # "resolved once at the front door" plumbing reaches this handler
    # without retrofitting its own internal policy/home-path derivation
    # (see this story's own Design Notes; `cli/main.py`'s module docstring
    # names the exact three already-shipped commands this applies to).
    del context
    # Local imports -- see this module's own docstring for why cli/deploy.py
    # and cli/init.py are never imported at module level here.
    from .deploy import (
        _BATCH_PR_WRITE_KIND,
        _batch_pr_body,
        _batch_pr_redact,
        _batch_pr_title,
        _deploy_writer_id,
        _DeployRun,
        _evaluate_hygiene,
        _gather_gate_verdicts,
        _land_redact_text,
        _malformed_landing_fallback,
        _malformed_landing_policy_key,
        _reconcile_open_intents,
    )
    from .init import _ack_state_path, _home_path, _read_acknowledged

    vcs = vcs if vcs is not None else GitVcs()
    fs = fs if fs is not None else LocalFs()
    forge = forge if forge is not None else GhForge()
    harness = harness if harness is not None else resolve_loop_runner()
    process = process if process is not None else PosixProcess()
    clock = clock if clock is not None else SystemClock()

    slug = args.slug
    findings: list[Finding] = []
    data: dict[str, object] = {
        "slug": slug,
        "opened": False,
        "updated": False,
        "merged": False,
    }

    if not policy.is_valid_project_slug(slug):
        findings.append(
            Finding(
                code="MRS-POLICY-006",
                severity=Severity.ERROR,
                message=(
                    f"malformed project slug {slug!r} -- must be one safe "
                    "path segment (letters, digits, '.', '_', '-'; not '.' "
                    "or '..'; at most 255 characters)"
                ),
            )
        )
        return _emit(args, data, findings)

    root = repo_root()
    home = _home_path(slug)
    head_branch = f"loop/{slug}"
    data["branch"] = head_branch

    try:
        git_repo_root = vcs.repo_common_root(home)
        branch_ok = vcs.branch_exists(git_repo_root, head_branch)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code=_MRS_LAND_001,
                severity=Severity.ERROR,
                message=(f"cannot resolve the loop-home station branch {head_branch!r} for {slug!r}'s landing: {exc}"),
            )
        )
        return _emit(args, data, findings)
    if not branch_ok:
        findings.append(
            Finding(
                code=_MRS_LAND_001,
                severity=Severity.ERROR,
                message=f"{head_branch!r} does not exist -- nothing to land for {slug!r}",
            )
        )
        return _emit(args, data, findings)

    project_data: Mapping[str, object] = {}
    if policy.is_valid_project_slug(slug):
        candidate = conventional_project_policy_path(slug)
        try:
            present = candidate.is_file()
        except OSError:
            present = True
        if present:
            try:
                project_data = _read_project_policy(candidate)
            except PolicyIOError as exc:
                findings.append(exc.finding)
                return _emit(args, data, findings)
    effective, policy_findings = policy.compose(project_slug=slug, project=project_data, flags={})
    findings.extend(policy_findings)

    # The malformed-landing_rules-hard-refuses precondition -- copied
    # verbatim from `batch-pr`'s own P1 review fix (`cli/deploy.py::
    # run_batch_pr`): `core/policy.py::compose` never raises, so a
    # malformed `landing_rules` layer degrades to an EMPTY rule set unless
    # refused here, before that empty set is ever trusted. Story 61.1
    # (CAP-271): a malformed `landing_base_branch` degrades to `main` -- a
    # landing onto a base nobody declared -- and refuses the same way.
    malformed = _malformed_landing_policy_key(policy_findings)
    if malformed is not None:
        findings.append(
            Finding(
                code=_MRS_LAND_002,
                severity=Severity.ERROR,
                message=(
                    f"refusing to land {head_branch!r}: policy composition "
                    f"reported a malformed {malformed!r} layer above -- "
                    f"proceeding would silently use {_malformed_landing_fallback(malformed, effective)} "
                    "instead of the project's declared one; fix "
                    "the malformed layer and re-run land"
                ),
            )
        )
        return _emit(args, data, findings)

    base = effective.landing_base_branch.value
    template = effective.merge_subject_template.value
    landing_rules = effective.landing_rules.value
    merge_strategy = effective.landing_merge_strategy.value
    landing_branch_retirement = effective.landing_branch_retirement.value
    delete_branch = landing_branch_retirement
    resync_enabled = effective.landing_resync.value
    data["base"] = base

    # Story 82.2: the ONE liveness verdict for this slug's own bmad-loop run,
    # shared by the retirement gate (Story 4.11) and the three
    # `_resync_home_branch` exits (DW-FU-4-12) -- gathered at most once, and
    # only when a caller actually needs it (a project with retirement off and
    # resync off triggers no new I/O). It gathers the SAME facts `marshal
    # status` already gathers (`cli/status.py::_gather_home_facts`, reused
    # verbatim, never re-derived independently here) and checks them with
    # `core/status.py::is_run_live`. `_gather_home_facts`/`_latest_run_dir`/
    # `_resolve_harness_run_id_for_resume` are imported LOCALLY, the same
    # load-order-cycle reason every other cross-module import in this
    # function already documents.
    run_live_verdict: list[bool] = []

    def home_run_live() -> bool:
        if not run_live_verdict:
            from .loop_run import _latest_run_dir, _resolve_harness_run_id_for_resume
            from .status import _gather_home_facts

            run_live_verdict.append(
                is_run_live(
                    _gather_home_facts(
                        fs=fs,
                        harness=harness,
                        process=process,
                        clock=clock,
                        home=home,
                        slug=slug,
                        branch=head_branch,
                        latest_run_dir=_latest_run_dir,
                        resolve_harness_run_id=_resolve_harness_run_id_for_resume,
                    )
                )
            )
        return run_live_verdict[0]

    def resync_home() -> bool | None:
        # `run_live` is only computed once `_resync_home_branch` would act
        # at all (resync on, `merge` strategy) -- the same early return the
        # function itself keeps -- so a no-op resync never gathers.
        return _resync_home_branch(
            vcs,
            resync_enabled,
            merge_strategy,
            git_repo_root,
            home,
            base,
            head_branch,
            findings,
            run_live=resync_enabled and merge_strategy == "merge" and home_run_live(),
        )

    # --- wave discovery (byte-for-byte batch-pr's own sequence) ---------
    # Both branches by their full refname (Story 61.1): a tag named like
    # either would otherwise stand in for it.
    head_ref, base_ref = local_branch_ref(head_branch), local_branch_ref(base)
    try:
        merge_base_sha = vcs.merge_base(git_repo_root, head_ref, base_ref)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DEPLOY-007",
                severity=Severity.ERROR,
                message=(f"cannot compute the merge base of {head_branch!r} and {base!r}: {exc}"),
            )
        )
        return _emit(args, data, findings)
    try:
        wave_subjects = vcs.commit_subjects(git_repo_root, f"{merge_base_sha}..{head_ref}")
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DEPLOY-007",
                severity=Severity.ERROR,
                message=(f"cannot enumerate commits between {merge_base_sha!r} and {head_branch!r}: {exc}"),
            )
        )
        return _emit(args, data, findings)
    wave_keys = sorted(promotion.merged_story_keys(wave_subjects, template, slug))
    data["wave"] = [str(key) for key in wave_keys]

    if not wave_keys:
        # Clean no-op -- nothing merged since the last landing. Still
        # resyncs the loop-home's own station branch to origin/<base>
        # (FR-173, Story 4.12) -- this is the story's own PRIMARY scenario:
        # between-runs drift accumulates unobserved exactly here, whether
        # or not this invocation finds anything new to land.
        home_current = resync_home()
        if home_current is not None:
            data["home_current"] = home_current
        return _emit(args, data, findings)

    try:
        base_subjects = vcs.commit_subjects(git_repo_root, base_ref)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code=_MRS_LAND_003,
                severity=Severity.WARN,
                message=f"could not read commit subjects on {base_ref}: {exc}",
            )
        )
        base_subjects = ()
    already_landed_keys = promotion.merged_story_keys(base_subjects, template, slug)

    deploy_run = _DeployRun(fs, root, slug, _deploy_writer_id("land"))
    _reconcile_open_intents(
        fs,
        root,
        slug,
        kind=_LAND_MERGE_PR_KIND,
        confirmed_story_keys=already_landed_keys,
        evidence_note=f"story key now reachable in {base!r}'s own commit history",
        deploy_run=deploy_run,
        findings=findings,
    )
    # AD-6 (marshal Story 139.6): an earlier run that stopped between a plan mark's intent and its outcome is closed once
    # the plan reads `done` in the tickets this checkout holds, never marked again for its sake.
    try:
        plans_done = done_ticket_keys(ticket_tree.read_statuses(root, slug))
    except ticket_tree.TicketTreeError, planning_store.PlanningStoreError:
        plans_done = frozenset()
    _reconcile_open_intents(
        fs,
        root,
        slug,
        kind=_LAND_PLAN_MARK_KIND,
        confirmed_story_keys=plans_done,
        evidence_note=_EVIDENCE_PLAN_DONE,
        deploy_run=deploy_run,
        findings=findings,
    )

    if wave_keys and all(key in already_landed_keys for key in wave_keys):
        # This wave already landed -- reused BATCH-PR's own already-landed
        # shortcut (never a fresh create_pr/update_pr). This run's only job
        # is confirming/retiring the branch and resyncing (the story's own
        # Always bullet).
        data["already_landed"] = True
        data["merged"] = True
        try:
            repo_ref = ForgeRef(forge_repo())
            existing = forge.find_open_pr(repo_ref, ForgeRef(head_branch))
        except ForgeCommandError as exc:
            findings.append(
                Finding(
                    code="MRS-DEPLOY-014",
                    severity=Severity.ERROR,
                    message=f"cannot look up an existing PR for {head_branch!r}: {exc}",
                )
            )
            data["branch_retired"] = None
        else:
            if existing is not None and existing.base != base:
                findings.append(
                    Finding(
                        code=_MRS_LAND_003,
                        severity=Severity.WARN,
                        message=(
                            f"{head_branch!r}'s wave is already reachable in "
                            f"{base!r}, but open PR #{existing.number} targets "
                            f"{existing.base!r}, not this landing base -- branch "
                            "retirement was not confirmed"
                        ),
                    )
                )
                data["branch_retired"] = None
            elif existing is not None:
                # The forge still shows an open PR for this head branch --
                # ForgePort has no standalone "delete this branch"
                # primitive (deliberately, see this story's own Design
                # Notes), so this run has no remaining forge-side action to
                # retire it through.
                findings.append(
                    Finding(
                        code=_MRS_LAND_003,
                        severity=Severity.WARN,
                        message=(
                            f"{head_branch!r}'s wave is already reachable in "
                            f"{base!r}, but PR #{existing.number} is still "
                            "open on the forge -- branch retirement could not "
                            "be confirmed or re-driven through ForgePort"
                        ),
                    )
                )
                data["branch_retired"] = None
            else:
                data["branch_retired"] = _branch_retired_from_remote(
                    vcs,
                    git_repo_root,
                    head_branch,
                    landing_branch_retirement=landing_branch_retirement,
                    merge_requested_delete=False,
                    findings=findings,
                )
        promoted = _promote_deferred_work(fs, vcs, root, slug, wave_keys, clock, deploy_run, findings)
        if promoted:
            data["deferred_work_promoted"] = list(promoted)
        data["plans_marked_done"] = list(
            _mark_wave_plans_done(vcs, git_repo_root, slug, wave_keys, deploy_run, findings)
        )
        home_current = resync_home()
        if home_current is not None:
            data["home_current"] = home_current
        return _emit(args, data, findings)

    # --- PR open/update+labels (byte-for-byte batch-pr's own sequence) --
    try:
        head_sha = vcs.resolve_ref(git_repo_root, head_branch)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DEPLOY-007",
                severity=Severity.ERROR,
                message=f"cannot resolve {head_branch!r}'s own tip: {exc}",
            )
        )
        return _emit(args, data, findings)

    try:
        home_head_sha = vcs.worktree_head_sha(home)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DEPLOY-017",
                severity=Severity.ERROR,
                message=(
                    f"cannot confirm {home}'s own checked-out commit before "
                    f"gathering changed files for {head_branch!r}: {exc}"
                ),
            )
        )
        return _emit(args, data, findings)
    if home_head_sha != head_sha:
        findings.append(
            Finding(
                code="MRS-DEPLOY-017",
                severity=Severity.ERROR,
                message=(
                    f"{home}'s checked-out commit ({home_head_sha!r}) does not "
                    f"match {head_branch!r}'s resolved tip ({head_sha!r}) -- "
                    "refusing to trust changed_files against a possibly stale "
                    f"or detached worktree; re-sync {home} and re-run land"
                ),
            )
        )
        return _emit(args, data, findings)

    try:
        changed_paths = vcs.changed_files(git_repo_root, home, base=base_ref)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DEPLOY-007",
                severity=Severity.ERROR,
                message=f"cannot gather {head_branch!r}'s changed files against {base!r}: {exc}",
            )
        )
        return _emit(args, data, findings)

    try:
        repo_ref = ForgeRef(forge_repo())
    except ForgeCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DEPLOY-014",
                severity=Severity.ERROR,
                message=f"cannot resolve the forge repository for {head_branch!r}: {exc}",
            )
        )
        return _emit(args, data, findings)
    head_branch_ref = ForgeRef(head_branch)

    # `_evaluate_hygiene` is reused VERBATIM for the PR-open/update gate
    # (the story's own Always bullet), but only over the LABEL-only rules
    # (`required_check is None`) -- a rule that ALSO carries a
    # `required_check` is evaluated EXCLUSIVELY by this module's own
    # `_evaluate_required_checks` below, never by both. `_evaluate_hygiene`
    # treats a check that has merely not concluded yet identically to a
    # real failure (an ERROR-tier block, unconditionally) -- reusing it
    # unfiltered for `land` would make this module's own idempotent,
    # re-entrant "pending -> WARN, re-run later" merge gate (this story's
    # whole reason to exist, per its own Design Notes) permanently
    # unreachable for any rule that also feeds hygiene: hygiene would
    # always refuse first, before the PR that step 2 gates even exists.
    label_only_rules = tuple(rule for rule in landing_rules if rule.required_check is None)
    hygiene_report, blocking_findings, hygiene_fired_labels = _evaluate_hygiene(
        label_only_rules, changed_paths, forge, repo_ref, head_sha
    )
    data["hygiene_rules"] = hygiene_report
    if blocking_findings:
        findings.extend(blocking_findings)
        return _emit(args, data, findings)

    # --- required-check satisfaction: evaluated HERE (one poll, before the
    # PR write) rather than after it -- `check_run_status` needs only
    # `head_sha`, not the PR's existence, and computing it now (rather than
    # after labels are applied) lets a rule carrying BOTH `label` AND
    # `required_check` still fire its label below, folded into the SAME
    # `add_labels` call `_evaluate_hygiene`'s own labels go through (code
    # review, 2026-08-06, both reviewers independently: a combined rule's
    # label previously never fired at all under `land`, since it was
    # excluded from `label_only_rules` above and the required-check path
    # never collected labels). The gate below (after the PR write) reuses
    # these SAME results -- never a second poll.
    from pyforge.core.gate_flags import apply_gate, list_skipped

    red_ci = apply_gate("marshal_red_ci")
    if red_ci.skipped:
        required_report: list[dict[str, object]] = []
        required_errors: list[Finding] = []
        required_warnings: list[Finding] = []
        required_fired_labels: tuple[str, ...] = ()
        data["required_checks"] = required_report
        data["skipped_gates"] = list(list_skipped())
        print(red_ci.record)
    else:
        (
            required_report,
            required_errors,
            required_warnings,
            required_fired_labels,
        ) = _evaluate_required_checks(landing_rules, changed_paths, forge, repo_ref, head_sha, slug)
        data["required_checks"] = required_report
    fired_labels = hygiene_fired_labels + required_fired_labels

    gate_verdicts = _gather_gate_verdicts(fs, root, slug)
    title_redacted = _batch_pr_redact(_batch_pr_title(slug, wave_keys))
    body_redacted = _batch_pr_redact(_batch_pr_body(wave_keys, gate_verdicts))
    if title_redacted is None or body_redacted is None:
        findings.append(
            Finding(
                code="MRS-DEPLOY-014",
                severity=Severity.ERROR,
                message="cannot redact the PR title/body -- refusing to write unredacted text through ForgePort",
            )
        )
        return _emit(args, data, findings)

    try:
        existing = forge.find_open_pr(repo_ref, head_branch_ref)
    except ForgeCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DEPLOY-014",
                severity=Severity.ERROR,
                message=f"cannot look up an existing PR for {head_branch!r}: {exc}",
            )
        )
        return _emit(args, data, findings)

    if existing is not None and existing.base != base:
        findings.append(
            Finding(
                code="MRS-DEPLOY-018",
                severity=Severity.ERROR,
                message=(
                    f"an open PR #{existing.number} already exists for "
                    f"{head_branch!r}, but targets base {existing.base!r}, "
                    f"not the policy-declared {base!r} -- refusing to update "
                    "a PR that may belong to an unrelated intent"
                ),
            )
        )
        return _emit(args, data, findings)

    _reconcile_open_intents(
        fs,
        root,
        slug,
        kind=_BATCH_PR_WRITE_KIND,
        confirmed_story_keys=set(),
        evidence_note="find_open_pr now shows a PR reflecting this content",
        deploy_run=deploy_run,
        findings=findings,
    )

    try:
        head_sha_now = vcs.resolve_ref(git_repo_root, head_branch)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DEPLOY-016",
                severity=Severity.ERROR,
                message=f"cannot reconfirm {head_branch!r}'s own tip immediately before the PR write: {exc}",
            )
        )
        return _emit(args, data, findings)
    if head_sha_now != head_sha:
        findings.append(
            Finding(
                code="MRS-DEPLOY-016",
                severity=Severity.ERROR,
                message=(
                    f"{head_branch!r} moved (from {head_sha!r} to "
                    f"{head_sha_now!r}) during hygiene evaluation -- refusing "
                    "to open/update a PR for content the hygiene preflight "
                    "never vetted; re-run land"
                ),
            )
        )
        return _emit(args, data, findings)

    pr_action = "create_pr" if existing is None else "update_pr"
    pr_intent_id = deploy_run.write(
        findings,
        kind=_BATCH_PR_WRITE_KIND,
        phase=Phase.INTENT,
        payload={"action": pr_action, "story_keys": [str(key) for key in wave_keys]},
    )
    try:
        if existing is None:
            pr = forge.create_pr(repo_ref, ForgeRef(base), head_branch_ref, title_redacted, body_redacted)
            data["opened"] = True
        else:
            pr = forge.update_pr(repo_ref, existing.number, title_redacted, body_redacted)
            data["updated"] = True
    except ForgeCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DEPLOY-014",
                severity=Severity.ERROR,
                message=f"cannot open/update the PR for {head_branch!r}: {exc}",
            )
        )
        return _emit(args, data, findings)

    data["pr_number"] = pr.number
    data["pr_url"] = pr.url
    if pr_intent_id is not None:
        deploy_run.write(
            findings,
            kind=_BATCH_PR_WRITE_KIND,
            phase=Phase.OUTCOME,
            payload={
                "action": pr_action,
                "story_keys": [str(key) for key in wave_keys],
                "pr_number": pr.number,
            },
            intent_id=pr_intent_id,
        )

    deduped_labels = tuple(sorted(set(fired_labels)))
    data["labels_applied"] = []
    if deduped_labels:
        try:
            forge.add_labels(repo_ref, pr.number, deduped_labels)
        except ForgeCommandError as exc:
            findings.append(
                Finding(
                    code="MRS-DEPLOY-031",
                    severity=Severity.WARN,
                    message=(
                        f"PR #{pr.number} opened/updated, but applying label(s) {list(deduped_labels)} failed: {exc}"
                    ),
                )
            )
        else:
            data["labels_applied"] = list(deduped_labels)

    # --- required-check merge gate: reuses the results `_evaluate_
    # required_checks` already computed above (one poll per invocation --
    # never re-polled here). Every warning is always folded into `findings`
    # (code review, 2026-08-06, Edge Case Hunter: the original version only
    # did this inside the `if required_warnings and not required_errors`-
    # shaped branch below, so a WARN for one still-pending rule was
    # silently dropped whenever an UNRELATED rule's check had already
    # failed) -- independent of whether an unrelated rule's check also
    # failed outright.
    findings.extend(required_warnings)
    if required_errors:
        findings.extend(required_errors)
        return _emit(args, data, findings)

    # --- acknowledgement gate (reuses cli/init.py's shared store) -------
    # Each WARN's own `path` carries its `_required_check_ack_key` scope
    # (rule/check/project-specific -- see that function's own docstring for
    # why the bare finding CODE alone must never be the ack key).
    if required_warnings:
        ack_path = _ack_state_path()
        acknowledged = _read_acknowledged(fs, ack_path)
        blocked = False
        for warn_finding in required_warnings:
            if warn_finding.path not in acknowledged:
                blocked = True
                findings.append(
                    Finding(
                        code=_MRS_LAND_006,
                        severity=Severity.ERROR,
                        message=(
                            f"required-check finding {warn_finding.path!r} "
                            "from this run's own evaluation is not "
                            "acknowledged -- acknowledge it via 'marshal "
                            f"preflight --acknowledge {warn_finding.path}' "
                            "or wait for the check to conclude; refusing to "
                            "merge"
                        ),
                    )
                )
        if blocked:
            return _emit(args, data, findings)

    # --- liveness gate (Story 4.11): a policy-true delete_branch is never
    # honored while THIS slug's own bmad-loop run is still using
    # head_branch -- confirmed 2026-08-09 against a live 9-story run,
    # avoided only because a human read the source first. Asks
    # `home_run_live()` (defined above -- the SAME facts `marshal status`
    # already gathers, never re-derived independently here) ONLY when
    # `delete_branch` is already True -- a project whose
    # `landing_branch_retirement` is False triggers no new I/O and no new
    # finding from this gate, unchanged from before this story. Since Story
    # 82.2 the same memoised verdict also feeds `resync_home()`.
    #
    # This check-then-act window (code review, 2026-08-09, both reviewers
    # independently) is intentionally left OPEN rather than re-verified
    # immediately before `forge.merge_pr` below: unlike `expected_head_sha`
    # (closed FORGE-SIDE, atomically, by `--match-head-commit` over a
    # required-check poll that can span minutes), there is no equivalent
    # atomic primitive for "this branch's run is still live" -- true
    # closure needs a cross-process lock between `land` and the bmad-loop
    # supervisor, out of this story's scope. The remaining window is one
    # local `deploy_run.write` journal call (no network, no polling) before
    # `merge_pr` is invoked -- as tight as this function's own established
    # intent-before/outcome-after ordering (AD-6) already places it.
    if delete_branch and not args.retire_live_branch:
        if home_run_live():
            # Downgraded for THIS invocation's merge_pr call/journal payload
            # only -- never writes back to the on-disk `landing_branch_
            # retirement` policy value itself.
            delete_branch = False
            findings.append(
                Finding(
                    code=_MRS_LAND_008,
                    severity=Severity.WARN,
                    message=(
                        f"{slug!r}'s bmad-loop run is still using "
                        f"{head_branch!r} -- skipping branch retirement "
                        "this run (the merge still proceeds); pass "
                        "--retire-live-branch to retire it anyway"
                    ),
                )
            )

    delete_branch = _downgrade_loop_head_branch_delete(head_branch, delete_branch, findings)

    # --- merge + retire (one ForgePort call), journaled intent-before/ ---
    # outcome-after (AD-6). `expected_head_sha=head_sha` (code review,
    # 2026-08-06, both reviewers independently, the single most severe
    # finding against this story): `head_sha` is the SAME commit
    # `head_sha_now != head_sha` above already reconfirmed immediately
    # before the PR write, and the one this run's required-check poll
    # actually evaluated -- `merge_pr`'s own `--match-head-commit` refuses
    # atomically, forge-side, if a commit lands on the branch anywhere
    # between that poll and this call, closing the exact TOCTOU window a
    # bare PR-number merge would leave open.
    # Render the merge subject (AD-24, Story 5.10) -- the SAME already-
    # shipped `identity.render_merge_subject` `deploy land-story` already
    # uses, from the wave's primary (lowest-sorted) key (`wave_keys[0]`; see
    # this story's own Design Notes for why a single key, not all wave
    # keys) -- never hand-typed, never a separate pre-merge PR-title-edit
    # call.
    # A rebase commit carries no subject of ours (DW-5-10-3).
    if merge_strategy == "rebase":
        subject = None
    else:
        subject = identity.render_merge_subject(wave_keys[0], template, slug)
    data["subject"] = subject

    merge_intent_id = deploy_run.write(
        findings,
        kind=_LAND_MERGE_PR_KIND,
        phase=Phase.INTENT,
        payload={
            "action": "merge_pr",
            "story_keys": [str(key) for key in wave_keys],
            "pr_number": pr.number,
            "strategy": merge_strategy,
            "expected_head_sha": head_sha,
            "delete_branch": delete_branch,
        },
    )
    try:
        forge.merge_pr(
            repo_ref,
            pr.number,
            ForgeRef(merge_strategy),
            expected_head_sha=ForgeRef(head_sha),
            delete_branch=delete_branch,
            subject=None if subject is None else ForgeRef(subject),
        )
    except ForgeCommandError as exc:
        findings.append(
            Finding(
                code=_MRS_LAND_007,
                severity=Severity.ERROR,
                message=f"merge of PR #{pr.number} failed: {exc}",
            )
        )
        return _emit(args, data, findings)

    data["merged"] = True
    retired = _branch_retired_from_remote(
        vcs,
        git_repo_root,
        head_branch,
        landing_branch_retirement=landing_branch_retirement,
        merge_requested_delete=delete_branch,
        findings=findings,
    )
    data["branch_retired"] = retired
    if merge_intent_id is not None:
        deploy_run.write(
            findings,
            kind=_LAND_MERGE_PR_KIND,
            phase=Phase.OUTCOME,
            payload={
                "action": "merge_pr",
                "story_keys": [str(key) for key in wave_keys],
                "pr_number": pr.number,
                "strategy": merge_strategy,
                "delete_branch": delete_branch,
            },
            intent_id=merge_intent_id,
        )

    promoted = _promote_deferred_work(fs, vcs, root, slug, wave_keys, clock, deploy_run, findings)
    if promoted:
        data["deferred_work_promoted"] = list(promoted)
    data["plans_marked_done"] = list(_mark_wave_plans_done(vcs, git_repo_root, slug, wave_keys, deploy_run, findings))

    # One journal OBSERVATION entry recording checks required/passed, what
    # merged, and under whose authority (the story's own Always bullet) --
    # redacted at capture via `_land_redact_text`, reused rather than
    # reimplemented (AD-34).
    required_summary = _land_redact_text(json.dumps([entry["required_check"] for entry in required_report]))
    deploy_run.write(
        findings,
        kind=_LAND_OBSERVATION_KIND,
        phase=Phase.OBSERVATION,
        payload={
            "story_keys": [str(key) for key in wave_keys],
            "pr_number": pr.number,
            "checks_required": required_summary,
            "checks_passed": True,
            "merge_strategy": merge_strategy,
            "branch_retired": retired,
            "authority": "marshal land (automated)",
        },
    )

    home_current = resync_home()
    if home_current is not None:
        data["home_current"] = home_current

    return _emit(args, data, findings)


def _promote_deferred_work(
    fs: FsPort,
    vcs: CommittingVcs,
    root: Path,
    slug: str,
    wave_keys: list[StoryKey],
    clock: ClockPort,
    deploy_run: "_DeployRun",
    findings: list[Finding],
) -> tuple[str, ...]:
    """FR-175 (Story 4.13): promotes each landing story's Tier-3
    ``review-budget-followup`` deferral -- bmad-loop's own follow-up-review
    damping safety valve, written to the gitignored ``implementation-
    artifacts/deferred-work.md`` (``planning_store.execution_dir``) -- into the
    tracked ``deferred-work-ledger.md`` of the station's initiative folder
    (``planning_store.initiative_dir``, marshal Story 139.6), at the moment
    ``wave_keys`` is confirmed landed. Mirrors the shape of the spec promotion marshal
    Story 139.25 retired (AD-42): a cheap unlocked read,
    the pure ``core.deferred_work`` classify/render core, THEN a lock ->
    write -> commit -> intent/outcome-journal sequence for the write alone.

    Reads both files fresh via ``fs.read_text`` (never a cached copy, per
    this story's own Boundaries) and returns ``()`` -- no lock acquired, no
    write, no finding -- when the Tier-3 file is absent/empty, no Tier-3
    block parses, or every parsed candidate is already promoted
    (``core.deferred_work.deferrals_to_promote``'s own idempotency check:
    a promoted id already present as a COMPLETE token anywhere in the
    tracked ledger's text -- never a bare substring test, which would
    false-positive on a prefix collision like ``"DW-FU-1-1"`` vs
    ``"DW-FU-1-10"`` -- is never re-appended). This single-shared-file
    idempotency check is simpler than that promotion's own
    per-path uncommitted-changes guard by design (see this story's
    Design Notes for the deviation and its rationale) -- this operation
    reads, writes, AND commits the one shared ledger file within this one
    call, unlike that promotion's per-story tracked-file copies, which a
    separate, earlier, possibly-crashed invocation could have left
    uncommitted.

    A MISSING tracked ledger (no file at all -- a brand-new project) is
    treated as an empty one and bootstrapped on write (review finding,
    2026-08-10): the very first promotion for such a project must not be a
    silent, permanent no-op. A tracked ledger that EXISTED at the first,
    unlocked read but is gone by the time the lock is held is a different,
    genuinely anomalous case -- a concurrent deletion -- and is reported
    (``MRS-LAND-010`` WARN) rather than silently resurrected from stale
    pre-lock content.

    Otherwise: acquires an advisory lock on the tracked ledger path itself
    (a sibling ``.lock`` file, as that promotion locked its
    ``specs_dir``), re-reads and re-filters under the lock (closing
    the window against a concurrent writer), appends every candidate's
    ``render_ledger_entry`` text, writes the whole file atomically, commits
    it in its OWN dedicated commit (never folded into any other write this
    run makes), and journals intent-before/outcome-after
    (``_LAND_DEFERRED_WORK_KIND``, the intent/outcome shape of ``cli/deploy.py``'s
    own kinds). Lock contention or a ``commit_paths`` failure fires ONE
    ``MRS-LAND-010`` WARN and returns ``()`` -- never blocking ``land``'s
    own exit code (the wave's own landing already succeeded by the time
    this best-effort step runs)."""
    # Marshal Story 139.6: the Tier-3 file stays under the station's execution folder and the tracked ledger is the
    # one the conversion leaves in the station's initiative folder, both found through `pyforge.core.planning_store`.
    # A project that names no station has neither, and the landing says so rather than doing nothing.
    try:
        tier3_path = planning_store.execution_dir(root, slug) / "deferred-work.md"
        tracked_path = planning_store.initiative_dir(root, slug) / "deferred-work-ledger.md"
    except planning_store.PlanningStoreError as exc:
        findings.append(
            Finding(
                code=_MRS_LAND_010,
                severity=Severity.WARN,
                message=f"the deferred work of {slug!r} cannot be promoted: it names no station's store: {exc}",
            )
        )
        return ()

    tier3_text = fs.read_text(tier3_path)
    if not tier3_text:
        return ()
    malformed = deferred_work.followup_deferral_malformed_count(tier3_text)
    if malformed:
        findings.append(
            Finding(
                code=_MRS_LAND_010,
                severity=Severity.WARN,
                message=(f"{malformed} follow-up deferral block(s) dropped: source_spec is not a story key"),
            )
        )
    candidates = deferred_work.parse_followup_deferrals(tier3_text)
    if not candidates:
        return ()

    tracked_text = fs.read_text(tracked_path)
    tracked_existed = tracked_text is not None
    if tracked_text is None:
        tracked_text = ""

    landing_keys = frozenset(wave_keys)
    if not deferred_work.deferrals_to_promote(candidates, landing_keys, tracked_text):
        return ()

    try:
        lock = fs.acquire_advisory_lock(tracked_path, timeout_s=_LAND_DEFERRED_WORK_LOCK_TIMEOUT_S)
    except FsError as exc:
        findings.append(
            Finding(
                code=_MRS_LAND_010,
                severity=Severity.WARN,
                message=(
                    f"cannot acquire the deferred-work-ledger lock on "
                    f"{str(tracked_path)!r} within "
                    f"{_LAND_DEFERRED_WORK_LOCK_TIMEOUT_S}s -- another land/"
                    f"promote is plausibly running concurrently for "
                    f"{slug!r}; nothing was promoted this run: {exc}"
                ),
            )
        )
        return ()

    try:
        fresh_tracked_text = fs.read_text(tracked_path)
        if fresh_tracked_text is None:
            if tracked_existed:
                findings.append(
                    Finding(
                        code=_MRS_LAND_010,
                        severity=Severity.WARN,
                        message=(
                            f"the tracked deferred-work ledger at "
                            f"{str(tracked_path)!r} existed moments ago but "
                            "is gone now -- skipping this run rather than "
                            "resurrecting it from stale pre-lock content"
                        ),
                    )
                )
                return ()
            fresh_tracked_text = ""
        to_promote = deferred_work.deferrals_to_promote(candidates, landing_keys, fresh_tracked_text)
        if not to_promote:
            return ()

        promoted_date = clock.now().date().isoformat()
        entry_text = "\n".join(
            deferred_work.render_ledger_entry(candidate, promoted_date=promoted_date) for candidate in to_promote
        )
        prefix = fresh_tracked_text.rstrip("\n")
        new_text = (prefix + "\n\n" if prefix else "") + entry_text
        try:
            fs.write_text_atomic(tracked_path, new_text)
        except FsError as exc:
            findings.append(
                Finding(
                    code=_MRS_LAND_010,
                    severity=Severity.WARN,
                    message=(f"cannot write the promoted deferred-work entries to {str(tracked_path)!r}: {exc}"),
                )
            )
            return ()

        promoted_ids = tuple(deferred_work.promoted_id(candidate.story_key) for candidate in to_promote)
        message = (
            f"marshal: promote {len(promoted_ids)} deferred-work "
            f"entr{'y' if len(promoted_ids) == 1 else 'ies'} for {slug!r}"
        )
        intent_id = deploy_run.write(
            findings,
            kind=_LAND_DEFERRED_WORK_KIND,
            phase=Phase.INTENT,
            payload={"action": "commit_paths", "promoted": list(promoted_ids)},
        )
        try:
            vcs.commit_paths(root, (tracked_path,), to_redacted_text(message))
        except VcsCommandError as exc:
            findings.append(
                Finding(
                    code=_MRS_LAND_010,
                    severity=Severity.WARN,
                    message=(
                        f"promoted deferred-work entries {list(promoted_ids)} "
                        f"written to {str(tracked_path)!r} but could not be "
                        f"committed: {exc}"
                    ),
                )
            )
            return ()
        if intent_id is not None:
            deploy_run.write(
                findings,
                kind=_LAND_DEFERRED_WORK_KIND,
                phase=Phase.OUTCOME,
                payload={
                    "action": "commit_paths",
                    "promoted": list(promoted_ids),
                    "commit_message": message,
                },
                intent_id=intent_id,
            )
        return promoted_ids
    finally:
        fs.release_advisory_lock(lock)


def _mark_wave_plans_done(
    vcs: CommittingVcs,
    git_repo_root: Path,
    slug: str,
    wave_keys: list[StoryKey],
    deploy_run: "_DeployRun",
    findings: list[Finding],
) -> tuple[str, ...]:
    """Marshal Story 139.6 (MARSHL-CAP-229): the wave's landing ends by marking each ticket's plan
    ``done`` on ``origin/main``, one ticket at a time, through the landing's one status write
    (``dispatch_land.mark_plan_done_on_origin_main``: a throwaway worktree of ``origin/main``'s tip, never the
    operator's checkout). It reads and writes no sprint ledger and no feed. Each mark is an AD-6 intent/outcome pair
    (``_LAND_PLAN_MARK_KIND``): a run that stops, or a mark that fails, leaves its intent open, and the next run closes
    it once the ticket's plan reads ``done``. A ticket whose mark fails is its ``MRS-DISP-071`` ERROR and the rest are
    still marked. Returns the refs whose plans read ``done`` after it."""
    marked: list[str] = []
    for key in wave_keys:
        ref = str(key)
        payload = {"action": "mark_plan_done", "story_keys": [ref]}
        intent_id = deploy_run.write(findings, kind=_LAND_PLAN_MARK_KIND, phase=Phase.INTENT, payload=payload)
        finding = mark_plan_done_on_origin_main(vcs, git_repo_root, slug, ref)
        if finding is not None:
            findings.append(finding)
            continue
        marked.append(ref)
        if intent_id is not None:
            deploy_run.write(
                findings, kind=_LAND_PLAN_MARK_KIND, phase=Phase.OUTCOME, payload=payload, intent_id=intent_id
            )
    return tuple(marked)


def _resync_home_branch(
    vcs: VcsPort,
    resync_enabled: bool,
    merge_strategy: str,
    git_repo_root: Path,
    home: Path,
    base: str,
    head_branch: str,
    findings: list[Finding],
    *,
    run_live: bool = False,
) -> bool | None:
    """FR-173 (Story 4.12): fast-forwards the loop-home's own checked-out
    station branch (``head_branch``, at ``home``) to ``origin/<base>`` --
    ``home`` shares the SAME ``.git`` as ``repo_root``, so a GitHub-side
    ``gh pr merge`` never updates any LOCAL ref there, and ``head_branch``
    goes stale immediately (even between runs when nothing new lands --
    this story's own named primary scenario). Called from ALL THREE of
    ``run_land``'s own wave-outcome exits (the ``if not wave_keys`` no-op,
    the already-landed shortcut, and the full-merge path), always gated on
    the ``landing_resync`` policy toggle (which marshal Story 139.25 kept
    for this alone).

    Returns ``None`` -- meaning ``data["home_current"]`` stays ABSENT,
    byte-identical to ``resync_enabled=False`` -- when either
    ``resync_enabled`` is ``False`` or ``merge_strategy`` is not
    ``"merge"``: under ``"squash"``/``"rebase"`` the landed commits are
    never ancestors of ``origin/<base>``, so ``fast_forward`` is impossible
    BY CONSTRUCTION, on every invocation, permanently -- firing a WARN that
    can never clear would be noise, not signal, so this resync capability
    is deliberately restricted to the ``"merge"`` strategy only (Boundaries
    & Constraints, corrected 2026-08-09).

    Before touching anything, reconfirms ``home`` is still checked out at
    ``head_branch``'s own tip (``VcsPort.worktree_head_sha`` vs
    ``VcsPort.resolve_ref``, the SAME pair the full-merge path above already
    uses for the identical reason at ``MRS-DEPLOY-017``) -- for the no-op and
    already-landed call sites this IS the only identity check ever reached,
    since neither has an earlier ``MRS-DEPLOY-017``-style pre-check of its
    own. ``fast_forward`` itself only ever asks "is this a fast-forward from
    whatever HEAD currently is," so without this guard a `home` that had
    drifted onto a different ref (or a detached HEAD) would get THAT ref
    silently advanced while ``head_branch`` stayed stale and ``home_current``
    still reported ``True`` (code review, 2026-08-10). A mismatch is reported
    exactly like any other resync failure -- one ``MRS-LAND-009`` WARN, no
    fast-forward attempted.

    ``run_live`` (Story 82.2, DW-FU-4-12) is ``run_land``'s own verdict from
    ``core/status.py::is_run_live`` for this home's bmad-loop run. While it is
    ``True`` the resync does NOTHING to the home -- no ``resolve_ref``, no
    ``fetch``, no ``fast_forward`` -- because this function runs from OUTSIDE
    the run with no lock, and a fast-forward rewrites tracked files the live
    run's own turn may be reading or editing. It reports one ``MRS-LAND-009``
    WARN naming the live run (the code's existing "resync did not happen"
    signal, no new code) and returns ``False``, so ``home_current`` stays
    honest. ``is_run_live``'s conservative arms count here exactly as they do
    for retirement: a run whose journal is unreadable, or whose state was
    retired (so a clean finish cannot be proven), also skips the resync --
    which is why the WARN says "live, or ... could not be proven finished"
    rather than claiming a live run. Keyword-only and defaulting to ``False``
    so a caller with no loop home (``dispatch_land_finalize`` resyncs the
    primary checkout) is unchanged. Checked AFTER the ``resync_enabled``/
    ``merge`` early return, which keeps ``None`` (key absent) when no resync
    was ever in play.

    Otherwise runs ``VcsPort.fetch`` (updates ONLY ``refs/remotes/origin/
    <base>``, a network read) then ``VcsPort.fast_forward`` (``git merge
    --ff-only``, never a forced merge/``--no-ff``/rebase/``reset --hard``)
    against ``home``, each in its own ``try`` so the WARN names the step
    that actually failed (code review, 2026-08-10). Success -- fast-forwarded
    OR already current, both of which ``--ff-only`` treats identically --
    returns ``True`` with no finding. Any failure (a diverged branch, e.g. a
    live bmad-loop run that kept committing past the landed wave; no
    network; a dirty working tree; a held lock) fires ONE new
    ``MRS-LAND-009`` WARN naming ``head_branch`` and git's own precise
    reason, and returns ``False`` -- never escalated, never affecting
    ``land``'s own exit code (AD-7: only the verdict STRING may move to
    ``warn``; the merge that matters, the wave landing on ``base``, already
    succeeded by the time this best-effort step runs). Never pushes the
    fast-forwarded branch to any remote -- Story 3.8's own stage-boundary
    push watcher already keeps a LIVE run's branch current; out of this
    story's scope."""
    if not resync_enabled or merge_strategy != "merge":
        return None

    def _warn(message: str) -> bool:
        findings.append(Finding(code=_MRS_LAND_009, severity=Severity.WARN, message=message))
        return False

    if run_live:
        return _warn(
            f"{head_branch!r}'s bmad-loop run in {home} is live, or its state could "
            f"not be proven finished -- skipping the resync with 'origin/{base}' "
            "(no fetch, no fast-forward) so a working tree a run may still be using "
            "is not rewritten from outside it; re-run land once the run is confirmed "
            "finished"
        )

    try:
        expected_sha = vcs.resolve_ref(git_repo_root, head_branch)
    except VcsCommandError as exc:
        return _warn(f"could not resolve {head_branch!r}'s own tip before resyncing with 'origin/{base}': {exc}")
    try:
        home_sha = vcs.worktree_head_sha(home)
    except VcsCommandError as exc:
        return _warn(
            f"could not confirm {home}'s own checked-out commit before "
            f"resyncing {head_branch!r} with 'origin/{base}': {exc}"
        )
    if home_sha != expected_sha:
        return _warn(
            f"{home}'s checked-out commit ({home_sha!r}) no longer matches "
            f"{head_branch!r}'s own tip ({expected_sha!r}) -- skipping resync "
            "rather than fast-forwarding whatever is actually checked out"
        )

    try:
        vcs.fetch(git_repo_root, "origin", base)
    except VcsCommandError as exc:
        return _warn(f"could not fetch {base!r} from origin for {head_branch!r}: {exc}")

    try:
        vcs.fast_forward(home, remote_tracking_ref(base))
    except VcsCommandError as exc:
        return _warn(f"could not fast-forward {head_branch!r} in {home} to 'origin/{base}': {exc}")
    return True


def _emit(args: argparse.Namespace, data: dict[str, object], findings: list[Finding]) -> int:
    """The envelope-build-then-print tail every ``cli/deploy.py`` command
    shares, mirrored here for this module's own single command (AD-14: one
    envelope shape per command)."""
    verdict_value = compute_verdict(findings)
    envelope = build_envelope(command="land", verdict=verdict_value, data=data, findings=tuple(findings))

    if args.format == "json":
        rendered = json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True)
    else:
        rendered = _render_text_land(envelope.data, envelope.findings)

    try:
        print(rendered, flush=True)
    except OSError:
        _suppress_downstream_pipe_close()

    return exit_code_for(envelope.verdict)


def _render_text_land(data: Mapping[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints (AD-14), matching ``cli/deploy.py``'s own
    ``_render_text*`` convention."""
    slug = data.get("slug") or "(no active project)"
    lines = [f"land: {slug!r}"]
    if "branch" in data:
        lines.append(f"branch: {data['branch']!r}")
    wave = data.get("wave")
    if wave is not None:
        lines.append(f"wave: {len(wave)} stor{'y' if len(wave) == 1 else 'ies'} ({', '.join(wave)})")
    if data.get("already_landed"):
        lines.append("already landed -- confirming retirement/resync only")
    if data.get("opened"):
        lines.append(f"opened: PR #{data.get('pr_number')} ({data.get('pr_url')})")
    elif data.get("updated"):
        lines.append(f"updated: PR #{data.get('pr_number')} ({data.get('pr_url')})")
    lines.append(f"merged: {data.get('merged')}")
    if "subject" in data:
        lines.append(f"subject: {data['subject']!r}")
    if "branch_retired" in data:
        lines.append(f"branch retired: {data.get('branch_retired')}")
    if "home_current" in data:
        lines.append(f"home current with {data.get('base')!r}: {data.get('home_current')}")
    if "deferred_work_promoted" in data:
        promoted = data["deferred_work_promoted"]
        lines.append(f"deferred work promoted: {', '.join(promoted)}")
    if data.get("plans_marked_done"):
        lines.append(f"plans marked done: {', '.join(data['plans_marked_done'])}")
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)
