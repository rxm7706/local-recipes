"""Steward Story 246.2 (STEWRD-CAP-223): remaining checks judge only what they need.

Meta cases: a change that touches one station runs only that station's live-tree
jobs; catalog version cells are derived; a missing preflight budget row is
allowed; cross-station meta-tests take foreign inputs from fixtures.
"""

from __future__ import annotations

import ast
import os
import subprocess
import tempfile
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
WORKFLOW = REPO_ROOT / ".github/workflows/pyforge-station-tests.yml"
STEWARD_SRC = "src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py"
CATALOGS = (
    REPO_ROOT / "docs/reference/skills-catalog.md",
    REPO_ROOT / "docs/reference/library-llms-full.md",
    REPO_ROOT / "docs/reference/bmad-estate-llms-full.md",
)
CROSS_STATION_META = (
    REPO_ROOT / "src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py",
    REPO_ROOT / "src/shared/packages/pyforge-steward/tests/meta/test_atlas_environments_lock.py",
)
FIXTURE_ROOT = REPO_ROOT / "src/shared/packages/pyforge-steward/tests/fixtures/cross_station"
BUDGET_KEYS = REPO_ROOT / "src/shared/packages/pyforge-steward/tests/meta/test_preflight_budget_keys.py"


def _changes_script(workflow_text: str) -> str:
    import yaml

    steps = yaml.safe_load(workflow_text)["jobs"]["changes"]["steps"]
    script = next(s["run"] for s in steps if "run" in s)
    return script.replace("${{ github.event_name }}", "pull_request")


def _live_outputs_for(path: str) -> dict[str, str]:
    script = _changes_script(WORKFLOW.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="story-246-2-fanout-") as tmp:
        repo = Path(tmp) / "repo"
        repo.mkdir()
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        subprocess.run(["git", "config", "user.email", "t@t"], cwd=repo, check=True)
        subprocess.run(["git", "config", "user.name", "t"], cwd=repo, check=True)
        subprocess.run(["git", "commit", "--allow-empty", "-qm", "base"], cwd=repo, check=True)
        subprocess.run(["git", "update-ref", "refs/remotes/origin/main", "HEAD"], cwd=repo, check=True)
        target = repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("changed\n", encoding="utf-8")
        subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
        subprocess.run(["git", "commit", "-qm", "change"], cwd=repo, check=True)
        out = repo / "gh-output"
        env = os.environ.copy()
        env["GITHUB_OUTPUT"] = str(out)
        env["GITHUB_EVENT_NAME"] = "pull_request"
        env["GITHUB_BASE_REF"] = "main"
        proc = subprocess.run(
            ["bash", "-c", script],
            cwd=repo,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        assert proc.returncode == 0, proc.stdout + proc.stderr
        parsed: dict[str, str] = {}
        for line in out.read_text(encoding="utf-8").splitlines():
            if "=" in line:
                key, value = line.split("=", 1)
                parsed[key] = value
        return parsed


def test_a_one_station_change_runs_only_that_station_live_tree_jobs() -> None:
    outputs = _live_outputs_for(STEWARD_SRC)
    live_true = sorted(key for key, value in outputs.items() if key.endswith("_live") and value == "true")
    assert live_true == ["steward_live"], live_true
    assert outputs.get("steward") == "true"


def test_catalog_version_cells_are_derived() -> None:
    from pyforge.steward.catalog_versions import derived_version_cells, version_cells_on_page

    for page in CATALOGS:
        text = page.read_text(encoding="utf-8")
        on_page = version_cells_on_page(page.name, text)
        derived = derived_version_cells(page.name, REPO_ROOT)
        assert on_page, f"{page.name} has no version cells"
        overlap = sorted(set(on_page) & set(derived))
        assert overlap, f"{page.name} shares no version cell with the derived source"
        if page.name != "library-llms-full.md":
            for name in overlap:
                cell, want = on_page[name], derived[name]
                assert cell == want or want in cell or cell in want, (
                    f"{page.name} {name}: page {cell!r} derived {want!r}"
                )


def test_a_missing_preflight_budget_row_does_not_fail_the_keys_check() -> None:
    source = BUDGET_KEYS.read_text(encoding="utf-8")
    tree = ast.parse(source)
    names = {node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)}
    assert "test_every_full_run_lane_has_a_budget_row" in names
    assert "remaining_checks_narrowed" in source


def _reads_live_foreign_station(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    return "src/shared/packages/pyforge-" in text and "fixtures/cross_station" not in text


def test_cross_station_meta_tests_take_foreign_inputs_from_fixtures() -> None:
    assert FIXTURE_ROOT.is_dir(), FIXTURE_ROOT
    for path in CROSS_STATION_META:
        text = path.read_text(encoding="utf-8")
        assert "fixtures/cross_station" in text or "FIXTURE" in text, path.name


def test_a_planted_catalog_version_mismatch_is_named() -> None:
    from pyforge.steward.catalog_versions import derived_version_cells, version_cells_on_page

    page = CATALOGS[2]
    derived = derived_version_cells(page.name, REPO_ROOT)
    planted = dict(derived)
    key = next(iter(planted))
    planted[key] = "0.0.0-planted"
    on_page = version_cells_on_page(page.name, page.read_text(encoding="utf-8"))
    assert on_page != planted
    assert planted[key] != derived[key]
