"""Pure dispatch path helpers and journal kinds (Story 22.1, FR-193 CAP-1).

Story 22.5 (FR-193 CAP-5) adds declared-surface overlap detection for
cross-station concurrent dispatch advisories.

Story 22.9 (FR-193 CAP-2/CAP-5) makes the dispatch BRANCH name carry its
station and puts the derivation here, once: ``dispatch_worktree_branch`` is
the sole site that renders a dispatch branch string, and
``resolve_dispatch_branch`` is the sole site that decides which branch a
station's work actually lives on. Everything else in the package -- worktree
provisioning, the in-flight conflict guard's git facts, and landing --
imports one of the two. Not every function here is pure: ``resolve_dispatch_
branch`` must ask git which branches exist; ``story_spec_candidates``/
``resolve_story_spec_path`` glob and stat the LOCAL working tree to find a
spec's physical path; ``spec_text_at_ref`` (Story 51.7/CAP-255) composes the
latter with a ``VcsPort.file_text_at_ref`` read to return a spec's content
as it stood at an arbitrary ref. All three take their I/O port (or read the
local filesystem directly) rather than reaching for one themselves, and
none of them write.
"""

from __future__ import annotations

import fnmatch
import re
import tomllib
from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path, PurePath
from typing import TYPE_CHECKING

from pyforge.core import planning_store, ticket_tree
from pyforge.core.errors import PyforgeError
from pyforge.core.landing_evidence import DISPATCH_BRANCH_PREFIX

from . import ticket_status
from .dispatch_harness_done import FollowupReview, parse_spec_status
from .identity import StoryKey, normalize, render_feed_key, render_filename_slug
from .model import Finding, Severity
from .policy import EffectivePolicy
from .promotion import set_spec_status
from .refs import ORIGIN_MAIN
from .tier_routing import TierLaunchResolution, resolve_tier_launch

if TYPE_CHECKING:  # pragma: no cover - typing only
    from ..ports.vcs import VcsPort

KIND_DISPATCH_LAUNCH = "dispatch-launch"
KIND_DISPATCH_SUPERVISOR_ATTACH = "dispatch-supervisor-attach"
KIND_DISPATCH_OPERATOR_ATTACH = "dispatch-operator-attach"
KIND_DISPATCH_OPERATOR_RESUME = "dispatch-operator-resume"
KIND_DISPATCH_COMPLETION = "dispatch-completion"
KIND_DISPATCH_VERIFICATION = "dispatch-verification"
KIND_DISPATCH_LAND = "dispatch-land"
KIND_DISPATCH_TIMING = "dispatch-timing"
KIND_DISPATCH_PRESERVE = "dispatch-preserve"
#: Story 28.21 (CAP-4): push ``origin/dispatch/<slug>/<story>`` once the
#: session has a commitable result, before independent verify.
KIND_DISPATCH_PUSH = "dispatch-push"
#: Story 83.9: ``ruff format`` applied to the story's own changed ``.py`` files
#: immediately before independent verification runs.
KIND_DISPATCH_RUFF_FORMAT = "dispatch-ruff-format"
#: Story 91.1: ``environment.yaml`` regenerated from the pixi exporter stdout
#: immediately before independent verification runs.
KIND_DISPATCH_ENVIRONMENT_YAML = "dispatch-environment-yaml"
#: Story 96.1: collapse repeated top-level keys in story specs before verify.
KIND_DISPATCH_SPEC_FRONTMATTER = "dispatch-spec-frontmatter"
#: Story 28.16 (parallel dispatch fan-out, CAP-3): one wave's membership,
#: cap, refused candidates, and per-member terminal outcomes.
KIND_DISPATCH_WAVE = "dispatch-wave"
#: Story 28.24 (CAP-7): supervisor commit/push/verify when the harness
#: cannot run shell.
KIND_DISPATCH_FINALIZE = "dispatch-finalize"
#: Story 51.4 (CAP-252): the supervisor stopped before verify/land because
#: the worktree spec is `blocked` or the entire diff is narration (the
#: tracked spec file itself) with no code progress behind it.
KIND_DISPATCH_BLOCKED = "dispatch-blocked"
#: Story 85.1 (CAP-286): one bounded harness turn after verification refuses.
KIND_DISPATCH_VERIFY_FIX = "dispatch-verify-fix"
#: Story 136.2 (CAP-306 amended 2026-11-30, AD-11 target (e)): the run's dispatch worktree added to, or found in, the
#: workspace-trust list its profile declares -- or why the step refused -- after the intent and before the launch.
KIND_DISPATCH_WORKSPACE_TRUST = "dispatch-workspace-trust"
#: Story 136.2 (operator ruling D79): the profile's hook listing, run in the run's dispatch worktree after the trust
#: step and before the launch -- the guardrail hook's row as listed, or why the step refused.
KIND_DISPATCH_HOOK_LISTING = "dispatch-hook-listing"

_DISPATCH_RUNS_DIRNAME = "dispatch-runs"
_WORKTREES_DIRNAME = ".worktrees"
_DISPATCH_WORKTREE_PREFIX = "dispatch-"

