"""The full preflight's receipt (STEWRD-CAP-159, amended 2026-11-29; Story 156.2, ruling D3).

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

**The run it names (Story 157.3).** The description has one fixed shape, ``pr-preflight full run <run_id> head <sha>
lanes <n> proved <k> unjudged <m>``: the journal run that earned it, the commit, its lanes, the rows its
``preflight-prove-rows`` lane proved and the hunks that lane did not judge. The record stores the run's id and the
worktree whose journal holds it (``repo_root``; records live machine-wide, journals per worktree), and ``receipt
post`` posts only a record whose run ``after_run`` would itself have recorded: that worktree's journal shows it green,
full, on that SHA, on a tree that was clean and did not move while it ran, with the prove-rows lane ok or covered. Any
other record, one of the 2026-11-29 shape included, is refused (exit 2) and nothing is posted; a record written by hand
that names such a run is the genuine one's twin. A green journal line written by hand beside such a record is not
caught: those are local files, and that route stays instruction-only, as a ``curl`` that posts a status does; the
session hook denies a ``gh api`` status write.

**The base it names (Story 71.15, CAP-159, operator ruling (co)).** A run whose diff was read against ``main`` posts
``pyforge/preflight-full`` as above. A run against another base (``PYFORGE_PREFLIGHT_BASE``, which a pusher sets for a
branch whose pull request targets another branch) posts ``pyforge/preflight-full:<base>``, records under
``<sha>@<base>.json`` with the base in the record, and is posted only for a journal run that names the same base; the
description keeps its one shape, so the 140-character bound holds. The Detectors step takes the context from the pull
request's base, so a base-qualified receipt never satisfies a pull request into ``main``. The detached waiter inherits
the run's environment, so it posts under the run's base; by hand, set the same variable for ``receipt post``.

**The head CI tests (Story 169.1, STEWRD-CAP-208).** CI tests a pull request's merge into its base, never the branch
tip alone, so a green full run on a head that does not contain ``origin/<base>`` (``git merge-base --is-ancestor``)
records and posts nothing and names the merge to make first; a base ref that does not resolve posts nothing either.

**Never a verdict.** A failed post is a warning on stderr; the run's exit code is the preflight's own. Nothing is
posted for a touched-scope run, a red run, a dirty tree, a head without its base's tip or ``PYFORGE_PREFLIGHT_SKIP=1``,
and nothing to any repository but this one (``root_layout.CI_DEFAULT_REPOSITORY``).
"""

from __future__ import annotations

import json
import os
import sys
import time
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path

from pyforge.core.process import PosixProcess, ProcessError

from . import preflight_ci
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
    """Start the waiter detached from this run (``pyforge.core.process``), so the push goes on; its output goes to
    ``waiter.log`` beside the receipts."""
    log = Path.home() / RECEIPTS_RELATIVE / "waiter.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    PosixProcess().spawn_detached(argv, cwd=Path.home(), log_path=log)


def _git(repo_root: Path, *args: str) -> str:
    return PosixProcess().run(["git", *args], cwd=repo_root, timeout_s=_GH_TIMEOUT_S).stdout or ""


@dataclass
class ReceiptDeps:
    receipts: Path = field(default_factory=lambda: Path.home() / RECEIPTS_RELATIVE)
    #: ``gh`` argv (without ``gh``) -> (exit code, output).
    gh: Callable[[list[str]], tuple[int, str]] = _default_gh
    clock: Callable[[], float] = time.monotonic
    sleep: Callable[[float], None] = time.sleep
    spawn: Callable[[list[str]], None] = _default_spawn


def context_for(base: str) -> str:
    """The receipt's context for a run whose diff was read against ``base`` (Story 71.15): :data:`CONTEXT` for
    ``main``, ``pyforge/preflight-full:<base>`` for any other branch, which never satisfies a pull request into
    ``main``."""
    return CONTEXT if base == preflight_ci.BASE_BRANCH else f"{CONTEXT}:{base}"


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


def _receipt_path(deps: ReceiptDeps, sha: str, base: str = preflight_ci.BASE_BRANCH) -> Path:
    """``<sha>.json`` for a main-based run; ``<sha>@<base>.json`` for another base (a ``/`` in the name as ``~``, which
    no branch name holds), so a head's two receipts never overwrite each other (Story 71.15)."""
    if base == preflight_ci.BASE_BRANCH:
        return deps.receipts / f"{sha}.json"
    return deps.receipts / f"{sha}@{base.replace('/', '~')}.json"


