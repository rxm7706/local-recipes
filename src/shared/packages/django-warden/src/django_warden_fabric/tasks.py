"""Celery tasks for warden_fabric — keys-not-blobs (Story 8.1)."""

from __future__ import annotations

import contextlib
import io
import json
import logging
import os
import shutil
import tempfile
import traceback
from collections.abc import Iterator
from pathlib import Path

from celery import chord, shared_task
from django.conf import settings
from django.utils import timezone

from .fleet import (
    FLEET_APPROVAL_EXPIRY_DEFAULT_SECONDS,
    FLEET_APPROVAL_EXPIRY_SETTING,
    mkdtemp_clone_dir,
    remove_clone_dir,
    shallow_clone,
)
from .fleet_inventory import (
    FLEET_INVENTORY_REQUEST_TIMEOUT_SECONDS,
    FLEET_INVENTORY_SOFT_TIME_LIMIT_SECONDS,
    FLEET_INVENTORY_TIME_LIMIT_SECONDS,
    FleetInventoryError,
    GhAuthTokenProvider,
    run_fleet_inventory_sync,
)
from .fleet_project_items import (
    FleetProjectItemsRunError,
    load_project_numbers_from_config,
    run_fleet_project_items_sync,
)
from .models import ComplianceJob, FixProposal, FleetRepo, FleetRepoScan, FleetRun, JobStatus
from .phases import PHASES, advance

logger = logging.getLogger(__name__)

# Story 16.8: the setting naming the provisioned offline OSV cache, and osv-scanner's
# own variable the scan reads it from.
FLEET_OSV_DB_CACHE_SETTING = "WARDEN_OSV_DB_CACHE_DIRECTORY"
_OSV_DB_CACHE_ENV = "OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY"

# A repo the run did not scan (archived) keeps a SUCCEEDED row whose error says why.
_SKIPPED_ERROR_PREFIX = "skipped: "
_SKIPPED_ARCHIVED = f"{_SKIPPED_ERROR_PREFIX}archived"


def supported_manifest_names() -> frozenset[str]:
    """The file names an upload may carry: the ones warden's discovery reads (Story 29.1).

    Warden's own accessor, never a second list here: the fixed manifest names, plus
    the native non-Python lockfile names only while warden's flag has discovery read
    them. A blob stored while the flag was on and scanned after it went off is
    refused by the job's own name check."""
    # Lazy: platform host must import without pyforge installed (Story 10.1 boundary).
    from pyforge.warden.discovery import discovered_manifest_names  # noqa: PLC0415

    return frozenset(discovered_manifest_names())


def _blob_path(storage_key: str) -> Path:
    root = Path(getattr(settings, "COMPLIANCE_FACE_BLOB_ROOT", tempfile.gettempdir()))
    path = (root / storage_key).resolve()
    if not str(path).startswith(str(root.resolve())):
        msg = "storage_key escapes blob root"
        raise ValueError(msg)
    return path


def _validate_manifest_blob(path: Path, storage_key: str) -> None:
    if not path.is_file():
        msg = f"missing blob for key {storage_key}"
        raise FileNotFoundError(msg)
    if path.name not in supported_manifest_names():
        msg = f"unsupported manifest: {path.name}"
        raise ValueError(msg)


def _remove_blob(storage_key: str) -> None:
    """The uploaded file and its per-upload directory do not outlive the job (Story 29.1)."""
    root = Path(getattr(settings, "COMPLIANCE_FACE_BLOB_ROOT", tempfile.gettempdir())).resolve()
    path = (root / storage_key).resolve()
    if root not in path.parents:
        return
    if path.parent == root:
        with contextlib.suppress(OSError):
            path.unlink(missing_ok=True)
        return
    shutil.rmtree(path.parent, ignore_errors=True)


def _require_a_scanned_manifest(report_json: str, exit_code: int) -> None:
    """Raise when the scan read no manifest: such a report says nothing about the upload (Story 29.1)."""
    try:
        document = json.loads(report_json)
    except json.JSONDecodeError:
        document = None
    if isinstance(document, dict) and document.get("resolved_scan_set"):
        return
    msg = f"warden scan read no manifest in the upload (exit {exit_code})"
    raise ValueError(msg)