#: Story 22.9. A dispatch branch is ``dispatch/<slug>/<story_key>``. The
#: station segment is load-bearing, not cosmetic:
#: ``_ensure_dispatch_worktree`` resolves an existing worktree BY BRANCH
#: NAME -- it still does -- so under the old station-less
#: ``marshal/<story_key>`` name two stations sharing a story key
#: (``pyforge-atlas 20.1`` and ``pyforge-doctor 20.1``) resolved to ONE
#: branch and silently shared a tree. With the slug in the name that
#: lookup can no longer cross stations.
#:
#: The literal lives in ``pyforge.core`` because both packages need it:
#: marshal mints these branches, and ``pyforge.core.landing_evidence``
#: must recognize them or a dispatch landing stops classifying. Imported,
#: never re-spelled.
_DISPATCH_BRANCH_PREFIX = DISPATCH_BRANCH_PREFIX

#: The pre-22.9 station-less name (``marshal/<story_key>``). Still rendered
#: -- never minted -- so in-flight and preserved branches under the old
#: shape stay resolvable instead of being silently stranded.
_LEGACY_DISPATCH_BRANCH_PREFIX = "marshal"


@dataclass(frozen=True)
class DispatchJournalFacts:
    """Facts recovered from a dispatch run's journal (Story 22.1/22.2)."""

    story_key: str | None
    session_pid: int | None
    model: str | None
    launched_at: datetime | None
    worktree_path: str | None
    baseline_head_sha: str | None = None
    supervisor_pid: int | None = None
    completion_verdict: str | None = None
    completion_stop_reason: str | None = None
    verification_verdict: str | None = None
    verification_failed_gate: str | None = None
    verification_failed_message: str | None = None
    # Story 28.15 (CAP-17): the station's own `warn`-mode scope-violation
    # advisories from the LATEST dispatch verification -- a tuple of plain
    # ``{code, message, path}`` dicts (JSON-safe), never journal-only (AC4:
    # ``marshal status``/``fleet-picture`` must render them). Empty when the
    # station's declared mode is `hard`/`off`, or when `warn` mode produced
    # no violation.
    verification_scope_advisories: tuple[dict[str, object], ...] = ()
    landing_verdict: str | None = None
    # Story 53.2 review (I1): `execute_dispatch_land`'s envelope findings
    # (MRS-DISP-047/048), a tuple of plain JSON-safe dicts -- same shape and
    # same "never journal-only" rationale as `verification_scope_advisories`.
    landing_findings: tuple[dict[str, object], ...] = ()
    harness_self_report_shipped: bool = False
    story_started_at: str | None = None
    story_ended_at: str | None = None
    baseline_revision: str | None = None
    final_revision: str | None = None
    preserve_ref: str | None = None
    # Story 87.5 (FR-234): annotated ``preserve/…/dispatch-<sha8>`` tag (short name), when the flag is on.
    preserve_tag: str | None = None
    # Story 73.1 (CAP-281): the follow-up review marker this run's own launch INTENT carries, else ``None``
    # (a normal run). Every reader that re-gathers the run's merge facts takes the marker from here --
    # read off the INTENT, never re-derived from a spec the review itself rewrites.
    followup_review: FollowupReview | None = None
    # Story 85.2 (CAP-286): the verification fix turn still in flight -- an open `dispatch-verify-fix` INTENT --
    # its session's journaled pid and its INTENT's UTC timestamp (the pid-reuse check's anchor); both ``None``
    # when no turn is open, or when the turn never recorded a pid.
    verify_fix_session_pid: int | None = None
    verify_fix_started_at: datetime | None = None
    # Story 92.1: the harness profile the launch journaled (its ``binary`` is the liveness fallback's identity) and
    # the group-read error the supervisor's latest heartbeat (or the completion INTENT) recorded, else ``None``.
    harness_profile: str | None = None
    session_liveness_error: str | None = None
    # Story 113.8 (CAP-300): the EGM readiness result the launch INTENT carries (``readiness_challenge``: report
    # path, counts, error), else ``None`` -- the switch off, or a run launched before the hook existed.
    readiness_challenge: dict[str, object] | None = None
    # Marshal Story 139.2 (CAP-159): the run was the one further review a ``built`` plan whose
    # ``followup_review_recommended`` read literally ``true`` was handed back for; a later dispatch of the same
    # ticket lands it instead of launching again.
    ticket_followup_pass: bool = False


#: Marshal Story 139.2: the launch INTENT key that marks a ``built`` plan's one further review run.
TICKET_FOLLOWUP_PASS_PAYLOAD_KEY = "ticket_followup_pass"


#: Story 83.1: how far a process's start time may sit from its journaled launch before the pid is judged reused.
PID_START_TOLERANCE_SECONDS = 30.0


def pid_start_matches_launch(start_time: float | None, launched_at: datetime | None) -> bool:
    """Story 83.1's pid-reuse guard, pure: ``False`` only when both readings exist and the process started more
    than ``PID_START_TOLERANCE_SECONDS`` before or after the journaled launch -- the pid now names another process.
    An unreadable start time or an unknown launch degrades to ``True`` (existence alone decides), as it always
    has. Shared by the dispatch session's liveness check and the fix turn's (Story 85.2)."""
    if start_time is None or launched_at is None:
        return True
    time_diff = start_time - launched_at.timestamp()
    return -PID_START_TOLERANCE_SECONDS <= time_diff <= PID_START_TOLERANCE_SECONDS


