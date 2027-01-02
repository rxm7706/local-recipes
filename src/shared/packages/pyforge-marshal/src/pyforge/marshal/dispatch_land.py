"""Dispatch landing via existing Epic 4 machinery (Story 22.4, FR-193 CAP-4).

Impure edge for the dispatch supervisor: after independent verification
passes, land through ``cli/land.py``/``deploy`` composition (PR merge with
FR-187 subject, Story 4.1 spec promotion, Epic 15 ledger). Lives outside
``cli/`` so ``dispatch_supervisor`` may import it (AD-9).

Story 80.1 (CAP-284): immediately before ``forge.merge_pr`` the landing waits
for the PR head's check runs and refuses on a red one or at the timeout
(``_wait_for_landing_checks``, bounded by the ``dispatch.landing_check_*``
policy keys) -- ``main`` has no branch protection, so nothing else makes a
landing wait for CI.
"""

from __future__ import annotations

import importlib.util
import json
import re
import shutil
import sys
import tempfile
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

from pyforge.core import planning_store, ticket_tree
from pyforge.core.flags import read_boolean
from pyforge.core.process import PosixProcess, ProcessError, ProcessPort

from .adapters.doctor_cli import Unavailable, read_spec_surface
from .adapters.forge_gh import GhForge
from .adapters.forge_root import forge_repo
from .adapters.fs_local import LocalFs
from .adapters.steward_cli import StewardCli
from .adapters.vcs_git import GitVcs, VcsCommandError
from .core import deferred_work, identity, promotion, ticket_status
from .core import dispatch as dispatch_core
from .core.commit_vcs import CommittingVcs
from .core.dispatch_harness_done import (
    FollowupReview,
    evaluate_landing_review_gate,
    land_only_spec_refusal_message,
    landing_review_passed,
    parse_spec_status,
    resolve_hold_dispatch_landing,
)
from .core.dispatch_landing import (
    SPEC_SURFACE_BASELINE_REL,
    DispatchLandingVerdict,
    may_attempt_dispatch_landing,
    merge_subject_is_marshal_native,
    refuse_unverified_landing,
)
from .core.dispatch_verification import DispatchVerificationVerdict
from .core.egress import Redacted, to_redacted_text
from .core.identity import MalformedStoryKeyError, StoryKey, normalize, render_feed_key
from .core.journal import CI_PAUSES_AT_MERGE_FIELD, LANDING_CHECKS_FIELD
from .core.landing_checks import CheckRun, CheckState, classify_check_runs
from .core.landing_ci_pauses import append_ci_pauses_line_to_pr_body
from .core.model import Envelope, Finding, Severity, Status, build_envelope, status_for
from .core.policy import EffectivePolicy, LandingCheckSettings, resolve_landing_check_settings
from .core.refs import ORIGIN_MAIN as _ORIGIN_MAIN
from .core.refs import ORIGIN_MAIN_SHORT
from .core.verdict import compute_verdict
from .dispatch_land_heal import DispatchLandHealResult, try_heal_dispatch_land_merge
from .dispatch_verify import (
    compose_dispatch_policy,
    landing_ci_pauses_enabled,
    run_verify_commands_only,
)
from .ports.commit import VcsRef
from .ports.forge import ForgeCommandError, ForgePort, ForgeRef
from .ports.fs import FsPort
from .ports.vcs import VcsPort

_MERGE_BASE = "main"
_MAINTENANCE_LABEL = "maintenance"
# Story 51.1: `_ORIGIN_MAIN` (imported above from `core.refs`, Story 60.1) is
# deliberately never `_MERGE_BASE`, which since Story 72.1 is only the PR's
# base branch, the fetch argument and the heal base -- every merge fact in
# this file reads `_ORIGIN_MAIN`. Verifying against the local `main` would reproduce
# the exact blind spot this story fixes: the 50.4/27.5 incident's
# operator-composed merge commit landed against `origin/main`, not
# whatever a stale local `main` happened to be.
_ORIGIN_REMOTE = "origin"
# `_ORIGIN_MAIN` is the full refname (Story 60.1, CAP-270; the heal's probe since 59.1);
# messages name it `ORIGIN_MAIN_SHORT`, as people read it.
# Story 68.1: how much of a failed finalize's stderr the MRS-DISP-020 message keeps (its tail).
_FINALIZE_DETAIL_MAX_CHARS = 1500


@dataclass(frozen=True)
class DispatchLandingResult:
    """Outcome of a dispatch land attempt.

    ``pr_number``/``subject``/``marshal_native`` are populated on
    ``REFUSED`` too, once each is known (Story 51.2) -- not just on
    ``LANDED``. ``merge_sha`` stays ``None`` on every ``REFUSED`` result;
    it is only ever set once an actual merge SHA exists."""

    verdict: DispatchLandingVerdict
    merge_sha: str | None = None
    pr_number: int | None = None
    subject: str | None = None
    marshal_native: bool = False


def _dispatch_pr_title(slug: str, story_key: StoryKey) -> Redacted:
    return Redacted(f"feat({slug.removeprefix('pyforge-')}): Story {story_key}")


def _dispatch_pr_body(story_key: StoryKey) -> Redacted:
    return Redacted(f"Dispatch-landed story {story_key} via marshal factory dispatch (CAP-4).")


# Story 100.1 (CAP-292): WARN when the pre-merge PR body update fails; merge proceeds.
_LANDING_CI_PAUSES_PR_UPDATE_CODE = "MRS-DISP-066"


def _record_ci_pauses_at_merge_before_merge(
    *,
    repo_root: Path,
    process: ProcessPort,
    forge: ForgePort,
    repo_ref: ForgeRef,
    pr_number: int,
    project_slug: str,
    key: StoryKey,
    findings: list[Finding],
    data: dict[str, object],
) -> None:
    """One steward read per landing; writes ``ci_pauses_at_merge`` and updates the PR body."""
    record = StewardCli(process).ci_status_record(repo_root=repo_root)
    data[CI_PAUSES_AT_MERGE_FIELD] = record
    body_text = append_ci_pauses_line_to_pr_body(_dispatch_pr_body(key).text, record)
    title = _dispatch_pr_title(project_slug, key)
    try:
        forge.update_pr(repo_ref, pr_number, title, Redacted(body_text))
    except ForgeCommandError as exc:
        findings.append(
            Finding(
                code=_LANDING_CI_PAUSES_PR_UPDATE_CODE,
                severity=Severity.WARN,
                message=f"could not update PR #{pr_number} with CI pause line before merge: {exc}",
            )
        )


def _tail_lines(text: str, *, limit: int = 20) -> str:
    lines = text.strip().splitlines()
    return "\n".join(lines[-limit:])


def _describe_verify_failures(reports: tuple[dict[str, object], ...], verify_findings: tuple[Finding, ...]) -> str:
    """Names each failing command plus the tail of its captured output, so
    a runtime exception (e.g. the 50.4/27.5 fixture's ``bare_merge.py``
    ``TypeError``) is legible directly from the ``MRS-DISP-044`` finding,
    not just from the envelope's own data blob.

    Review finding (2026-09-19): re-deriving the "ran but failed" phrasing
    from ``reports`` alone reported a signal-killed command as "exited -9"
    instead of "was terminated by signal 9", and a never-ran command's
    reason as a generic "could not be run" -- discarding the real reason
    ``gate.classify_outcome`` already computed. This now reuses each
    failing command's own ``Finding.message`` (already phrased correctly
    for both cases) as the header, only appending the captured
    stdout/stderr tail when the command actually ran -- ``Finding.message``
    itself never carries captured output. ``reports`` and
    ``verify_findings`` come from the same single pass over
    ``effective.verify_commands.value`` (one report per command, one
    finding only for a non-passing command), so filtering ``reports`` down
    to the non-passing ones lines them up with ``verify_findings`` in
    order."""
    failing_reports = [r for r in reports if r.get("returncode") != 0]
    parts: list[str] = []
    for report, finding in zip(failing_reports, verify_findings, strict=True):
        if not report.get("resolvable", True):
            parts.append(finding.message)
            continue
        captured = f"{report.get('stdout') or ''}{report.get('stderr') or ''}"
        parts.append(f"{finding.message}: {_tail_lines(captured)}")
    return "; ".join(parts)


def _refuse_via_merge_tree_preview(
    *,
    git_repo_root: Path,
    worktree: Path,
    head_branch: str,
    head_sha: str,
    effective: EffectivePolicy,
    vcs: VcsPort,
    process: ProcessPort,
) -> Finding | None:
    """Story 51.1: before ``forge.merge_pr``, when the branch's baseline is
    behind ``origin/main`` at all, materialize the tree ``git merge-tree
    --write-tree`` would actually produce into a throwaway worktree and
    re-run the station's own ``verify_commands`` against it -- catching a
    runtime break the branch's own verification never sees, because it only
    ever ran against the branch's own tree (the 2026-09-18 50.4/27.5
    incident this story fixes). Returns an ``MRS-DISP-044`` finding when the
    preview run is red or unevaluable; ``None`` when the branch is already
    even with ``origin/main``, or the preview is clean and green. A real
    (git-detected) merge conflict is untouched: ``merge_tree_write``
    returning ``None`` falls through to the existing ``forge.merge_pr``
    attempt and its ``MRS-DISP-038``/heal path, which already owns it."""
    try:
        vcs.fetch(git_repo_root, _ORIGIN_REMOTE, _MERGE_BASE)
        behind = vcs.commits_behind(worktree, _ORIGIN_MAIN)
    except VcsCommandError as exc:
        return Finding(
            code="MRS-DISP-044",
            severity=Severity.ERROR,
            message=(f"cannot determine whether {head_branch!r} is behind {ORIGIN_MAIN_SHORT!r} before landing: {exc}"),
        )
    if behind == 0:
        return None

    try:
        tree_oid = vcs.merge_tree_write(git_repo_root, _ORIGIN_MAIN, head_sha)
    except VcsCommandError as exc:
        return Finding(
            code="MRS-DISP-044",
            severity=Severity.ERROR,
            message=(f"cannot preview the merge of {head_branch!r} onto {ORIGIN_MAIN_SHORT!r} before landing: {exc}"),
        )
    if tree_oid is None:
        # A real git-detected conflict -- already owned by the existing
        # MRS-DISP-038/heal path once `forge.merge_pr` itself hits it.
        return None

    preview_home = Path(tempfile.mkdtemp(prefix="marshal-land-verify-"))
    # `git worktree add` refuses to reuse a directory it did not create
    # itself -- mirrors `merge_branch`'s own mkdtemp+rmdir dance.
    preview_home.rmdir()
    # Review finding (2026-09-19): the ORIGINAL version only wrapped
    # `run_verify_commands_only` in this `finally` -- an `add_worktree_for_tree`
    # failure returned immediately with no cleanup attempt at all, violating
    # this story's own acceptance criterion that the preview worktree is
    # always removed (best-effort) on every return-or-raise path. Both calls
    # now share one `try/finally`. The `finally` itself mirrors `merge_branch`'s
    # own two-stage cleanup (`adapters/vcs_git.py`): try `remove_worktree`
    # first; if that fails (or there was nothing to remove, e.g.
    # `add_worktree_for_tree` never got as far as registering the worktree),
    # fall back to a raw `shutil.rmtree` plus `prune_worktrees` -- both
    # swallowing any failure of their own, same as `merge_branch`.
    story_changed_files: tuple[str, ...] | None = None
    try:
        story_changed_files = vcs.changed_files(git_repo_root, worktree, base=_ORIGIN_MAIN)
    except VcsCommandError:
        story_changed_files = None

    try:
        try:
            vcs.add_worktree_for_tree(
                git_repo_root,
                preview_home,
                tree_oid,
                parent=_ORIGIN_MAIN,
                second_parent=head_sha,
            )
        except VcsCommandError as exc:
            return Finding(
                code="MRS-DISP-044",
                severity=Severity.ERROR,
                message=(
                    f"cannot materialize the merge-tree preview of {head_branch!r} onto {ORIGIN_MAIN_SHORT!r}: {exc}"
                ),
            )

        reports, command_findings, preview_findings = run_verify_commands_only(
            effective,
            process=process,
            worktree=preview_home,
            repo_root=git_repo_root,
            vcs=vcs,
            story_changed_files=story_changed_files,
        )
    finally:
        removed = False
        try:
            vcs.remove_worktree(git_repo_root, preview_home, force=True)
            removed = True
        except VcsCommandError:
            pass
        if not removed:
            shutil.rmtree(preview_home, ignore_errors=True)
            try:
                vcs.prune_worktrees(git_repo_root)
            except VcsCommandError:
                pass

    preview_errors = [f for f in preview_findings if f.severity is Severity.ERROR]
    if preview_errors:
        return Finding(
            code="MRS-DISP-044",
            severity=Severity.ERROR,
            message=(
                f"merge-tree preview of {head_branch!r} onto {ORIGIN_MAIN_SHORT!r} "
                f"could not derive verification scope: {preview_errors[0].message}"
            ),
        )
    if not command_findings:
        return None
    return Finding(
        code="MRS-DISP-044",
        severity=Severity.ERROR,
        message=(
            f"merge-tree preview of {head_branch!r} onto {ORIGIN_MAIN_SHORT!r} "
            f"failed verification: {_describe_verify_failures(reports, command_findings)}"
        ),
    )


