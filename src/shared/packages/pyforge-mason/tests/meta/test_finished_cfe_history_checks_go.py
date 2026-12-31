"""Story 54.1 (MASON-CAP-39): finished CFE history checks no longer run.

The two repo detectors that judged mason's commit history against the
conda-forge-expert surface leave detectors-ci and CI. Mason's seam tests
stay, and a planted fork of the wrapped skill still fails them.
"""

from __future__ import annotations

import ast
import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

_SEAM_MODULES = (
    "meta/test_no_recipe_knowledge.py",
    "meta/test_adapter_sole_caller.py",
    "meta/test_cfe_independence.py",
    "integration/test_delegation_fidelity.py",
)

_GONE_DETECTORS = (
    "mason_cfe_surface_check",
    "cfe_rebuild_guard_check",
)

_GONE_TASKS = (
    "mason-cfe-surface-check",
    "cfe-rebuild-guard-check",
)

_GONE_SCRIPTS = (
    "scripts/mason_cfe_surface_check.py",
    "scripts/cfe_rebuild_guard_check.py",
)


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "scripts" / "detectors.py").is_file():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + scripts/detectors.py)")


def _package_tests() -> Path:
    return Path(__file__).resolve().parents[1]


def test_finished_cfe_history_checks_are_absent_from_the_detector_registry():
    root = _repo_root()
    scripts_dir = str(root / "scripts")
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    import detectors  # noqa: E402  (scripts/ has no package marker)

    found, gaps = detectors.discover()
    names = {row["name"] for row in found}
    leftover = [name for name in _GONE_DETECTORS if name in names]
    assert leftover == [], f"finished CFE history checks still registered: {leftover}; gaps={gaps}"
    gap_text = "\n".join(gaps)
    for script in _GONE_SCRIPTS:
        assert script not in gap_text, f"registry still treats {script} as a detector gap: {gaps}"


def test_finished_cfe_history_check_tasks_are_absent_from_pixi():
    pixi = (_repo_root() / "pixi.toml").read_text(encoding="utf-8")
    leftover = [task for task in _GONE_TASKS if f"tasks.{task}" in pixi]
    leftover += [script for script in _GONE_SCRIPTS if f'cmd = "python {script}"' in pixi]
    assert leftover == [], f"pixi.toml still names finished CFE history checks: {leftover}"


def test_cfe_rebuild_guard_blocking_ci_step_is_gone():
    workflow = (_repo_root() / ".github" / "workflows" / "detectors.yml").read_text(encoding="utf-8")
    assert "scripts/cfe_rebuild_guard_check.py" not in workflow
    assert "scripts/mason_cfe_surface_check.py" not in workflow
    assert "CFE rebuild guard (blocking" not in workflow


def test_mason_seam_test_modules_still_run():
    tests = _package_tests()
    missing = [rel for rel in _SEAM_MODULES if not (tests / rel).is_file()]
    assert missing == [], f"mason seam tests missing: {missing}"
    collected = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            *[str(tests / rel) for rel in _SEAM_MODULES],
            "--collect-only",
            "-q",
        ],
        cwd=_repo_root(),
        check=False,
        capture_output=True,
        text=True,
    )
    assert collected.returncode == 0, collected.stdout + collected.stderr
    for rel in _SEAM_MODULES:
        assert rel.split("/")[-1] in collected.stdout, f"{rel} was not collected:\n{collected.stdout}"


def _load_sole_caller():
    path = Path(__file__).resolve().parent / "test_adapter_sole_caller.py"
    spec = importlib.util.spec_from_file_location("_mason_sole_caller_seam", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def test_a_planted_fork_of_the_wrapped_skill_fails_the_seam_tests(tmp_path: Path):
    """A mason module that names a CFE script is a fork of the wrap; the seam test fires."""
    seam = _load_sole_caller()
    root = tmp_path / "mason"
    root.mkdir()
    (root / "forked_cfe.py").write_text(
        'SCRIPT = "validate_recipe.py"\n',
        encoding="utf-8",
    )
    violations = seam._scan_tree(root, frozenset({"validate_recipe.py", "submit_pr.py"}))
    assert any(v.category == seam.CATEGORY_CFE_SCRIPT for v in violations), violations


def test_shipped_flag_tree_carries_cfe_seam():
    import json

    flags = json.loads((_repo_root() / "src" / "platform" / "config" / "flags.json").read_text(encoding="utf-8"))
    assert "pyforge.mason.gate.cfe_seam" in flags["flags"]


def test_seam_modules_keep_their_live_assertions():
    tests = _package_tests()
    for rel in _SEAM_MODULES:
        source = (tests / rel).read_text(encoding="utf-8")
        tree = ast.parse(source)
        asserts = [node for node in ast.walk(tree) if isinstance(node, ast.Assert)]
        assert asserts, f"{rel} has no assertions; seam tests stay"
