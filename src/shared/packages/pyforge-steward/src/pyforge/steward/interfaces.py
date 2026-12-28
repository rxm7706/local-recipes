"""The Duty contract (AD-7) — Steward's null-engine precedent, mirroring warden.

A duty is a unit of platform work (`cli.DUTIES` names the registered ones). It is a
``Protocol``, not a base class, so a duty never inherits behaviour it did not
ask for and conformance is checked structurally.

``DutyResult`` carries the outcome. A duty **never** calls ``sys.exit()``: it
returns a result and ``cli.main()`` is the sole owner of the process exit code
(AD-8). That separation is what lets a duty be unit-tested without a subprocess.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import sys
from collections.abc import Iterator, Mapping
from dataclasses import dataclass, field
from typing import Protocol, runtime_checkable


@dataclass(frozen=True)
class DutyResult:
    """What a duty returns. Frozen: a result is evidence, not a scratchpad."""

    ok: bool
    summary: str
    details: dict[str, object] = field(default_factory=dict)


@runtime_checkable
class Duty(Protocol):
    """Structural contract every duty satisfies."""

    name: str

    def run(self, ns: argparse.Namespace) -> DutyResult:
        """Execute the duty. Must not raise SystemExit and must not exit."""
        ...


class NullDuty:
    """The null engine — satisfies :class:`Duty` and does nothing.

    Exists so the protocol is exercised from Story 1.1 rather than first proven
    when a real duty lands, and so `cli` has something to dispatch to before any
    duty module exists.
    """

    def __init__(self, name: str) -> None:
        self.name = name

    def run(self, ns: argparse.Namespace) -> DutyResult:
        return DutyResult(ok=True, summary=f"{self.name}: no verbs yet (Story 1.1)")


def json_requested(ns: argparse.Namespace) -> bool:
    """``--json``, its twin ``--format json``, or ``--format json`` from a formatter list (steward Story 22.9)."""
    return getattr(ns, "json", False) is True or getattr(ns, "format", None) == "json"


def render(ns: argparse.Namespace, text: str, payload: Mapping[str, object]) -> str:
    """``text``, or under JSON the one object of the data it prints."""
    return json.dumps(payload, indent=2, sort_keys=True) if json_requested(ns) else text


def verdict_details(ns: argparse.Namespace) -> dict[str, object]:
    """A failing verdict (findings, a mismatch) prints its JSON object on stdout; its text stays on stderr."""
    return {"summary_stream": "stdout"} if json_requested(ns) else {}


_CONTROL_KEYS = frozenset({"exit_code", "summary_stream"})


def json_result(ns: argparse.Namespace, result: DutyResult, *, verdict: bool = False) -> DutyResult:
    """Under JSON a result's text becomes ``{"ok", "message", **details}``, ``message`` being the text. A failure
    stays text for ``main`` to print as its error line unless it is a ``verdict``, which prints its object on stdout
    with the failing exit code."""
    if not json_requested(ns) or not (result.ok or verdict):
        return result
    details = dict(result.details)
    payload = {key: value for key, value in details.items() if key not in _CONTROL_KEYS}
    payload.update(ok=result.ok, message=result.summary)
    if not result.ok:
        details["summary_stream"] = "stdout"
    return DutyResult(ok=result.ok, summary=json.dumps(payload, indent=2, sort_keys=True, default=str), details=details)


@contextlib.contextmanager
def stdout_to_stderr(active: bool) -> Iterator[None]:
    """While ``active``, what a duty or a child process it starts writes to stdout goes to stderr, so under JSON
    stdout holds the one object ``main`` prints."""
    if not active:
        yield
        return
    sys.stdout.flush()
    saved = os.dup(1)
    os.dup2(2, 1)
    try:
        with contextlib.redirect_stdout(sys.stderr):
            yield
    finally:
        sys.stdout.flush()
        os.dup2(saved, 1)
        os.close(saved)