def canonical_repo_root(repo_root: Path) -> Path:
    return repo_root.resolve()


def planning_specs_dir(repo_root: Path, slug: str) -> Path:
    return canonical_repo_root(repo_root) / "_bmad-output" / "projects" / slug / "planning-artifacts" / "specs"


def execution_rel(slug: str) -> Path:
    """The station's Tier-3 folder relative to the repository root, as ``pyforge.core.planning_store.execution_dir``
    answers it (marshal Story 139.2, operator ruling 2026-12-07 (ae)). A slug that names no station keeps the folder
    it always had."""
    try:
        return planning_store.execution_dir(Path(), slug)
    except planning_store.PlanningStoreError:
        return Path("_bmad-output") / "projects" / slug / "implementation-artifacts"


def execution_root(repo_root: Path, slug: str) -> Path:
    """The station's Tier-3 folder in the canonical checkout (``execution_rel``). It may be absent, as on a fresh
    clone: a dispatch creates what it writes there and refuses nothing for its absence."""
    return canonical_repo_root(repo_root) / execution_rel(slug)


def dispatch_runs_dir(repo_root: Path, slug: str) -> Path:
    return execution_root(repo_root, slug) / _DISPATCH_RUNS_DIRNAME


#: The breakdown file of an initiative and of each of its epics (``tickets/tickets.toml``), as ``tickets.py`` reads it.
_TICKETS_DIRNAME = "tickets"
_TICKETS_TOML = "tickets.toml"


def ticket_initiative(repo_root: Path, slug: str) -> Path | None:
    """The station's initiative folder in the canonical checkout when the ticket tree holds it, else ``None``.
    Marshal Stories 139.4 and 139.2: the tree decides, no flag. The initiative holds the station's tickets when it
    holds a breakdown -- its own ``tickets/tickets.toml`` or an epic's -- since ``tickets.py find`` resolves a
    reference only through one. A folder with none is refused; dispatch reads no v6 story spec."""
    try:
        folder = planning_store.initiative_dir(canonical_repo_root(repo_root), slug)
    except planning_store.PlanningStoreError:
        return None
    tickets = folder / _TICKETS_DIRNAME
    if (tickets / _TICKETS_TOML).is_file() or any(tickets.glob(f"*/{_TICKETS_DIRNAME}/{_TICKETS_TOML}")):
        return folder
    return None


def ticket_plan_path(root: Path, slug: str, ref: str) -> Path | None:
    """The plan the ticket tree's reader joins to ``ref`` in ``slug``'s initiative under ``root`` -- a dispatch
    worktree, where the build writes it, or the checkout -- else ``None`` (no plan yet, or no such ticket). Starts no
    process (``pyforge.core.ticket_tree.read_statuses``). Marshal Story 139.2."""
    try:
        rows = ticket_tree.read_statuses(root, slug)
    except ticket_tree.TicketTreeError, planning_store.PlanningStoreError:
        return None
    return next((row.plan for row in rows if row.ref == ref), None)


def ticket_file_in_worktree(worktree: Path, slug: str, ref: str, mapped: Path) -> Path:
    """The file a launch judges and names for the ticket ``ref``: the one the ``worktree``'s own ticket tree joins to
    it, which the session writes and the supervisor reads. The checkout may name another, so ``mapped``, the
    checkout's name moved into the worktree, stands only where that tree joins none. Raises ``TicketTreeError`` where
    the tree cannot be read, a plan and a result file for one ticket among the reasons: the supervisor could not read
    the ticket's file there, so the launch starts no session. Marshal Story 142.6."""
    try:
        rows = ticket_tree.read_statuses(worktree, slug)
    except (ticket_tree.TicketTreeError, OSError, UnicodeError) as exc:
        raise ticket_tree.TicketTreeError(
            f"no session starts in {str(worktree)!r}: its ticket tree cannot be read: {exc}"
        ) from exc
    return next((row.plan for row in rows if row.ref == ref and row.plan is not None), mapped)


def ticket_row(repo_root: Path, slug: str, story: str) -> ticket_tree.TicketRow | None:
    """The row ``pyforge.core.ticket_tree.read_statuses`` gives for ``story`` in ``slug``'s initiative in the canonical
    checkout: a key written before the move resolves through the initiative's ``v6_key``, any other form is read as
    the reference it normalizes to, as the launch resolves it. ``None`` when the initiative holds no breakdown (a
    checkout from before the move), no ticket answers ``story``, or the tree cannot be read. Starts no process.
    Marshal Story 139.28."""
    if ticket_initiative(repo_root, slug) is None:
        return None
    root = canonical_repo_root(repo_root)
    try:
        v6 = ticket_tree.v6_keys(root, slug)
        ref = v6[story] if story in v6 else render_feed_key(normalize(story))
        rows = ticket_tree.read_statuses(root, slug)
    except ticket_tree.TicketTreeError, planning_store.PlanningStoreError, ValueError:
        return None
    return next((row for row in rows if row.ref == ref), None)


def dispatch_run_dir(repo_root: Path, slug: str, run_id: str) -> Path:
    return dispatch_runs_dir(repo_root, slug) / run_id


