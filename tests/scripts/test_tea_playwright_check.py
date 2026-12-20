"""Story 86.6 — `scripts/tea_playwright_check.py` registry wrapper for CAP-5.

Marshal Story 139.16 (TEST-CAP-2): the wrapper runs `scripts/bmad_tea_playwright.py`, the
generator beside it, on the planning store of `--root`. The store each case reads is built with the testing kit's
`ticket_store` (TEST-CAP-8): the eight stations' initiatives, one epic and two tickets each,
and the guild's, which holds none. The kit and pyforge-core come from the tree (`tests/scripts/conftest.py`).
"""

from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

from pyforge.core import planning_store
from pyforge.core.roster import STATIONS
from pyforge.testing_kit.ticket_store import Entry, Epic, Initiative, Plan, build_store

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "tea_playwright_check.py"
GENERATOR = ROOT / "scripts" / "bmad_tea_playwright.py"


def _load():
    spec = importlib.util.spec_from_file_location("tea_playwright_check", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _kit_store(root: Path) -> Path:
    """The eight stations' initiatives, each with tickets 1.1 (finished, a plan) and 1.2 (unstarted, a story file),
    and the guild's with none; then one `--all` run of the generator writes each station's matrix."""
    stations = [
        Initiative(
            name,
            epics=(Epic(1, "Spine", entries=(Entry(1, "Scaffold", plan=Plan("done")), Entry(2, "Wire it", story={}))),),
        )
        for name in STATIONS
    ]
    build_store(root, (*stations, Initiative("guild")))
    proc = subprocess.run(
        [sys.executable, str(GENERATOR), "--all", "--repo-root", str(root)], capture_output=True, text=True, check=False
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    return root


def test_declares_repo_scope_for_the_registry() -> None:
    assert _load().DETECTOR == {"scope": "repo"}


def test_the_generator_is_the_one_in_scripts() -> None:
    assert _load().GENERATOR == GENERATOR
    assert GENERATOR.is_file()


def test_missing_generator_is_could_not_run(tmp_path: Path) -> None:
    module = _load()
    code, lines = module.run_check(tmp_path, tmp_path / "scripts" / "bmad_tea_playwright.py")
    assert code == 2
    assert lines == [f"{module.PREFIX} could-not-run: missing generator at scripts/bmad_tea_playwright.py"]


def test_a_kit_built_store_passes_check_after_one_generate(tmp_path: Path) -> None:
    root = _kit_store(tmp_path)
    code, lines = _load().run_check(root)
    assert code == 0, lines
    for name in STATIONS:
        assert f"OK pyforge-{name}: 2 story ids covered" in lines
        assert (planning_store.initiative_dir(root, name) / "test-architecture.md").is_file()
    assert "OK guild: holds no story, no matrix" in lines
    assert not (planning_store.initiative_dir(root, "guild") / "test-architecture.md").exists()


def test_a_ticket_missing_from_its_matrix_is_a_finding(tmp_path: Path) -> None:
    root = _kit_store(tmp_path)
    matrix = planning_store.initiative_dir(root, "mason") / "test-architecture.md"
    matrix.write_text(re.sub(r"^\| 1\.2 \|[^\n]*\n", "", matrix.read_text(encoding="utf-8"), flags=re.M), "utf-8")
    code, lines = _load().run_check(root)
    assert code == 1
    assert "DRIFT pyforge-mason: missing story id(s) in matrix: 1.2" in lines


def test_json_shape_on_success(tmp_path: Path, capsys) -> None:
    root = _kit_store(tmp_path)
    assert _load().main(["--root", str(root), "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["detector"] == "tea-playwright-check"
    assert payload["status"] == "ok" and payload["exit"] == 0
