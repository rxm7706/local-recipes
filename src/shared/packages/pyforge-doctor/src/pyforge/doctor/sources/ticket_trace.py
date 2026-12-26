"""Doctor Stories 83.11 and 84.3 (DOCTOR-CAP-105, DOCTOR-CAP-107): every coverage gap v7's ticket tree script
reports, for each initiative, as a FAIL.

v7 ships ``tickets.py trace``, which reports for one initiative the requirement ids no epic covers, the covers that name
nothing, and the plans that do not name what their ticket covers, and ``tickets.py status``, which reports three flags
of the tree's build order (``unpinned_after``, ``undeclared_after``, ``order_conflict``; doctor Story 83.2 left them
unread and gave them here). Doctor keeps no coverage rule of its own: the script decides what a gap is. This source runs
**Doctor's own checkout copy** of the script (``store.checkout_tickets_script``), never the judged tree's (Charter §5),
as ``<python> tickets.py --project-root <target> trace|status <initiative folder>``, once per command for each
initiative the store adapter lists (the nine), each through ``cli_bridge.run_argv`` (AD-5, AD-12), and relays the
reports.

Two readings of the reports are this plan's, not the operator's words (the rehearsals of 2026-12-07 make both
necessary):

* **Undeclared.** A report that declares a different number of ids than the store adapter reads requirement lines on
  the initiative ticket is ``ticket-trace-undeclared``, a WARN and never the OK row, whatever the report's ``clean``
  reads.
* **Joined.** The reports are read together: a cover the script calls dangling (an id its own container does not
  declare) is a cover of that id wherever any initiative declares it, at the initiative or at an epic, and drops the
  id from the uncovered ids there; it stays ``dangling`` only when no initiative declares it. Each WARN's evidence
  carries the script's own count beside the joined one.

For each initiative: one FAIL ``ticket-trace-<class>`` for each class of gap that is not empty (``_CLASSES``), its
message led by the initiative and the count, its evidence the first 20 gaps; one FAIL ``ticket-trace-undeclared`` when
the report is not the ticket's; and the ``ticket-trace`` OK row only when it has no gap and its declared count agrees.
Nothing is baselined or exempted (Story 84.3 retired the baseline Story 83.11 kept, ``data/ticket-trace-baseline.json``,
and ``ticket-trace-new-gap`` with it). A plan the script marks ``legacy_done`` is clean by the script's own rule. A
script that is not in Doctor's checkout, a run that exits other than 0, and output that is not a report are
``ticket-trace-unavailable`` with ``unevaluable: true`` (AD-15), for the initiative whose run it was; a store the
adapter cannot read is ``ticket-trace-unevaluable``; each is a WARN, and a FAIL with ``unevaluable_fails``
(``--fail-unevaluable``, the blocking Detectors step's option).

Read-only (NFR-1): the script's two commands write nothing. A gate since doctor Story 84.3 (ruling (au) of 2026-12-07,
DOCTOR-CAP-107, DOCTOR-REQ-40): a row of ``detectors-ci`` and a blocking step of the Detectors job. Not in ``doctor
check``'s default set (NFR-4) or ``monitor --fleet``'s axes, and Doctor's exit domain stays ``{0, 2, 130}`` (AD-2): a
FAIL exits 2.
"""

from __future__ import annotations

import json
import sys
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from pyforge.core.errors import PyforgeError

from .. import cli_bridge
from ..cli_bridge import CliBridgeError
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from . import degrade_on_exception, fail_unevaluable, store

__all__ = ("gather",)

#: The script's two commands this source runs, and the option naming the judged tree.
_TRACE = "trace"
_STATUS = "status"
_OPT_ROOT = "--project-root"
#: Seconds one run of the script may take.
_TIMEOUT = 120.0
#: Gaps kept in a WARN's evidence, and named in its message.
_EVIDENCE_MAX = 20
_MESSAGE_MAX = 3
_CHECK_OK = "ticket-trace"
_CHECK_UNDECLARED = "ticket-trace-undeclared"
_CHECK_UNAVAILABLE = "ticket-trace-unavailable"

