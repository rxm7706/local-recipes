"""Story 243.2 (STEWRD-CAP-220): a pixi task edit changes only pixi.toml among the pixi-derived
pages, and two unrelated CI job edits touch different registry files.

Story 211.10 (STEWRD-CAP-217): ``oracle_decision_path`` writes a file name Windows can hold.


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
    load_budgets,
    load_ci_surfaces,
    oracle_decision_path,
    pixi_task_edit_paths,
    refresh_assembled_budgets,
    refresh_assembled_ci,
    refresh_pixi_derived_pages,
    write_budget_row,
    write_ci_surface,
    write_oracle_decision,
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


def _stub_pixi_generators(root: Path) -> None:
    scripts = root / "scripts"
    scripts.mkdir(parents=True, exist_ok=True)
    (scripts / "docs_pixi_tasks.py").write_text(
        "from pathlib import Path\n"
        "Path('docs/how-to/pixi-tasks.md').write_text('regenerated pixi-tasks\\n', encoding='utf-8')\n",
        encoding="utf-8",
    )
    (scripts / "docs_environments.py").write_text(
        "from pathlib import Path\n"
        "Path('docs/reference/environments.md').write_text('regenerated environments\\n', encoding='utf-8')\n",
        encoding="utf-8",
    )
    (scripts / "pixi_env_matrix.py").write_text(
        "from pathlib import Path\n"
        "Path('docs/dreams/pyforge-unifying-strategy.md').write_text('regenerated matrix\\n', encoding='utf-8')\n",
        encoding="utf-8",
    )


def test_a_pixi_task_edit_changes_only_pixi_toml_among_pixi_derived_pages(flag_on: None, tmp_path: Path) -> None:
    assert FLAG == "pyforge.steward.derived_registries"
    _write(
        tmp_path,
        "pixi.toml",
        '[feature.guild-tasks.tasks.demo]\ndescription = "one"\ncmd = "true"\n',
    )
    for rel in PIXI_DERIVED_PAGES:
        _write(tmp_path, rel, f"generated from pixi.toml: {rel}\n")
    _stub_pixi_generators(tmp_path)
    before = {rel: (tmp_path / rel).read_bytes() for rel in PIXI_DERIVED_PAGES}
    (tmp_path / "pixi.toml").write_text(
        '[feature.guild-tasks.tasks.demo]\ndescription = "two"\ncmd = "true"\n',
        encoding="utf-8",
    )
    ran = refresh_pixi_derived_pages(tmp_path)
    changed = pixi_task_edit_paths(tmp_path)
    assert ran == ()
    assert changed == ("pixi.toml",)
    for rel in PIXI_DERIVED_PAGES:
        assert (tmp_path / rel).read_bytes() == before[rel]


def test_two_unrelated_ci_job_edits_touch_different_registry_files(flag_on: None, tmp_path: Path) -> None:
    write_ci_surface(
        tmp_path,
        "pages.yml",
        {"id": "pages", "workflow": "pages.yml", "kind": "workflow"},
    )
    pages = ci_surface_path(tmp_path, "pages.yml")
    pages_before = pages.read_bytes()
    write_ci_surface(
        tmp_path,
        "detectors.yml",
        {"id": "detectors", "workflow": "detectors.yml", "kind": "workflow"},
    )
    detectors = ci_surface_path(tmp_path, "detectors.yml")
    assert pages.is_file()
    assert detectors.is_file()
    assert pages != detectors
    assert pages.read_bytes() == pages_before
    write_budget_row(tmp_path, "pyforge-steward", "pyforge-steward-test@pyforge-steward", 10, 12)
    steward = budget_decision_path(tmp_path, "pyforge-steward")
    steward_before = steward.read_bytes()
    write_budget_row(tmp_path, "pyforge-herald", "pyforge-herald-test@pyforge-herald", 8, 9)
    herald = budget_decision_path(tmp_path, "pyforge-herald")
    assert steward.is_file()
    assert herald.is_file()
    assert steward != herald
    assert steward.read_bytes() == steward_before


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


def test_flag_off_oracle_write_updates_the_shared_map(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "pyforge.core.flags.read_boolean",
        lambda key, default=False, **_: False if key == _FLAG else default,
    )
    assembled = tmp_path.joinpath(
        "_bmad-output",
        "program-pyforge",
        "tickets",
        "initiative-pyforge-steward",
        "pyforge-steward",
        "oracle-map.md",
    )
    assembled.parent.mkdir(parents=True)
    assembled.write_text(
        "## Capabilities\n\n| Capability | Source modules | Proof | Tests | Notes |\n"
        "|---|---|---|---|---|\n| STEWRD-CAP-1 | `keys.py` | package | `unit/test_keys_list.py` | |\n",
        encoding="utf-8",
    )
    write_oracle_decision(
        tmp_path,
        "STEWRD-CAP-1",
        {"tests": ["unit/test_keys_list.py"], "notes": "held"},
    )
    assert not oracle_decision_path(tmp_path, "STEWRD-CAP-1").exists()
    assert not (assembled.parent / "oracle-map").exists()
    text = assembled.read_text(encoding="utf-8")
    assert "held" in text
    assert "`unit/test_keys_list.py`" in text
    assert "`keys.py`" in text


def test_flag_off_budget_write_keeps_the_shared_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "pyforge.core.flags.read_boolean",
        lambda key, default=False, **_: False if key == _FLAG else default,
    )
    assembled = tmp_path / "docs" / "governance" / "preflight-budgets.toml"
    assembled.parent.mkdir(parents=True)
    assembled.write_text(
        "# keep this comment\n[defaults]\nsingle_station = 90\nfull = 240\n\n"
        '[lanes]\n"pyforge-steward-test@pyforge-steward" = 10\n\n'
        '[work]\n"pyforge-steward-test@pyforge-steward" = 12\n',
        encoding="utf-8",
    )
    write_budget_row(tmp_path, "pyforge-steward", "pyforge-steward-test@pyforge-steward", 11, 13)
    assert not (tmp_path / "docs" / "governance" / "preflight-budgets").exists()
    text = assembled.read_text(encoding="utf-8")
    assert "# keep this comment" in text
    assert '"pyforge-steward-test@pyforge-steward" = 11' in text
    loaded = load_budgets(tmp_path)
    assert loaded["lanes"]["pyforge-steward-test@pyforge-steward"] == 11


def test_oracle_decision_path_writes_a_windows_file_name(tmp_path: Path) -> None:
    """STEWRD-CAP-217: the helper's file name holds no colon."""
    path = oracle_decision_path(tmp_path, "spec-pyforge-unifying-strategy:UNIFY-CAP-15")
    assert ":" not in path.name
    assert path.name == "spec-pyforge-unifying-strategy__UNIFY-CAP-15.yaml"


