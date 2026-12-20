#!/usr/bin/env python3
"""The Detectors job's last step: a pull request's head carries the full preflight's receipt.

steward Story 156.2 (STEWRD-CAP-159, amended 2026-11-29; operator ruling D3). A full ``pr-preflight``
that exits 0 on a clean tree posts the commit status ``pyforge/preflight-full`` (state ``success``) on the exact HEAD it
ran (``pyforge.steward.preflight_receipt``). The ``pre-push`` hook runs that preflight before the push, so the status
can land a little after the pull request's checks start: this step polls the statuses of the pull request's head
commit -- ``pull_request.head.sha``, never the merge ref ``GITHUB_SHA`` -- for a bounded time
(``PREFLIGHT_RECEIPT_WAIT``, default 600 s), passes as soon as a success status from that context carries the
receipt's shape on that head, and exits 1 at the bound. A pull request whose diff touches only ``recipes/`` needs no
receipt and passes at once; so does any run that is not on a pull request.

**The shape (steward Story 157.3, CAP-159).** The description must read ``pr-preflight full run <uuid4> head <the pull
request's head SHA> lanes <1 or more> proved <0 or more> unjudged <0 or more>``. A success status of the context that
does not is quoted in a ``::warning::`` and does not count; the step waits on to its bound. What that proves, plainly:
the shape is no secret, and CI cannot read the local journal the run id names. It stops an agent's hand-made status, a
receipt of the old shape and a description copied from another commit. A person holding a token that can post statuses
can still type a valid one, and so can a ``curl`` or a script that calls the statuses API with a token: those routes
stay instruction-only. The gate targets agents; the session hook's ``preflight-receipt-hand-post`` denial is its other
half, and ``pyforge steward preflight receipt post`` posts only a record a green full journal run stands behind.

**The base (steward Story 71.15, CAP-159, operator ruling (co)).** The context comes from the pull request's base,
``pull_request.base.ref`` in the event GitHub hands the job (never a value the step is given): a pull request into
``main`` is satisfied by ``pyforge/preflight-full`` alone, a run whose diff was read against main; a pull request into
any other branch by ``pyforge/preflight-full:<that branch>`` (a run whose diff was read against it, through
``PYFORGE_PREFLIGHT_BASE``) or by ``pyforge/preflight-full``, which judged the diff against main and so at least as
many lanes. A base-qualified receipt on a pull request into another base, ``main`` included, is quoted in a
``::warning::`` and never counts. An event that names no base is read as ``main``, the strictest.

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
#: The branch a receipt of :data:`CONTEXT` read its diff against; any other base's receipt is ``CONTEXT:<base>``.
MAIN = "main"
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


#: The receipt's one shape (Story 157.3): the journal run, the commit it ran, its lanes, the rows its prove-rows lane
#: proved and the hunks that lane did not judge.
RECEIPT_RE = re.compile(
    r"pr-preflight full run [0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12} "
    r"head (?P<head>[0-9a-f]{40}) lanes [1-9][0-9]* proved [0-9]+ unjudged [0-9]+"
)


def contexts_for(base: str) -> frozenset[str]:
    """The receipt contexts that satisfy a pull request into ``base`` (Story 71.15): :data:`CONTEXT` alone for ``main``;
    for any other branch its own ``CONTEXT:<base>`` or :data:`CONTEXT`, a run against main."""
    return frozenset({CONTEXT}) if base == MAIN else frozenset({CONTEXT, f"{CONTEXT}:{base}"})


def _has_receipt(
    statuses: Iterable[Mapping[str, Any]], head: str, warned: set[str], base: str = MAIN
) -> bool:
    """A success status of a context :func:`contexts_for` takes for ``base`` whose description has the receipt's shape
    on ``head``; each one that does not, and each receipt of another base, is quoted once in a ``::warning::`` (its
    ``repr``, so no text of it can start a workflow command) and never counts."""
    wanted = contexts_for(base)
    found = False
    for status in statuses:
        context = str(status.get("context") or "")
        if status.get("state") != "success":
            continue
        if context not in wanted:
            if context.startswith(f"{CONTEXT}:") and context not in warned:
                warned.add(context)
                print(
                    f"::warning::a {context!r} receipt is on {head[:12]}, but this pull request targets {base!r}, "
                    f"which takes only {' or '.join(sorted(wanted))}: it does not count"
                )
            continue
        description = str(status.get("description") or "")
        match = RECEIPT_RE.fullmatch(description)
        if match is not None and match.group("head") == head:
            found = True
        elif description not in warned:
            warned.add(description)
            print(
                f"::warning::a {CONTEXT} success status on {head[:12]} does not have the receipt's shape "
                f"(pr-preflight full run <run id> head <this head> lanes <n> proved <k> unjudged <m>) and does not "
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
    base: str = MAIN,
) -> int:
    deadline = clock() + bound_s
    warned: set[str] = set()
    wanted = " or ".join(sorted(contexts_for(base)))
    while True:
        if _has_receipt(fetch(sha), sha, warned, base):
            print(
                f"preflight-receipt: {wanted} is on {sha[:12]}: a full pr-preflight passed on this commit "
                f"for a pull request into {base}"
            )
            return 0
        if clock() >= deadline:
            break
        sleep(interval_s)
    variable = "" if base == MAIN else f"PYFORGE_PREFLIGHT_BASE={base} "
    print(
        f"::error::no {wanted} receipt on {sha[:12]} within {bound_s} s. Run "
        f"`{variable}PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` on a clean tree at that "
        "commit (the pre-push hook posts the receipt once the push lands; `pyforge steward preflight receipt post "
        "--sha <sha>` posts a recorded one by hand), then re-run this job: "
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
    base = str((pull_request.get("base") or {}).get("ref") or "") or MAIN
    return wait_for_receipt(
        head, fetch=fetch, clock=clock, sleep=sleep, bound_s=bound_s, base=base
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