#: Each class of gap, in the order its findings are written: (class, check code, what one gap of it is). The first
#: nine are ``trace``'s lists, the last three ``status``'s flags.
_CLASSES = (
    ("uncovered", "ticket-trace-uncovered", "requirement ids of the initiative no epic covers"),
    ("epic-uncovered", "ticket-trace-epic-uncovered", "requirement ids of an epic no entry covers"),
    ("dangling", "ticket-trace-dangling", "covers of an id no initiative declares"),
    ("covers-drift", "ticket-trace-covers-drift", "tickets whose covers differ between their table and their file"),
    ("dangling-invariant", "ticket-trace-dangling-invariant", "invariants a ticket claims that nothing above governs"),
    ("unmapped-okr", "ticket-trace-unmapped-okr", "OKRs no ticket maps"),
    ("missing-context", "ticket-trace-missing-context", "context paths a ticket names that are not there"),
    ("plan-missing-id", "ticket-trace-plan-missing-id", "ids a plan does not name though its ticket covers them"),
    ("plan-missing-context", "ticket-trace-plan-missing-context", "context paths a plan does not carry"),
    ("unpinned-after", "ticket-trace-unpinned-after", "epic waits no entry of the epic pins"),
    ("undeclared-after", "ticket-trace-undeclared-after", "entry waits into an epic its own epic does not declare"),
    ("order-conflict", "ticket-trace-order-conflict", "epic waits on an epic later in build order"),
)
_CLASS_NAMES = frozenset(name for name, _check, _noun in _CLASSES)


class _Unreadable(PyforgeError, Exception):
    """One report could not be read as the script's; the message is the cause."""


@dataclass(frozen=True)
class _Parsed:
    """One initiative's two reports, read before the reports are read together."""

    declared: int
    declared_anywhere: frozenset[str]
    #: (at the initiative, the container's folder, the id) for each uncovered id.
    uncovered: tuple[tuple[bool, str, str], ...]
    #: (the ref, the id) for each dangling cover.
    dangling: tuple[tuple[str, str], ...]
    other: Mapping[str, tuple[str, ...]]


@dataclass(frozen=True)
class _Trace:
    """One initiative's gaps after the reports are read together, or the cause it could not be read."""

    initiative: str
    project: str
    declared: int = 0
    requirement_lines: int = 0
    gaps: Mapping[str, tuple[str, ...]] | None = None
    script_counts: Mapping[str, int] | None = None
    unavailable: str | None = None


def gather(target: Path, *, unevaluable_fails: bool = False) -> tuple[Finding, ...]:
    """Every gap ``tickets.py trace`` and ``status`` report for each initiative of ``target``, as FAILs.

    With ``unevaluable_fails`` (``--fail-unevaluable``, which the blocking Detectors step passes; doctor Story 84.3) each
    WARN that says the reports could not be read (``ticket-trace-unavailable``, ``ticket-trace-unevaluable`` and the
    outer net's WARN) is one FAIL of the same check, so a script that gives no report cannot pass the step."""
    findings = degrade_on_exception(Source.TICKET_TRACE, _CHECK_UNAVAILABLE, lambda: _gather(Path(target)))
    return fail_unevaluable(findings) if unevaluable_fails else findings


def _gather(target: Path) -> tuple[Finding, ...]:
    try:
        traces = _read(target)
    except store.StoreUnavailable as exc:
        return (store.unevaluable(Source.TICKET_TRACE, str(exc)),)
    except FileNotFoundError as exc:
        return (_unavailable(None, f"the ticket tree script is not in Doctor's checkout ({exc})"),)
    findings: list[Finding] = []
    for trace in traces:
        findings.extend(_findings(trace))
    return tuple(findings)


# -- running the script ------------------------------------------------------------------------------------------


def _read(target: Path) -> tuple[_Trace, ...]:
    """Run the script's two commands on each initiative and read the reports together."""
    root = target.resolve()
    names = store.initiatives(root)
    if not names:
        raise store.StoreUnavailable(f"the planning store under {root} holds no initiative")
    script = store.checkout_tickets_script()
    folders = {name: store.initiative_folder(root, name) for name in names}
    jobs = [(name, command) for name in names for command in (_TRACE, _STATUS)]
    # One at a time: the script holds its store's lock for its whole run and gives up on it after 30 seconds, so runs
    # started together only wait on one another, and a slow machine starves one of them.
    outputs = {(name, command): _run(script, root, folders[name], command) for name, command in jobs}

    parsed: dict[str, _Parsed | str] = {}
    lines: dict[str, int] = {}
    for name in names:
        trace, status = outputs[(name, _TRACE)], outputs[(name, _STATUS)]
        if isinstance(trace, str) or isinstance(status, str):
            parsed[name] = trace if isinstance(trace, str) else str(status)
            continue
        try:
            parsed[name] = _parse(trace, status)
            lines[name] = len(store.initiative_ticket(root, name).requirements)
        except (_Unreadable, store.StoreUnavailable) as exc:
            parsed[name] = str(exc)

    readable = [each for each in parsed.values() if isinstance(each, _Parsed)]
    declared_anywhere = frozenset().union(*(each.declared_anywhere for each in readable))
    covered = frozenset(id_ for each in readable for _ref, id_ in each.dangling if id_ in declared_anywhere)
    out: list[_Trace] = []
    for name in names:
        project = store.project_slug(name)
        each = parsed[name]
        if isinstance(each, str):
            out.append(_Trace(initiative=name, project=project, unavailable=each))
            continue
        uncovered = [(top, folder, id_) for top, folder, id_ in each.uncovered if id_ not in covered]
        found: dict[str, tuple[str, ...]] = {
            "uncovered": tuple(id_ for top, _folder, id_ in uncovered if top),
            "epic-uncovered": tuple(f"{folder} {id_}" for top, folder, id_ in uncovered if not top),
            "dangling": tuple(f"{ref} {id_}" for ref, id_ in each.dangling if id_ not in declared_anywhere),
            **each.other,
        }
        counts = {
            "uncovered": sum(1 for top, _folder, _id in each.uncovered if top),
            "epic-uncovered": sum(1 for top, _folder, _id in each.uncovered if not top),
            "dangling": len(each.dangling),
            **{key: len(items) for key, items in each.other.items()},
        }
        out.append(
            _Trace(
                initiative=name,
                project=project,
                declared=each.declared,
                requirement_lines=lines[name],
                gaps=found,
                script_counts=counts,
            )
        )
    return tuple(out)