def test_assembled_refresh_preserves_ci_order_and_budget_comments(flag_on: None, tmp_path: Path) -> None:
    assembled_ci = tmp_path / "docs" / "governance" / "ci-surfaces.yaml"
    assembled_ci.parent.mkdir(parents=True)
    original_ci = (
        "version: 1\n"
        "conventions:\n"
        "  pause_prefix: PAUSE_\n"
        "  enable_prefix: ENABLE_\n"
        "  master: PAUSE_ALL_CI\n"
        "  dispatch_ignores_pauses: true\n"
        "grandfathered_names:\n"
        "- PAUSE_CONTAINER_BUILDS\n"
        "surfaces:\n"
        "- id: pages\n"
        "  workflow: pages.yml\n"
        "  kind: workflow\n"
        "  reason: folded into the station jobs of pyforge-station-tests.yml "
        "(Story 117.2, the gate reads the suite's own report)\n"
        "- id: detectors\n"
        "  workflow: detectors.yml\n"
        "  kind: workflow\n"
    )
    assembled_ci.write_text(original_ci, encoding="utf-8")
    split = tmp_path / "docs" / "governance" / "ci-surfaces"
    split.mkdir()
    (split / "pages.yaml").write_text(
        "workflow: pages.yml\nsurfaces:\n- id: pages\n  workflow: pages.yml\n  kind: workflow\n"
        "  reason: folded into the station jobs of pyforge-station-tests.yml "
        "(Story 117.2, the gate reads the suite's own report)\n",
        encoding="utf-8",
    )
    (split / "detectors.yaml").write_text(
        "workflow: detectors.yml\nsurfaces:\n- id: detectors\n  workflow: detectors.yml\n  kind: workflow\n",
        encoding="utf-8",
    )
    refresh_assembled_ci(tmp_path)
    refreshed = assembled_ci.read_text(encoding="utf-8")
    assert refreshed == original_ci
    budgets = tmp_path / "docs" / "governance" / "preflight-budgets.toml"
    original_budgets = (
        "# Per-lane preflight budgets\n# keep every comment\n\n"
        "[defaults]\nsingle_station = 90\nfull = 240\n\n"
        '[lanes]\n"pyforge-steward-test@pyforge-steward" = 10\n\n'
        '[work]\n"pyforge-steward-test@pyforge-steward" = 12\n'
    )
    budgets.write_text(original_budgets, encoding="utf-8")
    folder = tmp_path / "docs" / "governance" / "preflight-budgets"
    folder.mkdir()
    (folder / "pyforge-steward.toml").write_text(
        '[lanes]\n"pyforge-steward-test@pyforge-steward" = 10\n\n[work]\n"pyforge-steward-test@pyforge-steward" = 12\n',
        encoding="utf-8",
    )
    refresh_assembled_budgets(tmp_path)
    assert budgets.read_text(encoding="utf-8") == original_budgets


def test_ci_status_and_estate_verify_read_split_surfaces_when_flag_on(flag_on: None, tmp_path: Path) -> None:
    from pyforge.steward.ci import CiDeps, _load_registry
    from pyforge.steward.estate_verify import VerifyDeps, _load_ci_pauses

    assembled = tmp_path / "docs" / "governance" / "ci-surfaces.yaml"
    assembled.parent.mkdir(parents=True)
    assembled.write_text(
        "version: 1\nconventions: {}\ngrandfathered_names: []\nsurfaces:\n"
        "- id: pages\n  workflow: pages.yml\n  kind: workflow\n  state: live\n"
        "  switch: PAUSE_PAGES\n",
        encoding="utf-8",
    )
    split = tmp_path / "docs" / "governance" / "ci-surfaces"
    split.mkdir()
    (split / "pages.yaml").write_text(
        "workflow: pages.yml\nsurfaces:\n- id: pages\n  workflow: pages.yml\n  kind: ci-job\n"
        "  job: build\n  state: paused\n  switch: PAUSE_PAGES\n  paused_since: '2026-12-30'\n"
        "  local_twin: pages-build@site\n",
        encoding="utf-8",
    )
    loaded = _load_registry(CiDeps(root=tmp_path, runner=lambda *_a, **_k: None))
    states = {row["id"]: row.get("state") for row in loaded["surfaces"]}
    assert states["pages"] == "paused"
    pauses = _load_ci_pauses(VerifyDeps(root=tmp_path, runner=lambda *_a, **_k: None))
    assert pauses["pages-build@site"] == ("PAUSE_PAGES", "2026-12-30")
