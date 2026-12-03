"""FR-7 / Story 30.2 — Guildhall generator must stay gone."""

from __future__ import annotations

from pathlib import Path

import pytest

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import board


def test_retired_console_ok_on_empty_tree(tmp_path: Path) -> None:
    findings = board.gather_dashboard_drift(tmp_path)
    assert len(findings) == 1
    assert findings[0].status is DoctorStatus.OK
    assert findings[0].source is Source.DASHBOARD_DRIFT


def test_reintroduced_generate_py_fails(tmp_path: Path) -> None:
    path = tmp_path / "docs" / "dashboard" / "generate.py"
    path.parent.mkdir(parents=True)
    path.write_text("# resurrected\n", encoding="utf-8")
    findings = board.gather_dashboard_drift(tmp_path)
    assert any(f.status is DoctorStatus.FAIL and "generate.py" in f.message for f in findings)


def test_reintroduced_data_js_fails(tmp_path: Path) -> None:
    path = tmp_path / "docs" / "dashboard" / "data.js"
    path.parent.mkdir(parents=True)
    path.write_text("window.DASHBOARD_DATA = {};\n", encoding="utf-8")
    findings = board.gather_dashboard_drift(tmp_path)
    assert any(f.status is DoctorStatus.FAIL and "data.js" in f.message for f in findings)


@pytest.mark.parametrize(
    "header",
    [
        "[feature.local-recipes.tasks.dashboard-gen]",
        # steward Story 159.4: the factory's tasks left `local-recipes`, so a retired task can return in any feature
        "[feature.cfe-tasks.tasks.dashboard-gen]",
        "[feature.guild-tasks.tasks.dashboard-gen]",
        "[tasks.dashboard-gen]",
        "[feature.cfe-tasks.target.linux-64.tasks.dashboard-gen]",
    ],
)
def test_reintroduced_pixi_task_fails(tmp_path: Path, header: str) -> None:
    (tmp_path / "pixi.toml").write_text(f'{header}\ncmd = "true"\n', encoding="utf-8")
    findings = board.gather_dashboard_drift(tmp_path)
    assert any(f.status is DoctorStatus.FAIL and "dashboard-gen" in f.message for f in findings)


@pytest.mark.parametrize(
    "body",
    [
        # the review of steward Epic 159: an inline key in a tasks table is a task too
        '[feature.guild-tasks.tasks]\ndashboard-gen = "true"\n',
        '[tasks]\ndashboard-gen = { cmd = "true" }\n',
        '[target.win-64.tasks]\ndashboard-gen = "true"\n',
    ],
)
def test_reintroduced_pixi_task_as_an_inline_key_fails(tmp_path: Path, body: str) -> None:
    (tmp_path / "pixi.toml").write_text(body, encoding="utf-8")
    findings = board.gather_dashboard_drift(tmp_path)
    assert any(f.status is DoctorStatus.FAIL and "dashboard-gen" in f.message for f in findings)


def test_a_task_that_only_names_a_retired_one_is_not_a_reintroduction(tmp_path: Path) -> None:
    (tmp_path / "pixi.toml").write_text(
        '[feature.guild-tasks.tasks.dashboard-gen-docs]\ncmd = "true"\n# [feature.cfe-tasks.tasks.dashboard-gen]\n',
        encoding="utf-8",
    )
    findings = board.gather_dashboard_drift(tmp_path)
    assert all(f.status is DoctorStatus.OK for f in findings)