def story_spec_candidates(repo_root: Path, slug: str, key: StoryKey) -> list[Path]:
    specs = planning_specs_dir(repo_root, slug)
    stem = f"spec-{render_filename_slug(key)}"
    try:
        titled = sorted(specs.glob(f"{stem}-*.md"))
    except OSError:
        titled = []
    return [specs / f"{stem}.md", *titled]


def resolve_story_spec_path(repo_root: Path, slug: str, story: str) -> Path | None:
    try:
        key = normalize(story)
    except ValueError:
        return None
    for candidate in story_spec_candidates(repo_root, slug, key):
        if candidate.is_file():
            return candidate
    return None


def story_spec_rel_path(repo_root: Path, slug: str, story: str) -> str | None:
    """A story's tracked file path as a repo-relative POSIX string (Story 79.1) -- the path half of
    ``spec_text_at_ref``, for a caller that publishes the file rather than reads it.

    On a station whose initiative holds a breakdown this is the ticket's plan. A station whose initiative holds no
    breakdown has none. A slug that names no station still resolves a v6 story spec. ``None`` when ``story`` does
    not parse, no file resolves, or the resolved path is not under ``repo_root``."""
    root = canonical_repo_root(repo_root)
    if ticket_initiative(repo_root, slug) is not None:
        row = ticket_row(repo_root, slug, story)
        path = row.plan if row is not None else None
    else:
        try:
            planning_store.initiative_dir(root, slug)
        except planning_store.PlanningStoreError:
            path = resolve_story_spec_path(repo_root, slug, story)
        else:
            path = None
    if path is None:
        return None
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return None


def spec_text_at_ref(
    vcs: VcsPort,
    repo_root: Path,
    slug: str,
    story: str,
    *,
    ref: str = ORIGIN_MAIN,
) -> str | None:
    """A story's tracked spec content as it stood at ``ref`` (Story 51.7/
    CAP-255) -- the impure half of ``core.promotion.corroborated_merged_
    story_keys``'s injected ``spec_status_for`` reader (the pure half,
    ``core.promotion.read_spec_status``, parses the returned text).

    Resolves the spec's repo-relative PATH against the LOCAL working tree
    via ``resolve_story_spec_path`` -- the physical filename, once minted,
    is stable across a story's status lifecycle; only the frontmatter
    value inside it changes on promotion -- then reads that path's byte
    content specifically at ``ref`` via ``VcsPort.file_text_at_ref``,
    never the local working tree's own copy (which may be dirty, stale, or
    simply sit on a different branch). Reads the local filesystem (path
    resolution) and asks git for ref content; performs no writes.

    Returns ``None`` (fails closed, never corroborating a landing) when
    ``story`` does not parse as a story key, no local candidate resolves,
    or ``ref`` has no such path (a spec minted after ``ref`` was fetched,
    or not yet fetched at all)."""
    rel = story_spec_rel_path(repo_root, slug, story)
    if rel is None:
        return None
    return vcs.file_text_at_ref(repo_root, ref, rel)


def relocated_spec_path(spec_path: Path, repo_root: Path, worktree: Path) -> Path:
    """Map a primary-tree spec onto the dispatch worktree copy.

    Harness prompts must never receive ``repo_root`` paths: the build session
    writes status/baseline onto whatever path is named, and that leaked
    onto operator ``main`` (Story 42.5). Already-relocated paths are
    returned unchanged.
    """
    spec = spec_path.resolve()
    wt = worktree.resolve()
    root = canonical_repo_root(repo_root)
    try:
        spec.relative_to(wt)
    except ValueError:
        pass
    else:
        return spec
    try:
        relative = spec.relative_to(root)
    except ValueError as exc:
        raise ValueError(
            f"spec_path {str(spec)!r} is neither under worktree {str(wt)!r} nor repo root {str(root)!r}"
        ) from exc
    return wt / relative


#: Story 83.8: ``bmad-build-auto`` step-01 routes on story-spec frontmatter and
#: HALTs on ``backlog``; ledger mints at ``backlog`` anyway. Dispatch rewrites
#: only the worktree copy before launch. Both spellings are the status table's (Story 139.11).
_BMAD_BUILD_AUTO_LAUNCH_SPEC_STATUS = ticket_status.READY_FOR_DEV


def rewrite_worktree_spec_status_for_bmad_build_auto(text: str) -> tuple[str, dict[str, str] | None]:
    """Return ``text`` with a lone ``status: backlog`` rewritten for harness launch.

    Pure (AD-4). When the frontmatter reads ``backlog``, returns the same body
    with ``status: ready-for-dev`` and a journal payload ``{"from", "to"}``.
    Every other status (including a missing or unreadable ``status:``) is
    returned unchanged with ``None`` -- nothing is journaled."""
    status = parse_spec_status(text)
    if ticket_status.row(status) is not ticket_status.TABLE[ticket_status.BACKLOG]:
        return text, None
    rewritten = set_spec_status(text, _BMAD_BUILD_AUTO_LAUNCH_SPEC_STATUS)
    if rewritten == text:
        return text, None
    return rewritten, {"from": ticket_status.BACKLOG, "to": _BMAD_BUILD_AUTO_LAUNCH_SPEC_STATUS}