@shared_task(bind=True, name="warden_fabric.run_job")
def run_compliance_job(self, job_id: str) -> str:
    """Execute a job by storage_key only — never receive manifest bytes."""
    job = ComplianceJob.objects.get(pk=job_id)
    job.status = ComplianceJob.Status.RUNNING
    job.save(update_fields=["status", "updated_at"])
    try:
        advance(job, "validate")
        path = _blob_path(job.storage_key)
        _validate_manifest_blob(path, job.storage_key)

        advance(job, "materialize")
        target = path.parent
        advance(job, "scan")
        report_json, sbom_json, exit_code = _run_warden_engines(target, with_sbom=True)
        _require_a_scanned_manifest(report_json, exit_code)

        advance(job, "sbom")
        job.report_json = report_json
        job.sbom_json = sbom_json
        job.save(update_fields=["report_json", "sbom_json", "updated_at"])

        advance(job, "persist")
        advance(job, "complete")
        job.status = ComplianceJob.Status.SUCCEEDED
        job.save(update_fields=["status", "updated_at"])
        return str(job.id)
    except Exception as exc:
        logger.exception("compliance job %s failed", job_id)
        job.status = ComplianceJob.Status.FAILED
        job.error = f"{exc.__class__.__name__}: {exc}"
        job.save(update_fields=["status", "error", "updated_at"])
        raise
    finally:
        _remove_blob(job.storage_key)


@contextlib.contextmanager
def _osv_db_cache_env() -> Iterator[None]:
    """Point the in-process scan at the provisioned offline OSV databases (Story 16.8).

    ``WARDEN_OSV_DB_CACHE_DIRECTORY`` names the cache that
    ``scripts/platform-provision-osv-offline-db.sh`` fills (PyPI, npm, Go,
    crates.io); for the scan it becomes osv-scanner's own
    ``OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY``, then the worker's environment is
    restored. Unset, the worker's own environment stands. The scan stays
    ``--offline``: an ecosystem with no database there is ``indeterminate``."""
    cache_dir = str(getattr(settings, FLEET_OSV_DB_CACHE_SETTING, "") or "")
    if not cache_dir:
        yield
        return
    previous = os.environ.get(_OSV_DB_CACHE_ENV)
    os.environ[_OSV_DB_CACHE_ENV] = cache_dir
    try:
        yield
    finally:
        if previous is None:
            os.environ.pop(_OSV_DB_CACHE_ENV, None)
        else:
            os.environ[_OSV_DB_CACHE_ENV] = previous


def _run_warden_engines(
    target: Path,
    *,
    fix_prs_dry_run: bool = False,
    with_sbom: bool = False,
) -> tuple[str, str, int]:
    """Call EXISTING warden CLI scan — never reimplement analyzers.

    Story 29.1: ``with_sbom`` asks the scan for its own CycloneDX document
    (``--sbom-output``); the second value is that document, or ``""`` when the
    scan was not asked for one or wrote none."""
    # Lazy: platform host must import without pyforge installed (Story 10.1
    # boundary; Django check/migrate run in the platform-only env).
    from pyforge.warden.cli import main as warden_main  # noqa: PLC0415

    argv = ["scan", str(target), "--format", "json"]
    if fix_prs_dry_run:
        argv.append("--fix-prs-dry-run")
    out = io.StringIO()
    err = io.StringIO()
    sbom_json = ""
    with contextlib.ExitStack() as stack:
        sbom_path: Path | None = None
        if with_sbom:
            sbom_dir = stack.enter_context(tempfile.TemporaryDirectory(prefix="warden-sbom-"))
            sbom_path = Path(sbom_dir) / "sbom.json"
            argv.extend(["--sbom-output", str(sbom_path)])
        with _osv_db_cache_env(), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = warden_main(argv)
        if sbom_path is not None and sbom_path.is_file():
            sbom_json = sbom_path.read_text(encoding="utf-8")
    report_json = out.getvalue().strip() or "{}"
    if code not in (0, 1, 2):
        msg = f"warden scan exited {code}: {err.getvalue()[:500]}"
        raise RuntimeError(msg)
    return report_json, sbom_json, int(code)


