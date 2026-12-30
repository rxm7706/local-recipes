"""Story 243.1 (STEWRD-CAP-220): two capability mints touch different ledger files, and a landing
writes the derived row. Flag-on mint, ship and landing keep the assembled map and ledger current
for readers that still open those files.

The trees here are fixtures under ``tmp_path``. The mint and ship cases load
``scripts/bmad_v7_fold.py`` and ``_bmad/method/scripts/frontmatter.py``, so the module is
marked ``live_tree``.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest
import yaml
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.steward.capability_registries import (
    ledger_decision_path,
    map_decision_path,
    refresh_assembled_map,
    write_ledger_decision,
    write_map_decision,
)
from pyforge.steward.cutover_ledger import append, regenerate

pytestmark = pytest.mark.live_tree

LEDGER = Path("docs", "foundry", "capability-ledger.yaml")
ID_MAP = Path("docs", "foundry", "capability-id-map.yaml")
REPO = Path(__file__).resolve().parents[6]
FOLD = REPO / "scripts" / "bmad_v7_fold.py"
FRONTMATTER = REPO / "_bmad" / "method" / "scripts" / "frontmatter.py"


def _write(root: Path, rel: Path | str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _fold():
    spec = importlib.util.spec_from_file_location("bmad_v7_fold_derived", FOLD)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _assembled_map(root: Path) -> dict[str, dict]:
    held = yaml.safe_load((root / ID_MAP).read_text(encoding="utf-8"))
    return {row["id"]: row for row in held["capabilities"]}


def _assembled_ledger(root: Path) -> dict[str, dict]:
    held = yaml.safe_load((root / LEDGER).read_text(encoding="utf-8"))
    return {row["id"]: row for row in held["capabilities"]}


def _tree(root: Path, ids: tuple[str, ...], *, covering_done: bool = False) -> None:
    lines = "\n".join(f"- {cap_id}: {cap_id} holds. Success: it holds." for cap_id in ids)
    epics: tuple[kit.Epic, ...] = ()
    if covering_done:
        epics = (
            kit.Epic(
                id=1,
                title="cover",
                entries=(
                    kit.Entry(
                        id=1,
                        title="cover the capability",
                        covers=ids,
                        story={"status": "done"},
                        plan=kit.Plan(status="done"),
                    ),
                ),
            ),
        )
    kit.build_store(
        root,
        [
            kit.Initiative(
                name="steward",
                frontmatter={"status": "ready"},
                body=f"## Requirements\n\n{lines}\n\n## Constraints\n\n- none.\n",
                epics=epics,
            )
        ],
    )
    ticket = planning_store.initiative_dir(root, "steward") / "initiative-pyforge-steward.md"
    text = ticket.read_text(encoding="utf-8")
    ticket.write_text(text.replace('status: "ready"', "status: ready", 1), encoding="utf-8")
    rows = []
    for cap_id in ids:
        n = cap_id.rsplit("-", 1)[-1]
        rows.append(
            {
                "id": cap_id,
                "spec": "pyforge-steward",
                "n": n,
                "initiative": "initiative-pyforge-steward",
                "handle": f"{cap_id} holds",
                "marker": "(ready 2026-12-30)",
            }
        )
    _write(
        root,
        ID_MAP,
        yaml.safe_dump(
            {
                "schema": "pyforge.capability-id-map/v1",
                "prefixes": [
                    {
                        "prefix": "STEWRD",
                        "spec": "pyforge-steward",
                        "space": "CAP",
                        "initiative": "initiative-pyforge-steward",
                    }
                ],
                "capabilities": rows,
            },
            sort_keys=False,
        ),
    )
    _write(
        root,
        LEDGER,
        yaml.safe_dump({"schema": "pyforge.capability-ledger/v1", "capabilities": []}, sort_keys=False),
    )


@pytest.fixture
def flag_on(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "pyforge.core.flags.read_boolean",
        lambda key, default=False, **_: True if key == "pyforge.steward.derived_registries" else default,
    )


def test_two_unrelated_mints_touch_different_ledger_files(flag_on: None, tmp_path: Path) -> None:
    first = tmp_path / "one"
    second = tmp_path / "two"
    first.mkdir()
    second.mkdir()
    _tree(first, ("STEWRD-CAP-1",))
    _tree(second, ("STEWRD-CAP-2",))
    append(first, LEDGER)
    append(second, LEDGER)
    path_one = ledger_decision_path(first, "STEWRD-CAP-1")
    path_two = ledger_decision_path(second, "STEWRD-CAP-2")
    assert path_one.is_file()
    assert path_two.is_file()
    assert path_one.name != path_two.name
    assert "STEWRD-CAP-1" in _assembled_ledger(first)
    assert "STEWRD-CAP-2" in _assembled_ledger(second)
    assert not ledger_decision_path(first, "STEWRD-CAP-2").exists()
    assert not ledger_decision_path(second, "STEWRD-CAP-1").exists()


def test_a_landing_writes_the_derived_row(flag_on: None, tmp_path: Path) -> None:
    _tree(tmp_path, ("STEWRD-CAP-1",))
    write_ledger_decision(
        tmp_path,
        "STEWRD-CAP-1",
        {"mode": "rebuild", "state": "planned", "note": "kept"},
    )
    report = regenerate(tmp_path, LEDGER)
    assert "STEWRD-CAP-1" in report.added or report.changed
    path = ledger_decision_path(tmp_path, "STEWRD-CAP-1")
    held = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert held["id"] == "STEWRD-CAP-1"
    assert held["heading"]
    assert held["path"]
    assert held["spec"] == "pyforge-steward"
    assert held["note"] == "kept"
    assert "updated" not in held
    assert "source_sha" not in held


def test_flag_on_mint_writes_the_new_row_into_the_assembled_ledger(flag_on: None, tmp_path: Path) -> None:
    _tree(tmp_path, ("STEWRD-CAP-1",))
    append(tmp_path, LEDGER)
    assert ledger_decision_path(tmp_path, "STEWRD-CAP-1").is_file()
    assert "STEWRD-CAP-1" in _assembled_ledger(tmp_path)


def test_flag_on_append_row_writes_the_new_row_into_the_assembled_map(flag_on: None, tmp_path: Path) -> None:
    _tree(tmp_path, ("STEWRD-CAP-1", "STEWRD-CAP-2"))
    held = yaml.safe_load((tmp_path / ID_MAP).read_text(encoding="utf-8"))
    held["capabilities"] = [row for row in held["capabilities"] if row["id"] != "STEWRD-CAP-2"]
    (tmp_path / ID_MAP).write_text(yaml.safe_dump(held, sort_keys=False), encoding="utf-8")
    dest = tmp_path / "_bmad" / "method" / "scripts" / "frontmatter.py"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(FRONTMATTER.read_text(encoding="utf-8"), encoding="utf-8")
    _fold().append_rows(tmp_path, ["STEWRD-CAP-2"], today="2026-12-30")
    assert map_decision_path(tmp_path, "STEWRD-CAP-2").is_file()
    assert "STEWRD-CAP-2" in _assembled_map(tmp_path)


def test_flag_on_ship_updates_the_assembled_id_map_marker(flag_on: None, tmp_path: Path) -> None:
    _tree(tmp_path, ("STEWRD-CAP-1",), covering_done=True)
    write_map_decision(
        tmp_path,
        "STEWRD-CAP-1",
        {"handle": "STEWRD-CAP-1 holds", "marker": "(ready 2026-12-30)"},
    )
    _fold().ship_markers(tmp_path, ["STEWRD-CAP-1"], today="2026-12-30")
    per_cap = yaml.safe_load(map_decision_path(tmp_path, "STEWRD-CAP-1").read_text(encoding="utf-8"))
    assembled = _assembled_map(tmp_path)["STEWRD-CAP-1"]
    assert str(per_cap["marker"]).startswith("(shipped 2026-12-30")
    assert str(assembled["marker"]).startswith("(shipped 2026-12-30")


def test_landing_refreshes_the_assembled_id_map_from_the_per_capability_marker(flag_on: None, tmp_path: Path) -> None:
    _tree(tmp_path, ("STEWRD-CAP-1",))
    write_map_decision(
        tmp_path,
        "STEWRD-CAP-1",
        {"handle": "STEWRD-CAP-1 holds", "marker": "(shipped 2026-12-30)"},
    )
    write_ledger_decision(
        tmp_path,
        "STEWRD-CAP-1",
        {"mode": "rebuild", "state": "planned"},
    )
    regenerate(tmp_path, LEDGER)
    assembled = _assembled_map(tmp_path)["STEWRD-CAP-1"]
    assert str(assembled["marker"]).startswith("(shipped 2026-12-30")


def _fold_map(root: Path, cap_id: str = "STEWRD-CAP-1") -> str:
    text = (
        "# The capability id map fixture keeps the fold comment header.\n"
        'schema: "pyforge.capability-id-map/v1"\n'
        "prefixes:\n"
        '  - prefix: "STEWRD"\n'
        '    spec: "pyforge-steward"\n'
        '    space: "CAP"\n'
        '    initiative: "initiative-pyforge-steward"\n'
        "\n"
        "capabilities:\n"
        f'  - id: "{cap_id}"\n'
        '    spec: "pyforge-steward"\n'
        '    n: "1"\n'
        '    initiative: "initiative-pyforge-steward"\n'
        '    ledger: "pyforge-steward:CAP-1"\n'
        '    cited_as: ["spec-pyforge-steward CAP-1", "spec-pyforge-steward:CAP-1", "pyforge-steward:CAP-1"]\n'
        f'    handle: "{cap_id} holds"\n'
        '    marker: "(ready 2026-12-30)"\n'
        '    provenance: ""\n'
    )
    _write(root, ID_MAP, text)
    return text


def test_refresh_keeps_the_fold_map_format_and_rewrite_markers_still_finds_quoted_ids(
    flag_on: None, tmp_path: Path
) -> None:
    _tree(tmp_path, ("STEWRD-CAP-1",), covering_done=True)
    before = _fold_map(tmp_path)
    write_map_decision(
        tmp_path,
        "STEWRD-CAP-1",
        {
            "handle": "STEWRD-CAP-1 holds",
            "marker": "(ready 2026-12-30)",
            "ledger": "pyforge-steward:CAP-1",
            "cited_as": [
                "spec-pyforge-steward CAP-1",
                "spec-pyforge-steward:CAP-1",
                "pyforge-steward:CAP-1",
            ],
            "provenance": "",
        },
    )
    changed = refresh_assembled_map(tmp_path)
    after = (tmp_path / ID_MAP).read_text(encoding="utf-8")
    assert after.startswith("# The capability id map fixture keeps the fold comment header.\n")
    assert '  - id: "STEWRD-CAP-1"' in after
    assert "- id: STEWRD-CAP-1" not in after
    assert changed is False
    assert after == before
    write_map_decision(tmp_path, "STEWRD-CAP-1", {"marker": "(shipped 2026-12-30)"})
    assert refresh_assembled_map(tmp_path) is True
    shipped = (tmp_path / ID_MAP).read_text(encoding="utf-8")
    assert shipped.startswith("# The capability id map fixture keeps the fold comment header.\n")
    assert '  - id: "STEWRD-CAP-1"' in shipped
    rewritten, found = _fold().rewrite_markers(shipped, {"STEWRD-CAP-1": "(shipped 2026-12-30)"})
    assert found == []
    assert '    marker: "(shipped 2026-12-30)"' in rewritten
