"""Stories 74.1 and 75.1 (spec-pyforge-doctor CAP-101 / FR-34): whether herald's outputs are current.

Herald builds its decks, posters and docs pages, refreshes them, and ships the check that judges them,
``scripts/deck_currency.py`` (``spec-pyforge-herald:CAP-66``). Doctor holds the verdict (Charter §5: the hand that
builds is never the gate that judges): this source runs **Doctor's own checkout copy** of that script through
:func:`.locate_checkout_script` with ``--json --root <target>``, so the judged tree supplies data and never code (the
trust model of ``docs_currency``'s generated-page check, Story 40.2), and relays what the script reports. The script
decides what drift is; this module keeps no copy of herald's drift rules, deck roster or fact list, imports no
``pyforge.herald`` module, and never reads the volatile counts the report carries beside its verdict.

* Exit 0 with a JSON report whose ``verdict`` is ``current`` is one ``deck-currency`` OK row naming the script and the
  root.
* Exit 0 with the verdict ``drifted`` is one ``deck-currency-drift`` WARN per drifted deck (Story 75.1, the operator's
  ruling of 2026-11-29: "One per drifted deck"): the report's findings grouped by their ``deck``, decks in the order
  the report lists them. Each message leads with the deck, then its number of findings and its first finding by
  surface, line and rule (``fleet-picture`` prints the first 110 characters, so the deck name comes first); its
  evidence carries the script, the root, the deck, its count and its first 20 findings, unfiltered. A finding with no
  readable ``deck`` (the script always names one) is grouped under ``?``.
* Anything else is one ``deck-currency-unavailable`` WARN with ``evidence["unevaluable"] is True`` and no OK row
  (AD-15): the script absent from Doctor's checkout, a launch failure or a timeout, exit 2 (the script's "cannot
  run"), any other exit, a Python traceback, and an exit 0 whose standard output is not a JSON object with a verdict
  of ``current`` or ``drifted``. A traceback is read from standard error, where an uncaught exception prints it, and
  from standard output only when that output is not the report: a deck line quoted in a finding's ``detail`` can
  therefore never pass for a crash.

Every finding is the OK row or a WARN (AD-2); the source is advisory and never a pull-request gate. Read-only
(NFR-1): it runs one script and writes nothing; the one subprocess is ``cli_bridge.run_argv`` (AD-5, AD-12), reached
through the module so tests replace it there. Not in ``doctor check``'s default set (NFR-4), ``monitor --fleet``'s
axes or ``detectors-ci``. The option names and the report's key names are module constants: the contract herald
Story 67.4 built, read once here.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

from pyforge.core.errors import PyforgeError

from .. import cli_bridge
from ..cli_bridge import CliBridgeError
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from . import degrade_on_exception, locate_checkout_script

__all__ = ("gather",)

#: herald's check script (``spec-pyforge-herald:CAP-66``), always resolved from Doctor's own checkout.
_SCRIPT = "deck_currency.py"
_OPT_JSON = "--json"
_OPT_ROOT = "--root"

#: The report's key names and verdicts (``scripts/deck_currency.py``'s JSON contract, additive changes only).
_KEY_VERDICT = "verdict"
_KEY_FINDINGS = "findings"
_KEY_DECK = "deck"
_KEY_SURFACE = "surface"
_KEY_LINE = "line"
_KEY_RULE = "rule"
_VERDICT_CURRENT = "current"
_VERDICT_DRIFTED = "drifted"
#: The script's "cannot run" exit.
_EXIT_CANNOT_RUN = 2

#: Seconds the script may run; ``fleet-picture``'s probe allows 150, above this.
_CHECK_TIMEOUT = 120.0
#: Findings kept in each drift WARN's evidence (one deck's findings).
_EVIDENCE_FINDINGS_MAX = 20
#: The group of a finding whose ``deck`` is missing or not a non-empty string.
_NO_DECK = "?"
_OUTPUT_TAIL = 2000
_TRACEBACK = "Traceback (most recent call last)"

_CHECK_OK = "deck-currency"
_CHECK_DRIFT = "deck-currency-drift"
_CHECK_UNAVAILABLE = "deck-currency-unavailable"


class _Unavailable(PyforgeError, Exception):
    """The script could not give a verdict; the message is the finding's cause."""

    def __init__(self, cause: str, **evidence: Any) -> None:
        super().__init__(cause)
        self.evidence = evidence


def gather(target: Path) -> tuple[Finding, ...]:
    """Run Doctor's checkout copy of herald's currency check against ``target`` and relay its verdict."""
    return degrade_on_exception(
        Source.DECK_CURRENCY,
        _CHECK_UNAVAILABLE,
        lambda: _gather(target),
    )


def _gather(target: Path) -> tuple[Finding, ...]:
    root = str(target.resolve())
    try:
        script, report = _run(target)
    except _Unavailable as exc:
        return _unavailable(str(exc), root=root, **exc.evidence)

    verdict = report[_KEY_VERDICT]
    if verdict == _VERDICT_CURRENT:
        return (
            Finding(
                source=Source.DECK_CURRENCY,
                check=_CHECK_OK,
                status=DoctorStatus.OK,
                message=f"herald's outputs are current: {_SCRIPT} --root {root} reads verdict {_VERDICT_CURRENT}",
                evidence={"script": str(script), "root": root, "verdict": verdict},
            ),
        )

    return tuple(
        _drift(script, root, verdict, deck, findings) for deck, findings in _by_deck(report[_KEY_FINDINGS]).items()
    )