def _run(script: Path, root: Path, folder: Path, command: str) -> dict[str, Any] | str:
    """One run of the script, as its report, or the cause it gave none."""
    argv = [sys.executable, str(script), _OPT_ROOT, str(root), command, str(folder)]
    where = f"{script.name} {command} {folder.name}"
    try:
        returncode, stdout, stderr = cli_bridge.run_argv(argv, cwd=script.parent, timeout=_TIMEOUT)
    except CliBridgeError as exc:
        return f"{where} could not run: {exc}"
    except UnicodeDecodeError as exc:
        return f"{where} printed output that is not UTF-8: {exc}"
    if returncode != 0:
        return f"{where} exited {returncode}: {_error_text(stderr) or _first_line(stdout)}"
    try:
        report = json.loads(stdout)
    except json.JSONDecodeError:
        return f"{where} exited 0 and printed no JSON report: {_first_line(stdout)}"
    if not isinstance(report, dict):
        return f"{where} printed JSON that is not a report object"
    return report


def _error_text(stderr: str) -> str:
    """The script's ``error`` text: the last line of standard error that is a JSON object with one, else its last
    line."""
    lines = stderr.strip().splitlines()
    for line in reversed(lines):
        try:
            payload = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(payload, dict) and isinstance(payload.get("error"), str):
            return str(payload["error"])
    return lines[-1] if lines else ""


def _first_line(text: str) -> str:
    lines = text.strip().splitlines()
    return lines[0][:200] if lines else "no output"


# -- reading the reports -----------------------------------------------------------------------------------------


def _strings(container: Mapping[str, Any], key: str, where: str, *, required: bool = True) -> list[str]:
    if key not in container and not required:
        return []
    value = container.get(key)
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise _Unreadable(f"{where}: `{key}` is not a list of ids")
    return value


def _rows(container: Mapping[str, Any], key: str, where: str, *, required: bool = True) -> list[Mapping[str, Any]]:
    if key not in container and not required:
        return []
    value = container.get(key)
    if not isinstance(value, list) or not all(isinstance(item, dict) for item in value):
        raise _Unreadable(f"{where}: `{key}` is not a list of objects")
    return value


def _field(row: Mapping[str, Any], key: str) -> str:
    value = row.get(key)
    return "?" if value is None else str(value)


def _listed(row: Mapping[str, Any], key: str, where: str) -> list[str]:
    value = row.get(key, [])
    if not isinstance(value, list):
        raise _Unreadable(f"{where}: a row's `{key}` is not a list")
    return [str(item) for item in value]