#: The trailing `--write-baseline --spec {name}` remedy suffix every
#: `drift`/`drift-presumed` finding message ends with (verbatim from
#: `pyforge.doctor.sources.chain._drift_findings`) -- the one place the
#: spec name is recoverable from, since the Finding's own `evidence` carries
#: only `{"path": ...}`. `\S+` is safe: a spec name is `<project>/<spec-dir>`
#: and neither segment contains whitespace.
_SPEC_SURFACE_NAME_RE = re.compile(r"--write-baseline --spec (\S+)\s*$")


def _group_surface_findings(surface_findings: Iterable[Any]) -> tuple[dict[str, set[str]], set[str]]:
    """Split a spec-surface verdict into ``({spec: drifted paths}, {specs with
    no stamped baseline})``. Only ``drift``/``drift-presumed`` rows that carry
    both a spec name (recovered from the trailing remedy) and a path count;
    every other check is not reconcile's business."""
    by_spec: dict[str, set[str]] = {}
    no_baseline: set[str] = set()
    for finding in surface_findings:
        if finding.check == "no-baseline":
            # Story 53.2 review (B2/E1): a spec with no stamped baseline
            # entry has no per-file drift breakdown to diff against
            # `changed` at all -- collected separately so it can be
            # failed closed rather than silently skipped.
            match = _SPEC_SURFACE_NAME_RE.search(finding.message)
            if match:
                no_baseline.add(match.group(1))
            continue
        if finding.check not in ("drift", "drift-presumed"):
            continue
        match = _SPEC_SURFACE_NAME_RE.search(finding.message)
        path = finding.evidence.get("path") if finding.evidence else None
        if not match or not path:
            continue
        by_spec.setdefault(match.group(1), set()).add(path)
    return by_spec, no_baseline


_SPEC_SURFACE_CHECK_REPO_ROOT = "REPO_ROOT = Path(__file__).resolve().parent.parent"
_spec_surface_check_cache: dict[str, object] = {}


def _load_spec_surface_check(worktree: Path):
    """Load ``scripts/spec_surface_check.py`` with ``REPO_ROOT`` pinned to ``worktree``."""
    key = str(worktree.resolve())
    cached = _spec_surface_check_cache.get(key)
    if cached is not None:
        return cached
    script = worktree / "scripts" / "spec_surface_check.py"
    source = script.read_text(encoding="utf-8")
    repointed = f"REPO_ROOT = Path({str(worktree)!r})"
    if _SPEC_SURFACE_CHECK_REPO_ROOT in source:
        patched = source.replace(_SPEC_SURFACE_CHECK_REPO_ROOT, repointed)
    elif repointed in source:
        patched = source
    else:
        msg = "scripts/spec_surface_check.py REPO_ROOT assignment moved; update dispatch_land loader"
        raise RuntimeError(msg)
    spec = importlib.util.spec_from_file_location(f"spec_surface_check_{key}", script)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load spec-surface stamp helper from {script}")
    module = importlib.util.module_from_spec(spec)
    exec(compile(patched, str(script), "exec"), module.__dict__)  # noqa: S102 -- trusted repo script
    _spec_surface_check_cache[key] = module
    return module


def _initiative_memlog(worktree: Path, spec_name: str) -> Path:
    """Where Spec ``<initiative>/<slug>``'s ``Surface reconcile`` lines live, and where a scoped stamp appends its own
    (doctor Story 83.4): its initiative's ``.memlog.md``, which every Spec of the initiative shares. The path comes from
    the one resolver the stamp's reader places it with (``store.initiative_memlog``), never composed here. Raises
    ``planning_store.PlanningStoreError`` for a key whose first part is no initiative."""
    return planning_store.initiative_dir(worktree, spec_name.partition("/")[0]) / ".memlog.md"


def _spec_folder_prefix(worktree: Path, spec_name: str) -> str:
    """The repository-relative prefix (with its trailing ``/``) of Spec ``<initiative>/<slug>``'s own folder: its
    companion folder, ``<initiative folder>/<slug>/`` (doctor Story 83.4), placed by the same resolver as its memlog.
    A path under it touches the Spec; the initiative folder's own files (its ticket, plans and memlog) and a sibling
    Spec's folder do not. Raises ``planning_store.PlanningStoreError`` for a key whose first part is no initiative or
    that names no slug (which would otherwise be the whole initiative folder)."""
    initiative, _, slug = spec_name.partition("/")
    if not slug:
        raise planning_store.PlanningStoreError(f"{spec_name!r} is not <initiative>/<spec slug>")
    return (planning_store.initiative_dir(worktree, initiative) / slug).relative_to(worktree).as_posix() + "/"


def _stamp_commit_paths(worktree: Path, baseline_rel: str, spec_names: Iterable[str]) -> tuple[Path, ...]:
    """The baseline, and the initiative memlog of each Spec just stamped: a scoped stamp appends its own ``Surface
    reconcile`` line to the memlog and records the contract that reads it in the baseline, so the two are committed
    together, or the committed baseline names a contract no committed memlog holds."""
    memlogs: list[Path] = []
    for name in sorted(spec_names):
        try:
            memlog = _initiative_memlog(worktree, name).relative_to(worktree)
        except planning_store.PlanningStoreError, ValueError:
            continue  # a key no initiative holds: the stamp refused it already
        if memlog not in memlogs:
            memlogs.append(memlog)
    extras: list[Path] = []
    for memlog in memlogs:
        folder = (worktree / memlog).parent
        for bookkeeping in sorted(folder.glob("tickets/epic-*/tickets/story-*-bookkeeping.md")):
            rel = bookkeeping.relative_to(worktree)
            if rel not in extras:
                extras.append(rel)
    return (Path(baseline_rel), *memlogs, *extras)


def _story_file_for_key(worktree: Path, initiative: str, key: StoryKey) -> Path | None:
    try:
        rows = ticket_tree.read_statuses(worktree, initiative)
    except ticket_tree.TicketTreeError, planning_store.PlanningStoreError, OSError, ValueError:
        return None
    ref = str(key)
    for row in rows:
        if row.ref == ref and row.story is not None and row.story.is_file():
            return row.story
    return None


def _landing_story_arg(worktree: Path, memlog_path: Path, key: StoryKey) -> str | None:
    """The Story file ``--story`` names for a bookkeeping append on ``memlog_path``.

    The landing ticket is named even when it lives under another initiative, so a
    doctor landing that reconciles marshal still passes ``--story``. ``None``
    leaves ``scripts/memlog.py`` to resolve the Story from the branch.
    """
    try:
        target = None
        for station in planning_store.initiatives():
            if planning_store.initiative_dir(worktree, station) == memlog_path.parent:
                target = station
                break
        if target is not None:
            local = _story_file_for_key(worktree, target, key)
            if local is not None:
                return str(local)
        found: list[Path] = []
        for station in planning_store.initiatives():
            if station == target:
                continue
            story = _story_file_for_key(worktree, station, key)
            if story is not None:
                found.append(story)
        unique = tuple(dict.fromkeys(found))
        if len(unique) == 1:
            return str(unique[0])
    except planning_store.PlanningStoreError, OSError, ValueError:
        return None
    return None


def _bookkeeping_commit_paths(worktree: Path, memlog_path: Path, story_arg: str | None) -> tuple[Path, ...]:
    """The memlog, and the Story bookkeeping file when the append wrote one."""
    paths = [memlog_path.relative_to(worktree)]
    if story_arg:
        stem = Path(story_arg).stem
        candidates = [Path(story_arg).with_name(f"{stem}-bookkeeping.md")]
        candidates.extend(sorted(memlog_path.parent.glob(f"tickets/epic-*/tickets/{stem}-bookkeeping.md")))
        for bookkeeping in candidates:
            if bookkeeping.is_file():
                rel = bookkeeping.relative_to(worktree)
                if rel not in paths:
                    paths.append(rel)
    return tuple(paths)


def _own_path_stamp_refusals(worktree: Path, own_paths: frozenset[str]) -> dict[str, set[str]]:
    """Per-spec paths that would refuse ``--write-baseline --spec NAME``, among ``own_paths``.

    Story 53.4 (doctor 42.1 overlap tolerance): when one co-governor's memlog
    names a path, ``gather_spec_surface`` emits no row for that path at all,
    so reconcile never saw other co-governors (for example ``spec-pyforge-core``)
    the session left unnamed. The stamp script's per-spec ``_unreconciled_paths``
    uses the same bar as a scoped stamp -- read-only, never ``--write-baseline``."""
    if not own_paths:
        return {}
    script = worktree / "scripts" / "spec_surface_check.py"
    if not script.is_file():
        return {}
    mod = _load_spec_surface_check(worktree)
    unevaluable: dict[str, str] = {}
    current = mod._live_state(unevaluable)
    merged = mod._read_baseline()
    by_spec: dict[str, set[str]] = {}
    for name, cur in current.items():
        base = merged.get(name)
        if not isinstance(base, dict) or not isinstance(base.get("memlog"), str):
            continue
        for path, _what in mod._unreconciled_paths(name, base, cur, frozenset()):
            if path in own_paths:
                by_spec.setdefault(name, set()).add(path)
    return by_spec


@dataclass(frozen=True)
class _SpecSurfaceReconcileOutcome:
    """Result of ``_reconcile_spec_surface_drift``. ``finding`` is ``None``
    when there was nothing to reconcile (no drift at all, or the session
    already reconciled itself); otherwise it is exactly one aggregate
    finding -- ``MRS-DISP-047`` (WARN, non-blocking) on success, or
    ``MRS-DISP-048`` (ERROR) when ``refuse`` is also ``True``."""

    finding: Finding | None
    refuse: bool