def record(
    deps: ReceiptDeps,
    sha: str,
    *,
    run_id: str,
    repo_root: Path,
    lanes: int,
    proved: int = 0,
    unjudged: int = 0,
    base: str = preflight_ci.BASE_BRANCH,
) -> Path:
    path = _receipt_path(deps, sha, base)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "sha": sha,
        # Story 71.15: the branch the run's diff was read against; the context the receipt posts under names it.
        "base": base,
        # The journal run that earned the receipt, and the worktree whose journal holds it (Story 157.3): receipts
        # live machine-wide, journals per worktree, so `receipt post` judges the record against that worktree's.
        "run_id": run_id,
        "repo_root": str(repo_root.resolve()),
        "lanes": lanes,
        "proved": proved,
        "unjudged": unjudged,
        "recorded_at": datetime.now(tz=UTC).isoformat(),
        "posted": False,
    }
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return path


def _on_origin(deps: ReceiptDeps, sha: str) -> bool:
    code, _ = deps.gh(["api", f"repos/{REPOSITORY}/commits/{sha}", "--silent"])
    return code == 0


def _post(
    deps: ReceiptDeps,
    sha: str,
    *,
    run_id: str,
    lanes: int,
    proved: int,
    unjudged: int,
    base: str = preflight_ci.BASE_BRANCH,
) -> bool:
    # The receipt's one shape (Story 157.3), which the Detectors step validates against the pull request's head: at
    # most 138 characters with three-digit counts, inside GitHub's 140. The base is in the context (Story 71.15).
    description = f"pr-preflight full run {run_id} head {sha} lanes {lanes} proved {proved} unjudged {unjudged}"
    context = context_for(base)
    code, output = deps.gh(
        [
            "api", "-X", "POST", f"repos/{REPOSITORY}/statuses/{sha}",
            "-f", "state=success",
            "-f", f"context={context}",
            "-f", f"description={description}",
        ]
    )  # fmt: skip
    if code != 0:
        print(
            f"preflight: warning: the {context} receipt for {sha[:12]} was not posted: {output.strip()[:200]}",
            file=sys.stderr,
        )
        return False
    path = _receipt_path(deps, sha, base)
    payload = json.loads(path.read_text(encoding="utf-8"))
    payload["posted"] = True
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return True


def on_green_full_run(
    deps: ReceiptDeps,
    sha: str,
    *,
    run_id: str,
    repo_root: Path,
    lanes: int,
    proved: int = 0,
    unjudged: int = 0,
    base: str = preflight_ci.BASE_BRANCH,
) -> str:
    """Record the receipt, then post it now (``posted``), or hand it to a detached waiter (``waiting``), which reads
    the worktree to judge it by from the record (``repo_root``), never its own working directory, and the base from
    the ``PYFORGE_PREFLIGHT_BASE`` it inherits from this run (Story 71.15)."""
    record(deps, sha, run_id=run_id, repo_root=repo_root, lanes=lanes, proved=proved, unjudged=unjudged, base=base)
    if _on_origin(deps, sha):
        posted = _post(deps, sha, run_id=run_id, lanes=lanes, proved=proved, unjudged=unjudged, base=base)
        return "posted" if posted else "post-failed"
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


def _recorded_run(path: Path, sha: str, base: str = preflight_ci.BASE_BRANCH) -> tuple[str, int, int, int] | str:
    """``(run_id, lanes, proved, unjudged)`` of the journal run a recorded receipt names, or why ``receipt post``
    refuses it (Story 157.3): the record names a run (``run_id``) and the worktree that recorded it (``repo_root``),
    and that worktree's journal shows the run green, full and on ``sha``, on a clean tree that did not move while it
    ran (``tree`` set, as ``after_run`` requires), with the ``preflight-prove-rows`` lane ok (a run's ``lanes``) or
    covered (a reuse's ``lanes_covered``) and its report readable. Never the caller's journal. Story 71.15: the record
    and the run both name ``base`` (a record or run that names none is ``main``'s)."""
    from .preflight import JOURNAL_RELATIVE, SCOPE_FULL  # noqa: PLC0415 -- preflight imports this module

    try:
        receipt = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return f"the record {path} cannot be read ({exc.__class__.__name__})"
    run_id = receipt.get("run_id") if isinstance(receipt, dict) else None
    root = receipt.get("repo_root") if isinstance(receipt, dict) else None
    if not isinstance(run_id, str) or not run_id or not isinstance(root, str) or not root:
        return "the record names no preflight run (a record of the 2026-11-29 shape)"
    if receipt.get("base", preflight_ci.BASE_BRANCH) != base:
        return f"the record names base {receipt.get('base')!r}, not {base!r}"
    journal = Path(root) / JOURNAL_RELATIVE
    try:
        lines = journal.read_text(encoding="utf-8").splitlines()
    except OSError:
        return f"the worktree the record names has no preflight journal ({journal})"
    run: Mapping[str, object] | None = None
    for line in lines:
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(entry, dict) and entry.get("run_id") == run_id:
            run = entry
    if run is None:
        return f"no run {run_id} in {journal}"
    if run.get("verdict") != "ok" or run.get("mode") != SCOPE_FULL or run.get("head_sha") != sha:
        return f"run {run_id} in {journal} is not a green full run on {sha[:12]}"
    if run.get("base", preflight_ci.BASE_BRANCH) != base:
        return f"run {run_id} in {journal} read its diff against {run.get('base')!r}, not {base!r}"
    if run.get("tree") is None:  # `after_run`'s own rule: the tree was dirty, or moved while the lanes ran (review M2)
        return f"run {run_id} in {journal} ran on a tree that was dirty or changed while it ran"
    counts = _prove_rows_counts(Path(root), run)
    if isinstance(counts, str):
        return counts
    lanes_run = run.get("lanes") or run.get("lanes_covered") or []
    return run_id, len(lanes_run) if isinstance(lanes_run, list) else 0, counts[0], counts[1]


