"""Doctor Story 78.3 (DOCTOR-CAP-103; row DW-doctor-cursor-pilot-2026-11-30-4): ``detectors-ci`` runs
``burn-down-audit`` as its own row.

The node starts a child from the repository root, through Story 78.1's guard (``run_source_child``). The child puts
``scripts/`` on its path, points ``detectors.ROOT`` at a ``git init`` fixture tree whose program store (built by the
testing kit; doctor Story 83.6) holds one ``done`` burn-down plan with an empty Audit table, runs ``detectors._run_doctor_sources("repo")`` -- ``detectors-ci``'s own
run path, which reads ``_DOCTOR_SOURCE_TASKS``, ``scope_for`` and ``DISPATCH`` -- and prints the rows as JSON. The
node asserts a ``burn-down-audit`` row with task ``burn-down-audit-check`` reading ``FINDINGS``.

That run path turns a crash into a plain row (an ``ImportError`` makes every doctor row ``unknown``; a raise inside one
source makes its row ``unknown``). So the child first imports the names the path imports, outside any catch, runs with
the default ``jobs=1``, and when the row reads ``unknown`` or ``unmeasured`` it calls the source itself, outside any
catch, and prints its findings: a raise is a traceback and a ``degrade_on_exception`` WARN a finding with
``exception``, each a crash the guard reads with its own exception line. This module reads ``scripts/detectors.py``,
so it runs in the live-tree half of the doctor suite.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from doctor_source_child import run_source_child
from pyforge.testing_kit import ticket_store as kit

pytestmark = pytest.mark.live_tree

_ROOT = Path(__file__).resolve().parents[6]
_PAGE = "/".join(("docs", "how-to", "run-a-deferral-burn-down.md"))

#: The child: the run path's imports outside any catch, then the rows (or, on an `unknown` or `unmeasured` row, the
#: source's own findings, so a raise or a degraded gather reaches the crash guard).
_CHILD = """
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path("scripts").resolve()))

from pyforge.doctor.models import Source, is_gather_failure
from pyforge.doctor.sources import scope_for
from pyforge.doctor.sources.__main__ import DISPATCH
from pyforge.doctor.verdict import exit_code_for

import detectors

detectors.ROOT = Path(sys.argv[1])
rows = detectors._run_doctor_sources("repo")
row = next((r for r in rows if r["name"] == "burn-down-audit"), None)
if row is not None and row["status"] in ("unknown", "unmeasured"):
    print(json.dumps([finding.to_json_dict() for finding in DISPATCH["burn-down-audit"](detectors.ROOT)]))
    sys.exit(3)
print(json.dumps(rows))
"""


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True)


def _tree(tmp_path: Path) -> Path:
    """A ``git init`` tree whose program store holds one ``done`` burn-down plan whose Audit table has no data row."""
    root = tmp_path / "tree"
    root.mkdir()
    for args in (
        ("init", "-q", "--initial-branch=main"),
        ("config", "user.email", "doctor-test@example.com"),
        ("config", "user.name", "Doctor Test"),
        ("config", "commit.gpgsign", "false"),
        ("config", "core.hooksPath", "/dev/null"),
    ):
        _git(root, *args)
    entry = kit.Entry(id=1, title="A burn-down", plan=kit.Plan(status="done"))
    built = kit.build_store(
        root, (kit.Initiative(name="doctor", epics=(kit.Epic(id=1, title="E", entries=(entry,)),)),)
    )
    built.plans["doctor:1.1"].write_text(
        "---\ntitle: '1.1: a burn-down'\nstatus: 'done'\ncontext:\n"
        f"  - {_PAGE}\n---\n\n## Audit\n\n| Failure class | Gate | Verdict | Evidence |\n|---|---|---|---|\n\n"
        "## Spec Change Log\n\n- 2026-12-02: built.\n",
        encoding="utf-8",
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "seed")
    return root


def test_row_detectors_ci_runs_burn_down_audit_as_its_own_row(tmp_path: Path) -> None:
    tree = _tree(tmp_path)

    result = run_source_child(["-c", _CHILD, str(tree)], _ROOT)

    assert result.returncode == 0, result.stdout[-2000:] + result.stderr[-2000:]
    rows = {row["name"]: row for row in json.loads(result.stdout)}
    assert "burn-down-audit" in rows, sorted(rows)
    row = rows["burn-down-audit"]
    assert (row["task"], row["status"], row["scope"]) == ("burn-down-audit-check", "FINDINGS", "repo"), row
    assert "no complete row" in row["output"], row