@shared_task(
    bind=True,
    name="warden_fabric.run_fleet_inventory",
    soft_time_limit=FLEET_INVENTORY_SOFT_TIME_LIMIT_SECONDS,
    time_limit=FLEET_INVENTORY_TIME_LIMIT_SECONDS,
)
def run_fleet_inventory(self, inventory_run_id: str, organisation: str) -> str:
    """List github.com org repos — Celery message carries ids and org name only."""
    from pyforge.warden.fleet_github_rest import (
        FleetInventoryApiError,  # noqa: PLC0415
        GitHubRestOrgReposClient,  # noqa: PLC0415
    )

    try:
        # No ``token`` local: a logged traceback renders frame locals.
        client = GitHubRestOrgReposClient(
            token=GhAuthTokenProvider().token(),
            timeout=FLEET_INVENTORY_REQUEST_TIMEOUT_SECONDS,
        )
        run_fleet_inventory_sync(organisation=organisation, listing_client=client)
    except FleetInventoryError, FleetInventoryApiError:
        logger.exception("fleet inventory %s failed", inventory_run_id)
        raise
    else:
        return inventory_run_id


@shared_task(
    bind=True,
    name="warden_fabric.run_fleet_project_items",
    soft_time_limit=FLEET_INVENTORY_SOFT_TIME_LIMIT_SECONDS,
    time_limit=FLEET_INVENTORY_TIME_LIMIT_SECONDS,
)
def run_fleet_project_items(self, project_items_run_id: str, organisation: str) -> str:
    """List the items of the designated github.com Projects — ids and org name only.

    The project numbers are read from the gitignored config in the worker, never
    carried in the message; the credential is Story 16.1's provider, once per run.
    """
    from pyforge.warden.fleet_github_graphql import (  # noqa: PLC0415
        GitHubGraphQLProjectItemsClient,
    )
    from pyforge.warden.fleet_github_rest import FleetInventoryApiError  # noqa: PLC0415

    failure: str | None = None
    try:
        project_numbers = load_project_numbers_from_config()
        # No ``token`` local: a logged traceback renders frame locals.
        client = GitHubGraphQLProjectItemsClient(
            token=GhAuthTokenProvider().token(),
            timeout=FLEET_INVENTORY_REQUEST_TIMEOUT_SECONDS,
        )
        run_fleet_project_items_sync(
            organisation=organisation,
            project_numbers=project_numbers,
            listing_client=client,
        )
    except (FleetInventoryError, FleetInventoryApiError) as exc:
        # Typed, and its text holds no item title; the frames it passed through
        # (the listing, the export) may hold titles, so their locals are cleared.
        traceback.clear_frames(exc.__traceback__)
        logger.exception("fleet project items %s failed", project_items_run_id)
        raise
    except Exception as exc:
        # Anything else (a soft time limit during parse or the export write, an I/O
        # error): typed by name only, its frames cleared.
        failure = type(exc).__name__
        traceback.clear_frames(exc.__traceback__)
    if failure is not None:
        # Raised outside the handler, so no ``__context__`` keeps the original (its
        # text, like its frames, may carry item titles); the log line names the type.
        logger.error("fleet project items %s failed: %s", project_items_run_id, failure)
        raise FleetProjectItemsRunError(failure)
    return project_items_run_id


@shared_task(bind=True, name="warden_fabric.finalize_fleet_run")
def finalize_fleet_run(self, scan_results: list[object], fleet_run_id: str) -> str:
    """Mark the fleet run complete after all repo sub-tasks finish.

    Story 16.7: the run stays SUCCEEDED as a job and records its misses -- the
    repos whose scan FAILED and the repos it skipped (archived) -- as counts."""
    from .proposals import queue_proposals_from_scan  # noqa: PLC0415

    run = FleetRun.objects.get(pk=fleet_run_id)
    scans = FleetRepoScan.objects.filter(fleet_run=run)
    run.failed_repo_count = scans.filter(status=JobStatus.FAILED).count()
    run.skipped_repo_count = scans.filter(
        status=JobStatus.SUCCEEDED,
        error__startswith=_SKIPPED_ERROR_PREFIX,
    ).count()
    run.status = JobStatus.SUCCEEDED
    run.save(update_fields=["status", "failed_repo_count", "skipped_repo_count", "updated_at"])
    for scan in FleetRepoScan.objects.filter(fleet_run=run):
        queue_proposals_from_scan(scan)
    return str(run.id)