def expected_story_spec_glob(repo_root: Path, slug: str, story: str) -> str | None:
    """The ticket file operators must author (Story 28.19, CAP-2).

    Returns the station initiative's ticket plan glob, or ``None`` when ``story`` does not parse as a story key
    or ``slug`` names no station.
    """
    try:
        normalize(story)
        initiative = planning_store.initiative_dir(canonical_repo_root(repo_root), slug)
    except ValueError, planning_store.PlanningStoreError:
        return None
    try:
        rel = initiative.relative_to(canonical_repo_root(repo_root))
    except ValueError:
        rel = initiative
    return f"{rel.as_posix()}/tickets/**/*-plan.md"


_DIFFICULTY_RE = re.compile(r"^difficulty:\s*['\"]?([A-Za-z0-9_-]+)['\"]?\s*$", re.MULTILINE)


def read_declared_difficulty(spec_text: str) -> str | None:
    match = _DIFFICULTY_RE.search(spec_text.replace("\r\n", "\n").replace("\r", "\n"))
    return match.group(1) if match else None


def resolve_dispatch_model(policy: EffectivePolicy, *, difficulty: str | None) -> str | None:
    model, _, _, _ = resolve_dispatch_model_with_retry_escalation(policy, difficulty=difficulty)
    return model


def resolve_dispatch_model_with_retry_escalation(
    policy: EffectivePolicy,
    *,
    difficulty: str | None,
    prior_failed_attempts: int = 0,
) -> tuple[str | None, bool, str | None, str | None]:
    """Resolve the launch model and optionally floor-raise on dispatch retry.

    Story 33.6 (spec-adaptive-model-tiering CAP-2 on factory dispatch):
    when ``prior_failed_attempts`` reaches ``max_dev_attempts``, the dev-stage
    model is floor-raised to the review-tier model from the tier map — never
    a downgrade, never a loop-home-style on-disk policy.toml write.
    """
    from .dispatch_retry import (
        apply_dispatch_retry_floor_raise,
        should_dispatch_retry_escalate,
    )

    resolution = resolve_tier_launch(policy, difficulty, allow_unmapped_fallback=True)
    dev_model = resolution.resolved_models.get("dev")
    base_model: str | None
    if isinstance(dev_model, str) and dev_model:
        base_model = dev_model
    else:
        base_model = None
        for model in resolution.resolved_models.values():
            if isinstance(model, str) and model:
                base_model = model
                break

    review_model = resolution.resolved_models.get("review")
    review_model_str = review_model if isinstance(review_model, str) else None

    seed = policy.seed_view()
    max_dev_field = seed.get("max_dev_attempts")
    max_dev_attempts = max_dev_field.value if max_dev_field is not None else 2
    if not isinstance(max_dev_attempts, int) or isinstance(max_dev_attempts, bool):
        max_dev_attempts = 2

    if should_dispatch_retry_escalate(prior_failed_attempts, max_dev_attempts):
        return apply_dispatch_retry_floor_raise(base_model, review_model_str)
    return base_model, False, None, None


def resolve_tier_harness(
    policy: EffectivePolicy,
    *,
    difficulty: str | None,
    session_log: str | None = None,
    excluded_harnesses: frozenset[str] | None = None,
) -> TierLaunchResolution:
    """Launch-time tier routing for factory dispatch harness selection."""
    return resolve_tier_launch(
        policy,
        difficulty,
        session_log=session_log,
        excluded_harnesses=excluded_harnesses,
        allow_unmapped_fallback=True,
    )


def build_budget_env(policy: EffectivePolicy) -> dict[str, str]:
    seed = policy.seed_view()
    env: dict[str, str] = {}
    for key in (
        "max_tokens_per_story",
        "max_tokens_per_run",
        "max_wall_clock_minutes_per_story",
        "max_wall_clock_minutes_per_run",
    ):
        field = seed.get(key)
        if field is not None:
            env[f"MARSHAL_{key.upper()}"] = str(field.value)
    return env


def _safe_ref_segment(raw: str, fallback: str) -> str:
    """One path-and-ref-safe segment: the sanitization ``dispatch_worktree_
    path`` has always applied to the story key, extracted so the BRANCH name
    and the WORKTREE path derive their segments identically (Story 22.9).

    They must agree because ``resolve_dispatch_branch`` decides branch
    attribution by comparing a branch-derived expectation against a
    path-derived location; a key that sanitized on one side but not the
    other would make the two diverge (and could render a ref git rejects).
    Dot runs collapse to one dot and leading/trailing dots and dashes are
    stripped: ``git check-ref-format`` rejects a ref containing ``..``
    anywhere or a component that starts or ends with ``.``, and ``..`` is
    also the segment that would traverse as a path. A segment left empty by
    all of that becomes ``fallback``. Ordinary keys keep their single dot
    (``22.9`` -> ``22.9``).
    """
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", raw)
    cleaned = re.sub(r"\.{2,}", ".", cleaned).strip("-.")
    return cleaned or fallback


