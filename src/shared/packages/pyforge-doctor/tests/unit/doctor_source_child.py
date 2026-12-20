"""The one way a doctor row node starts its child, and the crash it asserts first (doctor Story 78.1; operator
rulings D49 and D54 of 2026-11-30).

A row node runs a doctor source as a subprocess and asserts on its exit code and JSON. Before it does, it asserts
that the child did not crash, with the fixed message ``crash: <exception line>``, so ``steward preflight prove-row``'s
rule 4 (steward Story 157.1) can read a crash on a missing name that a reverted hunk removes as ``unjudged``, and any
other crash as the node failing. The child crashed when:

- it exits outside the source's exit domain ``{0, 2, 130}`` with a traceback on stderr. The exception line is the
  one Python prints for the exception that ended the child, read after the last traceback header: after a column-0
  ``Traceback (most recent call last):`` header, the first line at column 0; after an exception group's header
  (``  + Exception Group Traceback (most recent call last):``), the first line that starts ``  | `` with no further
  indent, that prefix stripped. So a note ``add_note`` prints after the line, a chained cause (printed before the last
  header) and a group's member (indented deeper) are never read;
- its JSON holds a finding whose evidence carries the key ``exception``: ``degrade_on_exception``'s WARN for a gather
  that raised (``sources/__init__.py``). The exception line is the ``<class>: <text>`` the finding's message ends
  with. The key is read, never ``models.is_gather_failure``, which also matches a cannot-evaluate WARN.

A node that raises on purpose passes its expected line as ``expect``. No ``test_`` prefix: pytest does not collect
this module. ``ROW_NODE_MODULES`` lists the modules whose row nodes start children; an AST check holds each to this
helper.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

#: The test modules whose row nodes start a doctor child; each starts it through ``run_source_child`` only.
ROW_NODE_MODULES = (
    "test_sources_hunk_survival_citations.py",
    "test_sources_hunk_survival_counts.py",
    "test_sources_burn_down_audit.py",
    "test_sources_burn_down_audit_detectors_row.py",
)

#: A doctor source's exit domain (``verdict.exit_code_for`` and the ``KeyboardInterrupt`` exit).
_EXIT_DOMAIN = frozenset({0, 2, 130})
_HEADER = "Traceback (most recent call last):"
_GROUP_HEADER = "  + Exception Group Traceback (most recent call last):"
_GROUP_MARGIN = "  | "
#: A terminal colour sequence (CSI): Python 3.14 colours a traceback under ``FORCE_COLOR`` or ``PYTHON_COLORS``, and the
#: exception line must still begin with its class (78.1 review, L2).
_CSI_RE = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def traceback_exception_line(stderr: str) -> str | None:
    """The line Python printed for the exception that ended a process, read after the last traceback header of
    either form; ``None`` when ``stderr`` holds no header."""
    lines = _CSI_RE.sub("", stderr).splitlines()
    last: tuple[int, bool] | None = None
    for i, line in enumerate(lines):
        if line == _HEADER:
            last = (i, False)
        elif line == _GROUP_HEADER:
            last = (i, True)
    if last is None:
        return None
    start, group = last
    for line in lines[start + 1 :]:
        if group:
            if line.startswith(_GROUP_MARGIN) and not line[len(_GROUP_MARGIN) :][:1].isspace():
                return line[len(_GROUP_MARGIN) :]
        elif line and not line[0].isspace():
            return line
    return None


def gather_failure_line(stdout: str) -> str | None:
    """The ``<class>: <text>`` of the first finding whose evidence carries ``exception`` in a source's JSON, or
    ``None``."""
    try:
        findings = json.loads(stdout)
    except ValueError:
        return None
    if not isinstance(findings, list):
        return None
    for finding in findings:
        evidence = finding.get("evidence") if isinstance(finding, dict) else None
        if not isinstance(evidence, dict) or "exception" not in evidence:
            continue
        name = str(evidence["exception"])
        message = str(finding.get("message", ""))
        at = message.find(f"{name}: ")
        tail = message[at:] if at >= 0 else name
        return tail.splitlines()[0] if tail else name
    return None


def crash_line(result: subprocess.CompletedProcess[str]) -> str | None:
    """The exception line of a child that crashed, or ``None``."""
    if result.returncode not in _EXIT_DOMAIN:
        line = traceback_exception_line(result.stderr)
        if line is not None:
            return line
    return gather_failure_line(result.stdout)


def run_source_child(argv: list[str], cwd: Path, expect: str | None = None) -> subprocess.CompletedProcess[str]:
    """Run ``[sys.executable, *argv]`` in ``cwd`` and assert first that it did not crash (``crash: <exception
    line>``), unless the line is ``expect``. The environment is the test's own."""
    result = subprocess.run([sys.executable, *argv], cwd=cwd, capture_output=True, text=True, timeout=600, check=False)
    line = crash_line(result)
    if line is not None and line != expect:
        raise AssertionError(f"crash: {line}")
    return result
