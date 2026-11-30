"""The full preflight's receipt (spec-pyforge-steward CAP-159, amended 2026-11-29; Story 156.2, ruling D3).

Nothing on a pull request said whether a full ``pr-preflight`` passed: the skip journal is gitignored and per checkout,
and PR #2460 merged after 60 skipped pushes. A full run that exits 0 on a clean tree now posts the commit status
``pyforge/preflight-full`` (state ``success``) on the exact ``HEAD`` it ran, and the Detectors job's last step waits for
it on the pull request's head (``scripts/preflight_receipt_check.py``).

**Order.** GitHub refuses a status on a commit it does not have (HTTP 422), and the ``pre-push`` hook runs the
preflight before the push. So the run first records its receipt for ``HEAD`` under
``~/.cache/pyforge-preflight-tmp/receipts/<sha>.json`` (on disk, outside the checkout), then posts at once when the
commit is already on ``origin``, and otherwise hands the post to a detached waiter, ``pyforge steward preflight receipt
post --sha <sha> --wait <seconds>``, which polls ``repos/<repo>/commits/<sha>`` until the push lands, posts once, and
writes ``<sha>.timeout`` beside the receipt at its bound. The same verb run by hand after a push posts a recorded
receipt, and refuses (exit 2) a SHA no green full run recorded.

**Never a verdict.** A failed post is a warning on stderr; the run's exit code is the preflight's own. Nothing is
posted for a touched-scope run, a red run, a dirty tree or ``PYFORGE_PREFLIGHT_SKIP=1``, and nothing to any repository
but this one (``root_layout.CI_DEFAULT_REPOSITORY``).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path

from pyforge.core.process import PosixProcess, ProcessError

from .root_layout import CI_DEFAULT_REPOSITORY

CONTEXT = "pyforge/preflight-full"
REPOSITORY = CI_DEFAULT_REPOSITORY
#: Where receipts live: the preflight's own on-disk scratch default (Story 155.2), never the checkout.
RECEIPTS_RELATIVE = Path(".cache") / "pyforge-preflight-tmp" / "receipts"
#: How long a detached waiter polls for the push before it writes a timeout (the push itself, then GitHub's ingest).
WAITER_BOUND_S = 1800
_POLL_S = 10.0
_GH_TIMEOUT_S = 60.0

EXIT_POSTED = 0
#: The post failed, or the push did not land inside the bound.
EXIT_NOT_POSTED = 1
#: No green full run recorded that SHA, so there is nothing to post.
EXIT_NO_RECEIPT = 2


def _default_gh(argv: list[str]) -> tuple[int, str]:
    try:
        result = PosixProcess().run(["gh", *argv], cwd=Path.home(), timeout_s=_GH_TIMEOUT_S)
    except ProcessError as exc:
        return 127, str(exc)
    return result.returncode, (result.stdout or result.stderr)


def _default_spawn(argv: list[str]) -> None:
    """Start the waiter detached from this run: its own session, no inherited stdio, so the push goes on."""
    log = Path.home() / RECEIPTS_RELATIVE / "waiter.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("a", encoding="utf-8") as sink:
        subprocess.Popen(  # noqa: S603 -- our own interpreter and verb, never shell text
            argv, stdin=subprocess.DEVNULL, stdout=sink, stderr=sink, start_new_session=True, close_fds=True
        )


@dataclass
class ReceiptDeps:
    receipts: Path = field(default_factory=lambda: Path.home() / RECEIPTS_RELATIVE)
    #: ``gh`` argv (without ``gh``) -> (exit code, output).
    gh: Callable[[list[str]], tuple[int, str]] = _default_gh
    clock: Callable[[], float] = time.monotonic
    sleep: Callable[[float], None] = time.sleep
    spawn: Callable[[list[str]], None] = _default_spawn


def why_not(*, scope: str, exit_code: int, porcelain: str, environ: Mapping[str, str]) -> str | None:
    """Why this run posts no receipt, or ``None`` when it does: a full-scope run, exit 0, a clean tree, no skip."""
    from .preflight import SCOPE_FULL  # noqa: PLC0415 -- preflight imports this module

    if environ.get("PYFORGE_PREFLIGHT_SKIP") == "1":
        return "the preflight was skipped (PYFORGE_PREFLIGHT_SKIP=1)"
    if scope != SCOPE_FULL:
        return f"a {scope}-scope run is not the full preflight"
    if exit_code != 0:
        return f"the run is red (exit {exit_code})"
    if porcelain.strip():
        return "the tree is dirty, so the run did not judge HEAD alone"
    return None


def _receipt_path(deps: ReceiptDeps, sha: str) -> Path:
    return deps.receipts / f"{sha}.json"


def record(deps: ReceiptDeps, sha: str, *, lanes: int) -> Path:
    path = _receipt_path(deps, sha)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"sha": sha, "lanes": lanes, "recorded_at": datetime.now(tz=UTC).isoformat(), "posted": False}
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return path


def _on_origin(deps: ReceiptDeps, sha: str) -> bool:
    code, _ = deps.gh(["api", f"repos/{REPOSITORY}/commits/{sha}", "--silent"])
    return code == 0


def _post(deps: ReceiptDeps, sha: str, lanes: int) -> bool:
    code, output = deps.gh(
        [
            "api", "-X", "POST", f"repos/{REPOSITORY}/statuses/{sha}",
            "-f", "state=success",
            "-f", f"context={CONTEXT}",
            "-f", f"description=a full pr-preflight passed on this commit ({lanes} lanes)",
        ]
    )  # fmt: skip
    if code != 0:
        print(
            f"preflight: warning: the {CONTEXT} receipt for {sha[:12]} was not posted: {output.strip()[:200]}",
            file=sys.stderr,
        )
        return False
    path = _receipt_path(deps, sha)
    payload = json.loads(path.read_text(encoding="utf-8"))
    payload["posted"] = True
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return True


def on_green_full_run(deps: ReceiptDeps, sha: str, *, lanes: int) -> str:
    """Record the receipt, then post it now (``posted``), or hand it to a detached waiter (``waiting``)."""
    record(deps, sha, lanes=lanes)
    if _on_origin(deps, sha):
        return "posted" if _post(deps, sha, lanes) else "post-failed"
    deps.spawn(
        [
            sys.executable,
            "-m",
            "pyforge.steward",
            "preflight",
            "receipt",
            "post",
            "--sha",
            sha,
            "--wait",
            str(WAITER_BOUND_S),
        ]
    )
    return "waiting"


def post_recorded(deps: ReceiptDeps, sha: str, *, wait_s: int) -> int:
    """Post the recorded receipt of ``sha`` once it is on ``origin``, polling up to ``wait_s`` seconds."""
    path = _receipt_path(deps, sha)
    if not path.is_file():
        return EXIT_NO_RECEIPT
    lanes = int(json.loads(path.read_text(encoding="utf-8")).get("lanes", 0))
    deadline = deps.clock() + max(wait_s, 0)
    while not _on_origin(deps, sha):
        if deps.clock() >= deadline:
            path.with_suffix(".timeout").write_text(
                f"{datetime.now(tz=UTC).isoformat()} {sha} was not on {REPOSITORY} within {wait_s} s\n",
                encoding="utf-8",
            )
            return EXIT_NOT_POSTED
        deps.sleep(_POLL_S)
    return EXIT_POSTED if _post(deps, sha, lanes) else EXIT_NOT_POSTED


def _last_journal_record(repo_root: Path) -> Mapping[str, object] | None:
    from .preflight import JOURNAL_RELATIVE  # noqa: PLC0415

    path = repo_root / JOURNAL_RELATIVE
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    for line in reversed(lines):
        try:
            record_ = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(record_, dict) and "head_sha" in record_:  # a run's or a reuse's record, never an install phase
            return record_
    return None


def after_run(repo_root: Path, scope: str, exit_code: int, deps: ReceiptDeps | None = None) -> str | None:
    """``pr-preflight``'s last act (``preflight.main``): post the receipt when this run earns one. Never raises."""
    try:
        porcelain = subprocess.run(
            ["git", "status", "--porcelain"], cwd=repo_root, capture_output=True, text=True, check=False
        ).stdout
        reason = why_not(scope=scope, exit_code=exit_code, porcelain=porcelain, environ=os.environ)
        if reason is not None:
            return None
        head = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=repo_root, capture_output=True, text=True, check=False
        ).stdout.strip()
        last = _last_journal_record(repo_root) or {}
        # The journal's last run must be this one: green, full, on HEAD, with the tree unchanged while it ran.
        if not head or last.get("head_sha") != head or last.get("verdict") != "ok" or last.get("mode") != scope:
            return None
        if last.get("tree") is None:
            return None
        lanes_run = last.get("lanes") or last.get("lanes_covered") or []
        outcome = on_green_full_run(
            deps or ReceiptDeps(), head, lanes=len(lanes_run) if isinstance(lanes_run, list) else 0
        )
        print(f"preflight: {CONTEXT} receipt for {head[:12]}: {outcome}", file=sys.stderr)
        return outcome
    except Exception as exc:  # noqa: BLE001 -- the receipt is never the run's verdict
        print(f"preflight: warning: the {CONTEXT} receipt was not handled: {exc}", file=sys.stderr)
        return None