def dispatch_worktree_branch(slug: str, story_key: str) -> str:
    """The ONE dispatch-branch derivation (Story 22.9).

    ``slug`` is a required positional, deliberately: the pre-22.9 signature
    was ``dispatch_worktree_branch(story_key)``, so any consumer that was
    not updated fails loudly with a ``TypeError`` instead of quietly
    rendering a station-less name that could resolve another station's
    worktree.

    Both segments are sanitized by ``_safe_ref_segment`` -- the SAME rule
    ``dispatch_worktree_path`` applies -- so a slug or key carrying ``/`` or
    ``..`` can neither traverse nor split this name into extra ref
    components. Ordinary inputs (``pyforge-marshal``, ``22.9``) render
    unchanged.
    """
    return f"{_DISPATCH_BRANCH_PREFIX}/{_safe_ref_segment(slug, 'project')}/{_safe_ref_segment(story_key, 'story')}"


def legacy_dispatch_worktree_branch(story_key: str) -> str:
    """The pre-22.9 station-less branch name -- read, never minted."""
    return f"{_LEGACY_DISPATCH_BRANCH_PREFIX}/{_safe_ref_segment(story_key, 'story')}"


@dataclass(frozen=True)
class DispatchBranchResolution:
    """Which branch a station's dispatch work actually lives on (22.9).

    ``branch`` is always the station-scoped name. ``resolved`` is the branch
    that EXISTS and demonstrably belongs to this station (either
    ``branch`` itself, or -- for work started before 22.9 -- the legacy
    ``marshal/<key>`` name, in which case ``legacy`` is ``True``); it is
    ``None`` when no branch exists yet and the caller may mint ``branch``.
    ``refusal`` is set (and ``resolved`` is ``None``) when a legacy branch
    exists that cannot be attributed to this station: the loud land-first
    message, never a silent reuse of another station's tree.
    """

    branch: str
    resolved: str | None = None
    legacy: bool = False
    refusal: str | None = None

    @property
    def effective_branch(self) -> str:
        """The branch to act on: the resolved one, else the name to mint."""
        return self.branch if self.resolved is None else self.resolved


def _lexically_normalized(path: Path) -> PurePath:
    """``path`` with ``..`` collapsed, without touching the filesystem.

    ``PurePath.parts`` already drops ``.`` segments, duplicate separators
    and trailing slashes, so ``..`` is the only spelling difference left
    that would make two names for the same worktree compare unequal. Done
    by hand rather than with ``os.path.normpath`` because AD-4 forbids
    ``pyforge.marshal.core`` from importing ``os`` at all.
    """
    parts: list[str] = []
    for part in path.parts:
        if part == ".." and parts and parts[-1] not in ("..", path.anchor):
            parts.pop()
            continue
        parts.append(part)
    return PurePath(*parts) if parts else PurePath(".")


def _same_path(left: Path, right: Path) -> bool:
    """Do two path spellings name the same worktree?

    ``resolve()`` is the real answer (it follows symlinks). Its fallback
    matters: ``resolve()`` can raise ``OSError`` (a symlink loop, an
    over-long name), and a bare ``left == right`` there would call two
    spellings of ONE worktree different and raise a spurious
    ``MRS-DISP-030`` refusal on a dispatch that should have proceeded --
    so the fallback compares lexically normalized forms instead.
    """
    try:
        return left.resolve() == right.resolve()
    except OSError:
        return _lexically_normalized(left) == _lexically_normalized(right)


def format_legacy_branch_refusal(
    *,
    legacy_branch: str,
    branch: str,
    checked_out_at: Path | None,
) -> str:
    """The land-first refusal for an unattributable legacy branch (22.9)."""
    where = (
        f"is checked out at {str(checked_out_at)!r}, which is not this station's dispatch worktree"
        if checked_out_at is not None
        else "still exists with work that predates station-scoped branch names and cannot be attributed to a station"
    )
    return (
        f"legacy dispatch branch {legacy_branch!r} {where} — refusing to "
        f"reuse it for {branch!r}. Land that branch first (merge its PR onto "
        "main), then delete it; re-dispatch afterwards and the work lands on "
        f"{branch!r}."
    )


def resolve_dispatch_branch(
    vcs: VcsPort,
    repo_root: Path,
    *,
    slug: str,
    story_key: str,
    worktree: Path | None = None,
) -> DispatchBranchResolution:
    """Resolve the branch holding ``slug``'s ``story_key`` dispatch (22.9).

    The single place the legacy ``marshal/<key>`` name is reconciled, shared
    by worktree provisioning, the completion supervisor's git facts, and
    landing so all three agree.

    Attribution of a legacy branch is a git fact, never a guess: a legacy
    branch belongs to this station only when the worktree git reports it
    checked out at is this station's dispatch worktree -- ``worktree``,
    which defaults to ``dispatch_worktree_path(repo_root, slug,
    story_key)`` and which existing runs pass explicitly from their
    journal. A legacy branch git has checked out somewhere else belongs to
    another station; a legacy branch with no worktree at all cannot be
    attributed to any station. Both refuse.

    Read-only. Raises whatever ``vcs`` raises (``VcsCommandError``); every
    caller already handles it. Callers must act on ``resolved``, not on
    ``effective_branch``, whenever they are about to ask git about the
    branch: ``resolved is None`` means no branch of this story's exists.
    """
    branch = dispatch_worktree_branch(slug, story_key)
    if vcs.branch_exists(repo_root, branch):
        return DispatchBranchResolution(branch=branch, resolved=branch)

    legacy_branch = legacy_dispatch_worktree_branch(story_key)
    expected = worktree if worktree is not None else dispatch_worktree_path(repo_root, slug, story_key)
    legacy_worktree = vcs.worktree_path_for_branch(repo_root, legacy_branch)
    if legacy_worktree is not None:
        if _same_path(legacy_worktree, expected):
            return DispatchBranchResolution(branch=branch, resolved=legacy_branch, legacy=True)
        return DispatchBranchResolution(
            branch=branch,
            refusal=format_legacy_branch_refusal(
                legacy_branch=legacy_branch,
                branch=branch,
                checked_out_at=legacy_worktree,
            ),
        )
    if vcs.branch_exists(repo_root, legacy_branch):
        return DispatchBranchResolution(
            branch=branch,
            refusal=format_legacy_branch_refusal(
                legacy_branch=legacy_branch,
                branch=branch,
                checked_out_at=None,
            ),
        )
    return DispatchBranchResolution(branch=branch)


