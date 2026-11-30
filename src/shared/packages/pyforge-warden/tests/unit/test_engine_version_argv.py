"""DW-5-1-5 (Story 38.1): --version argv literals live in one constant per engine.

Own module so ``steward preflight prove-row`` can judge a new test without
origin/main's pytest exit-4 (node not found in an existing file).
"""

from __future__ import annotations

import subprocess
import types

from pyforge.warden import engines
from pyforge.warden.engines import DeptryEngine, run_doctor_checks
from pyforge.warden.inventory import ResolvedInventory, merge_components
from pyforge.warden.models import ScannedManifest


def test_version_argv_constants_reach_self_check_and_engine_preflight(monkeypatch, tmp_path):
    """With each engine's --version argv constant monkeypatched to a
    sentinel, the self-check and DeptryEngine's pre-flight pass that
    sentinel to the process runner."""
    seen: list[list[str]] = []

    def fake_run(argv, **kwargs):
        seen.append(list(argv))
        owner = argv[0]
        if "deptry" in owner:
            stdout = b"deptry 0.25.3\n"
        else:
            stdout = b"osv-scanner version: 2.4.1\n"
        return types.SimpleNamespace(returncode=0, stdout=stdout, stderr=b"")

    monkeypatch.setattr(subprocess, "run", fake_run)
    monkeypatch.setattr(engines, "DEPTRY_VERSION_ARGV", ["sentinel-deptry", "--version"])
    monkeypatch.setattr(engines, "OSV_SCANNER_VERSION_ARGV", ["sentinel-osv", "--version"])

    run_doctor_checks(tmp_path)
    assert ["sentinel-deptry", "--version"] in seen
    assert ["sentinel-osv", "--version"] in seen

    seen.clear()
    inventory = ResolvedInventory(
        components=merge_components(()),
        resolved_scan_set=(ScannedManifest(path="pyproject.toml", kind="pyproject.toml"),),
    )
    DeptryEngine().run(tmp_path, inventory)
    assert ["sentinel-deptry", "--version"] in seen
