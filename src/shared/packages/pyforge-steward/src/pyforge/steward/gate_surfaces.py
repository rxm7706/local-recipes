"""Story 245.1 (STEWRD-CAP-222): CI, preflight, marshal, pytest and the hook consult origin/main.

Each surface calls the shared reader. A skip records the gate, lists it with
any other skip of the same run, and exits 0.
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from pyforge.core.gate_flags import GateApply, apply_gate, read_gate


def run_ci_gate(name: str, *, repo: Path | None = None, run: Callable[[], int]) -> GateApply:
    """CI: skip and exit 0 when the switch is off; otherwise run the gate."""
    applied = apply_gate(name, repo=repo)
    if applied.skipped:
        return applied
    return GateApply(skipped=False, exit_code=run(), record="")


def preflight_consults_gate(name: str, *, repo: Path | None = None) -> GateApply:
    """Local preflight consults the gate's origin/main switch."""
    return apply_gate(name, repo=repo)


def marshal_consults_gate(name: str, *, repo: Path | None = None) -> GateApply:
    """Marshal consults the gate's origin/main switch."""
    return apply_gate(name, repo=repo)


def pytest_consults_gate(name: str, *, repo: Path | None = None) -> bool:
    """True when pytest should run the gate. False means skip it."""
    return read_gate(name, repo=repo)


def hook_consults_gate(name: str, *, repo: Path | None = None) -> GateApply:
    """A gate's hook consults the origin/main switch."""
    return apply_gate(name, repo=repo)
