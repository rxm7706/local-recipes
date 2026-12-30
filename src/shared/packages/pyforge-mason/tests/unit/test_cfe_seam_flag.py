"""Story 54.1 (MASON-CAP-39): ``pyforge.mason.gate.cfe_seam`` in each state.

Wave 1 removes the finished CFE history checks from detectors-ci and CI.
The residual CLIs stay callable: ON skips them, OFF is the fallback and
the finished checks still run. Epic 245 later puts the remaining seam
tests behind this permanent switch.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.core.flags import read_boolean
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states, flagd_tree

pytestmark = pytest.mark.live_tree

FLAG_KEY = "pyforge.mason.gate.cfe_seam"

_RESIDUAL_CLIS = (
    "scripts/mason_cfe_surface_check.py",
    "scripts/cfe_rebuild_guard_check.py",
)

flag_provider = make_flag_provider_fixture()


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "scripts" / "detectors.py").is_file():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + scripts/detectors.py)")


def _run_residual(script: str, flags_path: Path) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PYFORGE_FLAGS_PATH"] = str(flags_path)
    return subprocess.run(
        [sys.executable, str(_repo_root() / script)],
        cwd=_repo_root(),
        check=False,
        capture_output=True,
        text=True,
        env=env,
    )


@flag_states(FLAG_KEY)
def test_cfe_seam_flag_reads_each_state(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    on = flag_provider[FLAG_KEY]
    tree = flagd_tree(tmp_path, {FLAG_KEY: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    assert read_boolean(FLAG_KEY, flags_path=tree) is on


@flag_states(FLAG_KEY)
def test_cfe_seam_flag_controls_finished_history_checks(
    flag_provider: dict[str, bool], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """ON: residual CLIs skip. OFF: the finished checks still run (story fallback)."""
    on = flag_provider[FLAG_KEY]
    tree = flagd_tree(tmp_path, {FLAG_KEY: "on" if on else "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    for script in _RESIDUAL_CLIS:
        proc = _run_residual(script, tree)
        combined = proc.stdout + proc.stderr
        assert proc.returncode == 0, f"{script} exited {proc.returncode}: {combined}"
        if on:
            assert "clean" not in proc.stdout, f"{script} still scanned while {FLAG_KEY} is on:\n{combined}"
            assert FLAG_KEY in combined, f"{script} skip did not name {FLAG_KEY}:\n{combined}"
        else:
            assert "clean" in proc.stdout, (
                f"{script} did not run the finished check while {FLAG_KEY} is off:\n{combined}"
            )