def dispatch_worktree_path(repo_root: Path, slug: str, story_key: str) -> Path:
    # Story 22.9: both segments go through `_safe_ref_segment`, the same
    # rule `dispatch_worktree_branch` applies, so the branch name and this
    # path never disagree about a key -- `resolve_dispatch_branch` compares
    # one against the other to attribute a legacy branch.
    safe_slug = _safe_ref_segment(slug, "project")
    safe_key = _safe_ref_segment(story_key, "story")
    return canonical_repo_root(repo_root) / _WORKTREES_DIRNAME / f"{_DISPATCH_WORKTREE_PREFIX}{safe_slug}-{safe_key}"


def sanitize_worktree_name(repo_root: Path, slug: str, story_key: str) -> str:
    return dispatch_worktree_path(repo_root, slug, story_key).name


def list_station_slugs(repo_root: Path) -> tuple[str, ...]:
    """BMAD project slugs under ``_bmad-output/projects/`` (Story 22.5)."""
    projects = canonical_repo_root(repo_root) / "_bmad-output" / "projects"
    if not projects.is_dir():
        return ()
    try:
        return tuple(sorted(p.name for p in projects.iterdir() if p.is_dir()))
    except OSError:
        return ()


def _glob_probe_paths(glob: str) -> tuple[str, ...]:
    """Sample concrete paths a glob might match (overlap heuristic only)."""
    cleaned = glob.rstrip("/")
    if cleaned.endswith("/**"):
        base = cleaned[:-3]
        return (base, f"{base}/x", f"{base}/x/y")
    if cleaned.endswith("/*"):
        base = cleaned[:-2]
        return (base, f"{base}/x")
    if any(ch in cleaned for ch in "*?[]"):
        concrete = cleaned.replace("**", "x").replace("*", "x").replace("?", "x")
        return (concrete,)
    return (cleaned,)


def declared_globs_overlap(glob_a: str, glob_b: str) -> bool:
    """True when two declared surface globs could match the same path."""
    if glob_a == glob_b:
        return True
    stem_a = glob_a.rstrip("*").rstrip("/")
    stem_b = glob_b.rstrip("*").rstrip("/")
    if stem_a == stem_b:
        return True
    if stem_a.startswith(stem_b + "/") or stem_b.startswith(stem_a + "/"):
        return True
    for probe in _glob_probe_paths(glob_a) + _glob_probe_paths(glob_b):
        if fnmatch.fnmatch(probe, glob_a) and fnmatch.fnmatch(probe, glob_b):
            return True
    return False


def find_declared_surface_overlaps(
    left: tuple[str, ...] | None,
    right: tuple[str, ...] | None,
) -> tuple[tuple[str, str], ...]:
    """Pairs of overlapping globs between two declared surfaces (Story 22.5)."""
    if left is None or right is None:
        return ()
    pairs: list[tuple[str, str]] = []
    for glob_a in left:
        for glob_b in right:
            if declared_globs_overlap(glob_a, glob_b):
                pairs.append((glob_a, glob_b))
    return tuple(pairs)


def format_surface_overlap_advisory(
    *,
    in_flight_station: str,
    in_flight_story_key: str,
    requested_station: str,
    requested_story_key: str,
    overlapping: tuple[tuple[str, str], ...],
) -> str:
    pair_desc = ", ".join(f"{left!r} ∩ {right!r}" for left, right in overlapping)
    return (
        "LOUD ADVISORY: declared frozen surfaces overlap between in-flight "
        f"story {in_flight_story_key!r} on station {in_flight_station!r} and "
        f"requested dispatch {requested_story_key!r} on "
        f"{requested_station!r}: {pair_desc}"
    )


# --- a dispatch worktree is its own project root (marshal Story 139.10, MARSHL-CAP-311) ---------------
#
# v7 finds `_bmad/` by walking up from the working directory and, in a linked worktree that has none, falls back to
# the main checkout's (`find_project_root` in the tree's script and in `_bmad/scripts/config_utils.py`). A dispatch
# worktree is a linked worktree nested in the main checkout, so one without these files would read, and its session
# write, the main checkout's ticket tree.