def _reconcile_spec_surface_drift(
    *,
    git_repo_root: Path,
    worktree: Path,
    head_branch: str,
    key: StoryKey,
    run_id: str | None,
    vcs: CommittingVcs,
    process: ProcessPort,
    own_changed_paths: frozenset[str] | None = None,
    push_when_done: bool = True,
    foreign_drift_refuses: bool = True,
    branch_stamp_specs: frozenset[str] | None = None,
) -> _SpecSurfaceReconcileOutcome:
    """Story 53.2 (MARSHL-CAP-261b): before ``forge.merge_pr``,
    run the spec-surface verdict over the branch's own tree and reconcile
    any drift that consists ONLY of this branch's own changed files --
    appending one memlog event per drifted spec (naming the story key, the
    run id, and every path) and scoped-stamping exactly those specs -- so a
    session that lands with drift on its own governed files no longer goes
    green while leaving ``main`` red until a human runs the "Story X landed:
    <paths>" ritual by hand (the four fallout PRs of 2026-09-20 this story
    closes). A spec whose drift ALSO names a path this branch did not touch
    is foreign drift: refused (``MRS-DISP-048``) rather than silently
    absorbed into a scoped stamp -- scoping the stamp would accept that
    unrelated drift as reconciled too.

    Doctor Story 94.1 (DOCTOR-CAP-122): WHILE ``pyforge.doctor.narrowed_docs_checks``
    is on, a landing writes no spec-surface stamp and this reconcile returns
    without calling the stamp. WHILE the flag is off, the stamp still runs.

    Doctor Story 83.4: a spec is keyed ``<initiative>/<slug>`` and its memlog is its initiative's
    (``_initiative_memlog``), the file the stamp reads its ``Surface reconcile`` lines from. The landing
    appends its own event there, and the stamp appends its line there too, so each pass commits the baseline
    together with the stamped specs' initiative memlogs (``_stamp_commit_paths``). A key whose initiative the
    store does not hold refuses (``MRS-DISP-048``) before any append. A spec with no stamped baseline is judged
    touched by a path under its companion folder, ``<initiative folder>/<slug>/`` (``_spec_folder_prefix``).

    Story 115.2 (CAP-261 (b)): reads Doctor's spec-surface verdict through
    Doctor's own command (``python -m pyforge.doctor.sources spec-surface
    --json``, the worktree's own Doctor source first on the child's
    ``sys.path``) via ``adapters/doctor_cli.py`` and this landing's
    ``ProcessPort`` -- never by importing ``pyforge.doctor`` (Boundaries:
    doctor's verdict is read-only here, and stays doctor's alone).

    Story 82.3 (DW-FU-53-2-3, DW-9-1-1): doctor's verdict keeps ONE row per
    path -- the lowest ``(rank, spec name)`` co-governor -- so a station's
    ``src/`` edit names only ``spec-pyforge-core`` on the first read and the
    station's own spec stays drifted until a later pass. The reconcile is
    therefore a bounded loop: stamp the specs the verdict names, RE-READ the
    verdict, and reconcile any further spec that names one of the branch's own
    paths, until none does. Each pass commits its own memlogs and its stamped
    baseline as it goes, so a later refusal strands nothing uncommitted; the
    branch is pushed once, after the loop. Each pass reconciles a spec no
    earlier pass did, and a reconciled spec governs a path of the branch, so the loop is bounded by the number of specs governing
    those paths: a spec still named after its own stamp (the stamp did not
    settle it), or a re-read that yields no verdict, refuses (``MRS-DISP-048``). The
    scoped stamp itself refuses a differing path its spec's memlog does not
    name, so each pass ``--accept``s the branch's own paths (and the memlogs and
    baseline this loop writes) and nothing else: hidden foreign drift refuses
    at the stamp.

    Two families of failure, two tiers (AD-31's established reuse pattern;
    c.f. ``MRS-DEPLOY-003``/``MRS-DEPLOY-024``): failing to even EVALUATE
    drift (Doctor's command printing no verdict: it could not launch, timed
    out, crashed, or exited outside ``{0, 2}`` or without a JSON list --
    each should be unreachable in a real dispatch worktree, which is always
    a full checkout, but is defended against here regardless) reports
    through the same non-blocking ``MRS-DISP-047`` tier a successful
    reconcile does, since blocking every landing on an environment gap this
    story is not scoped to fix would be a worse outage than the ritual it
    closes. Failing to safely APPLY a reconcile once drift is already known
    (``VcsPort.changed_files`` failing to tell own from foreign, a memlog
    append erroring on a locked/missing-frontmatter file, the scoped stamp
    subprocess failing, or the reconcile commit failing to push) reports
    through ``MRS-DISP-048`` and refuses: none of THESE may reach
    ``forge.merge_pr`` with known, un-reconciled drift left behind."""
    if read_boolean("pyforge.doctor.narrowed_docs_checks", default=False):
        return _SpecSurfaceReconcileOutcome(finding=None, refuse=False)
    first_read = read_spec_surface(worktree, process)
    if isinstance(first_read, Unavailable):
        # Unlike the failures below, this fires before we know whether the
        # branch left ANY drift behind at all -- a real dispatch worktree is
        # always a full checkout with the doctor source tree in place, so
        # this is an environmental/wiring gap, not a git fact about this
        # landing. Blocking every landing on it would be a worse outage than
        # the ritual this story closes, so it degrades to the same
        # non-blocking MRS-DISP-047 tier as a successful reconcile (AD-31
        # reuse) rather than refusing via MRS-DISP-048 -- visible, never
        # silent, but never gating on an environment problem this story was
        # not scoped to fix.
        return _SpecSurfaceReconcileOutcome(
            finding=Finding(
                code="MRS-DISP-047",
                severity=Severity.WARN,
                message=(
                    f"cannot reach the spec-surface verdict from {worktree}: "
                    f"{first_read.reason} — landing {key} without a drift reconcile"
                ),
            ),
            refuse=False,
        )

    by_spec, no_baseline = _group_surface_findings(first_read.rows)

    if own_changed_paths is not None:
        changed = set(own_changed_paths)
    else:
        try:
            changed = set(vcs.changed_files(git_repo_root, worktree, base=_ORIGIN_MAIN))
        except VcsCommandError as exc:
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"cannot determine {head_branch!r}'s own changed files to "
                        f"reconcile spec-surface drift: {exc} — refusing to land"
                    ),
                ),
                refuse=True,
            )

    memlog_script = worktree / "scripts" / "memlog.py"
    stamp_script = worktree / "scripts" / "spec_surface_check.py"
    run_note = f" (run {run_id})" if run_id else ""
    # Story 82.3 (DW-FU-53-2-3): Doctor's verdict keeps ONE row per path -- the
    # lowest (rank, spec name) co-governor -- so the first read names only that
    # spec for a path two specs govern, and the other stays drifted until the
    # first is stamped. The reconcile therefore re-reads the verdict after each
    # stamp and reconciles every further spec that names one of the branch's own
    # paths. `changed` is read once, before any commit; what the loop itself
    # writes (each memlog it appends and the baseline) counts as the branch's own
    # too, so a spec governing those files never reads as foreign on a re-read.
    baseline_rel = SPEC_SURFACE_BASELINE_REL
    written: set[str] = {baseline_rel}
    reconciled: dict[str, set[str]] = {}

    while True:
        own_paths = changed | written
        try:
            stamp_refusals = _own_path_stamp_refusals(worktree, frozenset(own_paths))
        except OSError as exc:
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"cannot read the per-spec stamp contract from {worktree} "
                        f"while reconciling spec-surface drift: {exc} — refusing to land"
                    ),
                ),
                refuse=True,
            )
        except Exception as exc:  # noqa: BLE001 -- corrupt baseline, loader drift
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"cannot evaluate co-governor stamp refusals on {worktree} "
                        f"({exc.__class__.__name__}: {exc}) — refusing to land"
                    ),
                ),
                refuse=True,
            )
        else:
            for name, paths in stamp_refusals.items():
                by_spec.setdefault(name, set()).update(paths)

        if not by_spec and not no_baseline:
            break

        foreign: dict[str, set[str]] = {}
        own: dict[str, set[str]] = {}
        for name in no_baseline:
            # Story 53.2 review (B2/E1): fail closed rather than silently
            # skip. A never-baselined spec cannot be split into own/foreign
            # paths (no per-file drift to diff), so only refuse when this
            # branch actually touched that spec's own tracked folder --
            # an unrelated repo-wide never-baselined spec stays none of this
            # landing's business, same as zero-overlap drift below.
            try:
                spec_prefix = _spec_folder_prefix(worktree, name)
            except planning_store.PlanningStoreError as exc:
                return _SpecSurfaceReconcileOutcome(
                    finding=Finding(
                        code="MRS-DISP-048",
                        severity=Severity.ERROR,
                        message=(
                            f"cannot place the folder of {name}, which has no stamped baseline, to tell whether "
                            f"{head_branch!r} touched it: {exc} — refusing to land"
                        ),
                    ),
                    refuse=True,
                )
            touched = {p for p in own_paths if p.startswith(spec_prefix)}
            if touched:
                foreign[name] = touched
        for name, paths in by_spec.items():
            overlap = paths & own_paths
            if not overlap:
                # Drift with zero overlap against this branch's own changed
                # files is pre-existing and unrelated -- not this landing's to
                # reconcile or refuse on (only a path THIS branch touched makes
                # a spec's drift ours or foreign).
                continue
            not_ours = paths - own_paths
            overlap_paths = paths & own_paths
            if not_ours:
                foreign[name] = not_ours
            if overlap_paths:
                own[name] = overlap_paths

        if foreign and foreign_drift_refuses:
            detail = "; ".join(f"{name}: {', '.join(sorted(paths))}" for name, paths in sorted(foreign.items()))
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"spec-surface drift on {head_branch!r} cannot be safely "
                        f"reconciled — foreign drift, or a spec with no stamped "
                        f"baseline to diff against — refusing to land rather than "
                        f"absorb it into a scoped stamp: {detail}"
                    ),
                ),
                refuse=True,
            )

        # Nothing of this branch's left to reconcile: every drifted spec had
        # zero overlap with its own paths (all skipped above), or the previous
        # stamp settled the last one. Breaking here (rather than falling
        # through) also guards against building a bare `--write-baseline` with
        # no `--spec` flags below, which Boundaries forbid outright.
        if not own:
            break

        # Every pass reconciles a spec no earlier pass did, and a reconciled
        # spec governs at least one own path, so the loop is bounded by the
        # number of specs governing the branch's own paths. A spec the verdict
        # still names after its own stamp did not settle: refuse BEFORE a second
        # memlog append (a stamp that cannot settle it cannot be helped by one).
        survivors = {name: paths for name, paths in own.items() if name in reconciled}
        if survivors:
            detail = "; ".join(f"{name}: {', '.join(sorted(paths))}" for name, paths in sorted(survivors.items()))
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"spec-surface drift on {head_branch!r} survived the scoped "
                        f"stamp of its own spec — the stamp did not settle it — "
                        f"refusing to land: {detail}"
                    ),
                ),
                refuse=True,
            )

        memlog_paths: dict[str, Path] = {}
        for name in sorted(own):
            try:
                memlog_paths[name] = _initiative_memlog(worktree, name)
            except planning_store.PlanningStoreError as exc:
                return _SpecSurfaceReconcileOutcome(
                    finding=Finding(
                        code="MRS-DISP-048",
                        severity=Severity.ERROR,
                        message=(
                            f"cannot place the memlog of {name} while reconciling spec-surface "
                            f"drift on {head_branch!r}: {exc} — refusing to land"
                        ),
                    ),
                    refuse=True,
                )

        for name, paths in sorted(own.items()):
            memlog_path = memlog_paths[name]
            text = f"Story {key} landed{run_note}: {', '.join(sorted(paths))}"
            story_arg = _landing_story_arg(worktree, memlog_path, key)
            argv = [
                sys.executable,
                str(memlog_script),
                "append",
                "--path",
                str(memlog_path),
                "--type",
                "event",
                "--text",
                text,
                "--by",
                "marshal",
            ]
            if story_arg:
                argv.extend(["--story", story_arg])
            try:
                result = process.run(
                    argv,
                    cwd=worktree,
                )
            except ProcessError as exc:
                return _SpecSurfaceReconcileOutcome(
                    finding=Finding(
                        code="MRS-DISP-048",
                        severity=Severity.ERROR,
                        message=(
                            f"memlog append failed for {name} while reconciling "
                            f"spec-surface drift on {head_branch!r}: {exc} — "
                            "refusing to land"
                        ),
                    ),
                    refuse=True,
                )
            if result.returncode != 0:
                return _SpecSurfaceReconcileOutcome(
                    finding=Finding(
                        code="MRS-DISP-048",
                        severity=Severity.ERROR,
                        message=(
                            f"memlog append refused for {name} while reconciling "
                            f"spec-surface drift on {head_branch!r} "
                            f"(exit {result.returncode}): {result.stderr.strip()} "
                            "— refusing to land"
                        ),
                    ),
                    refuse=True,
                )
            commit_paths = _bookkeeping_commit_paths(worktree, memlog_path, story_arg)
            for rel in commit_paths:
                written.add(rel.as_posix())
            reconciled[name] = paths
            # Story 53.2 review (B4/E2): commit each spec's memlog append as
            # soon as it succeeds, rather than batching every spec's commit
            # until the end -- a later spec's failure then refuses the
            # landing without leaving an earlier spec's already-successful
            # append as an uncommitted working-tree edit a retry could
            # silently under-commit (doctor reads on-disk text regardless of
            # commit state, so a retry would see the earlier spec as already
            # clean and never re-touch, and therefore never re-commit, it).
            try:
                vcs.commit_paths(
                    worktree,
                    commit_paths,
                    to_redacted_text(f"marshal: reconcile spec-surface drift for {key} ({name})"),
                )
            except VcsCommandError as exc:
                return _SpecSurfaceReconcileOutcome(
                    finding=Finding(
                        code="MRS-DISP-048",
                        severity=Severity.ERROR,
                        message=(
                            f"cannot commit the spec-surface reconcile memlog "
                            f"for {name} on {head_branch!r}: {exc} — refusing "
                            "to land"
                        ),
                    ),
                    refuse=True,
                )

        # ONE stamp for this pass's specs. Story 82.3 (DW-9-1-1): the scoped
        # stamp refuses a differing path its spec's memlog does not name, and a
        # spec's stamp absorbs ALL its drifted paths -- including ones Doctor
        # reports under a co-governor or hides behind a clean one. Each is the
        # branch's own and is narrated on some memlog, so every path of the
        # branch (and of the loop's own writes) is `--accept`ed; a path the
        # branch did not touch is not, so the stamp itself refuses hidden
        # foreign drift.
        stamp_argv = [sys.executable, str(stamp_script), "--write-baseline"]
        specs_for_stamp = set(own)
        if branch_stamp_specs:
            specs_for_stamp |= branch_stamp_specs - set(reconciled)
        for name in sorted(specs_for_stamp):
            stamp_argv.extend(["--spec", name])
        for path in sorted(changed | written):
            stamp_argv.extend(["--accept", path])
        try:
            stamp_result = process.run(stamp_argv, cwd=worktree)
        except ProcessError as exc:
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(f"scoped spec-surface baseline stamp failed on {head_branch!r}: {exc} — refusing to land"),
                ),
                refuse=True,
            )
        if stamp_result.returncode != 0:
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"scoped spec-surface baseline stamp refused on "
                        f"{head_branch!r} (exit {stamp_result.returncode}): "
                        f"{stamp_result.stderr.strip()} — refusing to land"
                    ),
                ),
                refuse=True,
            )

        # Commit the stamped baseline NOW, not after the loop (the Story 53.2
        # B4/E2 reasoning, applied to the baseline): a refusal in a later pass
        # would otherwise strand a stamped, uncommitted baseline that a retry
        # reads as clean and never re-commits, landing a stale baseline on main.
        # The push stays one, after the loop.
        try:
            vcs.commit_paths(
                worktree,
                _stamp_commit_paths(worktree, baseline_rel, specs_for_stamp),
                to_redacted_text(f"marshal: reconcile spec-surface drift for {key}"),
            )
        except VcsCommandError as exc:
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"cannot commit/push the spec-surface reconcile for {head_branch!r}: {exc} — refusing to land"
                    ),
                ),
                refuse=True,
            )

        # Re-read the verdict over the stamped tree: a co-governor the first
        # read hid behind this pass's specs shows now. A re-read that yields
        # no verdict leaves the post-stamp state unverified, so it refuses.
        re_read = read_spec_surface(worktree, process)
        if isinstance(re_read, Unavailable):
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"cannot re-read the spec-surface verdict on {head_branch!r} "
                        f"after the scoped stamp ({re_read.reason}) — "
                        "the post-stamp state is unverified — refusing to land"
                    ),
                ),
                refuse=True,
            )
        by_spec, no_baseline = _group_surface_findings(re_read.rows)

    pending_branch_stamp = (branch_stamp_specs or frozenset()) - set(reconciled)
    if pending_branch_stamp:
        stamp_argv = [sys.executable, str(stamp_script), "--write-baseline"]
        for name in sorted(pending_branch_stamp):
            stamp_argv.extend(["--spec", name])
        for path in sorted(changed | written):
            stamp_argv.extend(["--accept", path])
        try:
            stamp_result = process.run(stamp_argv, cwd=worktree)
        except ProcessError as exc:
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(f"scoped spec-surface baseline stamp failed on {head_branch!r}: {exc} — refusing to land"),
                ),
                refuse=True,
            )
        if stamp_result.returncode != 0:
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"scoped spec-surface baseline stamp refused on "
                        f"{head_branch!r} (exit {stamp_result.returncode}): "
                        f"{stamp_result.stderr.strip()} — refusing to land"
                    ),
                ),
                refuse=True,
            )
        try:
            vcs.commit_paths(
                worktree,
                _stamp_commit_paths(worktree, baseline_rel, pending_branch_stamp),
                to_redacted_text(f"marshal: reconcile spec-surface drift for {key}"),
            )
        except VcsCommandError as exc:
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"cannot commit/push the spec-surface reconcile for {head_branch!r}: {exc} — refusing to land"
                    ),
                ),
                refuse=True,
            )
        for name in pending_branch_stamp:
            reconciled[name] = set()

    if not reconciled:
        return _SpecSurfaceReconcileOutcome(finding=None, refuse=False)

    if push_when_done:
        try:
            vcs.push(git_repo_root, head_branch)
        except VcsCommandError as exc:
            return _SpecSurfaceReconcileOutcome(
                finding=Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"cannot commit/push the spec-surface reconcile for {head_branch!r}: {exc} — refusing to land"
                    ),
                ),
                refuse=True,
            )

    summary = "; ".join(f"{name}: {', '.join(sorted(paths))}" for name, paths in sorted(reconciled.items()))
    return _SpecSurfaceReconcileOutcome(
        finding=Finding(
            code="MRS-DISP-047",
            severity=Severity.WARN,
            message=(
                f"reconciled spec-surface drift on {head_branch!r} before "
                f"landing {key} — the session left this unreconciled: {summary}"
            ),
        ),
        refuse=False,
    )