def _no_record_note(deps: ReceiptDeps, sha: str, base: str) -> str:
    """Why ``receipt post`` found nothing: the base it looked for, and any base the head is recorded against instead
    (steward Story 71.15's review: a record made against another base is posted only with that base set)."""
    others = sorted(
        preflight_ci.BASE_BRANCH if p.name == f"{sha}.json" else p.name[len(sha) + 1 : -len(".json")].replace("~", "/")
        for p in (*deps.receipts.glob(f"{sha}.json"), *deps.receipts.glob(f"{sha}@*.json"))
    )
    note = f"no receipt recorded against base {base!r}"
    if others:
        note += (
            f"; recorded against {', '.join(repr(o) for o in others)}: set {preflight_ci.BASE_ENV} to that base "
            f"(unset for {preflight_ci.BASE_BRANCH!r}) to post it"
        )
    return note


def post_recorded(deps: ReceiptDeps, sha: str, *, wait_s: int, base: str | None = None) -> int:
    """Post the recorded receipt of ``sha`` once it is on ``origin``, polling up to ``wait_s`` seconds; refuse (exit 2,
    nothing posted) a record no green full journal run on ``sha`` stands behind (Story 157.3). ``base`` (Story 71.15;
    ``PYFORGE_PREFLIGHT_BASE`` when ``None``) picks the record and the context it posts under."""
    if base is None:
        try:
            base = preflight_ci.base_branch()
        except preflight_ci.PreflightBaseError as exc:
            print(f"preflight receipt: {sha[:12]}: {exc}", file=sys.stderr)
            return EXIT_NO_RECEIPT
    path = _receipt_path(deps, sha, base)
    if not path.is_file():
        print(f"preflight receipt: {sha[:12]}: {_no_record_note(deps, sha, base)}", file=sys.stderr)
        return EXIT_NO_RECEIPT
    run = _recorded_run(path, sha, base)
    if isinstance(run, str):
        print(f"preflight receipt: {sha[:12]}: {run}", file=sys.stderr)
        return EXIT_NO_RECEIPT
    run_id, lanes, proved, unjudged = run
    deadline = deps.clock() + max(wait_s, 0)
    while not _on_origin(deps, sha):
        if deps.clock() >= deadline:
            path.with_suffix(".timeout").write_text(
                f"{datetime.now(tz=UTC).isoformat()} {sha} was not on {REPOSITORY} within {wait_s} s\n",
                encoding="utf-8",
            )
            return EXIT_NOT_POSTED
        deps.sleep(_POLL_S)
    posted = _post(deps, sha, run_id=run_id, lanes=lanes, proved=proved, unjudged=unjudged, base=base)
    return EXIT_POSTED if posted else EXIT_NOT_POSTED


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
        porcelain = _git(repo_root, "status", "--porcelain")
        reason = why_not(scope=scope, exit_code=exit_code, porcelain=porcelain, environ=os.environ)
        if reason is not None:
            return None
        base = preflight_ci.base_branch()
        context = context_for(base)
        head = _git(repo_root, "rev-parse", "HEAD").strip()
        last = _last_journal_record(repo_root) or {}
        # The journal's last run must be this one: green, full, on HEAD, with the tree unchanged while it ran, its diff
        # read against this run's base (Story 71.15; a record that names none is main's).
        if not head or last.get("head_sha") != head or last.get("verdict") != "ok" or last.get("mode") != scope:
            return None
        if last.get("tree") is None or last.get("base", preflight_ci.BASE_BRANCH) != base:
            return None
        # Story 169.1 (STEWRD-CAP-208): CI tests the pull request's merge into its base as the base stands now, so a head
        # without the tip origin serves earns no receipt (a local ref a fetch has not moved is not that tip; it stands in
        # only when origin cannot be read, and the line says so); the run's verdict, and its exit code, stay its own.
        containment = preflight_ci.head_contains_base(repo_root, base)
        note = containment.note(base)
        if containment.contained is not True:
            why = (
                f"HEAD does not contain origin/{base}, and CI tests the pull request's merge into {base}: merge it "
                f"first (git fetch origin {base} && git merge origin/{base}), then run the full preflight again"
                if containment.contained is False
                else f"whether HEAD contains origin/{base} cannot be told ({containment.why or 'git could not say'}): "
                f"fetch it (git fetch origin {base}), then run the full preflight again"
            )
            print(f"preflight: {context} receipt for {head[:12]}: not posted, {why}", file=sys.stderr)
            if note is not None:
                print(f"preflight: {note}", file=sys.stderr)
            return None
        if note is not None:
            print(f"preflight: {note}", file=sys.stderr)
        lanes_run = last.get("lanes") or last.get("lanes_covered") or []
        # Story 157.2 (ruling D35): no receipt unless the run proved the branch's fixed rows -- the lane green in the
        # journal, and its report, under the run's id (or the reused run's), outside the scratch.
        counts = _prove_rows_counts(repo_root, last)
        if isinstance(counts, str):
            print(f"preflight: {context} receipt for {head[:12]}: not posted, {counts}", file=sys.stderr)
            return None
        proved, unjudged = counts
        outcome = on_green_full_run(
            deps or ReceiptDeps(),
            head,
            run_id=str(last.get("run_id") or ""),
            repo_root=repo_root,
            lanes=len(lanes_run) if isinstance(lanes_run, list) else 0,
            proved=proved,
            unjudged=unjudged,
            base=base,
        )
        print(f"preflight: {context} receipt for {head[:12]}: {outcome}", file=sys.stderr)
        return outcome
    except Exception as exc:  # noqa: BLE001 -- the receipt is never the run's verdict
        import traceback  # noqa: PLC0415

        line = traceback.format_exception_only(exc)[0].strip()
        print(f"preflight: warning: the {CONTEXT} receipt was not handled: {line}", file=sys.stderr)
        return None


