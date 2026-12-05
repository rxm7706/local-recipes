#!/usr/bin/env python3
"""The Detectors job's last step: a pull request's head carries the full preflight's receipt.

steward Story 156.2 (spec-pyforge-steward CAP-159, amended 2026-11-29; operator ruling D3). A full ``pr-preflight``
that exits 0 on a clean tree posts the commit status ``pyforge/preflight-full`` (state ``success``) on the exact HEAD it
ran (``pyforge.steward.preflight_receipt``). The ``pre-push`` hook runs that preflight before the push, so the status
can land a little after the pull request's checks start: this step polls the statuses of the pull request's head
commit -- ``pull_request.head.sha``, never the merge ref ``GITHUB_SHA`` -- for a bounded time
(``PREFLIGHT_RECEIPT_WAIT``, default 600 s), passes as soon as a success status from that context carries the
receipt's shape on that head, and exits 1 at the bound. A pull request whose diff touches only ``recipes/`` needs no
receipt and passes at once; so does any run that is not on a pull request.

**The shape (steward Stories 157.3 and 117.49, CAP-159).** The description must read ``full run <uuid4> head <the pull
request's head SHA> lanes <1 or more> reused <0 to the lane count> proved <0 or more> unjudged <0 or more>`` (at most
136 characters with three-digit counts; Story 117.49 counts the lanes a run reused from an earlier green full run of a
commit it descends from), or the 2026-11-30 shape, ``pr-preflight full run <uuid4> head <the head SHA> lanes <1 or
more> proved <0 or more> unjudged <0 or more>``, which a receipt already posted keeps. A success status of the context
that does not -- a reused count above the lane count and a count that is not a number included -- is quoted in a
``::warning::`` and does not count; the step waits on to its bound. What that proves, plainly:
the shape is no secret, and CI cannot read the local journal the run id names. It stops an agent's hand-made status, a
receipt of the old shape and a description copied from another commit. A person holding a token that can post statuses
can still type a valid one, and so can a ``curl`` or a script that calls the statuses API with a token: those routes
stay instruction-only. The gate targets agents; the session hook's ``preflight-receipt-hand-post`` denial is its other
half, and ``pyforge steward preflight receipt post`` posts only a record a green full journal run stands behind.

A receipt posted after the bound is not seen by this run: re-run the failed job once it is posted
(``gh run rerun <run-id> --failed --repo rxm7706/local-recipes``).

Stdlib only: ``GITHUB_EVENT_PATH`` for the pull request, ``git diff --name-only base...head`` (the job checks out with
``fetch-depth: 0``) for its paths, and the REST API with the workflow's token (``statuses: read``) for the statuses.
Exit codes: 0 receipt present, or none needed; 1 no receipt by the bound.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections.abc import Callable, Iterable, Mapping
from pathlib import Path
from typing import Any

# Not a detector (scripts/detectors.py): a step of one CI job that reads a pull request event and the GitHub API, so no
# repo-scope or runtime sweep can run it; the Detectors workflow names it as its own blocking step.
DETECTOR = None

CONTEXT = "pyforge/preflight-full"
DEFAULT_BOUND_S = 600
DEFAULT_INTERVAL_S = 20
DEFAULT_REPOSITORY = "rxm7706/local-recipes"
_API = "https://api.github.com"

Fetch = Callable[[str], list[dict[str, Any]]]


def bound_from(environ: Mapping[str, str]) -> int:
    """``PREFLIGHT_RECEIPT_WAIT`` seconds, else the default; a value that is not a positive integer is the default."""
    raw = environ.get("PREFLIGHT_RECEIPT_WAIT", "").strip()
    try:
        value = int(raw)
    except ValueError:
        return DEFAULT_BOUND_S
    return value if value > 0 else DEFAULT_BOUND_S


#: The receipt's shape (Stories 157.3, 117.49): the journal run, the commit it ran, its lanes, those of them reused from
#: an earlier green full run, the rows its prove-rows lane proved and the hunks that lane did not judge.
RECEIPT_RE = re.compile(
    r"full run [0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12} "
    r"head (?P<head>[0-9a-f]{40}) lanes (?P<lanes>[1-9][0-9]*) reused (?P<reused>[0-9]+) "
    r"proved [0-9]+ unjudged [0-9]+"
)
#: The 2026-11-30 shape, which carries no reused count: accepted beside the new one.
LEGACY_RECEIPT_RE = re.compile(
    r"pr-preflight full run [0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12} "
    r"head (?P<head>[0-9a-f]{40}) lanes [1-9][0-9]* proved [0-9]+ unjudged [0-9]+"
)


def receipt_head(description: str) -> str | None:
    """The head SHA a description names when it has a receipt's shape, else ``None``: either shape, and in the new one
    a reused count no larger than the lane count."""
    legacy = LEGACY_RECEIPT_RE.fullmatch(description)
    if legacy is not None:
        return legacy.group("head")
    match = RECEIPT_RE.fullmatch(description)
    if match is not None and int(match.group("reused")) <= int(match.group("lanes")):
        return match.group("head")
    return None


def _has_receipt(statuses: Iterable[Mapping[str, Any]], head: str, warned: set[str]) -> bool:
    """A success status of the context whose description has the receipt's shape on ``head``; each one that does not
    is quoted once in a ``::warning::`` (its ``repr``, so no text of it can start a workflow command) and never counts."""
    found = False
    for status in statuses:
        if status.get("context") != CONTEXT or status.get("state") != "success":
            continue
        description = str(status.get("description") or "")
        if receipt_head(description) == head:
            found = True
        elif description not in warned:
            warned.add(description)
            print(
                f"::warning::a {CONTEXT} success status on {head[:12]} does not have the receipt's shape "
                f"(full run <run id> head <this head> lanes <n> reused <r> proved <k> unjudged <m>, r no more than n) "
                f"and does not "
                f"count: {description!r}"
            )
    return found


def wait_for_receipt(
    sha: str,
    *,
    fetch: Fetch,
    clock: Callable[[], float] = time.monotonic,
    sleep: Callable[[float], None] = time.sleep,
    bound_s: int = DEFAULT_BOUND_S,
    interval_s: int = DEFAULT_INTERVAL_S,
) -> int:
    deadline = clock() + bound_s
    warned: set[str] = set()
    while True:
        if _has_receipt(fetch(sha), sha, warned):
            print(
                f"preflight-receipt: {CONTEXT} is on {sha[:12]}: a full pr-preflight passed on this commit"
            )
            return 0
        if clock() >= deadline:
            break
        sleep(interval_s)
    print(
        f"::error::no {CONTEXT} receipt on {sha[:12]} within {bound_s} s. Run "
        "`PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` on a clean tree at that commit (the "
        "pre-push hook posts the receipt once the push lands; `pyforge steward preflight receipt post --sha <sha>` "
        "posts a recorded one by hand), then re-run this job: "
        "`gh run rerun <run-id> --failed --repo rxm7706/local-recipes`."
    )
    return 1


def _recipes_only(changed: Iterable[str]) -> bool:
    paths = [p for p in changed if p]
    return bool(paths) and all(p.startswith("recipes/") for p in paths)


def main_with(
    *,
    event: Mapping[str, Any],
    changed: list[str],
    fetch: Fetch,
    clock: Callable[[], float],
    sleep: Callable[[float], None],
    bound_s: int,
) -> int:
    pull_request = event.get("pull_request")
    if not isinstance(pull_request, Mapping):
        print("preflight-receipt: not a pull request; no receipt is required")
        return 0
    if _recipes_only(changed):
        print(
            "preflight-receipt: the diff touches recipes/ only; no receipt is required"
        )
        return 0
    head = str((pull_request.get("head") or {}).get("sha") or "")
    if not head:
        print("::error::preflight-receipt: the pull request event names no head SHA")
        return 1
    return wait_for_receipt(
        head, fetch=fetch, clock=clock, sleep=sleep, bound_s=bound_s
    )


def _changed_paths(base: str, head: str) -> list[str]:
    done = subprocess.run(
        ["git", "diff", "--name-only", f"{base}...{head}"],
        capture_output=True,
        text=True,
        check=False,
    )
    if done.returncode != 0:
        # Fail closed: a diff that cannot be read is not a recipes-only diff, so the receipt is required.
        print(
            f"preflight-receipt: warning: git diff {base[:12]}...{head[:12]} exited {done.returncode}"
        )
        return []
    return [line.strip() for line in done.stdout.splitlines() if line.strip()]


def _api_fetch(repository: str, token: str) -> Fetch:
    def fetch(sha: str) -> list[dict[str, Any]]:
        request = urllib.request.Request(
            f"{_API}/repos/{repository}/commits/{sha}/statuses?per_page=100",
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": f"Bearer {token}",
                "X-GitHub-Api-Version": "2022-11-28",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = json.load(response)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            print(
                f"preflight-receipt: warning: reading the statuses of {sha[:12]} failed: {exc}"
            )
            return []
        return (
            [s for s in payload if isinstance(s, dict)]
            if isinstance(payload, list)
            else []
        )

    return fetch


def main() -> int:
    event_path = os.environ.get("GITHUB_EVENT_PATH", "")
    try:
        event = (
            json.loads(Path(event_path).read_text(encoding="utf-8"))
            if event_path
            else {}
        )
    except (OSError, json.JSONDecodeError) as exc:
        print(
            f"::error::preflight-receipt: cannot read the event payload {event_path!r}: {exc}"
        )
        return 1
    pull_request = event.get("pull_request") if isinstance(event, dict) else None
    changed: list[str] = []
    if isinstance(pull_request, dict):
        base = str((pull_request.get("base") or {}).get("sha") or "")
        head = str((pull_request.get("head") or {}).get("sha") or "")
        if base and head:
            changed = _changed_paths(base, head)
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""
    repository = os.environ.get("GITHUB_REPOSITORY") or DEFAULT_REPOSITORY
    return main_with(
        event=event if isinstance(event, dict) else {},
        changed=changed,
        fetch=_api_fetch(repository, token),
        clock=time.monotonic,
        sleep=time.sleep,
        bound_s=bound_from(os.environ),
    )


if __name__ == "__main__":
    sys.exit(main())