# Story 80.1 (CAP-284): `data["landing_checks"]["outcome"]` -- how the wait ended.
_CHECKS_GREEN = "green"
_CHECKS_NO_RUNS = "no-runs"
_CHECKS_RED = "red"
_CHECKS_TIMEOUT = "timeout"
_CHECKS_READ_ERROR = "read-error"

# Story 80.1 (CAP-284): the longest the wait goes without calling `on_wait_tick`. The portal's
# `sweep_lost_runs` marks a published run FAILED `heartbeat_lost` once its heartbeat is older than
# the station time limit (300 s by default), and a landing can wait 45 minutes -- so a wait that
# sleeps `poll_seconds` in one piece must slice it, however large the operator sets that.
_WAIT_TICK_SECONDS = 60.0


@dataclass(frozen=True)
class _LandingChecksOutcome:
    """The end of the landing's check wait (Story 80.1): ``finding`` is the
    refusal (``None`` when the merge may proceed) and ``record`` is the
    plain-JSON account the landing journals -- the ``head_sha`` waited on,
    outcome, polls, seconds waited and every run last read with its status
    and conclusion."""

    finding: Finding | None
    record: dict[str, object]


def _describe_runs(runs: tuple[CheckRun, ...], *, field: str) -> str:
    return ", ".join(f"{run.name} ({getattr(run, field) or 'no conclusion'})" for run in runs)


def _sleep_with_ticks(
    seconds: float,
    *,
    sleep: Callable[[float], None],
    on_wait_tick: Callable[[], None] | None,
) -> None:
    """Sleep ``seconds`` in slices of at most ``_WAIT_TICK_SECONDS``, calling
    ``on_wait_tick`` between slices. No tick after the last slice: the poll
    that follows ticks itself, so a wait of ``poll_seconds <= 60`` ticks once
    per poll and a longer one every minute."""
    remaining = seconds
    while True:
        piece = min(remaining, _WAIT_TICK_SECONDS)
        sleep(piece)
        remaining -= piece
        if remaining <= 0:
            return
        if on_wait_tick is not None:
            on_wait_tick()


def _wait_for_landing_checks(
    *,
    forge: ForgePort,
    repo_ref: ForgeRef,
    head_sha: str,
    pr_number: int,
    settings: LandingCheckSettings,
    sleep: Callable[[float], None],
    monotonic: Callable[[], float],
    on_wait_tick: Callable[[], None] | None = None,
) -> _LandingChecksOutcome:
    """Story 80.1 (CAP-284, AD-8): wait for ``head_sha``'s check runs before
    the merge. ``main`` has no branch protection and the landing never
    evaluated ``landing_rules``, so nothing else made a landing wait for CI
    (doctor 38.3 merged over a failing ``Detectors / scripts-suite``).

    Polls ``forge.check_runs`` every ``settings.poll_seconds`` for at most
    ``settings.timeout_seconds``. The classifier (``core/landing_checks``) is
    pure; THIS loop owns the clock (``sleep``/``monotonic`` are injected so a
    test drives a fake one). Order inside one poll: read; a read error
    refuses (MRS-DISP-018, never passes); red refuses (MRS-DISP-056, at once,
    even with runs still pending); green proceeds; the empty set proceeds only
    once ``settings.grace_seconds`` have elapsed (workflows register a little
    after a push -- an empty read straight after one is not "no checks");
    otherwise the timeout refuses (MRS-DISP-057, naming the pending runs); else
    sleep ``min(poll, time left)`` and read again. The timeout therefore wins
    over a grace that outlasts it: an empty set never merges past the timeout.

    ``on_wait_tick`` (the supervisor's heartbeat; ``None`` on the CLI landing path,
    which has no run to keep alive) is called after every poll and, via
    ``_sleep_with_ticks``, at least every ``min(poll_seconds, 60)`` seconds of
    waiting -- this loop knows nothing about what a tick does.

    A refusal leaves the PR open -- this function closes and merges nothing --
    so re-running the landing merges once CI is green."""
    timeout_s = settings.timeout_seconds
    started = monotonic()
    polls = 0
    elapsed = 0.0
    runs: tuple[CheckRun, ...] = ()

    def _outcome(outcome: str, finding: Finding | None, **extra: object) -> _LandingChecksOutcome:
        record: dict[str, object] = {
            "head_sha": head_sha,
            "outcome": outcome,
            "polls": polls,
            "waited_seconds": round(elapsed, 3),
            "runs": [run.to_json_dict() for run in runs],
        }
        record.update(extra)
        return _LandingChecksOutcome(finding=finding, record=record)

    while True:
        polls += 1
        try:
            runs = forge.check_runs(repo_ref, ForgeRef(head_sha))
        except ForgeCommandError as exc:
            elapsed = monotonic() - started
            return _outcome(
                _CHECKS_READ_ERROR,
                Finding(
                    code="MRS-DISP-018",
                    severity=Severity.ERROR,
                    message=(
                        f"cannot read the check runs on {head_sha!r} for PR #{pr_number} before landing: "
                        f"{exc} -- refusing to land; the PR stays open"
                    ),
                ),
                error=str(exc),
            )
        elapsed = monotonic() - started
        if on_wait_tick is not None:
            on_wait_tick()
        verdict = classify_check_runs(runs)
        if verdict.state is CheckState.RED:
            return _outcome(
                _CHECKS_RED,
                Finding(
                    code="MRS-DISP-056",
                    severity=Severity.ERROR,
                    message=(
                        f"PR #{pr_number}'s head {head_sha!r} has red check run(s): "
                        f"{_describe_runs(verdict.red, field='conclusion')} -- refusing to merge; "
                        "the PR stays open, re-run the landing once CI is green"
                    ),
                ),
            )
        if verdict.state is CheckState.GREEN:
            return _outcome(_CHECKS_GREEN, None)
        if verdict.state is CheckState.EMPTY and elapsed >= settings.grace_seconds:
            return _outcome(_CHECKS_NO_RUNS, None)
        if elapsed >= timeout_s:
            if verdict.state is CheckState.PENDING:
                reason = f"check run(s) still pending: {_describe_runs(verdict.pending, field='status')}"
            else:
                reason = "no check run was reported"
            return _outcome(
                _CHECKS_TIMEOUT,
                Finding(
                    code="MRS-DISP-057",
                    severity=Severity.ERROR,
                    message=(
                        f"PR #{pr_number}'s head {head_sha!r}: {reason} after waiting "
                        f"{settings.timeout_minutes:g} minute(s) -- refusing to merge; "
                        "the PR stays open, re-run the landing once CI has finished"
                    ),
                ),
            )
        _sleep_with_ticks(
            min(settings.poll_seconds, timeout_s - elapsed),
            sleep=sleep,
            on_wait_tick=on_wait_tick,
        )