def _by_deck(findings: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    """The report's findings grouped by their ``deck``, each deck where it first appears (the script sorts by deck)."""
    groups: dict[str, list[dict[str, Any]]] = {}
    for finding in findings:
        deck = finding.get(_KEY_DECK)
        groups.setdefault(deck if isinstance(deck, str) and deck else _NO_DECK, []).append(finding)
    return groups


def _drift(script: Path, root: str, verdict: str, deck: str, findings: list[dict[str, Any]]) -> Finding:
    """One deck's ``deck-currency-drift`` WARN: the deck first, then its count and its first finding."""
    count = len(findings)
    noun = "finding" if count == 1 else "findings"
    return Finding(
        source=Source.DECK_CURRENCY,
        check=_CHECK_DRIFT,
        status=DoctorStatus.WARN,
        message=(
            f"{deck}: {count} currency {noun}, first {_describe(findings[0])} "
            f"(herald's outputs no longer match the tree; {_SCRIPT} --root {root})"
        ),
        evidence={
            "script": str(script),
            "root": root,
            "verdict": verdict,
            "deck": deck,
            "finding_count": count,
            "findings": findings[:_EVIDENCE_FINDINGS_MAX],
        },
    )


def _run(target: Path) -> tuple[Path, dict[str, Any]]:
    """Run Doctor's checkout copy of the script with ``--json --root <target>``.

    Returns the script's path and its report, or raises ``_Unavailable``. The script is resolved from Doctor's own
    checkout and runs from that checkout's root; ``target`` is only ever the ``--root`` value (Story 40.2's trust
    model, pinned by ``tests/meta/test_docs_currency_generator_trust.py``).
    """
    try:
        script = locate_checkout_script(_SCRIPT)
    except FileNotFoundError as exc:
        raise _Unavailable(f"{_SCRIPT} is not in Doctor's checkout ({exc})") from exc
    checkout = str(script)
    try:
        returncode, stdout, stderr = cli_bridge.run_argv(
            [sys.executable, str(script), _OPT_JSON, _OPT_ROOT, str(target.resolve())],
            cwd=script.parent.parent,
            timeout=_CHECK_TIMEOUT,
        )
    except CliBridgeError as exc:
        text = str(exc)
        if "timed out" in text:
            raise _Unavailable(f"{_SCRIPT} timed out after {_CHECK_TIMEOUT:g} s", script=checkout, error=text) from exc
        raise _Unavailable(f"{_SCRIPT} could not be launched", script=checkout, error=text) from exc
    except UnicodeDecodeError as exc:
        raise _Unavailable(f"{_SCRIPT} printed output that is not UTF-8", script=checkout, error=str(exc)) from exc

    output = stdout + stderr
    tail = {"script": checkout, "exit": returncode, "output": output[-_OUTPUT_TAIL:]}
    if _TRACEBACK in stderr:
        raise _Unavailable(f"{_SCRIPT} crashed (exit {returncode}, a Python traceback)", **tail)
    if returncode == _EXIT_CANNOT_RUN:
        raise _Unavailable(f"{_SCRIPT} cannot run (exit {returncode}): {_first_line(stderr)}", **tail)
    if returncode != 0:
        if _TRACEBACK in stdout:
            raise _Unavailable(f"{_SCRIPT} crashed (exit {returncode}, a Python traceback)", **tail)
        raise _Unavailable(f"{_SCRIPT} exited {returncode}, not 0 or {_EXIT_CANNOT_RUN}", **tail)
    return script, _read_report(stdout, tail)


def _read_report(stdout: str, tail: dict[str, Any]) -> dict[str, Any]:
    """The report on an exit 0, or ``_Unavailable`` when the output is not one this source can read."""
    try:
        report = json.loads(stdout)
    except json.JSONDecodeError as exc:
        crashed = _TRACEBACK in stdout
        cause = "crashed (exit 0, a Python traceback)" if crashed else "exited 0 but printed no JSON report"
        raise _Unavailable(f"{_SCRIPT} {cause}", **tail) from exc
    if not isinstance(report, dict):
        raise _Unavailable(f"{_SCRIPT} printed JSON that is not a report object", **tail)
    verdict = report.get(_KEY_VERDICT)
    if verdict not in (_VERDICT_CURRENT, _VERDICT_DRIFTED):
        raise _Unavailable(
            f"{_SCRIPT} reported verdict {verdict!r}, not {_VERDICT_CURRENT!r} or {_VERDICT_DRIFTED!r}", **tail
        )
    if verdict == _VERDICT_DRIFTED:
        findings = report.get(_KEY_FINDINGS)
        if not isinstance(findings, list) or not findings or not all(isinstance(f, dict) for f in findings):
            raise _Unavailable(f"{_SCRIPT} reported {_VERDICT_DRIFTED!r} with no readable findings list", **tail)
    return report


def _describe(finding: dict[str, Any]) -> str:
    """``<surface>:<line> (<rule>)``, the way the script's own text output names a finding after its deck."""
    where = f"{finding.get(_KEY_SURFACE, '?')}:{finding.get(_KEY_LINE, '?')}"
    rule = finding.get(_KEY_RULE)
    return f"{where} ({rule})" if rule else where


def _first_line(text: str) -> str:
    lines = text.strip().splitlines()
    return lines[0] if lines else "no message"


def _unavailable(cause: str, **evidence: Any) -> tuple[Finding, ...]:
    return (
        Finding(
            source=Source.DECK_CURRENCY,
            check=_CHECK_UNAVAILABLE,
            status=DoctorStatus.WARN,
            message=f"deck currency could not be judged: {cause}",
            evidence={"cause": cause, **evidence, UNEVALUABLE_EVIDENCE_KEY: True},
        ),
    )
