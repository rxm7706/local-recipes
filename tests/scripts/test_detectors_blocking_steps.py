"""steward Story 155.1 (operator ruling D1 of 2026-11-29): each blocking step ruling D1 adds to
``.github/workflows/detectors.yml`` reds the case it exists for and is green on this branch.

The step commands are read from the workflow itself, the job's interpreter (``${{ steps.py.outputs.cmd }}``)
replaced by this interpreter, and run the way the step runs them: from a checkout's root, the exit code read
directly. No ``act``:

* the citation step (``deferred-work``, doctor Story 77.1) exits 2 on a tree whose tracked ledger holds a bare
  ``resolution:`` line dated on the cutoff, naming ``resolution-line-uncited``;
* the hunk-survival step (doctor Story 77.2) exits 2 on a clone of this repository whose ``origin/main`` is
  ``29ed526669`` and whose ``HEAD`` is ``870b8c6437``, the burn-down of PR #2460, naming the three reverted fixes and the
  out-of-scope test-only row;
* both exit 0 on this branch.

The hunk-survival case needs this repository's history (the Detectors scripts-suite job checks out with
``fetch-depth: 0``). Doctor's sources must be importable, so the module skips in the stdlib-only ``pyforge-ci``
environment and runs in ``scripts-lib-test`` (``pyforge-guild``).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

chain = pytest.importorskip("pyforge.doctor.sources.chain")
yaml = pytest.importorskip("yaml")

_ROOT = Path(__file__).resolve().parents[2]
_WORKFLOW = _ROOT / ".github" / "workflows" / "detectors.yml"
_INTERPRETER = "${{ steps.py.outputs.cmd }}"
_BURN_DOWN_BASE = "29ed526669"
_BURN_DOWN_HEAD = "870b8c6437"
_BURN_DOWN_ROWS = ("DW-atlas-egm-2026-11-1", "DW-FU-53-3", "DW-2-9-1", "DW-marshal-87-14")


def _step_argv(source: str) -> list[str]:
    """The blocking step's own ``run:`` line for ``source``, as an argv for this interpreter."""
    workflow = yaml.safe_load(_WORKFLOW.read_text(encoding="utf-8"))
    runs = [str(step.get("run", "")).strip() for step in workflow["jobs"]["detectors"]["steps"]]
    command = f"{_INTERPRETER} -m pyforge.doctor.sources {source}"
    assert command in runs, f"no Detectors step runs {command!r}"
    return [sys.executable, *command.removeprefix(_INTERPRETER).split()]


def _run(argv: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(argv, cwd=cwd, capture_output=True, text=True, timeout=600, check=False)


def _git(cwd: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=True).stdout


def test_detectors_blocking_citation_step_reds_a_bare_post_cutoff_closure(tmp_path: Path) -> None:
    ledger = tmp_path.joinpath("_bmad-output", "projects", "proj", "planning-artifacts", "deferred-work-ledger.md")
    ledger.parent.mkdir(parents=True)
    dated = chain.RESOLUTION_CITATION_CUTOFF.isoformat()
    ledger.write_text(
        f"## DW-x-1\nstatus: closed\nresolution: {dated} — already fixed: re-checked against the tree\n",
        encoding="utf-8",
    )
    baseline = tmp_path / "scripts" / ".deferred-work-baseline.json"
    baseline.parent.mkdir()
    baseline.write_text("{}", encoding="utf-8")

    result = _run(_step_argv("deferred-work"), tmp_path)

    assert result.returncode == 2, result.stdout + result.stderr
    assert "resolution-line-uncited" in result.stdout


def test_detectors_blocking_hunk_survival_step_reds_the_burn_down_range(tmp_path: Path) -> None:
    for sha in (_BURN_DOWN_BASE, _BURN_DOWN_HEAD):
        assert _git(_ROOT, "cat-file", "-t", sha).strip() == "commit", f"{sha} is not in this clone's history"
    clone = tmp_path / "clone"
    common = Path(_git(_ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    _git(tmp_path, "clone", "--quiet", "--shared", "--no-checkout", str(common), str(clone))
    _git(clone, "update-ref", "refs/remotes/origin/main", _BURN_DOWN_BASE)
    _git(clone, "update-ref", "--no-deref", "HEAD", _BURN_DOWN_HEAD)

    result = _run([*_step_argv("hunk-survival"), "--json"], clone)

    assert result.returncode == 2, result.stdout[-2000:] + result.stderr[-2000:]
    findings = json.loads(result.stdout)
    failed = {f["evidence"]["id"] for f in findings if f["status"] == "fail"}
    assert set(_BURN_DOWN_ROWS) <= failed, sorted(set(_BURN_DOWN_ROWS) - failed)


@pytest.mark.parametrize("source", ["deferred-work", "hunk-survival"])
def test_detectors_blocking_step_is_green_on_this_branch(source: str) -> None:
    result = _run(_step_argv(source), _ROOT)

    assert result.returncode == 0, result.stdout[-3000:] + result.stderr[-2000:]
