"""Doctor Stories 83.11, 84.4 and 87.1 (DOCTOR-CAP-106, DOCTOR-CAP-107, DOCTOR-CAP-114): BMAD's specification
linter, relayed for each initiative as one finding with every finding counted, and a FAIL when there is any.

BMAD v7 shipped ``spec_lint.py``, an advisory linter of EARS patterns and ASD-STE100 prose in specifications and
tickets, up to v7.2.1; v7.3.0 ships none. This source runs **the copy Doctor's own package carries**
(``store.packaged_spec_lint_script``, ``pyforge/doctor/bmad_spec_lint/``: v7.2.1's, byte for byte), never the BMAD
install's and never the judged tree's (Charter §5), through ``cli_bridge.run_argv`` (AD-5, AD-12), once for each initiative
the store adapter lists (the nine), over the ticket files ``store.lint_tickets`` hands: the initiative ticket and every
epic and story ticket under it. It never passes ``--fail-on-findings``. The linter itself skips a file whose status,
or whose plan's, is ``done`` or ``dropped``, and lists it under ``files_skipped``; that skip is the linter's rule. It
reads no result file, so for a story, spike or bug whose status sits in one (BMAD v7.3.0's build writes it in a plan's
place) Doctor applies the same rule (doctor Story 88.2, DOCTOR-CAP-115): a ticket whose result file reads ``done`` or
``dropped`` is not handed to the linter and is listed under ``files_skipped`` beside the linter's own. Doctor filters no
other ticket by status. It passes no plan, no result file, no file under ``archive-v6/``, no deferred-work ledger, no
research and no companion folder. Which files it passes is this plan's reading, not the operator's words; what ruling
(am) asks beyond the linter's reach is the operator's open question.

For each initiative: one FAIL ``spec-lint-findings`` whose message leads with the initiative, the total and the count by
rule, with the count by file and the first 20 findings in its evidence; an initiative with none is one ``spec-lint``
OK row. Doctor adds no rule and drops no finding of a file it passes, and the FAIL is Doctor's finding: the source
still never passes the linter ``--fail-on-findings``, so the linter's own exit code is not the gate. A linter that is not
in Doctor's package, a run that exits other than 0 and output that is not a report are ``spec-lint-unavailable`` with
``unevaluable: true`` (AD-15), and an initiative the store adapter cannot list is ``spec-lint-unevaluable``; each is a
WARN, and a FAIL with ``unevaluable_fails`` (``--fail-unevaluable``, the blocking Detectors step's option).

Read-only (NFR-1). A gate since doctor Story 84.4 (ruling (au) of 2026-12-07, DOCTOR-CAP-107, DOCTOR-REQ-40): a row of
``detectors-ci`` and a blocking step of the Detectors job, nothing exempted or baselined. Not in ``doctor check``'s
default set (NFR-4) or ``monitor --fleet``'s axes, and Doctor's exit domain stays ``{0, 2, 130}`` (AD-2): a FAIL exits 2.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from .. import cli_bridge
from ..cli_bridge import CliBridgeError
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from . import degrade_on_exception, fail_unevaluable, store

__all__ = ("gather",)

#: Seconds one run of the linter may take.
_TIMEOUT = 120.0
#: Findings kept in a WARN's evidence.
_EVIDENCE_MAX = 20
#: The report's keys (``spec_lint.py``'s JSON).
_KEY_FINDINGS = "findings"
_KEY_CHECKED = "files_checked"
_KEY_SKIPPED = "files_skipped"
_KEY_FILE = "file"
_KEY_RULE = "rule"

_CHECK_OK = "spec-lint"
_CHECK_FINDINGS = "spec-lint-findings"
_CHECK_UNAVAILABLE = "spec-lint-unavailable"


def gather(target: Path, *, unevaluable_fails: bool = False) -> tuple[Finding, ...]:
    """Run the linter Doctor's package carries over each initiative's ticket files and relay its findings: one FAIL
    for each initiative with a finding, one OK row for each without.

    With ``unevaluable_fails`` (``--fail-unevaluable``, which the blocking Detectors step passes; doctor Story 84.4) each
    WARN that says the linter could not be read (``spec-lint-unavailable``, ``spec-lint-unevaluable`` and the outer net's
    WARN) is one FAIL of the same check, so a linter that gives no report cannot pass the step."""
    findings = degrade_on_exception(Source.SPEC_LINT, _CHECK_UNAVAILABLE, lambda: _gather(Path(target)))
    return fail_unevaluable(findings) if unevaluable_fails else findings


def _argv(script: Path, files: tuple[Path, ...]) -> list[str]:
    """The command the source runs for one initiative: the linter over its ticket files, never with
    ``--fail-on-findings``."""
    return [sys.executable, str(script), *(str(path) for path in files)]


def _gather(target: Path) -> tuple[Finding, ...]:
    root = target.resolve()
    try:
        names = store.initiatives(root)
        if not names:
            raise store.StoreUnavailable(f"the planning store under {root} holds no initiative")
    except store.StoreUnavailable as exc:
        return (store.unevaluable(Source.SPEC_LINT, str(exc)),)
    try:
        script = store.packaged_spec_lint_script()
    except FileNotFoundError as exc:
        return (_unavailable(None, f"the linter is not in Doctor's package ({exc})"),)

    findings: list[Finding] = []
    for name in names:
        project = store.project_slug(name)
        try:
            rows = store.ticket_rows(root, name)
            files = store.lint_tickets(root, name, rows=rows)
        except store.StoreUnavailable as exc:
            findings.append(store.unevaluable(Source.SPEC_LINT, f"{project}: {exc}"))
            continue
        finished = store.finished_by_result(rows)
        handed = tuple(path for path in files if path not in finished)
        left_out = [_relative(str(path), root) for path in files if path in finished]
        if not handed:
            findings.append(_ok(project, 0, left_out))
            continue
        report = _run(script, handed)
        if isinstance(report, str):
            findings.append(_unavailable(project, report))
        else:
            findings.append(_relay(project, root, report, left_out))
    return tuple(findings)


def _run(script: Path, files: tuple[Path, ...]) -> dict[str, Any] | str:
    """One run of the linter over one initiative's files, as its report, or the cause it gave none."""
    try:
        returncode, stdout, stderr = cli_bridge.run_argv(_argv(script, files), cwd=script.parent, timeout=_TIMEOUT)
    except CliBridgeError as exc:
        return f"{script.name} could not run: {exc}"
    except UnicodeDecodeError as exc:
        return f"{script.name} printed output that is not UTF-8: {exc}"
    if returncode != 0:
        return f"{script.name} exited {returncode}: {_last_line(stderr) or _last_line(stdout)}"
    try:
        report = json.loads(stdout)
    except json.JSONDecodeError:
        return f"{script.name} exited 0 and printed no JSON report: {_last_line(stdout) or 'no output'}"
    if not isinstance(report, dict):
        return f"{script.name} printed JSON that is not a report object"
    findings = report.get(_KEY_FINDINGS)
    if not isinstance(findings, list) or not all(isinstance(item, dict) for item in findings):
        return f"{script.name} printed a report with no list of findings"
    return report