# Story 22.19: the healed-tree check's three commands, each `(display name, argv, cwd relative to the
# worktree)`. The platform test runs with the interpreter and cwd `scripts/platform-ci-local.sh`'s test
# stage uses (the `platform-ci-test` env, `src/platform`), with `PYTHONSAFEPATH` unset (it breaks
# `config.settings.*` imports there).
_FLAG_REGISTRY_CHECK_COMMANDS: tuple[tuple[str, tuple[str, ...], str], ...] = (
    (
        "flag-gate-check",
        ("pixi", "run", "--frozen", "-e", "pyforge-guild", "flag-gate-check"),
        ".",
    ),
    (
        "test_flags.py",
        (
            "pixi",
            "run",
            "--frozen",
            "-e",
            "pyforge-core",
            "pytest",
            "src/shared/packages/pyforge-core/tests/unit/test_flags.py",
            "-q",
        ),
        ".",
    ),
    (
        "test_openfeature_file_flags.py",
        (
            "pixi",
            "run",
            "--frozen",
            "-e",
            "platform-ci-test",
            "env",
            "-u",
            "PYTHONSAFEPATH",
            "python",
            "-m",
            "pytest",
            "tests/test_openfeature_file_flags.py",
            "-q",
            "-p",
            "no:cacheprovider",
        ),
        "src/platform",
    ),
)
_FLAG_REGISTRY_CHECK_TIMEOUT_S = 1800.0
_FLAG_REGISTRY_CHECK_DETAIL_LINES = 8
_FLAG_REGISTRY_CHECK_DETAIL_CHARS = 1200


def _flag_check_detail(output: str) -> str:
    """The gate's own FAIL lines (else the output's tail), bounded."""
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    chosen = [line for line in lines if "FAIL" in line] or lines
    detail = " | ".join(chosen[-_FLAG_REGISTRY_CHECK_DETAIL_LINES:])
    if len(detail) > _FLAG_REGISTRY_CHECK_DETAIL_CHARS:
        detail = "..." + detail[-_FLAG_REGISTRY_CHECK_DETAIL_CHARS:]
    return detail


def _healed_tree_flag_registry_check(worktree: Path, process: ProcessPort) -> Callable[[], Finding | None]:
    """Story 22.19: the check ``try_heal_dispatch_land_merge`` runs on a flag-registry heal's merged
    commit, before it pushes -- `flag-gate-check` and the two flag test modules, in ``worktree``.

    Each command's exit code is read directly: non-zero (``flag-gate-check`` exits 1 or 2 on a red
    verdict; 0 may carry warnings), a timeout or an env that will not run is ``MRS-DISP-038``, naming
    the command and its exit code and carrying the gate's own FAIL lines, bounded. The first failure
    stops the check. ``None`` means all three passed."""

    def check() -> Finding | None:
        for name, argv, cwd_rel in _FLAG_REGISTRY_CHECK_COMMANDS:
            cwd = worktree / cwd_rel if cwd_rel != "." else worktree
            try:
                result = process.run(list(argv), cwd=cwd, timeout_s=_FLAG_REGISTRY_CHECK_TIMEOUT_S)
            except ProcessError as exc:
                return Finding(
                    code="MRS-DISP-038",
                    severity=Severity.ERROR,
                    message=(
                        f"flag-registry heal refused: `{' '.join(argv)}` ({name}) could not run on the merged "
                        f"tree: {exc} — nothing pushed (Story 22.19)"
                    ),
                )
            if result.returncode != 0:
                detail = _flag_check_detail(f"{result.stdout or ''}\n{result.stderr or ''}")
                return Finding(
                    code="MRS-DISP-038",
                    severity=Severity.ERROR,
                    message=(
                        f"flag-registry heal refused: `{' '.join(argv)}` ({name}) exited {result.returncode} on "
                        f"the merged tree" + (f": {detail}" if detail else "") + " — nothing pushed (Story 22.19)"
                    ),
                )
        return None

    return check


#: Marshal Story 139.6 (MARSHL-CAP-229): the landing's one status write -- the mark of the ticket's plan
#: `done` on `origin/main` -- failed, or the plan does not read `done` there after it. ERROR; `origin/main` is as it was.
PLAN_MARK_FAILED_CODE = "MRS-DISP-071"
#: Marshal Story 139.6: the ticket is not landable -- no plan joins its reference in the dispatch worktree, or the plan
#: reads a status the table (`core/ticket_status.py`) does not let land. ERROR, before any push.
PLAN_NOT_LANDABLE_CODE = "MRS-DISP-072"
#: Marshal Story 139.6 (CAP-244): the ticket's plan already reads `done` on `origin/main` -- a landing never lands it
#: again. ERROR, before any push.
PLAN_ALREADY_DONE_CODE = "MRS-DISP-073"


def ticket_plan_row(root: Path, project_slug: str, ref: str) -> ticket_tree.TicketRow | None:
    """The ticket ``ref`` of ``project_slug``'s initiative as the tree under ``root`` holds it (a dispatch worktree, a
    checkout, a publish worktree), else ``None`` (no such ticket, or no tree). Starts no process
    (``pyforge.core.ticket_tree.read_statuses``). Marshal Story 139.6."""
    try:
        rows = ticket_tree.read_statuses(root, project_slug)
    except ticket_tree.TicketTreeError, planning_store.PlanningStoreError:
        return None
    return next((found for found in rows if found.ref == ref), None)


def done_ticket_keys(rows: Iterable[ticket_tree.TicketRow]) -> frozenset[StoryKey]:
    """The story keys of the tickets in ``rows`` whose plan reads ``done`` (the status table's final, landed row): the
    evidence an earlier run's open plan-mark intent is closed by (AD-6, ``_reconcile_open_intents``). A ref that is no
    story key is skipped. Marshal Story 139.6."""
    done_row = ticket_status.TABLE[ticket_status.DONE]
    keys: set[StoryKey] = set()
    for row in rows:
        if ticket_status.row(row.status) is done_row:
            try:
                keys.add(normalize(row.ref))
            except MalformedStoryKeyError:
                continue
    return frozenset(keys)


def plan_status_at_ref(vcs: VcsPort, git_root: Path, plan_rel: str, *, ref: str = _ORIGIN_MAIN) -> str | None:
    """The ``status:`` of the plan at the repo-relative ``plan_rel`` as ``ref`` holds it, else ``None`` (no such file
    at ``ref``, no status, or a git read that failed: a caller treats each as "not ``done`` there"). Marshal Story
    139.6."""
    try:
        text = vcs.file_text_at_ref(git_root, ref, plan_rel)
    except VcsCommandError:
        return None
    return promotion.read_spec_status(text)


def _plan_reads_done_on_fresh_origin_main(vcs: VcsPort, git_root: Path, plan_rel: str) -> bool:
    """Does the plan at ``plan_rel`` read ``done`` on ``origin/main`` as the remote holds it right now? Fetches first, so
    a stale remote-tracking ref is never what it judges; a fetch or a read that fails is "no". Marshal Story 139.6."""
    try:
        vcs.fetch(git_root, _ORIGIN_REMOTE, _MERGE_BASE)
    except VcsCommandError:
        return False
    return ticket_status.row(plan_status_at_ref(vcs, git_root, plan_rel)) is ticket_status.TABLE[ticket_status.DONE]


def mark_plan_done_on_origin_main(
    vcs: CommittingVcs,
    git_root: Path,
    project_slug: str,
    ref: str,
    *,
    runner: ProcessPort | None = None,
) -> Finding | None:
    """Marshal Story 139.6 (MARSHL-CAP-229, MARSHL-CAP-277): the landing's one status write, and marshal's only
    caller of ``pyforge.core.ticket_tree.mark`` with ``done`` (``tests/meta/test_ticket_mark_done_has_one_caller.py``).

    Runs ``tickets.py mark <ref> done`` on ``project_slug``'s initiative inside a throwaway detached worktree of
    ``origin/main``'s fetched tip (``CommitPort.commit_onto_remote_tip``), commits the plan the script changed there and
    fast-forward-pushes it to ``main`` under the preflight opt-out, whose fence admits only a path under a station's
    initiative folder. Never the operator's checkout, never the dispatch worktree. Then reads the plan back at
    ``origin/main``. ``None`` when it reads ``done`` there; otherwise one ``MRS-DISP-071`` ERROR naming what failed --
    the store refused the mark, the script or the publish failed, or the plan does not read ``done`` after it -- and
    a failure before the push leaves ``origin/main`` as it was.

    Marking a plan that already reads ``done`` on ``origin/main`` is no error: the script changes nothing there, the
    publish refuses an empty commit, and the plan -- found by the write, read again at a freshly fetched
    ``origin/main`` -- reads ``done``, which is what the mark is for. So a re-run of ``marshal land`` over a merged
    wave, or of ``deploy reconcile-completions`` before the checkout was pulled, finds nothing to report. Any other
    failed publish stays ``MRS-DISP-071``."""
    plan_rel: list[str] = []

    def write(tree: Path) -> None:
        plan_rel.clear()
        ticket_tree.mark(tree, project_slug, ref, ticket_status.DONE, runner=runner)
        found = ticket_plan_row(tree, project_slug, ref)
        if found is None or found.plan is None:
            raise ticket_tree.TicketTreeError(f"no plan joins ticket {ref!r} of {project_slug} after the mark")
        plan_rel[:] = [found.plan.relative_to(tree).as_posix()]

    try:
        vcs.commit_onto_remote_tip(
            git_root,
            remote=VcsRef(_ORIGIN_REMOTE),
            ref=VcsRef(_MERGE_BASE),
            write=write,
            message=to_redacted_text(f"marshal: mark ticket {ref} of {project_slug} done after its landing"),
            preflight_skip_reason=to_redacted_text(
                f"marshal landing bookkeeping for {project_slug}, story {ref}: its plan marked done"
            ),
        )
    except (
        ticket_tree.TicketTreeError,
        ticket_tree.TicketStoreRefused,
        planning_store.PlanningStoreError,
        VcsCommandError,
    ) as exc:
        if (
            isinstance(exc, VcsCommandError)
            and plan_rel
            and _plan_reads_done_on_fresh_origin_main(vcs, git_root, plan_rel[0])
        ):
            return None
        return Finding(
            code=PLAN_MARK_FAILED_CODE,
            severity=Severity.ERROR,
            message=(
                f"the landing of ticket {ref} of {project_slug} could not mark its plan done on "
                f"{ORIGIN_MAIN_SHORT}; {ORIGIN_MAIN_SHORT} is as it was: {exc}"
            ),
        )
    status = plan_status_at_ref(vcs, git_root, plan_rel[0]) if plan_rel else None
    if ticket_status.row(status) is not ticket_status.TABLE[ticket_status.DONE]:
        return Finding(
            code=PLAN_MARK_FAILED_CODE,
            severity=Severity.ERROR,
            message=(
                f"the plan of ticket {ref} of {project_slug} reads {status!r} on {ORIGIN_MAIN_SHORT} after its mark, "
                "not done"
            ),
            path=plan_rel[0] if plan_rel else None,
        )
    return None