#: The code a launch refuses with when the worktree is not its own project root (ERROR, before any session).
PROJECT_ROOT_REFUSAL_CODE = "MRS-DISP-069"
#: The code ``marshal preflight`` reports a checkout's ``core.standalone`` or ``bmad.workspace`` with (WARN).
PROJECT_ROOT_SETTING_CODE = "MRS-PREFLIGHT-017"
#: The three config layers of a checkout v7 merges for ``core.*``, nearest first (the knowledge base's layers 1, 3, 4).
_BMAD_CONFIG_LAYERS = ("_bmad/custom/config.user.toml", "_bmad/custom/config.toml", "_bmad/config.toml")


def project_root_files() -> tuple[str, ...]:
    """The files that make a folder v7's project root, relative to it: ``_bmad/config.toml``,
    ``_bmad/scripts/render_skill.py`` and the ticket tree's own script (``planning_store.tickets_script``)."""
    return ("_bmad/config.toml", "_bmad/scripts/render_skill.py", planning_store.tickets_script(Path()).as_posix())


def missing_project_root_files(checkout: Path, worktree: Path) -> tuple[str, ...]:
    """Each of ``project_root_files`` the dispatching ``checkout`` holds and ``worktree`` lacks, in that order.

    Empty when the worktree holds every one the checkout holds. A checkout that holds none is no v7 checkout and has
    no ``_bmad/`` a worktree could fall back to, so nothing is missing (Story 139.10's plan, reading 1)."""
    return tuple(rel for rel in project_root_files() if (checkout / rel).is_file() and not (worktree / rel).is_file())


def project_root_refusal(worktree: Path, missing: tuple[str, ...]) -> Finding:
    """The ``MRS-DISP-069`` refusal for a worktree that lacks ``missing``."""
    return Finding(
        code=PROJECT_ROOT_REFUSAL_CODE,
        severity=Severity.ERROR,
        message=(
            f"refusing dispatch: worktree {str(worktree)!r} is not its own project root -- it lacks "
            f"{', '.join(missing)}, so v7 would resolve the main checkout's _bmad/ and the session would read and "
            "write the main checkout's ticket tree; nothing was launched"
        ),
        path=str(worktree),
    )


def git_config_value(text: str, section: str, key: str) -> str | None:
    """The last value ``text`` (a git config file) gives ``<section>.<key>``, unquoted; ``None`` when unset.

    Sections and keys compare case-insensitively; a subsection (``[bmad "x"]``) is another section. A bare key
    reads as ``""`` (git's boolean true)."""
    current: str | None = None
    found: str | None = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line[0] in "#;":
            continue
        if line.startswith("["):
            current = line[1 : line.find("]")].strip().lower() if "]" in line else None
            # git reads a setting written on the header line itself (`[bmad] workspace = z`; DW-marshal-139-10-3).
            line = line[line.find("]") + 1 :].strip() if current is not None else ""
            if not line or line[0] in "#;":
                continue
        if current != section.lower():
            continue
        name, eq, value = line.partition("=")
        if name.strip().lower() != key.lower():
            continue
        found = value.split("#", 1)[0].split(";", 1)[0].strip().strip('"') if eq else ""
    return found


def project_root_setting_findings(repo_root: Path, read_text: Callable[[Path], str | None]) -> tuple[Finding, ...]:
    """One ``MRS-PREFLIGHT-017`` (WARN) for each setting of the checkout at ``repo_root`` that moves where v7
    resolves ``_bmad/``: ``core.standalone`` in one of its three config layers, and ``bmad.workspace`` in its common
    git config. ``read_text`` answers ``None`` for a file that is absent; a file it cannot read, and a layer that does
    not parse, are skipped (this report never blocks)."""

    def _read(path: Path) -> str | None:
        try:
            return read_text(path)
        except OSError, PyforgeError:
            return None

    findings: list[Finding] = []
    for rel in _BMAD_CONFIG_LAYERS:
        text = _read(repo_root / rel)
        if text is None:
            continue
        try:
            core = tomllib.loads(text).get("core")
        except tomllib.TOMLDecodeError:
            continue
        if isinstance(core, dict) and "standalone" in core:
            # v7 honours only `true`; any other value changes nothing (DW-marshal-139-10-2).
            effect = (
                "v7 then ignores any outer workspace for this checkout"
                if core["standalone"] is True
                else "v7 honours only true, so this value changes nothing"
            )
            findings.append(
                Finding(
                    code=PROJECT_ROOT_SETTING_CODE,
                    severity=Severity.WARN,
                    message=(
                        f"{rel} sets core.standalone = {core['standalone']!r}: {effect}; "
                        "a dispatch worktree still needs its own _bmad/ (MRS-DISP-069)"
                    ),
                    path=str(repo_root / rel),
                )
            )
    git_config = _read(repo_root / ".git" / "config")
    workspace = git_config_value(git_config, "bmad", "workspace") if git_config is not None else None
    if workspace is not None:
        findings.append(
            Finding(
                code=PROJECT_ROOT_SETTING_CODE,
                severity=Severity.WARN,
                message=(
                    f"the checkout's git config sets bmad.workspace = {workspace!r}: v7 resolves that workspace's "
                    "_bmad/ for a folder of this repository that has none, a dispatch worktree among them"
                ),
                path=str(repo_root / ".git" / "config"),
            )
        )
    return tuple(findings)