#: The blocking lane whose report the receipt reads (Story 157.2): its task and environment, as the journal names it.
PROVE_ROWS_LANE = ("preflight-prove-rows", "pyforge-guild")


def _prove_rows_counts(repo_root: Path, last: Mapping[str, object]) -> tuple[int, int] | str:
    """``(proved rows, not-judged hunks)`` from the ``preflight-prove-rows`` lane's report for the record's run (a
    reuse record's ``reused_run_id``), or why there is no receipt: the lane is not green in the record, or its report
    is missing or unreadable (fail closed)."""
    task, environment = PROVE_ROWS_LANE
    lanes = last.get("lanes")
    covered = last.get("lanes_covered")
    if isinstance(lanes, list):
        green = any(
            isinstance(lane, Mapping)
            and lane.get("task") == task
            and lane.get("environment") == environment
            and lane.get("status") == "ok"
            for lane in lanes
        )
        run_id = last.get("run_id")
    elif isinstance(covered, list):
        green = f"{task}@{environment}" in covered
        run_id = last.get("reused_run_id")
    else:
        green, run_id = False, None
    skipped = False
    if isinstance(lanes, list):
        skipped = any(
            isinstance(lane, Mapping)
            and lane.get("task") == task
            and lane.get("environment") == environment
            and "skip" in str(lane.get("skip", "")).lower()
            for lane in lanes
        )
    if skipped:
        return 0, 0
    if not green:
        return f"the {task} lane is not green in the run's journal record"
    path = repo_root / ".steward" / "preflight" / "prove-rows" / f"{run_id}.json"
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
        rows = report["rows"]
        unjudged = int(report["not_judged"])
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return f"the {task} lane's report {path} cannot be read ({exc.__class__.__name__})"
    if report.get("exit_code") != 0 or not isinstance(rows, list):
        return f"the {task} lane's report {path} is not green"
    return len(rows), unjudged
