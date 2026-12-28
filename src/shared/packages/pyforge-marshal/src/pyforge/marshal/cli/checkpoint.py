"""Story 34.2: explicit ``factory checkpoint`` entrypoint."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from pyforge.core.process import PosixProcess, ProcessPort

from ..adapters.fs_local import LocalFs
from ..adapters.vcs_git import GitVcs, VcsCommandError
from ..core.commit_vcs import CommittingVcs
from ..core.model import Finding, Severity, Verdict, build_envelope
from ..core.verdict import compute_verdict, exit_code_for
from ..core.worktree_checkpoint import WorktreeCheckpointResult, commit_worktree_checkpoint
from ..ports.fs import FsPort
from .dispatch import _load_latest_dispatch_context
from .init import _home_path


def run_factory_checkpoint(args: argparse.Namespace) -> int:
    return _run_factory_checkpoint(
        args.slug,
        fs=LocalFs(),
        vcs=GitVcs(),
        process=PosixProcess(),
        fmt=args.format,
    )


def _run_factory_checkpoint(
    slug: str,
    *,
    fs: FsPort | None = None,
    vcs: CommittingVcs | None = None,
    process: ProcessPort | None = None,
    fmt: str = "text",
) -> int:
    """Checkpoint the in-flight dispatch or loop worktree for ``slug``."""
    fs = fs if fs is not None else LocalFs()
    vcs = vcs if vcs is not None else GitVcs()
    process = process if process is not None else PosixProcess()
    findings: list[Finding] = []

    dispatch_ctx = _load_latest_dispatch_context(fs=fs, vcs=vcs, process=process, slug=slug)
    if dispatch_ctx is not None:
        repo_root, _run_dir, _run_id, journal, _policy = dispatch_ctx
        if journal.worktree_path is None or journal.story_key is None:
            findings.append(
                Finding(
                    code="MRS-CHK-001",
                    severity=Severity.ERROR,
                    message=f"no dispatch worktree to checkpoint for station {slug!r}",
                )
            )
            return _refuse(findings, fmt=fmt)

        worktree = Path(journal.worktree_path)
        result = commit_worktree_checkpoint(
            vcs,
            repo_root=repo_root,
            worktree=worktree,
            story_key=journal.story_key,
        )
        return _emit_checkpoint_result(result, worktree=worktree, fmt=fmt)

    try:
        repo_root = vcs.repo_common_root(Path.cwd())
    except VcsCommandError as exc:
        findings.append(
            Finding(
                code="MRS-CHK-002",
                severity=Severity.ERROR,
                message=f"not inside a git repository: {exc}",
            )
        )
        return _refuse(findings, fmt=fmt)

    home = _home_path(slug)
    if not home.is_dir():
        findings.append(
            Finding(
                code="MRS-CHK-003",
                severity=Severity.ERROR,
                message=(f"no in-flight dispatch or loop worktree to checkpoint for station {slug!r}"),
            )
        )
        return _refuse(findings, fmt=fmt)

    result = commit_worktree_checkpoint(
        vcs,
        repo_root=repo_root,
        worktree=home,
        story_key=slug,
    )
    return _emit_checkpoint_result(result, worktree=home, fmt=fmt)


def _print_envelope(data: dict[str, object], findings: tuple[Finding, ...], verdict: Verdict) -> None:
    envelope = build_envelope(
        command="factory checkpoint", verdict=verdict, data=data, data_version=1, findings=findings
    )
    print(json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True))


def _refuse(findings: list[Finding], *, fmt: str) -> int:
    verdict = compute_verdict(tuple(findings))
    if fmt == "json":
        data: dict[str, object] = {"worktree": None, "committed": False, "head_sha": None, "skipped_reason": None}
        _print_envelope(data, tuple(findings), verdict)
    return exit_code_for(verdict)


def _emit_checkpoint_result(result: WorktreeCheckpointResult, *, worktree: Path, fmt: str = "text") -> int:
    reason = None if result.committed else (result.skipped_reason or "nothing to commit")
    code = 0 if reason in (None, "clean worktree") else 1
    if fmt == "json":
        data: dict[str, object] = {
            "worktree": str(worktree),
            "committed": result.committed,
            "head_sha": result.head_sha if result.committed else None,
            "skipped_reason": reason,
        }
        _print_envelope(data, (), Verdict.CLEAN if code == 0 else Verdict.UNEVALUABLE)
    elif result.committed:
        print(
            f"checkpointed {worktree} at {result.head_sha}",
            file=sys.stdout,
        )
    if reason is not None:
        print(f"checkpoint skipped for {worktree}: {reason}", file=sys.stderr)
    return code
