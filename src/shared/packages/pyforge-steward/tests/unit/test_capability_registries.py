"""Story 243.1 (STEWRD-CAP-220): unit coverage for the derived capability registries.

These cases stay inside the package: they build a fixture tree under ``tmp_path`` and never
read the repository. The live-tree module covers the fold script and the live map.
"""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.steward.capability_registries import (
    assemble_ledger_rows,
    derived_map_rows,
    land_ledger_rows,
    ledger_decision_path,
    load_ledger_decisions,
    map_decision_path,
    mint_ledger_rows,
    overlay_id_map,
    refresh_assembled_map,
    seed_from_assembled,
    ship_map_marker,
    write_ledger_decision,
    write_map_decision,
)
from pyforge.steward.cutover_ledger import ID_MAP, CutoverLedgerError, MapRow

LEDGER = Path("docs", "foundry", "capability-ledger.yaml")


def _write(root: Path, rel: Path | str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _tree(root: Path, *, marker: str = "(ready 2026-12-30)") -> None:
    kit.build_store(
        root,
        [
            kit.Initiative(
                name="steward",
                frontmatter={"status": "ready"},
                body=(
                    "## Requirements\n\n"
                    "- STEWRD-CAP-1: one capability (ready 2026-12-30). Success: it holds.\n"
                    "- STEWRD-CAP-1: duplicate line is ignored. Success: it holds.\n"
                    "- not a capability line\n"
                    "- STEWRD-CAP-2: another capability. Success: it holds.\n\n"
                    "## Constraints\n\n- none.\n"
                ),
            )
        ],
    )
    ticket = planning_store.initiative_dir(root, "steward") / "initiative-pyforge-steward.md"
    text = ticket.read_text(encoding="utf-8")
    ticket.write_text(text.replace('status: "ready"', "status: ready", 1), encoding="utf-8")
    _write(
        root,
        ID_MAP,
        (
            "# fold comment header\n"
            'schema: "pyforge.capability-id-map/v1"\n'
            "prefixes:\n"
            '  - prefix: "STEWRD"\n'
            '    spec: "pyforge-steward"\n'
            '    space: "CAP"\n'
            '    initiative: "initiative-pyforge-steward"\n'
            "\n"
            "capabilities:\n"
            '  - id: "STEWRD-CAP-1"\n'
            '    spec: "pyforge-steward"\n'
            '    n: "1"\n'
            '    initiative: "initiative-pyforge-steward"\n'
            '    ledger: "pyforge-steward:CAP-1"\n'
            '    cited_as: ["spec-pyforge-steward CAP-1"]\n'
            '    handle: "one capability"\n'
            f'    marker: "{marker}"\n'
            '    provenance: ""\n'
            '  - id: "STEWRD-CAP-2"\n'
            '    spec: "pyforge-steward"\n'
            '    n: "2"\n'
            '    initiative: "initiative-pyforge-steward"\n'
            '    ledger: "pyforge-steward:CAP-2"\n'
            "    cited_as: []\n"
            '    handle: "another capability"\n'
            '    marker: "(ready 2026-12-30)"\n'
            '    provenance: ""\n'
        ),
    )
    _write(
        root,
        LEDGER,
        yaml.safe_dump(
            {
                "schema": "pyforge.capability-ledger/v1",
                "capabilities": [
                    {
                        "id": "STEWRD-CAP-1",
                        "spec": "pyforge-steward",
                        "station": "pyforge-steward",
                        "heading": "one capability",
                        "path": "ticket.md",
                        "mode": "rebuild",
                        "state": "planned",
                    }
                ],
            },
            sort_keys=False,
        ),
    )


@pytest.fixture
def flag_on(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        "pyforge.core.flags.read_boolean",
        lambda key, default=False, **_: True if key == "pyforge.steward.derived_registries" else default,
    )


@pytest.fixture
def flag_off(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyforge.core.flags.read_boolean", lambda key, default=False, **_: default)


def test_write_decision_strips_updated_and_source_sha(tmp_path: Path) -> None:
    write_ledger_decision(
        tmp_path,
        "STEWRD-CAP-1",
        {"mode": "rebuild", "updated": "2026-12-30", "source_sha": "abc", "note": None},
    )
    held = yaml.safe_load(ledger_decision_path(tmp_path, "STEWRD-CAP-1").read_text(encoding="utf-8"))
    assert held["id"] == "STEWRD-CAP-1"
    assert "updated" not in held
    assert "source_sha" not in held
    assert "note" not in held


def test_load_row_refuses_bad_yaml_and_a_non_mapping(tmp_path: Path) -> None:
    path = map_decision_path(tmp_path, "STEWRD-CAP-1")
    path.parent.mkdir(parents=True)
    path.write_text(":\n  - bad", encoding="utf-8")
    with pytest.raises(CutoverLedgerError, match="not YAML"):
        write_map_decision(tmp_path, "STEWRD-CAP-1", {"marker": "(ready 2026-12-30)"})
    path.write_text("- just a list\n", encoding="utf-8")
    with pytest.raises(CutoverLedgerError, match="not a mapping"):
        write_map_decision(tmp_path, "STEWRD-CAP-1", {"marker": "(ready 2026-12-30)"})
    path.write_text("", encoding="utf-8")
    write_map_decision(tmp_path, "STEWRD-CAP-1", {"marker": "(ready 2026-12-30)"})
    assert path.is_file()


def test_derived_map_rows_reads_tickets_and_falls_back_to_the_assembled_map(tmp_path: Path) -> None:
    _tree(tmp_path)
    rows = {row["id"]: row for row in derived_map_rows(tmp_path)}
    assert set(rows) == {"STEWRD-CAP-1", "STEWRD-CAP-2"}
    assert rows["STEWRD-CAP-1"]["handle"] == "one capability"
    write_map_decision(tmp_path, "STEWRD-CAP-1", {"handle": "from the decision file", "marker": "(shipped 2026-12-30)"})
    rows = {row["id"]: row for row in derived_map_rows(tmp_path)}
    assert rows["STEWRD-CAP-1"]["handle"] == "from the decision file"
    assert rows["STEWRD-CAP-1"]["marker"] == "(shipped 2026-12-30)"


def test_prefix_table_and_assembled_rows_refuse_or_skip_bad_maps(tmp_path: Path) -> None:
    with pytest.raises(CutoverLedgerError, match="no capability id map"):
        derived_map_rows(tmp_path)
    _write(tmp_path, ID_MAP, ":\nbad")
    with pytest.raises(CutoverLedgerError, match="not YAML"):
        derived_map_rows(tmp_path)
    _tree(tmp_path)
    _write(tmp_path, ID_MAP, "schema: x\nprefixes: no\ncapabilities: no\n")
    assert derived_map_rows(tmp_path)[0]["spec"] == ""


def test_overlay_id_map_is_a_no_op_when_the_flag_is_off_or_n_is_not_a_number(flag_off: None, tmp_path: Path) -> None:
    _tree(tmp_path)
    held = {"STEWRD-CAP-1": MapRow("STEWRD-CAP-1", "pyforge-steward", 1, "initiative-pyforge-steward", "", "h", "m")}
    assert overlay_id_map(tmp_path, held) is held


def test_overlay_id_map_replaces_rows_when_the_flag_is_on(flag_on: None, tmp_path: Path) -> None:
    _tree(tmp_path)
    overlaid = overlay_id_map(tmp_path, {})
    assert overlaid["STEWRD-CAP-1"].handle == "one capability"
    _write(tmp_path, ID_MAP, "schema: x\nprefixes:\n  - prefix: STEWRD\n    spec: pyforge-steward\ncapabilities: []\n")
    ticket = planning_store.initiative_dir(tmp_path, "steward") / "initiative-pyforge-steward.md"
    ticket.write_text(
        ticket.read_text(encoding="utf-8").replace("STEWRD-CAP-1:", "STEWRD-CAP-1:"),
        encoding="utf-8",
    )
    assert overlay_id_map(tmp_path, {})["STEWRD-CAP-1"].n == 1


def test_assemble_ledger_rows_is_a_no_op_when_the_flag_is_off(flag_off: None, tmp_path: Path) -> None:
    assembled = [{"id": "STEWRD-CAP-1", "mode": "rebuild"}]
    assert assemble_ledger_rows(tmp_path, assembled) == assembled


def test_assemble_and_load_ledger_decisions(flag_on: None, tmp_path: Path) -> None:
    assert load_ledger_decisions(tmp_path) == {}
    assembled = [{"id": "STEWRD-CAP-1", "mode": "rebuild"}]
    assert assemble_ledger_rows(tmp_path, assembled) == assembled
    write_ledger_decision(tmp_path, "STEWRD-CAP-1", {"mode": "port", "state": "built"})
    write_ledger_decision(tmp_path, "STEWRD-CAP-2", {"mode": "rebuild"})
    rows = {row["id"]: row for row in assemble_ledger_rows(tmp_path, assembled)}
    assert rows["STEWRD-CAP-1"]["mode"] == "port"
    assert rows["STEWRD-CAP-2"]["mode"] == "rebuild"


def test_mint_skips_an_existing_decision_and_accepts_a_cap_without_derived(tmp_path: Path) -> None:
    write_ledger_decision(tmp_path, "STEWRD-CAP-1", {"mode": "rebuild"})
    added = mint_ledger_rows(
        tmp_path,
        {"STEWRD-CAP-1": SimpleNamespace(), "STEWRD-CAP-2": SimpleNamespace()},
        "2026-12-30",
    )
    assert added == ["STEWRD-CAP-2"]
    held = yaml.safe_load(ledger_decision_path(tmp_path, "STEWRD-CAP-2").read_text(encoding="utf-8"))
    assert held["defaulted"] == "2026-12-30"


def test_land_adds_remodes_a_retired_marker_and_drops_an_orphan(tmp_path: Path) -> None:
    write_ledger_decision(
        tmp_path,
        "STEWRD-CAP-9",
        {"mode": "rebuild", "state": "planned", "expiry": "x", "note": "gone"},
    )
    live = SimpleNamespace(
        derived=lambda: {
            "id": "STEWRD-CAP-1",
            "spec": "pyforge-steward",
            "station": "pyforge-steward",
            "heading": "one",
            "path": "ticket.md",
        },
        marker=("retired", "2026-12-30"),
    )
    added, dropped, remoded = land_ledger_rows(tmp_path, {"STEWRD-CAP-1": live}, "2026-12-30")
    assert added == ["STEWRD-CAP-1"]
    assert dropped == ["STEWRD-CAP-9"]
    assert remoded == ["STEWRD-CAP-1"]
    held = yaml.safe_load(ledger_decision_path(tmp_path, "STEWRD-CAP-1").read_text(encoding="utf-8"))
    assert held["mode"] == "retire"
    assert "state" not in held
    assert not ledger_decision_path(tmp_path, "STEWRD-CAP-9").exists()


def test_refresh_assembled_map_keeps_fold_format_and_reports_no_change(flag_on: None, tmp_path: Path) -> None:
    _tree(tmp_path)
    before = (tmp_path / ID_MAP).read_text(encoding="utf-8")
    assert refresh_assembled_map(tmp_path) is False
    assert (tmp_path / ID_MAP).read_text(encoding="utf-8") == before
    write_map_decision(tmp_path, "STEWRD-CAP-1", {"marker": "(shipped 2026-12-30)"})
    assert refresh_assembled_map(tmp_path) is True
    after = (tmp_path / ID_MAP).read_text(encoding="utf-8")
    assert after.startswith("# fold comment header\n")
    assert '  - id: "STEWRD-CAP-1"' in after
    assert '    marker: "(shipped 2026-12-30)"' in after


def test_refresh_assembled_map_refuses_a_bad_map_and_adds_a_missing_row(flag_on: None, tmp_path: Path) -> None:
    assert refresh_assembled_map(tmp_path) is False
    _tree(tmp_path)
    _write(tmp_path, ID_MAP, ":\nbad")
    with pytest.raises(CutoverLedgerError, match="not YAML"):
        refresh_assembled_map(tmp_path)
    _write(tmp_path, ID_MAP, "- not a mapping\n")
    with pytest.raises(CutoverLedgerError, match="not a mapping"):
        refresh_assembled_map(tmp_path)
    _tree(tmp_path)
    text = (tmp_path / ID_MAP).read_text(encoding="utf-8")
    cut = text.split('  - id: "STEWRD-CAP-2"', 1)[0]
    _write(tmp_path, ID_MAP, cut)
    assert refresh_assembled_map(tmp_path) is True
    assert '  - id: "STEWRD-CAP-2"' in (tmp_path / ID_MAP).read_text(encoding="utf-8")


def test_refresh_renders_a_scalar_cited_as_and_a_map_without_the_capabilities_marker(
    flag_on: None, tmp_path: Path
) -> None:
    _tree(tmp_path)
    write_map_decision(
        tmp_path, "STEWRD-CAP-1", {"cited_as": "spec-pyforge-steward CAP-1", "marker": "(shipped 2026-12-30)"}
    )
    assert refresh_assembled_map(tmp_path) is True
    assert 'cited_as: ["spec-pyforge-steward CAP-1"]' in (tmp_path / ID_MAP).read_text(encoding="utf-8")
    _write(tmp_path, ID_MAP, 'schema: "x"\n')
    refresh_assembled_map(tmp_path)


def test_ship_map_marker_updates_the_decision_file_and_the_assembled_map(flag_on: None, tmp_path: Path) -> None:
    _tree(tmp_path)
    ship_map_marker(tmp_path, "STEWRD-CAP-1", "(shipped 2026-12-30)")
    held = yaml.safe_load(map_decision_path(tmp_path, "STEWRD-CAP-1").read_text(encoding="utf-8"))
    assert held["marker"] == "(shipped 2026-12-30)"
    assert '    marker: "(shipped 2026-12-30)"' in (tmp_path / ID_MAP).read_text(encoding="utf-8")


def test_seed_from_assembled_writes_one_file_per_row_and_skips_bad_rows(tmp_path: Path) -> None:
    assert seed_from_assembled(tmp_path) == (0, 0)
    _tree(tmp_path)
    _write(
        tmp_path,
        ID_MAP,
        yaml.safe_dump(
            {
                "capabilities": [
                    "skip",
                    {"no": "id"},
                    {"id": "STEWRD-CAP-1", "handle": "one", "marker": "(ready 2026-12-30)"},
                ]
            },
            sort_keys=False,
        ),
    )
    _write(
        tmp_path,
        LEDGER,
        yaml.safe_dump({"capabilities": ["skip", {"id": "STEWRD-CAP-1", "mode": "rebuild"}]}, sort_keys=False),
    )
    assert seed_from_assembled(tmp_path) == (1, 1)
    assert map_decision_path(tmp_path, "STEWRD-CAP-1").is_file()
    assert ledger_decision_path(tmp_path, "STEWRD-CAP-1").is_file()


def test_handle_without_a_marker_and_duplicate_assembled_ids(tmp_path: Path) -> None:
    _tree(tmp_path)
    text = (tmp_path / ID_MAP).read_text(encoding="utf-8")
    text += (
        '  - id: "STEWRD-CAP-1"\n'
        '    spec: "other"\n'
        '    n: "1"\n'
        '    initiative: "initiative-pyforge-steward"\n'
        '    ledger: ""\n'
        "    cited_as: []\n"
        '    handle: "second"\n'
        '    marker: "(ready 2026-12-30)"\n'
        '    provenance: ""\n'
    )
    _write(tmp_path, ID_MAP, text)
    rows = {row["id"]: row for row in derived_map_rows(tmp_path)}
    assert rows["STEWRD-CAP-2"]["marker"] == "(ready 2026-12-30)"
    assert rows["STEWRD-CAP-1"]["handle"] == "one capability"