@shared_task(bind=True, name="warden_fabric.run_fleet_run")
def run_fleet_run(self, fleet_run_id: str) -> str:
    """Fan out one sub-task per inventoried repo — message carries ids only.

    An inactive row (a repo the inventory no longer lists) is not part of the run."""
    run = FleetRun.objects.get(pk=fleet_run_id)
    run.status = JobStatus.RUNNING
    run.save(update_fields=["status", "updated_at"])
    repos = FleetRepo.objects.filter(organisation=run.organisation, active=True).order_by("full_name")
    try:
        signatures = []
        for repo in repos:
            if repo.archived:
                FleetRepoScan.objects.update_or_create(
                    fleet_run=run,
                    fleet_repo=repo,
                    defaults={
                        "status": JobStatus.SUCCEEDED,
                        "error": _SKIPPED_ARCHIVED,
                        "commit_sha": "",
                        "report_json": "{}",
                        "scan_exit_code": None,
                    },
                )
                continue
            signatures.append(scan_fleet_repo.s(fleet_run_id, str(repo.pk)))
        if signatures:
            chord(signatures)(finalize_fleet_run.s(fleet_run_id))
        else:
            finalize_fleet_run.delay(fleet_run_id)
        return str(run.id)
    except Exception as exc:
        logger.exception("fleet run %s failed", fleet_run_id)
        run.status = JobStatus.FAILED
        run.error = f"{exc.__class__.__name__}: {exc}"
        run.save(update_fields=["status", "error", "updated_at"])
        raise


@shared_task(
    bind=True,
    name="warden_fabric.scan_fleet_repo",
    soft_time_limit=FLEET_INVENTORY_SOFT_TIME_LIMIT_SECONDS,
    time_limit=FLEET_INVENTORY_TIME_LIMIT_SECONDS,
)
def scan_fleet_repo(self, fleet_run_id: str, fleet_repo_id: str) -> str:
    """Clone one repo, run ``warden scan``, persist per-repo verdict.

    Story 16.7: bounded like ``run_fleet_inventory`` (soft 240 s < hard 300 s), and
    the clone's ``git`` calls time out first; a timeout is this repo's FAILED row."""
    run = FleetRun.objects.get(pk=fleet_run_id)
    repo = FleetRepo.objects.get(pk=fleet_repo_id)
    row, _created = FleetRepoScan.objects.get_or_create(
        fleet_run=run,
        fleet_repo=repo,
        defaults={"status": JobStatus.PENDING},
    )
    row.status = JobStatus.RUNNING
    row.save(update_fields=["status", "updated_at"])
    clone_dir = mkdtemp_clone_dir()
    try:
        commit_sha = shallow_clone(
            clone_url=repo.clone_url,
            branch=repo.default_branch,
            dest=clone_dir,
        )
        report_json, _sbom, exit_code = _run_warden_engines(
            clone_dir,
            fix_prs_dry_run=True,
        )
        row.commit_sha = commit_sha
        row.report_json = report_json
        row.scan_exit_code = exit_code
        row.status = JobStatus.SUCCEEDED
        row.error = ""
        row.save(
            update_fields=[
                "commit_sha",
                "report_json",
                "scan_exit_code",
                "status",
                "error",
                "updated_at",
            ],
        )
        return str(row.id)
    except Exception as exc:
        logger.exception("fleet repo scan %s failed", fleet_repo_id)
        row.status = JobStatus.FAILED
        row.error = f"{exc.__class__.__name__}: {exc}"
        row.save(update_fields=["status", "error", "updated_at"])
        return str(row.id)
    finally:
        remove_clone_dir(clone_dir)


def _finding_from_report_dict(data: dict[str, object]):
    from pyforge.warden.models import (
        Finding,  # noqa: PLC0415
        Severity,  # noqa: PLC0415
        SeverityTier,  # noqa: PLC0415
    )

    finding_id = data["id"]
    axis = data["axis"]
    message = data["message"]
    if not isinstance(finding_id, str) or not isinstance(axis, str) or not isinstance(message, str):
        msg = "invalid finding entry in report"
        raise ValueError(msg)
    subject = data.get("subject")
    severity_raw = data.get("severity")
    severity = None
    if isinstance(severity_raw, dict) and isinstance(severity_raw.get("tier"), str):
        severity = Severity(tier=SeverityTier(severity_raw["tier"]), raw=severity_raw.get("raw"))
    return Finding(
        id=finding_id,
        axis=axis,
        message=message,
        subject=subject if isinstance(subject, str) else "",
        severity=severity,
    )


