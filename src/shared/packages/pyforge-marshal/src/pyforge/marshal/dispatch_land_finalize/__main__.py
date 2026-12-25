"""Post-merge finalize for dispatch land (Story 22.4, CAP-4).

Spawned as a subprocess by ``dispatch_land`` so ``dispatch_supervisor`` never
imports ``cli/`` (AD-9). Marshal Story 139.6 (MARSHL-CAP-229): the landing's one status write is the
mark of the ticket's plan ``done`` on ``origin/main`` (``dispatch_land.mark_plan_done_on_origin_main``, the ticket
tree's own ``tickets.py mark``); a failed mark is ``MRS-DISP-071`` and exit 1. Then the primary checkout is
fast-forwarded when it is a clean ``main``, the landed ticket's recommended follow-up review and the initiative's
deferrals (a plan's ``deferred:`` entries, the ``## Follow-ups`` bullets a v7.3.0 build leaves and the bullets of its
``deferred-work.md``) reach its ``deferred-work-ledger.md``, and the run is journaled under
``pyforge.core.planning_store.execution_dir``. No sprint ledger, feed, story spec or ``epics.md`` is read or written.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path

from pyforge.core import planning_store
from pyforge.core.flags import kill_switch_on
from pyforge.core.process import PosixProcess, ProcessError, ProcessPort

from pyforge.marshal.adapters.clock_system import SystemClock
from pyforge.marshal.adapters.fs_local import FsError, LocalFs
from pyforge.marshal.adapters.vcs_git import GitVcs, VcsCommandError
from pyforge.marshal.cli.config import repo_root
from pyforge.marshal.cli.deploy import _deploy_writer_id, _DeployRun
from pyforge.marshal.cli.land import _resync_home_branch
from pyforge.marshal.core import deferred_work
from pyforge.marshal.core import dispatch as dispatch_core
from pyforge.marshal.core.commit_vcs import CommittingVcs
from pyforge.marshal.core.egress import to_redacted_text
from pyforge.marshal.core.identity import MalformedStoryKeyError, StoryKey, normalize
from pyforge.marshal.core.journal import CI_PAUSES_AT_MERGE_FIELD, Phase
from pyforge.marshal.core.landing_ci_pauses import CI_PAUSES_UNKNOWN_PARSE_FINALIZE
from pyforge.marshal.core.model import Finding, Severity
from pyforge.marshal.core.refs import ORIGIN_MAIN, ORIGIN_MAIN_SHORT
from pyforge.marshal.dispatch_land import mark_plan_done_on_origin_main, ticket_plan_row
from pyforge.marshal.ports.clock import ClockPort
from pyforge.marshal.ports.commit import VcsRef
from pyforge.marshal.ports.fs import FsPort
from pyforge.marshal.ports.vcs import VcsPort

# Story 53.2 review (B5/B6/B7): mirrors `_LAND_DEFERRED_WORK_LOCK_TIMEOUT_S`
# (cli/land.py) -- same class of lock, same timeout, a distinct constant
# only because this module never imports that one (AD-9).
_FINALIZE_DEFERRED_WORK_LOCK_TIMEOUT_S = 5.0

# Story 51.9 (re-mint of 51.3): distinct journal-kind namespace for this
# module's own resync observation -- never conflated with `cli/land.py`'s
# own `_LAND_*_KIND` constants (a different writer namespace entirely).
_FINALIZE_RESYNC_KIND = "dispatch-land-finalize-resync"

#: `deferred_work_intake.py`'s own `--project` flag takes the SHORT slug
#: (`_project_slug_map` strips this prefix) -- never the full
#: `_bmad-output/projects/<slug>` directory name.
_PROJECT_SLUG_PREFIX = "pyforge-"

#: Marshal Story 139.6: the initiative's tracked deferred-work ledger, beside its Spec.
_DEFERRED_WORK_LEDGER = "deferred-work-ledger.md"


# Story 110.26 (FTFLAG-CAP-7): the kill switch for CAP-275, spelled literally.
FOLLOWUP_REVIEW_TO_LEDGER_FLAG_KEY = "pyforge.marshal.followup_review_to_ledger"


def followup_review_to_ledger_enabled() -> bool:
    """Whether finalize carries a recommended follow-up review into the ledger (CAP-275's kill switch, ON by default)."""
    return kill_switch_on(FOLLOWUP_REVIEW_TO_LEDGER_FLAG_KEY)


@dataclass
class _FollowupReviewCarry:
    """Story 66.1 (MARSHL-CAP-275): the one ``DW-FRR-<story>`` row ``_run_deferred_work_intake``
    publishes beside the intake's own rows, and what came of it. ``candidate`` and ``promoted_date`` go in;
    ``promoted_id`` (set only once the row is on ``origin/main``) and ``finding`` (a WARN the intake's own
    single return value has no room for) come back -- the out-parameter shape ``_execute_promotion_plan``'s
    ``findings`` / ``data`` already use."""

    candidate: deferred_work.FollowupReviewCandidate
    promoted_date: str
    promoted_id: str | None = None
    finding: Finding | None = None


@dataclass
class _FollowupReviewClose:
    """Story 73.1 (MARSHL-CAP-281): the open ``DW-FRR-<story>`` row a landed follow-up review
    run served, to be rendered closed in the same locked publish. ``dw_id``, ``landing`` (the merge subject
    the landing rendered) and ``resolved_date`` go in; ``closed_id`` (set only once the closure is on
    ``origin/main``) and ``finding`` (the WARN the intake's single return value has no room for) come
    back -- ``_FollowupReviewCarry``'s own in/out shape."""

    dw_id: str
    landing: str
    resolved_date: str
    closed_id: str | None = None
    finding: Finding | None = None


def _run_intake_script(process: ProcessPort, root: Path, short_slug: str) -> Finding | None:
    """Run ``scripts/deferred_work_intake.py --fix`` (Story 53.2): ``None`` on a clean run, an
    ``MRS-DISP-047`` WARN when it cannot launch or refuses."""
    try:
        result = process.run(
            [
                sys.executable,
                str(root / "scripts" / "deferred_work_intake.py"),
                "--fix",
                "--project",
                short_slug,
            ],
            cwd=root,
        )
    except ProcessError as exc:
        return Finding(
            code="MRS-DISP-047",
            severity=Severity.WARN,
            message=f"deferred-work intake could not run for {short_slug!r}: {exc}",
        )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        return Finding(
            code="MRS-DISP-047",
            severity=Severity.WARN,
            message=(f"deferred-work intake refused (exit {result.returncode}) for {short_slug!r}: {detail}"),
        )
    return None


def _restore_ledger_copy(fs: FsPort, path: Path, text: str | None) -> None:
    """Put ``path`` back to ``text`` -- the file is removed when it did not exist (``None``)."""
    if text is None:
        path.unlink(missing_ok=True)
    else:
        fs.write_text_atomic(path, text)


def _ledger_publish_base(
    vcs: VcsPort,
    root: Path,
    ledger_rel: str,
    original_text: str | None,
    new_text: str | None,
    *,
    retry: str,
) -> tuple[str | None, str | None]:
    """The ledger text a row edit is built on (Story 66.1's base-text rule, shared by Story 73.1's closure):
    ``(base, None)``, or ``(None, reason)`` when the edit must be skipped. ``retry`` is the verb the skip
    reason's re-run hint uses (``carries`` / ``closes``).

    ``commit_paths_onto_remote_tip`` writes the caller's text over the fetched ``origin/main`` tip, so the
    base is the tip's ledger -- fetched and read here, under the lock the caller holds -- never the primary's
    possibly stale copy: ``remote_text`` when the intake changed nothing (``new_text == original_text``);
    ``new_text`` when the intake changed a primary copy that was the tip's text
    (``original_text == remote_text``); otherwise no base, because two texts are never merged. A tip that
    cannot be fetched or read, and a ledger absent at the tip (one row never creates it), give no base."""
    try:
        vcs.fetch(root, "origin", "main")
        remote_text = vcs.file_text_at_ref(root, ORIGIN_MAIN, ledger_rel)
    except VcsCommandError as exc:
        return None, f"cannot read the deferred-work ledger {ledger_rel!r} at {ORIGIN_MAIN_SHORT}: {exc}"
    if remote_text is None:
        return (
            None,
            f"the deferred-work ledger {ledger_rel!r} does not exist at {ORIGIN_MAIN_SHORT} (one row never creates it)",
        )
    if new_text == original_text:
        return remote_text, None
    if original_text == remote_text:
        return new_text or "", None
    return None, (
        f"the deferred-work ledger {ledger_rel!r} at {ORIGIN_MAIN_SHORT} is not the copy the intake just "
        f"changed, so the two are not merged; a re-run of finalize {retry} it"
    )


def _carry_followup_row(
    vcs: VcsPort,
    root: Path,
    ledger_rel: str,
    original_text: str | None,
    new_text: str | None,
    followup: _FollowupReviewCarry,
) -> tuple[str | None, str | None]:
    """Story 66.1 (CAP-275): the ledger text to publish with ``followup``'s ``DW-FRR-<story>`` row appended,
    and that row's id -- or ``(new_text, None)`` when there is no row to publish (already carried, or skipped
    with a WARN on ``followup.finding``).

    The row is built on the ledger the publish REPLACES, never on the primary's working copy:
    ``commit_paths_onto_remote_tip`` writes the caller's whole text over the fetched ``origin/main`` tip, and
    the primary's copy is stale whenever finalize skipped its resync (a dirty or non-``main`` primary) or a
    concurrent finalize published since. So the tip is fetched and its ledger read here, under the lock the
    caller holds, and the base is:

    * ``remote_text`` when the intake changed nothing (``new_text == original_text``);
    * ``new_text`` when the intake changed the primary's copy and that copy was the tip's text
      (``original_text == remote_text``) -- a faithful successor of the tip;
    * neither otherwise: the intake changed a copy that is not the tip's, and merging two texts is never
      attempted -- the row is skipped (a re-run of finalize carries it).

    A tip that cannot be fetched or read, and a ledger absent at the tip (one row never creates it), skip the
    row the same way. Idempotency (``followup_review_to_promote``) is judged on the base. A skip never touches
    the intake's own publish."""
    story = followup.candidate.story_key
    row_id = deferred_work.followup_review_id(story)
    base, skip_reason = _ledger_publish_base(vcs, root, ledger_rel, original_text, new_text, retry="carries")
    if base is None:
        followup.finding = Finding(
            code="MRS-DISP-047",
            severity=Severity.WARN,
            message=f"story {story}'s recommended follow-up review row ({row_id}) was not carried: {skip_reason}",
            path=ledger_rel,
        )
        return new_text, None
    row = deferred_work.followup_review_to_promote(followup.candidate, base)
    if row is None:
        return new_text, None
    entry = deferred_work.render_followup_review_entry(row, promoted_date=followup.promoted_date)
    return deferred_work.append_ledger_entry(base, entry), row_id


def _close_followup_row(
    vcs: VcsPort,
    root: Path,
    ledger_rel: str,
    original_text: str | None,
    new_text: str | None,
    publish_text: str | None,
    carried: bool,
    close: _FollowupReviewClose,
) -> tuple[str | None, str | None]:
    """Story 73.1 (CAP-281): the ledger text to publish with ``close``'s ``DW-FRR-<story>`` row rendered closed,
    and that row's id -- or ``(publish_text, None)`` when there is nothing to close (the row is absent or no
    longer ``open``, so a re-run closes nothing twice) or the closure was skipped with a WARN on
    ``close.finding``. A skip never touches the text already built for the intake's own publish.

    It rides the same base as the carry (``_ledger_publish_base``): ``publish_text`` itself when the carry
    just built it on the tip's ledger (``carried``), else the tip's ledger the closure fetches and reads."""
    row_id = close.dw_id
    if carried:
        base: str | None = publish_text
        skip_reason: str | None = None
    else:
        base, skip_reason = _ledger_publish_base(vcs, root, ledger_rel, original_text, new_text, retry="closes")
    if base is None:
        close.finding = Finding(
            code="MRS-DISP-047",
            severity=Severity.WARN,
            message=f"the follow-up review row ({row_id}) was not closed: {skip_reason}",
            path=ledger_rel,
        )
        return publish_text, None
    closed = deferred_work.close_followup_review_row(
        base, row_id, resolved_date=close.resolved_date, landing=close.landing
    )
    if closed is None:
        return publish_text, None
    return closed, row_id


def _run_deferred_work_intake(
    process: ProcessPort,
    fs: FsPort,
    vcs: CommittingVcs,
    root: Path,
    project_slug: str,
    story_key: str,
    *,
    followup: _FollowupReviewCarry | None = None,
    close: _FollowupReviewClose | None = None,
) -> Finding | None:
    """Story 53.2 (MARSHL-CAP-261b): promote this landing's
    story spec's own frontmatter ``deferred:`` entries, and the bullets a
    v7.3.0 build leaves under ``## Follow-ups`` (marshal Stories 142.2 and 142.6)
    or in the initiative's ``deferred-work.md``, into the project's
    tracked ``deferred-work-ledger.md`` via ``scripts/deferred_work_intake.py
    --fix`` -- the hand-driven gap that script's own module docstring names
    (bmad-loop's harvest only covers loop runs, never a dispatch land).

    Returns ``None`` on a clean or no-op intake run. Never blocking -- the
    PR has already merged by the time this runs, so an intake refusal (e.g.
    a deferral with no resolvable ``location:``) is journaled through the
    same non-gating ``MRS-DISP-047`` tier ``_reconcile_spec_surface_drift``
    (``dispatch_land.py``) uses, never silently dropped, and never a second
    landing refusal this far past the merge.

    Review pass 2026-09-20 (B5/B6/B7): the script's own ``--fix`` writes the
    tracked ledger directly to ``root``'s working tree (``os.replace``) with
    no commit and no lock -- left as-is, this both loses the promotion (B5)
    and poisons the NEXT finalize's ``has_uncommitted_changes`` gate with
    dirt that was never actually committed on ``main`` (B6). Held under the
    same advisory-lock primitive ``_promote_deferred_work`` already uses
    (B7), this now: reads the
    ledger's pre-``--fix`` text, runs ``--fix``, and -- only when the text
    actually changed -- publishes the new text onto ``origin/main`` via
    ``commit_paths_onto_remote_tip`` (CAP-5: an isolated detached worktree,
    never a commit on ``root`` itself) and restores ``root``'s own working
    -tree copy back to its pre-``--fix`` text. The authoritative write now
    lives on ``origin/main``; a later resync picks it up the normal way, and
    ``root`` is never left dirty by this step.

    Story 66.1 (CAP-275): ``followup``, when given, is the landed story's
    recommended follow-up review. Its ``DW-FRR-<story>`` row is added to the
    text this step publishes, in ONE publish with the intake's own rows, so
    neither can drop the other, and a refused or no-op intake still
    publishes the row. ``_carry_followup_row`` builds it on ``origin/main``'s
    ledger -- the text the publish replaces -- never on the primary's
    possibly stale copy. A script that refused or could not launch leaves the
    primary's copy as it read before the script (a half-written ledger is
    put back). Any failure to carry the row is a WARN on ``followup.finding``
    and never touches the intake's own publish; a publish that fails after a
    refused intake has no return slot of its own (the refusal holds it) and
    lands there too.

    Story 73.1 (CAP-281): ``close``, when given, is the open ``DW-FRR-<story>`` row a landed follow-up review
    run served. It is rendered ``status: closed`` (``resolved:`` naming the landing) on the same
    ``origin/main``-based text, inside the same lock and the same single publish, by ``_close_followup_row``;
    its failures are a WARN on ``close.finding`` and never touch the intake's own publish."""
    short_slug = project_slug.removeprefix(_PROJECT_SLUG_PREFIX)
    # Marshal Story 139.6: the tracked ledger is the initiative's, found through the store's one resolver.
    tracked_path = planning_store.initiative_dir(root, project_slug) / _DEFERRED_WORK_LEDGER
    tracked_rel = tracked_path.relative_to(root).as_posix()
    try:
        lock = fs.acquire_advisory_lock(tracked_path, timeout_s=_FINALIZE_DEFERRED_WORK_LOCK_TIMEOUT_S)
    except FsError as exc:
        not_carried = ""
        if followup is not None:
            story = followup.candidate.story_key
            not_carried = (
                f"; story {story}'s recommended follow-up review row "
                f"({deferred_work.followup_review_id(story)}) was not carried"
            )
        if close is not None:
            not_carried += f"; the follow-up review row ({close.dw_id}) was not closed"
        return Finding(
            code="MRS-DISP-047",
            severity=Severity.WARN,
            message=(
                f"cannot acquire the deferred-work-ledger lock on "
                f"{str(tracked_path)!r} within "
                f"{_FINALIZE_DEFERRED_WORK_LOCK_TIMEOUT_S}s -- another "
                f"finalize is plausibly running concurrently for "
                f"{short_slug!r}; deferred-work intake skipped this run: {exc}{not_carried}"
            ),
        )
    try:
        original_text = fs.read_text(tracked_path)
        intake_finding = _run_intake_script(process, root, short_slug)
        if intake_finding is None:
            new_text = fs.read_text(tracked_path)
        else:
            # A refused or unlaunchable run leaves the ledger as it read before the script: a script that
            # wrote before it failed must not leave the primary dirty, nor feed a half-written ledger on.
            new_text = original_text
            if fs.read_text(tracked_path) != original_text:
                _restore_ledger_copy(fs, tracked_path, original_text)
        publish_text, row_id = new_text, None
        if followup is not None:
            publish_text, row_id = _carry_followup_row(vcs, root, tracked_rel, original_text, new_text, followup)
        closed_id: str | None = None
        if close is not None:
            publish_text, closed_id = _close_followup_row(
                vcs, root, tracked_rel, original_text, new_text, publish_text, row_id is not None, close
            )
        if row_id is None and closed_id is None and publish_text == original_text:
            return intake_finding
        intake_rows = new_text != original_text
        if closed_id is not None:
            # Story 73.1: the closure names every edit this one publish carries.
            actions = [
                *(["promote deferred-work intake"] if intake_rows else []),
                *([f"carry follow-up review row {row_id}"] if row_id is not None else []),
                f"close follow-up review row {closed_id}",
            ]
            kinds = [
                *(["intake"] if intake_rows else []),
                *(["follow-up review carry"] if row_id is not None else []),
                "follow-up review closure",
            ]
            commit_message = f"marshal: {' and '.join(actions)} for {short_slug!r}"
            skip_reason = f"marshal deferred-work {' and '.join(kinds)} for {short_slug!r}, story {story_key}"
            published = " and ".join(
                [
                    *(["deferred-work intake"] if intake_rows else []),
                    *([f"follow-up review row {row_id}"] if row_id is not None else []),
                    f"closure of follow-up review row {closed_id}",
                ]
            )
        elif row_id is None:
            commit_message = f"marshal: promote deferred-work intake for {short_slug!r}"
            skip_reason = f"marshal deferred-work intake for {short_slug!r}, story {story_key}"
            published = "deferred-work intake"
        elif intake_rows:
            commit_message = (
                f"marshal: promote deferred-work intake and carry follow-up review row {row_id} for {short_slug!r}"
            )
            skip_reason = (
                f"marshal deferred-work intake and follow-up review carry for {short_slug!r}, story {story_key}"
            )
            published = f"deferred-work intake and follow-up review row {row_id}"
        else:
            commit_message = (
                f"marshal: carry follow-up review row {row_id} into the deferred-work ledger for {short_slug!r}"
            )
            skip_reason = f"marshal deferred-work follow-up review carry for {short_slug!r}, story {story_key}"
            published = f"deferred-work ledger update (follow-up review row {row_id})"
        commit_finding: Finding | None = None
        try:
            vcs.commit_paths_onto_remote_tip(
                root,
                remote=VcsRef("origin"),
                ref=VcsRef("main"),
                writes=((tracked_rel, publish_text or ""),),
                message=to_redacted_text(commit_message),
                # Story 68.1 (CAP-277): an initiative-folder-only publish, named by its story;
                # the adapter proves the commit's paths before it sets the journaled opt-out.
                preflight_skip_reason=to_redacted_text(skip_reason),
            )
        except VcsCommandError as exc:
            commit_finding = Finding(
                code="MRS-DISP-047",
                severity=Severity.WARN,
                message=(
                    f"{published} for {short_slug!r} wrote "
                    f"{str(tracked_path)!r} but could not be "
                    f"published to 'origin/main': {exc}"
                ),
            )
        else:
            if followup is not None and row_id is not None:
                followup.promoted_id = row_id
            if close is not None and closed_id is not None:
                close.closed_id = closed_id
        finally:
            _restore_ledger_copy(fs, tracked_path, original_text)
        if intake_finding is None:
            return commit_finding
        # A refused run publishes only the follow-up rows, so a failed publish has no other place to go.
        if commit_finding is not None:
            if followup is not None:
                followup.finding = commit_finding
            elif close is not None:
                close.finding = commit_finding
        return intake_finding
    finally:
        fs.release_advisory_lock(lock)


def _local_spec_rel_path(root: Path, worktree: Path | None, project_slug: str, key: StoryKey) -> str | None:
    """Story 66.1 (Story 79.1): the landed story's plan path, repo-relative, resolved against ``root`` and then the
    dispatch ``worktree`` -- the primary's local tree may not hold a plan the merged PR added until the resync later in
    a finalize run. ``None`` when neither does. Marshal Story 139.6: on the ticket tree it is the ticket's plan
    (``pyforge.core.ticket_tree``); a checkout from before the move resolves its tracked v6 spec as before."""
    for base in (root, worktree):
        if base is None:
            continue
        found = ticket_plan_row(base, project_slug, str(key))
        if found is not None and found.plan is not None and found.plan.is_relative_to(base):
            return found.plan.relative_to(base).as_posix()
        rel = dispatch_core.story_spec_rel_path(base, project_slug, str(key))
        if rel is not None:
            return rel
    return None


def _followup_review_carry(
    vcs: VcsPort,
    root: Path,
    project_slug: str,
    key: StoryKey,
    worktree: Path | None,
    clock: ClockPort,
    findings: list[Finding],
) -> _FollowupReviewCarry | None:
    """Story 66.1 (MARSHL-CAP-275): the landed story's recommended follow-up review, ready for
    ``_run_deferred_work_intake`` to publish -- or ``None``. The spec is read at ``ORIGIN_MAIN`` (the ref the
    landing's own bookkeeping reads) through the two halves ``dispatch_core.spec_text_at_ref`` is made of
    (``_local_spec_rel_path`` + ``file_text_at_ref``), so the path resolves through the dispatch worktree too.
    A story with no local spec, a spec absent at ``ORIGIN_MAIN``, a spec that does not read ``status: done``
    and an absent, ``false`` or unreadable flag all answer ``None`` silently. A spec that cannot be read at
    ``ORIGIN_MAIN`` is an ``MRS-DISP-047`` WARN appended to ``findings`` -- the post-merge bookkeeping tier,
    never a landing refusal this far past the merge."""
    rel = _local_spec_rel_path(root, worktree, project_slug, key)
    if rel is None:
        return None
    try:
        # Marshal Story 139.6: the plan is read at a freshly fetched `origin/main` (the landing's merge and its mark),
        # never at a remote-tracking ref the primary last fetched before the merge.
        vcs.fetch(root, "origin", "main")
        spec_text = vcs.file_text_at_ref(root, ORIGIN_MAIN, rel)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DISP-047",
                severity=Severity.WARN,
                message=(
                    f"cannot read story {key}'s tracked spec {rel!r} at {ORIGIN_MAIN_SHORT} to carry its "
                    f"recommended follow-up review: {exc}"
                ),
                path=rel,
            )
        )
        return None
    candidate = deferred_work.followup_review_candidate(spec_text, key, rel)
    if candidate is None:
        return None
    return _FollowupReviewCarry(candidate=candidate, promoted_date=clock.now().date().isoformat())