def _relay(project: str, root: Path, report: dict[str, Any], left_out: list[str]) -> Finding:
    """The initiative's one finding: the OK row when the linter found nothing, else one FAIL counting every finding by
    rule and by file. ``left_out``, the finished tickets Doctor did not hand the linter, are listed as skipped with the
    linter's own."""
    skipped = [_relative(str(path), root) for path in report.get(_KEY_SKIPPED, []) if isinstance(path, str)]
    skipped += left_out
    checked = report.get(_KEY_CHECKED)
    found = [{**item, _KEY_FILE: _relative(str(item.get(_KEY_FILE, "?")), root)} for item in report[_KEY_FINDINGS]]
    if not found:
        return _ok(project, checked if isinstance(checked, int) else 0, skipped)
    by_rule = Counter(str(item.get(_KEY_RULE, "?")) for item in found)
    by_file = Counter(str(item[_KEY_FILE]) for item in found)
    rules = ", ".join(
        f"{rule} {count}" for rule, count in sorted(by_rule.items(), key=lambda pair: (-pair[1], pair[0]))
    )
    return Finding(
        source=Source.SPEC_LINT,
        check=_CHECK_FINDINGS,
        status=DoctorStatus.FAIL,
        message=f"{project}: {len(found)} lint findings ({rules}) in {len(by_file)} of the files the linter read",
        evidence={
            "initiative": project,
            "total": len(found),
            "by_rule": dict(sorted(by_rule.items())),
            "by_file": dict(sorted(by_file.items())),
            "files_checked": checked,
            "files_skipped": skipped,
            "findings": found[:_EVIDENCE_MAX],
        },
    )


def _ok(project: str, checked: int, skipped: list[str]) -> Finding:
    return Finding(
        source=Source.SPEC_LINT,
        check=_CHECK_OK,
        status=DoctorStatus.OK,
        message=f"{project}: no lint finding in {checked} ticket files ({len(skipped)} skipped)",
        evidence={"initiative": project, "files_checked": checked, "files_skipped": skipped},
    )


def _relative(path: str, root: Path) -> str:
    """``path`` relative to the judged root, in POSIX form, when it is under it; else as written."""
    try:
        return Path(path).resolve().relative_to(root).as_posix()
    except ValueError:
        return path


def _last_line(text: str) -> str:
    lines = text.strip().splitlines()
    return lines[-1][:200] if lines else ""


def _unavailable(project: str | None, cause: str) -> Finding:
    lead = f"{project}: " if project else ""
    return Finding(
        source=Source.SPEC_LINT,
        check=_CHECK_UNAVAILABLE,
        status=DoctorStatus.WARN,
        message=f"{lead}the specification linter could not be read: {cause}",
        evidence={"initiative": project, "cause": cause, UNEVALUABLE_EVIDENCE_KEY: True},
    )
