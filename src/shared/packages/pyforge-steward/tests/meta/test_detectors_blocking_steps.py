"""steward Story 155.1 (operator ruling D1 of 2026-11-29): the Detectors workflow blocks on the citation rule and on hunk
survival.

``.github/workflows/detectors.yml`` runs the repo-scope sweep as advisory and blocks only on dedicated steps that re-run
one source and let its exit code stand. Ruling D1 adds two of them, in the same shape, after the ``ledger-regression``
step (ruling 2026-09-14): ``python -m pyforge.doctor.sources deferred-work`` (doctor Story 77.1, the resolution-line
citation rule) and ``python -m pyforge.doctor.sources hunk-survival --fail-unevaluable`` (doctor Stories 77.2 and
78.2: the flag makes a range it cannot read a FAIL there), and a third in their shape,
``python -m pyforge.doctor.sources burn-down-audit`` (doctor Story 78.3). This module pins them: each step exists, runs
that exact command through the job's chosen interpreter, comes after the ``ledger-regression`` step, and carries
nothing that would let a FAIL pass (``continue-on-error``, an ``if:``, ``|| true``); the header comment names the
ruling beside the two earlier ones. ``tests/scripts/test_detectors_blocking_steps.py`` runs each step's command
against a fixture that must red it.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

# This module reads the live tree outside its package, so it runs in the station's live-tree half.
pytestmark = pytest.mark.live_tree

_INTERPRETER = "${{ steps.py.outputs.cmd }}"
_LEDGER_REGRESSION = f"{_INTERPRETER} -m pyforge.doctor.sources ledger-regression"
_BLOCKING = (
    f"{_INTERPRETER} -m pyforge.doctor.sources deferred-work",
    f"{_INTERPRETER} -m pyforge.doctor.sources hunk-survival --fail-unevaluable",
    f"{_INTERPRETER} -m pyforge.doctor.sources burn-down-audit",
)


def _workflow_path() -> Path:
    root = Path(__file__).resolve().parents[6]
    path = root / ".github" / "workflows" / "detectors.yml"
    assert path.is_file(), f"{path} is missing"
    return path


def _detectors_steps() -> list[dict]:
    workflow = yaml.safe_load(_workflow_path().read_text(encoding="utf-8"))
    steps = workflow["jobs"]["detectors"]["steps"]
    assert isinstance(steps, list) and steps, "the detectors job has no steps"
    return steps


def _index_of(steps: list[dict], command: str) -> int:
    matches = [i for i, step in enumerate(steps) if str(step.get("run", "")).strip() == command]
    assert len(matches) == 1, f"expected exactly one step running {command!r}, found {len(matches)}"
    return matches[0]


@pytest.mark.parametrize("command", _BLOCKING)
def test_detectors_blocking_step_runs_its_source_and_its_exit_code_stands(command: str) -> None:
    steps = _detectors_steps()
    step = steps[_index_of(steps, command)]

    assert "ruling D1" in step.get("name", ""), step.get("name")
    assert "continue-on-error" not in step, step
    assert "if" not in step, step  # never gated on a path filter or a ledger diff
    assert "|| true" not in str(step["run"]), step


def test_detectors_blocking_steps_follow_the_ledger_regression_step() -> None:
    steps = _detectors_steps()
    after = _index_of(steps, _LEDGER_REGRESSION)

    assert [_index_of(steps, command) for command in _BLOCKING] == [after + 1, after + 2, after + 3]


def test_detectors_blocking_header_names_ruling_d1_beside_the_two_earlier_rulings() -> None:
    header = _workflow_path().read_text(encoding="utf-8").split("\non:", 1)[0]

    # mason Story 54.1 dropped the Story 12.2 CFE rebuild-guard blocking step, so three
    # numbered scoped exceptions remain: ledger-regression, ruling D1, and ruling D3.
    assert "WITH THREE SCOPED" in header  # (4) is ruling D3, the preflight receipt (Story 156.2)
    assert "Operator ruling D1 of 2026-11-29" in header
    assert "ruling 2026-09-14" in header
    assert "Story 12.2" not in header