def _plan_text(found: ticket_tree.TicketRow | None) -> str:
    if found is None or found.plan is None:
        return ""
    try:
        return found.plan.read_text(encoding="utf-8")
    except OSError:
        return ""


def ticket_landability_findings(
    found: ticket_tree.TicketRow | None, ref: str, project_slug: str, *, followup_review: bool
) -> tuple[Finding, ...]:
    """Marshal Story 139.6: why ticket ``ref`` may not land, judged from its plan in the dispatch worktree through the
    status table, else ``()``. A ticket with no joined plan, or whose plan reads a status the table does not let land
    (``land_only`` and not ``final``: ``in-review``, ``built``), is ``MRS-DISP-072``; a status the table lacks is its
    ``MRS-STATUS-019`` as well. A follow-up review run lands a ticket that is already ``done`` (CAP-281), so for it
    ``land_only`` alone decides."""
    where = f"ticket {ref} of {project_slug}"
    if found is None or found.plan is None:
        return (
            Finding(
                code=PLAN_NOT_LANDABLE_CODE,
                severity=Severity.ERROR,
                message=f"refusing to land {where}: no plan joins it in the dispatch worktree; nothing was pushed",
            ),
        )
    status_row, problems = ticket_status.evaluate(found.status, where=where)
    if status_row is not None and status_row.land_only and (followup_review or not status_row.final):
        return ()
    landable = ", ".join(spelling for spelling, r in ticket_status.TABLE.items() if r.land_only and not r.final)
    return (
        *problems,
        Finding(
            code=PLAN_NOT_LANDABLE_CODE,
            severity=Severity.ERROR,
            message=(
                f"refusing to land {where}: its plan reads {found.status!r}, and a landing takes a plan that reads "
                f"one of {landable}; nothing was pushed"
            ),
            path=found.plan.as_posix(),
        ),
    )


def _deferred_work_ledger_rel(project_slug: str) -> str:
    """The station's tracked deferred-work ledger, in its initiative folder (marshal Story 139.6)."""
    return (planning_store.initiative_dir(Path(), project_slug) / "deferred-work-ledger.md").as_posix()


def _carry_followup_review_on_branch_before_push(
    *,
    followup_review: FollowupReview | None,
    project_slug: str,
    key: StoryKey,
    feed_story: str,
    worktree: Path,
    story_spec_text: str,
    vcs: CommittingVcs,
    findings: list[Finding],
) -> bool:
    """Story 22.21 (CAP-275): publish ``DW-FRR-<story>`` on the branch before the landing push.

    Returns ``True`` when an error finding was appended and the landing must refuse."""
    if followup_review is not None:
        return False
    spec_rel = dispatch_core.story_spec_rel_path(worktree, project_slug, feed_story)
    if spec_rel is None:
        return False
    candidate = deferred_work.landing_followup_review_candidate(story_spec_text or None, key, spec_rel)
    if candidate is None:
        return False
    ledger_rel = _deferred_work_ledger_rel(project_slug)
    ledger_path = worktree / ledger_rel
    if not ledger_path.is_file():
        row_id = deferred_work.followup_review_id(key)
        findings.append(
            Finding(
                code="MRS-DISP-047",
                severity=Severity.WARN,
                message=(
                    f"story {key}'s recommended follow-up review row ({row_id}) was not carried: "
                    f"the deferred-work ledger {ledger_rel!r} does not exist on the branch "
                    "(one row never creates it)"
                ),
                path=ledger_rel,
            )
        )
        return False
    try:
        ledger_text = ledger_path.read_text(encoding="utf-8")
    except OSError as exc:
        findings.append(
            Finding(
                code="MRS-DISP-017",
                severity=Severity.ERROR,
                message=f"cannot read the deferred-work ledger {ledger_rel!r} before landing: {exc}",
                path=ledger_rel,
            )
        )
        return True
    row = deferred_work.followup_review_to_promote(candidate, ledger_text)
    if row is None:
        return False
    row_id = deferred_work.followup_review_id(key)
    entry = deferred_work.render_followup_review_entry(
        row,
        promoted_date=date.today().isoformat(),
        landing_evidence=(
            f"Story {key} reads a landable plan with `followup_review_recommended: true` on the dispatch "
            "branch; dispatch land carried the recommendation before push."
        ),
        promoted_label="dispatch land",
    )
    new_text = deferred_work.append_ledger_entry(ledger_text, entry)
    try:
        ledger_path.write_text(new_text, encoding="utf-8")
    except OSError as exc:
        findings.append(
            Finding(
                code="MRS-DISP-017",
                severity=Severity.ERROR,
                message=f"cannot write the deferred-work ledger {ledger_rel!r} before landing: {exc}",
                path=ledger_rel,
            )
        )
        return True
    try:
        vcs.commit_paths(
            worktree,
            (Path(ledger_rel),),
            to_redacted_text(f"marshal: carry {row_id} for follow-up review before landing"),
        )
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DISP-017",
                severity=Severity.ERROR,
                message=(
                    f"cannot commit the deferred-work ledger {ledger_rel!r} "
                    f"with follow-up review row {row_id} before landing: {exc}"
                ),
                path=ledger_rel,
            )
        )
        return True
    return False


