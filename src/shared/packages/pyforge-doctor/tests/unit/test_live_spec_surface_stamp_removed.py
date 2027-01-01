"""Doctor Story 94.1 (DOCTOR-CAP-122): the spec-surface stamp is a write gate.

``detectors-ci``'s ``spec-surface`` row is the read-only verdict
(``python -m pyforge.doctor.sources spec-surface``). The stamp is
``scripts/spec_surface_check.py --write-baseline``. WHILE
``pyforge.doctor.narrowed_docs_checks`` is on, detectors-ci and a landing
branch write no stamp. WHILE it is off, the stamp still writes.

This module loads the checkout's stamp script and ``scripts/detectors.py``,
so it runs in the live-tree half.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType

import pytest
from pyforge.testing_kit.flags import flagd_tree
from test_live_sources_chain_spec_surface import (
    _drifted_repo,
    _run,
    _stamp_script_module,
)
from test_sources_chain_spec_surface import _isolate_git_env  # noqa: F401

pytestmark = pytest.mark.live_tree

_FLAG = "pyforge.doctor.narrowed_docs_checks"


def _repo_root() -> Path:
    root = Path(__file__).resolve().parents[6]
    assert (root / ".claude").is_dir(), f"{root} is not the local-recipes checkout root (no .claude/)"
    return root


@pytest.fixture
def script(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    mod = _stamp_script_module()
    repo = tmp_path / "repo"
    monkeypatch.setattr(mod, "REPO_ROOT", repo)
    monkeypatch.setattr(mod, "BASELINE", repo / "scripts" / ".spec-surface-baseline.json")
    return mod


def _pin_flag(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, state: str) -> None:
    tree = flagd_tree(tmp_path, {_FLAG: state})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


def test_detectors_ci_runs_no_spec_surface_stamp_when_the_flag_is_on(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """DOCTOR-CAP-122 stamp: a planted stamp call stays unrun by detectors-ci."""
    _pin_flag(tmp_path, monkeypatch, "on")
    planted: list[object] = []
    stamp = _stamp_script_module()

    def _planted_write(merged: object) -> None:
        planted.append(merged)
        raise AssertionError("detectors-ci ran the spec-surface stamp")

    monkeypatch.setattr(stamp, "_write_baseline", _planted_write)
    monkeypatch.setattr(stamp, "main", lambda: planted.append("main") or 0)

    detectors_path = _repo_root() / "scripts" / "detectors.py"
    spec = importlib.util.spec_from_file_location("_detectors_stamp_gate", detectors_path)
    assert spec is not None and spec.loader is not None
    detectors = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(detectors)

    row = detectors._doctor_source_row("spec-surface", "spec-surface-check", "repo")
    assert row["name"] == "spec-surface"
    assert planted == [], planted
    source = (_repo_root() / "scripts" / "detectors.py").read_text(encoding="utf-8")
    assert "--write-baseline" not in source
    pixi = (_repo_root() / "pixi.toml").read_text(encoding="utf-8")
    assert 'cmd = "python -m pyforge.doctor.sources spec-surface"' in pixi


def test_a_landing_stamp_writes_no_stamp_file_when_the_flag_is_on(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """DOCTOR-CAP-122 land: the stamp a landing invokes leaves the baseline unwritten."""
    _pin_flag(tmp_path, monkeypatch, "on")
    repo = tmp_path / "repo"
    _drifted_repo(repo)
    before = script.BASELINE.read_bytes()

    rc = _run(script, monkeypatch, "--write-baseline", "--spec", "doctor/foo", "--accept", "pkg/mod.py")

    assert rc == 0
    assert script.BASELINE.read_bytes() == before


def test_the_stamp_still_writes_when_the_flag_is_off(
    script: ModuleType, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """DOCTOR-CAP-122 flag: WHILE the flag is off, the stamp still writes."""
    _pin_flag(tmp_path, monkeypatch, "off")
    repo = tmp_path / "repo"
    _drifted_repo(repo)
    before = script.BASELINE.read_bytes()

    rc = _run(script, monkeypatch, "--write-baseline", "--spec", "doctor/foo", "--accept", "pkg/mod.py")

    assert rc == 0
    assert script.BASELINE.read_bytes() != before