def _findings_for_proposal(scan: FleetRepoScan, finding_id: str):
    document = json.loads(scan.report_json or "{}")
    findings_raw = document.get("findings")
    if not isinstance(findings_raw, list):
        msg = "report has no findings"
        raise ValueError(msg)
    for entry in findings_raw:
        if isinstance(entry, dict) and entry.get("id") == finding_id:
            return (_finding_from_report_dict(entry),)
    msg = f"finding {finding_id!r} not in stored report"
    raise ValueError(msg)


def _stored_fix_candidates(scan: FleetRepoScan, finding_id: str) -> dict[str, tuple[str, ...]]:
    """The finding's dry-run ``fix_resolution`` candidates from the stored report (Story 16.6)."""
    document = json.loads(scan.report_json or "{}")
    actuation = document.get("actuation") if isinstance(document, dict) else None
    outcomes = actuation.get("outcomes") if isinstance(actuation, dict) else None
    for outcome in outcomes if isinstance(outcomes, list) else ():
        if not isinstance(outcome, dict) or outcome.get("finding_id") != finding_id:
            continue
        resolution = outcome.get("fix_resolution")
        candidates = resolution.get("candidates") if isinstance(resolution, dict) else None
        if isinstance(candidates, list):
            return {finding_id: tuple(c for c in candidates if isinstance(c, str))}
    return {}


def _approval_expiry_reason(proposal: FixProposal) -> str | None:
    """Why an approval is too old to act on, or ``None`` (Story 16.7).

    The age is the proposal's, from its queueing to its approval; the bound is the
    ``WARDEN_FLEET_APPROVAL_EXPIRY_SECONDS`` setting (default seven days)."""
    expiry = float(getattr(settings, FLEET_APPROVAL_EXPIRY_SETTING, FLEET_APPROVAL_EXPIRY_DEFAULT_SECONDS))
    age = ((proposal.approved_at or timezone.now()) - proposal.created_at).total_seconds()
    if age <= expiry:
        return None
    return (
        f"refused: proposal expired -- queued {age:.0f} s before its approval, "
        f"older than {FLEET_APPROVAL_EXPIRY_SETTING}={expiry:g}"
    )


def _vanished_finding_reason(clone_dir: Path, finding_id: str, commit_sha: str) -> str | None:
    """Re-scan the fresh clone; why the finding no longer holds, or ``None`` (Story 16.7).

    The approve acts only on a finding a fresh ``warden scan`` of the clone still
    reports; the stored report may be older than the repo."""
    report_json, _sbom, exit_code = _run_warden_engines(clone_dir)
    document = json.loads(report_json or "{}")
    findings = document.get("findings") if isinstance(document, dict) else None
    fresh_ids = {
        entry["id"]
        for entry in (findings if isinstance(findings, list) else ())
        if isinstance(entry, dict) and isinstance(entry.get("id"), str)
    }
    if finding_id in fresh_ids:
        return None
    return (
        f"refused: finding {finding_id} vanished -- a fresh warden scan of the clone at "
        f"{commit_sha or 'HEAD'} (exit {exit_code}) no longer reports it"
    )


def _fleet_fix_solver():
    """The fix-target solver the approve passes to the actuator (Story 16.6).

    ``None`` runs warden's default ``pixi lock`` solver; the one test seam on
    the approve path -- a test returns a stub here and the real actuator runs."""
    return None