def execute_dispatch_land(
    *,
    project_slug: str,
    story_key: str,
    worktree: Path,
    repo_root: Path,
    verification_verdict: DispatchVerificationVerdict,
    run_id: str | None = None,
    effective: EffectivePolicy | None = None,
    fs: FsPort | None = None,
    vcs: CommittingVcs | None = None,
    forge: ForgePort | None = None,
    process: ProcessPort | None = None,
    sleep: Callable[[float], None] | None = None,
    monotonic: Callable[[], float] | None = None,
    on_wait_tick: Callable[[], None] | None = None,
    followup_review: FollowupReview | None = None,
    hold_landing_cli: bool = False,
    story_spec_text: str | None = None,
) -> tuple[DispatchLandingResult, Envelope]:
    """Land a verified dispatch through existing marshal land/deploy semantics.

    Story 73.1 (CAP-281): ``followup_review`` marks the run a follow-up review of a story that already
    landed, so the story key's own merge subject on ``origin/main`` (its FIRST landing) is not evidence the
    review landed. Such a run answers ALREADY_LANDED only when its own head is an ancestor of
    ``origin/main``, and otherwise merges its branch through the path below; when the marker names an open
    ``DW-FRR-<story>`` row, that id and the rendered merge subject go to the finalize subprocess, which
    closes the row. ``None`` (every normal run) is judged exactly as before.

    Story 80.1 (CAP-284): immediately before ``forge.merge_pr`` the landing
    waits for the PR head's check runs (``_wait_for_landing_checks``) and
    refuses on a red one or a timeout -- and so does the head a union heal
    pushes after a failed merge (``try_heal_dispatch_land_merge``'s
    ``await_checks``), which CI has not seen. ``sleep``/``monotonic`` default to
    ``time.sleep``/``time.monotonic``; they are keyword-only seams so a test
    drives a fake clock. ``on_wait_tick`` is called after every poll and at
    least every ``min(poll_seconds, 60)`` seconds of waiting -- the dispatch
    supervisor passes its heartbeat so the portal does not sweep a live run as
    ``heartbeat_lost`` mid-wait; the CLI landing path passes none."""
    sleep = sleep if sleep is not None else time.sleep
    monotonic = monotonic if monotonic is not None else time.monotonic
    process = process if process is not None else PosixProcess()
    fs = fs if fs is not None else LocalFs()
    vcs = vcs if vcs is not None else GitVcs()
    forge = forge if forge is not None else GhForge()
    effective = effective if effective is not None else compose_dispatch_policy(project_slug, repo_root)

    findings: list[Finding] = []
    data: dict[str, object] = {
        "slug": project_slug,
        "story": story_key,
        "worktree": str(worktree),
    }

    if refuse_unverified_landing(verification_verdict):
        findings.append(
            Finding(
                code="MRS-DISP-014",
                severity=Severity.ERROR,
                message=(
                    f"refusing dispatch land for {story_key!r}: independent "
                    f"verification is {verification_verdict.value!r}, not "
                    "'verified' — no landing on self-report (CAP-3/CAP-4)"
                ),
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.SKIPPED_UNVERIFIED), envelope

    try:
        key = normalize(story_key)
    except ValueError as exc:
        findings.append(
            Finding(
                code="MRS-DISP-015",
                severity=Severity.ERROR,
                message=f"malformed story key {story_key!r}: {exc}",
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope

    feed_story = render_feed_key(key)
    template = effective.merge_subject_template.value
    merge_strategy = effective.landing_merge_strategy.value
    delete_branch = effective.landing_branch_retirement.value

    git_repo_root = dispatch_core.canonical_repo_root(repo_root)
    # Marshal Story 139.6 (CAP-229): on the ticket tree the landing reads the ticket's plan in the dispatch worktree
    # (through `pyforge.core.ticket_tree`) for what it read from a v6 story spec, refuses a ticket it may not land
    # before anything is pushed, and judges `origin/main` by the plan there. A station whose initiative holds no
    # breakdown has no plan.
    ticket_ref = str(key)
    ticket_mode = dispatch_core.ticket_initiative(repo_root, project_slug) is not None
    plan_row = ticket_plan_row(worktree, project_slug, ticket_ref) if ticket_mode else None
    if not ticket_mode:
        findings.append(
            Finding(
                code="MRS-DISP-005",
                severity=Severity.ERROR,
                message=f"station {project_slug!r} holds no ticket breakdown",
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope
    if ticket_mode:
        refusals = ticket_landability_findings(
            plan_row, ticket_ref, project_slug, followup_review=followup_review is not None
        )
        if refusals:
            findings.extend(refusals)
            envelope = build_envelope(
                command="dispatch land",
                verdict=compute_verdict(tuple(findings)),
                data=data,
                findings=tuple(findings),
            )
            return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope
        if story_spec_text is None:
            story_spec_text = _plan_text(plan_row)
    plan_rel = (
        plan_row.plan.relative_to(worktree).as_posix()
        if plan_row is not None and plan_row.plan is not None and plan_row.plan.is_relative_to(worktree)
        else None
    )
    if story_spec_text is None:
        story_spec_text = ""
    # Marshal bug 142.7 (MARSHL-REQ-267): a file whose own review did not pass is refused at the end of its run, as
    # it is at a relaunch.
    from pyforge.core.gate_flags import apply_gate, list_skipped

    failed_review = apply_gate("marshal_failed_review")
    if failed_review.skipped:
        data["skipped_gates"] = list(list_skipped())
        review_permitted = True
        review_gate = None
    else:
        review_gate = evaluate_landing_review_gate(
            spec_text=story_spec_text, spec_status=parse_spec_status(story_spec_text)
        )
        review_permitted = review_gate.permitted
    if not review_permitted:
        assert review_gate is not None
        findings.append(
            Finding(
                code=review_gate.refusal_code,
                severity=Severity.ERROR,
                message=land_only_spec_refusal_message(
                    story_key=feed_story, verdict=review_gate, refused="landing refused, nothing was merged"
                ),
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope
    hold_after_verify = resolve_hold_dispatch_landing(
        spec_text=story_spec_text,
        hold_landing_cli=hold_landing_cli,
        pr_ready_for_review=None,
    )
    # Story 22.9: the branch carries the station. A run that started under
    # the pre-22.9 `marshal/<key>` name still lands from it -- but only when
    # git has THAT branch checked out at THIS run's worktree; a legacy
    # branch belonging to some other station is refused with the land-first
    # remedy, never pushed and merged under this station's story key.
    try:
        branch_resolution = dispatch_core.resolve_dispatch_branch(
            vcs,
            git_repo_root,
            slug=project_slug,
            story_key=feed_story,
            worktree=worktree,
        )
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DISP-017",
                severity=Severity.ERROR,
                message=f"cannot resolve the dispatch branch for {feed_story!r}: {exc}",
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope

    head_branch = branch_resolution.effective_branch
    data["branch"] = head_branch
    if branch_resolution.refusal is not None:
        findings.append(
            Finding(
                code="MRS-DISP-030",
                severity=Severity.ERROR,
                message=branch_resolution.refusal,
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope

    # Story 72.1 (CAP-280): the ALREADY_LANDED read judges a merge from
    # `origin/main`, never local `main` -- local `main` moves only when
    # finalize can fast-forward the primary checkout, so a story merged on
    # GitHub would read unlanded and be pushed and PR'd again. A failed
    # fetch is tolerated (the read then uses the last-fetched remote-tracking
    # ref); the merge-tree preview's own fetch still refuses a landing it
    # cannot preview.
    try:
        vcs.fetch(git_repo_root, _ORIGIN_REMOTE, _MERGE_BASE)
    except VcsCommandError:
        pass
    try:
        main_subjects = vcs.commit_subjects(git_repo_root, _ORIGIN_MAIN)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DISP-016",
                severity=Severity.ERROR,
                message=f"cannot read {ORIGIN_MAIN_SHORT!r} history for landing: {exc}",
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope

    if plan_rel is not None and followup_review is None:
        # Marshal Story 139.6 (CAP-244): a ticket whose plan already reads `done` on `origin/main` is not landed again.
        at_main = plan_status_at_ref(vcs, git_repo_root, plan_rel)
        if ticket_status.row(at_main) is ticket_status.TABLE[ticket_status.DONE]:
            findings.append(
                Finding(
                    code=PLAN_ALREADY_DONE_CODE,
                    severity=Severity.ERROR,
                    message=(
                        f"refusing to land ticket {ticket_ref} of {project_slug} again: its plan already reads "
                        f"done on {ORIGIN_MAIN_SHORT}; nothing was pushed"
                    ),
                    path=plan_rel,
                )
            )
            envelope = build_envelope(
                command="dispatch land",
                verdict=compute_verdict(tuple(findings)),
                data=data,
                findings=tuple(findings),
            )
            return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope

    def _spec_status_for(candidate_key: StoryKey) -> str | None:
        if ticket_mode:
            # Marshal Story 139.6: on the ticket tree a key's status on `origin/main` is its plan's there.
            return plan_status_at_ref(vcs, git_repo_root, plan_rel) if candidate_key == key and plan_rel else None
        # Story 51.7/CAP-255: a station-branch match reached through a
        # GitHub PR-merge subject only corroborates a landing when the
        # key's tracked spec reads `status: done` on origin/main -- a
        # mint/fallout/fix PR merges it ready/backlog, not done. Fails
        # closed (never corroborates) on any git read failure.
        try:
            spec_text = dispatch_core.spec_text_at_ref(vcs, git_repo_root, project_slug, str(candidate_key))
        except VcsCommandError:
            return None
        return promotion.read_spec_status(spec_text)

    if followup_review is None:
        merged_keys = promotion.corroborated_merged_story_keys(
            main_subjects, template, project_slug, spec_status_for=_spec_status_for
        )
        already_landed = key in merged_keys
    else:
        # Story 73.1 (CAP-281): the story's own merge subject is on `origin/main` from its FIRST landing, so
        # a follow-up review run is judged by its OWN head -- an ancestor of `origin/main` is landed, and
        # anything else merges through the path below.
        try:
            run_head = vcs.resolve_ref(git_repo_root, head_branch)
            already_landed = vcs.merge_base(git_repo_root, run_head, _ORIGIN_MAIN) == run_head
        except VcsCommandError as exc:
            findings.append(
                Finding(
                    code="MRS-DISP-017",
                    severity=Severity.ERROR,
                    message=(
                        f"cannot judge whether the follow-up review branch {head_branch!r} reached "
                        f"{ORIGIN_MAIN_SHORT!r}: {exc}"
                    ),
                )
            )
            envelope = build_envelope(
                command="dispatch land",
                verdict=compute_verdict(tuple(findings)),
                data=data,
                findings=tuple(findings),
            )
            return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope
        data["followup_review"] = True
    if already_landed:
        data["already_landed"] = True
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.ALREADY_LANDED), envelope

    if not may_attempt_dispatch_landing(verification_verdict, story_merged_on_main=False):
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope

    if _carry_followup_review_on_branch_before_push(
        followup_review=followup_review,
        project_slug=project_slug,
        key=key,
        feed_story=feed_story,
        worktree=worktree,
        story_spec_text=story_spec_text,
        vcs=vcs,
        findings=findings,
    ):
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope

    try:
        vcs.push(git_repo_root, head_branch)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DISP-017",
                severity=Severity.ERROR,
                message=f"cannot push {head_branch!r} before landing: {exc}",
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope

    try:
        head_sha = vcs.resolve_ref(git_repo_root, head_branch)
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DISP-017",
                severity=Severity.ERROR,
                message=f"cannot resolve {head_branch!r} tip: {exc}",
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope
    data["head_sha"] = head_sha

    head_branch_ref = ForgeRef(head_branch)
    try:
        # Story 115.4 (CAP-208): the root of record's repository, read at this use; a malformed
        # flag tree is a ForgeCommandError, so it refuses here as MRS-DISP-018.
        repo_ref = ForgeRef(forge_repo())
        existing = forge.find_open_pr(repo_ref, head_branch_ref)
    except ForgeCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DISP-018",
                severity=Severity.ERROR,
                message=f"cannot look up PR for {head_branch!r}: {exc}",
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope

    try:
        if existing is None:
            pr = forge.create_pr(
                repo_ref,
                ForgeRef(_MERGE_BASE),
                head_branch_ref,
                _dispatch_pr_title(project_slug, key),
                _dispatch_pr_body(key),
                draft=hold_after_verify,
            )
            data["opened"] = True
        else:
            pr = forge.update_pr(
                repo_ref,
                existing.number,
                _dispatch_pr_title(project_slug, key),
                _dispatch_pr_body(key),
            )
            data["updated"] = True
            if hold_after_verify and not pr.is_draft:
                pr = forge.set_pr_draft(repo_ref, pr.number, draft=True)
    except ForgeCommandError as exc:
        findings.append(
            Finding(
                code="MRS-DISP-018",
                severity=Severity.ERROR,
                message=f"cannot open/update PR for {head_branch!r}: {exc}",
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED), envelope

    data["pr_number"] = pr.number
    data["pr_url"] = pr.url
    try:
        forge.add_labels(repo_ref, pr.number, (_MAINTENANCE_LABEL,))
    except ForgeCommandError:
        pass

    subject = identity.render_merge_subject(key, template, project_slug)
    data["subject"] = subject
    if not merge_subject_is_marshal_native(subject, template, project_slug):
        findings.append(
            Finding(
                code="MRS-DISP-019",
                severity=Severity.ERROR,
                message=(
                    f"rendered merge subject for {key!r} is not marshal-native "
                    f"per marshal_native_merged_keys — refusing to land"
                ),
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return (
            DispatchLandingResult(verdict=DispatchLandingVerdict.REFUSED, pr_number=pr.number, subject=subject),
            envelope,
        )

    preview_finding = _refuse_via_merge_tree_preview(
        git_repo_root=git_repo_root,
        worktree=worktree,
        head_branch=head_branch,
        head_sha=head_sha,
        effective=effective,
        vcs=vcs,
        process=process,
    )
    if preview_finding is not None:
        findings.append(preview_finding)
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return (
            DispatchLandingResult(
                verdict=DispatchLandingVerdict.REFUSED,
                pr_number=pr.number,
                subject=subject,
                marshal_native=True,
            ),
            envelope,
        )

    reconcile_outcome = _reconcile_spec_surface_drift(
        git_repo_root=git_repo_root,
        worktree=worktree,
        head_branch=head_branch,
        key=key,
        run_id=run_id,
        vcs=vcs,
        process=process,
    )
    if reconcile_outcome.finding is not None:
        findings.append(reconcile_outcome.finding)
    if reconcile_outcome.refuse:
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return (
            DispatchLandingResult(
                verdict=DispatchLandingVerdict.REFUSED,
                pr_number=pr.number,
                subject=subject,
                marshal_native=True,
            ),
            envelope,
        )

    if reconcile_outcome.finding is not None:
        # A non-refusing finding here is MRS-DISP-047: the reconcile
        # actually committed and pushed onto `head_branch`, so the sha
        # captured before this step is stale -- `forge.merge_pr`'s
        # `expected_head_sha` (and the reported `data["head_sha"]`) must
        # reflect the pushed reconcile commit, not the pre-reconcile tip.
        try:
            head_sha = vcs.resolve_ref(git_repo_root, head_branch)
        except VcsCommandError as exc:
            findings.append(
                Finding(
                    code="MRS-DISP-048",
                    severity=Severity.ERROR,
                    message=(
                        f"cannot resolve {head_branch!r} tip after reconciling "
                        f"spec-surface drift: {exc} — refusing to land"
                    ),
                )
            )
            envelope = build_envelope(
                command="dispatch land",
                verdict=compute_verdict(tuple(findings)),
                data=data,
                findings=tuple(findings),
            )
            return (
                DispatchLandingResult(
                    verdict=DispatchLandingVerdict.REFUSED,
                    pr_number=pr.number,
                    subject=subject,
                    marshal_native=True,
                ),
                envelope,
            )
        data["head_sha"] = head_sha

    # Story 80.1 (CAP-284): `head_sha` is final here (the reconcile refresh
    # above has run), so this is the commit whose checks gate the merge.
    check_settings = resolve_landing_check_settings(effective)
    checks = _wait_for_landing_checks(
        forge=forge,
        repo_ref=repo_ref,
        head_sha=head_sha,
        pr_number=pr.number,
        settings=check_settings,
        sleep=sleep,
        monotonic=monotonic,
        on_wait_tick=on_wait_tick,
    )
    data[LANDING_CHECKS_FIELD] = checks.record
    if checks.finding is not None:
        findings.append(checks.finding)
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return (
            DispatchLandingResult(
                verdict=DispatchLandingVerdict.REFUSED,
                pr_number=pr.number,
                subject=subject,
                marshal_native=True,
            ),
            envelope,
        )

    ci_pauses_flag_on, _ci_flag_warning = landing_ci_pauses_enabled(repo_root=git_repo_root)
    if ci_pauses_flag_on:
        _record_ci_pauses_at_merge_before_merge(
            repo_root=git_repo_root,
            process=process,
            forge=forge,
            repo_ref=repo_ref,
            pr_number=pr.number,
            project_slug=project_slug,
            key=key,
            findings=findings,
            data=data,
        )

    hold_after_verify = resolve_hold_dispatch_landing(
        spec_text=story_spec_text,
        hold_landing_cli=hold_landing_cli,
        pr_ready_for_review=not pr.is_draft,
    )
    if hold_after_verify:
        if not pr.is_draft:
            try:
                pr = forge.set_pr_draft(repo_ref, pr.number, draft=True)
            except ForgeCommandError as exc:
                findings.append(
                    Finding(
                        code="MRS-DISP-018",
                        severity=Severity.ERROR,
                        message=f"cannot mark PR #{pr.number} as a draft for landing review hold: {exc}",
                    )
                )
                envelope = build_envelope(
                    command="dispatch land",
                    verdict=compute_verdict(tuple(findings)),
                    data=data,
                    findings=tuple(findings),
                )
                return (
                    DispatchLandingResult(
                        verdict=DispatchLandingVerdict.REFUSED,
                        pr_number=pr.number,
                        subject=subject,
                        marshal_native=True,
                    ),
                    envelope,
                )
        data["held_for_review"] = True
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return (
            DispatchLandingResult(
                verdict=DispatchLandingVerdict.HELD_FOR_REVIEW,
                pr_number=pr.number,
                subject=subject,
                marshal_native=True,
            ),
            envelope,
        )

    # Story 94.2: a held draft whose spec reads ``passed`` must be marked ready before merge.
    if landing_review_passed(story_spec_text) and pr.is_draft:
        try:
            pr = forge.set_pr_draft(repo_ref, pr.number, draft=False)
        except ForgeCommandError as exc:
            findings.append(
                Finding(
                    code="MRS-DISP-018",
                    severity=Severity.ERROR,
                    message=f"cannot mark PR #{pr.number} ready for landing merge: {exc}",
                )
            )
            envelope = build_envelope(
                command="dispatch land",
                verdict=compute_verdict(tuple(findings)),
                data=data,
                findings=tuple(findings),
            )
            return (
                DispatchLandingResult(
                    verdict=DispatchLandingVerdict.REFUSED,
                    pr_number=pr.number,
                    subject=subject,
                    marshal_native=True,
                ),
                envelope,
            )
        if pr.is_draft:
            findings.append(
                Finding(
                    code="MRS-DISP-018",
                    severity=Severity.ERROR,
                    message=f"cannot mark PR #{pr.number} ready for landing merge: PR is still a draft",
                )
            )
            envelope = build_envelope(
                command="dispatch land",
                verdict=compute_verdict(tuple(findings)),
                data=data,
                findings=tuple(findings),
            )
            return (
                DispatchLandingResult(
                    verdict=DispatchLandingVerdict.REFUSED,
                    pr_number=pr.number,
                    subject=subject,
                    marshal_native=True,
                ),
                envelope,
            )
        data["marked_ready_for_review"] = True

    try:
        forge.merge_pr(
            repo_ref,
            pr.number,
            ForgeRef(merge_strategy),
            expected_head_sha=ForgeRef(head_sha),
            delete_branch=delete_branch,
            subject=ForgeRef(subject),
        )
    except ForgeCommandError as exc:
        # Story 80.1 (CAP-284): the union heal pushes a NEW head (`origin/main` merged into the
        # branch) that the wait above never read, so the heal waits for its checks before it
        # retries the merge. Each head's record is journaled: `landing_checks` holds the first
        # head's, with the healed head's under `heal`.
        heal_waits: list[_LandingChecksOutcome] = []

        def _await_healed_head_checks(new_sha: str) -> Finding | None:
            healed_checks = _wait_for_landing_checks(
                forge=forge,
                repo_ref=repo_ref,
                head_sha=new_sha,
                pr_number=pr.number,
                settings=check_settings,
                sleep=sleep,
                monotonic=monotonic,
                on_wait_tick=on_wait_tick,
            )
            heal_waits.append(healed_checks)
            return healed_checks.finding

        # Story 59.1 (CAP-269): the heal measures against what GitHub merges against, fetched now;
        # a failed fetch skips the heal and the landing refuses as before (MRS-DISP-020).
        heal_skipped = ""
        try:
            vcs.fetch(git_repo_root, _ORIGIN_REMOTE, _MERGE_BASE)
        except VcsCommandError as fetch_exc:
            heal = DispatchLandHealResult(healed=False)
            heal_skipped = f" (heal skipped: could not fetch {ORIGIN_MAIN_SHORT}: {fetch_exc})"
        else:

            def _heal_reconcile_spec_surface(
                *,
                branch_stamp_specs: frozenset[str],
                push_when_done: bool,
            ) -> _SpecSurfaceReconcileOutcome:
                return _reconcile_spec_surface_drift(
                    git_repo_root=git_repo_root,
                    worktree=worktree,
                    head_branch=head_branch,
                    key=key,
                    run_id=run_id,
                    vcs=vcs,
                    process=process,
                    branch_stamp_specs=branch_stamp_specs,
                    push_when_done=push_when_done,
                )

            heal = try_heal_dispatch_land_merge(
                project_slug=project_slug,
                git_repo_root=git_repo_root,
                worktree=worktree,
                base=_MERGE_BASE,
                head_branch=head_branch,
                head_sha=head_sha,
                subject=subject,
                merge_strategy=merge_strategy,
                delete_branch=delete_branch,
                repo_ref=repo_ref,
                pr=pr,
                fs=fs,
                vcs=vcs,
                forge=forge,
                probe_ref=_ORIGIN_MAIN,
                await_checks=_await_healed_head_checks,
                reconcile_spec_surface=_heal_reconcile_spec_surface,
                healed_tree_check=_healed_tree_flag_registry_check(worktree, process),
            )
        if heal_waits:
            data[LANDING_CHECKS_FIELD] = {**checks.record, "heal": heal_waits[-1].record}
        if heal.escalated_paths:
            paths = ", ".join(heal.escalated_paths)
            findings.append(
                Finding(
                    code="MRS-DISP-038",
                    severity=Severity.ERROR,
                    message=(
                        f"merge of PR #{pr.number} has unknown conflict path(s) "
                        f"({paths}) — refusing to merge or heal mechanically "
                        "(CAP-4/Story 28.20)"
                    ),
                )
            )
            envelope = build_envelope(
                command="dispatch land",
                verdict=compute_verdict(tuple(findings)),
                data=data,
                findings=tuple(findings),
            )
            return (
                DispatchLandingResult(
                    verdict=DispatchLandingVerdict.REFUSED,
                    pr_number=pr.number,
                    subject=subject,
                    marshal_native=True,
                ),
                envelope,
            )
        if heal.healed_tree_refusal is not None:
            # Story 22.19: a flag check failed on the merged commit -- nothing was pushed, and the merge
            # is not retried. The finding names the command and its exit code.
            findings.append(heal.healed_tree_refusal)
            envelope = build_envelope(
                command="dispatch land",
                verdict=compute_verdict(tuple(findings)),
                data=data,
                findings=tuple(findings),
            )
            return (
                DispatchLandingResult(
                    verdict=DispatchLandingVerdict.REFUSED,
                    pr_number=pr.number,
                    subject=subject,
                    marshal_native=True,
                ),
                envelope,
            )
        if heal.reconcile_refusal is not None:
            findings.append(heal.reconcile_refusal)
            envelope = build_envelope(
                command="dispatch land",
                verdict=compute_verdict(tuple(findings)),
                data=data,
                findings=tuple(findings),
            )
            return (
                DispatchLandingResult(
                    verdict=DispatchLandingVerdict.REFUSED,
                    pr_number=pr.number,
                    subject=subject,
                    marshal_native=True,
                ),
                envelope,
            )
        if heal.checks_refusal is not None:
            # Story 80.1 (CAP-284): the healed head is red or still pending -- the retried merge never
            # ran, so the wait's own finding (MRS-DISP-056/057) is the refusal, not MRS-DISP-020.
            findings.append(heal.checks_refusal)
            envelope = build_envelope(
                command="dispatch land",
                verdict=compute_verdict(tuple(findings)),
                data=data,
                findings=tuple(findings),
            )
            return (
                DispatchLandingResult(
                    verdict=DispatchLandingVerdict.REFUSED,
                    pr_number=pr.number,
                    subject=subject,
                    marshal_native=True,
                ),
                envelope,
            )
        if not heal.healed:
            findings.append(
                Finding(
                    code="MRS-DISP-020",
                    severity=Severity.ERROR,
                    message=f"merge of PR #{pr.number} failed: {exc}{heal_skipped}",
                )
            )
            envelope = build_envelope(
                command="dispatch land",
                verdict=compute_verdict(tuple(findings)),
                data=data,
                findings=tuple(findings),
            )
            return (
                DispatchLandingResult(
                    verdict=DispatchLandingVerdict.REFUSED,
                    pr_number=pr.number,
                    subject=subject,
                    marshal_native=True,
                ),
                envelope,
            )
        if heal.landed_via_local_merge:
            data["local_main_advance"] = True
        if heal.retried_forge_merge:
            data["ledger_union_heal"] = True
            if heal_waits:
                # Story 80.1 (CAP-284): the union heal pushed a new head and the retried merge landed IT,
                # so report that head (the one `landing_checks.heal` waited on), not the pre-heal one.
                head_sha = str(heal_waits[-1].record["head_sha"])
                data["head_sha"] = head_sha
        if heal.healed_memlog_paths:
            # Story 78.1 (CAP-283): the Spec memlogs the union merge resolved, beside the flag above.
            data["memlog_union_heal"] = list(heal.healed_memlog_paths)

    data["merged"] = True

    finalize_failure: str | None = None
    finalize_argv = [
        sys.executable,
        "-m",
        "pyforge.marshal.dispatch_land_finalize",
        project_slug,
        render_feed_key(key),
        str(worktree),
    ]
    if followup_review is not None and followup_review.dw_id is not None:
        # Story 73.1 (CAP-281): finalize closes the row this follow-up review served, naming this landing.
        finalize_argv += ["--followup-review-id", followup_review.dw_id, "--landing-subject", subject]
    ci_pauses_payload = data.get(CI_PAUSES_AT_MERGE_FIELD)
    if ci_pauses_payload is not None:
        finalize_argv += ["--ci-pauses-at-merge", json.dumps(ci_pauses_payload, separators=(",", ":"))]
    try:
        finalize_result = process.run(finalize_argv, cwd=git_repo_root)
    except ProcessError as exc:
        finalize_failure = str(exc)
    else:
        # Story 68.1 (CAP-277): `ProcessPort.run` does not raise on a non-zero exit, so a finalize
        # that exited 1 (an ERROR finding -- MRS-DISP-071 since marshal Story 139.6, its ticket's plan not
        # marked `done` on `origin/main`) was read as a clean landing until the exit code was read here.
        if finalize_result.returncode != 0:
            detail = (finalize_result.stderr or finalize_result.stdout or "").strip()
            if len(detail) > _FINALIZE_DETAIL_MAX_CHARS:
                # A crashed finalize's traceback is the tail that matters; keep the finding readable.
                detail = "..." + detail[-_FINALIZE_DETAIL_MAX_CHARS:]
            finalize_failure = f"finalize exited with code {finalize_result.returncode}" + (
                f": {detail}" if detail else ""
            )
    if finalize_failure is not None:
        findings.append(
            Finding(
                code="MRS-DISP-020",
                severity=Severity.ERROR,
                message=(f"dispatch land finalize (promote + plan mark) failed for {key}: {finalize_failure}"),
            )
        )
        envelope = build_envelope(
            command="dispatch land",
            verdict=compute_verdict(tuple(findings)),
            data=data,
            findings=tuple(findings),
        )
        return (
            DispatchLandingResult(
                verdict=DispatchLandingVerdict.REFUSED,
                pr_number=pr.number,
                subject=subject,
                marshal_native=True,
            ),
            envelope,
        )

    envelope = build_envelope(
        command="dispatch land",
        verdict=compute_verdict(tuple(findings)),
        data=data,
        findings=tuple(findings),
    )
    landed = status_for(envelope.verdict) is Status.OK
    result = DispatchLandingResult(
        verdict=DispatchLandingVerdict.LANDED if landed else DispatchLandingVerdict.REFUSED,
        merge_sha=head_sha,
        pr_number=pr.number,
        subject=subject,
        marshal_native=True,
    )
    return result, envelope
