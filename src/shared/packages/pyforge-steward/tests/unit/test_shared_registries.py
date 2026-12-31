"""Story 243.2 (STEWRD-CAP-220): a pixi task edit changes only pixi.toml among the pixi-derived
pages, and two unrelated CI job edits touch different registry files.

The trees here are fixtures under ``tmp_path``. The live-tree module covers the checkout.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from pyforge.steward.shared_registries import (
    FLAG,
    PIXI_DERIVED_PAGES,
    budget_decision_path,
    ci_surface_path,
    derived_oracle_rows,
    load_ci_surfaces,
    pixi_task_edit_paths,
    write_budget_row,
    write_ci_surface,
)

_FLAG = "pyforge.steward.derived_registries"


@pytest.fixture
def flag_on(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "pyforge.core.flags.read_boolean",
        lambda key, default=False, **_: True if key == _FLAG else default,
    )


def _write(root: Path, rel: Path | str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_a_pixi_task_edit_changes_only_pixi_toml_among_pixi_derived_pages(flag_on: None, tmp_path: Path) -> None:
    assert FLAG == "pyforge.steward.derived_registries"
    _write(
        tmp_path,
        "pixi.toml",
        '[feature.guild-tasks.tasks.demo]\ndescription = "one"\ncmd = "true"\n',
    )
    for rel in PIXI_DERIVED_PAGES:
        _write(tmp_path, rel, f"generated from pixi.toml: {rel}\n")
    before = {rel: (tmp_path / rel).read_bytes() for rel in PIXI_DERIVED_PAGES}
    (tmp_path / "pixi.toml").write_text(
        '[feature.guild-tasks.tasks.demo]\ndescription = "two"\ncmd = "true"\n',
        encoding="utf-8",
    )
    changed = pixi_task_edit_paths(tmp_path)
    assert changed == ("pixi.toml",)
    for rel in PIXI_DERIVED_PAGES:
        assert (tmp_path / rel).read_bytes() == before[rel]


def test_two_unrelated_ci_job_edits_touch_different_registry_files(flag_on: None, tmp_path: Path) -> None:
    first = tmp_path / "one"
    second = tmp_path / "two"
    first.mkdir()
    second.mkdir()
    write_ci_surface(
        first,
        "pages.yml",
        {"id": "pages", "workflow": "pages.yml", "kind": "workflow"},
    )
    write_ci_surface(
        second,
        "detectors.yml",
        {"id": "detectors", "workflow": "detectors.yml", "kind": "workflow"},
    )
    path_one = ci_surface_path(first, "pages.yml")
    path_two = ci_surface_path(second, "detectors.yml")
    assert path_one.is_file()
    assert path_two.is_file()
    assert path_one.name != path_two.name
    assert not ci_surface_path(first, "detectors.yml").exists()
    assert not ci_surface_path(second, "pages.yml").exists()
    write_budget_row(first, "pyforge-steward", "pyforge-steward-test@pyforge-steward", 10, 12)
    write_budget_row(second, "pyforge-herald", "pyforge-herald-test@pyforge-herald", 8, 9)
    assert budget_decision_path(first, "pyforge-steward").is_file()
    assert budget_decision_path(second, "pyforge-herald").is_file()
    assert budget_decision_path(first, "pyforge-steward").name != budget_decision_path(second, "pyforge-herald").name


def test_derived_oracle_rows_read_capability_citations_from_test_metadata(tmp_path: Path) -> None:
    tests = tmp_path / "src" / "shared" / "packages" / "pyforge-steward" / "tests" / "unit"
    tests.mkdir(parents=True)
    (tests / "test_keys_list.py").write_text(
        '"""Story 1.5 (STEWRD-CAP-1): keys list."""\n',
        encoding="utf-8",
    )
    (tests / "test_budget_show.py").write_text(
        '"""Story 2.1 (STEWRD-CAP-4): budget show."""\n',
        encoding="utf-8",
    )
    rows = {row["id"]: row for row in derived_oracle_rows(tmp_path)}
    assert "unit/test_keys_list.py" in rows["STEWRD-CAP-1"]["tests"]
    assert "unit/test_budget_show.py" in rows["STEWRD-CAP-4"]["tests"]
    assert "unit/test_budget_show.py" not in rows["STEWRD-CAP-1"]["tests"]


def test_flag_on_ci_loader_reads_the_per_workflow_files(flag_on: None, tmp_path: Path) -> None:
    write_ci_surface(
        tmp_path,
        "pages.yml",
        {"id": "pages", "workflow": "pages.yml", "kind": "workflow", "state": "live"},
    )
    loaded = load_ci_surfaces(tmp_path)
    ids = {row["id"] for row in loaded["surfaces"]}
    assert ids == {"pages"}
    assembled = tmp_path / "docs" / "governance" / "ci-surfaces.yaml"
    assert assembled.is_file()
    data = yaml.safe_load(assembled.read_text(encoding="utf-8"))
    assert {row["id"] for row in data["surfaces"]} == {"pages"}