def _run_fix_actuator(scan: FleetRepoScan, finding_id: str, *, clone_dir: Path):
    """Call EXISTING warden actuator for one stored finding -- never reimplement it.

    Story 16.6: the approve re-solves on the fresh clone -- the stored dry-run
    candidates go in as ``fixed_version_candidates``, the clone's own
    ``manifest_locations`` come from warden's one builder, and a proposal the
    actuator prepares no manifest edit for records ``failed`` with no forge call."""
    # Lazy: platform host must import without pyforge installed (Story 10.1
    # boundary), the same seam as _run_warden_engines.
    from pyforge.warden.actuator import run_actuator  # noqa: PLC0415
    from pyforge.warden.manifest_locations import manifest_locations_for_target  # noqa: PLC0415

    repo_full_name = scan.fleet_repo.full_name
    env = os.environ.copy()
    env["GITHUB_REPOSITORY"] = repo_full_name
    return run_actuator(
        _findings_for_proposal(scan, finding_id),
        dry_run=False,
        env=env,
        fixed_version_candidates=_stored_fix_candidates(scan, finding_id),
        scan_target=clone_dir,
        solver=_fleet_fix_solver(),
        fix_draft_pr_estate_enabled=True,
        manifest_locations=manifest_locations_for_target(clone_dir),
        authorized_fleet_repo=repo_full_name,
        require_manifest_fix=True,
    )


def _refuse_proposal(proposal: FixProposal, reason: str) -> str:
    """Record a refused approve as a failed actuation -- no forge call was made."""
    proposal.state = FixProposal.State.FAILED
    proposal.error = reason
    proposal.pr_url = ""
    proposal.save(update_fields=["state", "pr_url", "error", "updated_at"])
    return str(proposal.id)


@shared_task(
    bind=True,
    name="warden_fabric.open_fix_proposal",
    soft_time_limit=FLEET_INVENTORY_SOFT_TIME_LIMIT_SECONDS,
    time_limit=FLEET_INVENTORY_TIME_LIMIT_SECONDS,
)
def open_fix_proposal(self, proposal_id: str) -> str:
    """Clone, act on exactly one approved finding, record opened or failed.

    Story 16.7: bounded like ``scan_fleet_repo``; an approval older than the expiry
    setting is refused before the clone, and the fresh clone is re-scanned so a
    finding it no longer reports is refused -- both as a failed actuation with no
    forge call."""
    proposal = FixProposal.objects.select_related(
        "fleet_repo_scan__fleet_repo",
    ).get(pk=proposal_id)
    if proposal.state != FixProposal.State.APPROVED:
        return str(proposal.id)
    expired = _approval_expiry_reason(proposal)
    if expired is not None:
        return _refuse_proposal(proposal, expired)
    scan = proposal.fleet_repo_scan
    repo = scan.fleet_repo
    clone_dir = mkdtemp_clone_dir(prefix="warden-fleet-open-")
    try:
        commit_sha = shallow_clone(
            clone_url=repo.clone_url,
            branch=repo.default_branch,
            dest=clone_dir,
        )
        vanished = _vanished_finding_reason(clone_dir, proposal.finding_id, commit_sha)
        if vanished is not None:
            return _refuse_proposal(proposal, vanished)
        actuation = _run_fix_actuator(scan, proposal.finding_id, clone_dir=clone_dir)
        matching = [outcome for outcome in actuation.outcomes if outcome.finding_id == proposal.finding_id]
        if not matching:
            # Story 29.1: a failure that stopped the run before any proposal was tried is
            # one failed record naming no finding; its detail is this proposal's cause.
            whole_run = [
                outcome.detail
                for outcome in actuation.outcomes
                if outcome.finding_id == "" and outcome.status == "failed" and outcome.detail
            ]
            proposal.state = FixProposal.State.FAILED
            proposal.error = whole_run[0] if whole_run else "actuator produced no outcome for finding"
            proposal.save(update_fields=["state", "error", "updated_at"])
            return str(proposal.id)
        (outcome,) = matching
        if outcome.status == "opened" and outcome.pr_url:
            proposal.state = FixProposal.State.OPENED
            proposal.pr_url = outcome.pr_url
            proposal.error = ""
        else:
            proposal.state = FixProposal.State.FAILED
            proposal.error = outcome.detail or outcome.status
            proposal.pr_url = ""
        proposal.save(update_fields=["state", "pr_url", "error", "updated_at"])
        return str(proposal.id)
    except Exception as exc:
        logger.exception("open fix proposal %s failed", proposal_id)
        proposal.state = FixProposal.State.FAILED
        proposal.error = f"{exc.__class__.__name__}: {exc}"
        proposal.save(update_fields=["state", "error", "updated_at"])
        return str(proposal.id)
    finally:
        remove_clone_dir(clone_dir)


_ = PHASES