def _parse_ci_pauses_at_merge_arg(raw: str | None) -> dict[str, object] | None:
    if raw is None:
        return None
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        return dict(CI_PAUSES_UNKNOWN_PARSE_FINALIZE)
    if not isinstance(parsed, dict):
        return dict(CI_PAUSES_UNKNOWN_PARSE_FINALIZE)
    return parsed


def finalize_dispatch_land(
    project_slug: str,
    story_key: str,
    worktree: Path | None = None,
    process: ProcessPort | None = None,
    clock: ClockPort | None = None,
    followup_review_id: str | None = None,
    landing: str | None = None,
    ci_pauses_at_merge: str | None = None,
) -> int:
    """Run the post-merge finalize sequence for ``story_key``.

    ``worktree`` (Story 51.2), when given, is the dispatch worktree the
    session actually ran in -- the second place the ticket's plan is looked
    for (Story 79.1). ``None`` (the default) looks only in the primary.
    ``clock`` (Story 66.1) dates the follow-up review row; ``None`` is the
    system clock. ``followup_review_id`` and ``landing`` (Story 73.1, CAP-281)
    are the open ``DW-FRR-<story>`` row a landed follow-up review run served and
    the merge subject that landed it: the row is closed in the intake step's own
    locked publish. ``None`` (every normal landing) closes nothing."""
    root = repo_root()
    fs = LocalFs()
    vcs = GitVcs()
    process = process if process is not None else PosixProcess()
    clock = clock if clock is not None else SystemClock()
    try:
        key = normalize(story_key)
    except MalformedStoryKeyError as exc:
        print(f"dispatch land finalize: {exc}", file=sys.stderr)
        return 1

    findings: list = []
    deploy_run = _DeployRun(fs, root, project_slug, _deploy_writer_id("dispatch-land-finalize"))
    # Marshal Story 139.6 (CAP-229): the landing's one status write. The merge is on `origin/main` (finalize runs only
    # after it); the ticket's plan is marked `done` there by the ticket tree's own script, in a throwaway worktree of
    # the tip, and read back. A failed mark is an ERROR finding, so the exit rule below makes it exit 1.
    mark_finding = mark_plan_done_on_origin_main(vcs, root, project_slug, str(key))
    if mark_finding is not None:
        findings.append(mark_finding)
    # Story 51.9 (re-mint of 51.3): the mark above deliberately
    # never touches the primary checkout's own working tree (CAP-5) -- so
    # nothing else picked up that write either, and the fleet
    # campaign's next cycle kept reading the primary's stale on-disk
    # copy until a human ran `git pull`. Reuse
    # `_resync_home_branch` VERBATIM (same primitive `marshal land` already
    # uses to keep a loop-home current with `origin/main`) to fast-forward
    # THIS primary checkout too, whenever it is safely a clean `main` at
    # its own tip -- a dirty or non-`main` checkout is refused exactly as
    # `_resync_home_branch` already refuses one, via its own pre-existing
    # `_MRS_LAND_009` WARN, never a second write path.
    #
    # Review pass 2026-09-19: `_resync_home_branch` only checks SHA-match,
    # never dirtiness -- a dirty checkout sitting exactly at local `main`'s
    # own tip would pass that check unchanged and still get fast-forwarded
    # with the dirty changes in place. Gate on dirtiness HERE, before even
    # calling it, rather than modifying that shared primitive.
    if vcs.has_uncommitted_changes(root):
        resynced = False
    else:
        resynced = _resync_home_branch(vcs, True, "merge", root, root, "main", "main", findings)
    # Story 66.1 (CAP-275): the landed story's recommended follow-up review rides the intake's own locked
    # publish, read after the resync so the primary holds the spec the merged PR may have added. Every
    # failure is a WARN: the PR has already merged.
    followup = _followup_review_carry(vcs, root, project_slug, key, worktree, clock, findings)
    # Story 73.1 (CAP-281): the follow-up review run that just landed closes the row it served, in the
    # same locked publish as the carry above -- a normal landing passes no row id and closes nothing.
    close = (
        _FollowupReviewClose(
            dw_id=followup_review_id,
            landing=landing or "",
            resolved_date=clock.now().date().isoformat(),
        )
        if followup_review_id is not None
        else None
    )
    # Story 110.26 (spec-feature-flag-governance CAP-7; CAP-275): the kill switch. OFF carries no follow-up
    # review into the deferred-work ledger and closes none -- the recommendation stays in the story spec only --
    # while the intake itself (Story 53.2: a build's deferrals reach the ledger) runs as before.
    if not followup_review_to_ledger_enabled():
        followup = None
        close = None
    intake_finding = _run_deferred_work_intake(
        process, fs, vcs, root, project_slug, str(key), followup=followup, close=close
    )
    if intake_finding is not None:
        findings.append(intake_finding)
    if followup is not None and followup.finding is not None:
        findings.append(followup.finding)
    if close is not None and close.finding is not None:
        findings.append(close.finding)
    finalize_payload: dict[str, object] = {
        "story_key": str(key),
        "resynced": resynced,
        "deferred_work_intake_finding": (intake_finding.to_json_dict() if intake_finding is not None else None),
        # Marshal Story 139.6: the ticket's plan reads `done` on `origin/main` after THIS run's mark.
        "plan_marked_done": mark_finding is None,
        # Story 66.1 (CAP-275): the `DW-FRR-<story>` row THIS run published onto origin/main, else null
        # (not flagged, already carried, or a failed read/publish -- the WARN names which).
        "followup_review_promoted_id": followup.promoted_id if followup is not None else None,
        # Story 73.1 (CAP-281): the `DW-FRR-<story>` row THIS run closed on origin/main, else null (a
        # normal landing, a row already closed or absent, or a failed publish -- the WARN names which).
        "followup_review_closed_id": close.closed_id if close is not None else None,
        # Story 68.1 (CAP-277): every finding this run collected, all severities -- the
        # mark's MRS-DISP-071, the resync's MRS-LAND-009, the intake's MRS-DISP-047 -- so a failed
        # step is on the journal, not only in a stderr nobody reads.
        "findings": [finding.to_json_dict() for finding in findings],
    }
    ci_pauses_record = _parse_ci_pauses_at_merge_arg(ci_pauses_at_merge)
    if ci_pauses_record is not None:
        finalize_payload[CI_PAUSES_AT_MERGE_FIELD] = ci_pauses_record
    deploy_run.write(
        findings,
        kind=_FINALIZE_RESYNC_KIND,
        phase=Phase.OBSERVATION,
        payload=finalize_payload,
    )
    blocking = [f for f in findings if f.severity.name == "ERROR"]
    if blocking:
        for finding in blocking:
            print(f"finding {finding.code}: {finding.message}", file=sys.stderr)
        return 1
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Dispatch land finalize (Story 22.4)")
    parser.add_argument("project_slug")
    parser.add_argument("story_key")
    parser.add_argument("worktree", nargs="?", default=None)
    # Story 73.1 (CAP-281): a follow-up review run's landing names the row it closes and the merge subject.
    parser.add_argument("--followup-review-id", dest="followup_review_id", default=None)
    parser.add_argument("--landing-subject", dest="landing_subject", default=None)
    parser.add_argument("--ci-pauses-at-merge", dest="ci_pauses_at_merge", default=None)
    args = parser.parse_args(argv)
    worktree = Path(args.worktree) if args.worktree is not None else None
    if args.followup_review_id is None:
        return finalize_dispatch_land(
            args.project_slug,
            args.story_key,
            worktree,
            ci_pauses_at_merge=args.ci_pauses_at_merge,
        )
    return finalize_dispatch_land(
        args.project_slug,
        args.story_key,
        worktree,
        followup_review_id=args.followup_review_id,
        landing=args.landing_subject,
        ci_pauses_at_merge=args.ci_pauses_at_merge,
    )


if __name__ == "__main__":
    raise SystemExit(main())