def _parse(trace: Mapping[str, Any], status: Mapping[str, Any]) -> _Parsed:
    """Both reports of one initiative, by class; ``_Unreadable`` when either is not shaped as the script writes it."""
    top_folder = _field(trace, "folder")
    epics = _rows(trace, "epics", f"{top_folder} trace", required=False)
    declared = _strings(trace, "declared_ids", f"{top_folder} trace")
    declared_anywhere: set[str] = set(declared)
    uncovered: list[tuple[bool, str, str]] = []
    dangling: list[tuple[str, str]] = []
    other: dict[str, list[str]] = {name: [] for name in _CLASS_NAMES - {"uncovered", "epic-uncovered", "dangling"}}

    for top, container in ((True, trace), *((False, epic) for epic in epics)):
        folder = _field(container, "folder")
        where = f"{folder} trace"
        if not top:
            declared_anywhere.update(_strings(container, "declared_ids", where))
        uncovered.extend((top, folder, id_) for id_ in _strings(container, "uncovered_ids", where))
        for row in _rows(container, "dangling_covers", where):
            dangling.extend((_field(row, "ref"), id_) for id_ in _listed(row, "missing", where))
        other["covers-drift"].extend(_field(row, "ref") for row in _rows(container, "covers_drift", where))
        for row in _rows(container, "dangling_invariants", where, required=False):
            other["dangling-invariant"].extend(f"{_field(row, 'ref')} {inv}" for inv in _listed(row, "missing", where))
        other["unmapped-okr"].extend(f"{folder} {okr}" for okr in _strings(container, "unmapped_okrs", where))
        for row in _rows(container, "missing_context", where, required=False):
            other["missing-context"].extend(f"{_field(row, 'ref')} {path}" for path in _listed(row, "missing", where))
        for row in _rows(container, "plan_coverage", where, required=False):
            if row.get("legacy_done"):
                continue
            ref = _field(row, "ref")
            other["plan-missing-id"].extend(f"{ref} {id_}" for id_ in _listed(row, "missing_ids", where))
            other["plan-missing-context"].extend(f"{ref} {path}" for path in _listed(row, "missing_context", where))

    where = f"{top_folder} status"
    other["unpinned-after"] = [
        f"{_field(row, 'epic')} {_field(row, 'after')}" for row in _rows(status, "unpinned_after", where)
    ]
    other["undeclared-after"] = [
        f"{_field(row, 'ref')} {_field(row, 'names')}" for row in _rows(status, "undeclared_after", where)
    ]
    other["order-conflict"] = [
        f"{_field(row, 'epic')} {_field(row, 'after')}" for row in _rows(status, "order_conflict", where)
    ]
    return _Parsed(
        declared=len(declared),
        declared_anywhere=frozenset(declared_anywhere),
        uncovered=tuple(uncovered),
        dangling=tuple(dangling),
        other={name: tuple(items) for name, items in other.items()},
    )


# -- the findings ------------------------------------------------------------------------------------------------


def _findings(trace: _Trace) -> list[Finding]:
    """One initiative's findings: its unavailable WARN, else its undeclared FAIL, one FAIL per class with a gap, and the
    OK row only when there is none of these."""
    if trace.unavailable is not None or trace.gaps is None or trace.script_counts is None:
        return [_unavailable(trace.project, trace.unavailable or "no report")]
    out: list[Finding] = []
    if trace.declared != trace.requirement_lines:
        out.append(
            Finding(
                source=Source.TICKET_TRACE,
                check=_CHECK_UNDECLARED,
                status=DoctorStatus.FAIL,
                message=(
                    f"{trace.project}: the trace declares {trace.declared} ids and the initiative ticket holds "
                    f"{trace.requirement_lines} requirement lines, so its report is not the ticket's, whatever its "
                    "`clean` reads"
                ),
                evidence={
                    "initiative": trace.project,
                    "declared": trace.declared,
                    "requirement_lines": trace.requirement_lines,
                },
            )
        )
    for name, check, noun in _CLASSES:
        items = trace.gaps.get(name, ())
        if not items:
            continue
        count = len(items)
        out.append(
            Finding(
                source=Source.TICKET_TRACE,
                check=check,
                status=DoctorStatus.FAIL,
                message=(
                    f"{trace.project}: {count} {noun} (the script's own count {trace.script_counts.get(name, 0)}), "
                    f"first {_first(items)}"
                ),
                evidence={
                    "initiative": trace.project,
                    "class": name,
                    "count": count,
                    "script_count": trace.script_counts.get(name, 0),
                    "gaps": list(items[:_EVIDENCE_MAX]),
                },
            )
        )
    if not out:
        out.append(
            Finding(
                source=Source.TICKET_TRACE,
                check=_CHECK_OK,
                status=DoctorStatus.OK,
                message=(
                    f"{trace.project}: {trace.declared} requirement ids declared, as many as the ticket's lines; the "
                    "trace and the tree's order report no gap"
                ),
                evidence={"initiative": trace.project, "declared": trace.declared},
            )
        )
    return out


def _first(items: Sequence[str]) -> str:
    shown = ", ".join(items[:_MESSAGE_MAX])
    return shown + (", ..." if len(items) > _MESSAGE_MAX else "")


def _unavailable(project: str | None, cause: str) -> Finding:
    lead = f"{project}: " if project else ""
    return Finding(
        source=Source.TICKET_TRACE,
        check=_CHECK_UNAVAILABLE,
        status=DoctorStatus.WARN,
        message=f"{lead}the ticket trace could not be read: {cause}",
        evidence={"initiative": project, "cause": cause, UNEVALUABLE_EVIDENCE_KEY: True},
    )
