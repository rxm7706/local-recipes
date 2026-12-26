"""Story 121.1 (CUTOVR-CAP-9, CAPBLT-CAP-1): the capability ledger's generator derives its rows from the live
capabilities and keeps every decided field.

A live capability is a requirement line (``- <PREFIX>-CAP-<n>:``) of a live initiative ticket, joined to its Spec,
handle and marker by the capability id map; a row's id is the map's prefixed id and its ``path`` the ticket (Story
165.7, STEWRD-CAP-198). A fixture writes its capabilities in ``cutover_ledger_testkit``'s notation, and ``_spec`` puts
them in a kit-built store and a fixture id map.

Every tree here is a fixture under ``tmp_path``: this module never reads the repository, so it runs in steward's
package half.
"""

from __future__ import annotations

import subprocess
from datetime import date
from pathlib import Path
from typing import Any

import pytest
import yaml
from cutover_ledger_testkit import capabilities
from pyforge.core import planning_store
from pyforge.core.process import ProcessError, ProcessResult
from pyforge.testing_kit import ticket_store as kit

from pyforge.steward import cutover_ledger as cl
from pyforge.steward.cutover_ledger import (
    CutoverLedgerError,
    LedgerReport,
    append,
    live_caps,
    live_specs,
    marker,
    regenerate,
    requirement_ids,
    unmapped,
)

TODAY = date(2026, 11, 10)
SHA = "0123abcd"
# Story 124.2: tracked paths are spelled as joins here -- steward's trigger-map scan counts a bare
# tracked-path literal as a read of the live tree, and this module reads none.
LEDGER = Path("docs", "foundry", "capability-ledger.yaml")
ID_MAP = Path("docs", "foundry", "capability-id-map.yaml")

#: The fixture map's prefix table: (Spec, id space) -> prefix.
PREFIX = {
    ("pyforge-atlas", ""): "ATLAS",
    ("pyforge-scribe", ""): "SCRIBE",
    ("pyforge-steward", ""): "STEWRD",
    ("pyforge-unifying-strategy", ""): "UNIFY",
    ("pyforge-unifying-strategy", "pap"): "PLTFRM",
    ("pyforge-unifying-strategy", "daf"): "ACCEL",
    ("python-foundry-cutover", ""): "CUTOVR",
    ("feature-flag-governance", ""): "FTFLAG",
    ("draft-one", ""): "DRAFT",
    ("shipped-one", ""): "SHIPD",
    ("no-status", ""): "NOSTAT",
    ("listy", ""): "LISTY",
    ("a-spec", "pap"): "SHARED",
    ("b-spec", "pap"): "SHARED",
}
_TREES: dict[Path, dict[str, Any]] = {}


def _write(root: Path, rel: str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _initiative(project: str) -> str:
    return "guild" if project == "governance" else project.removeprefix("pyforge-")


def _ticket(root: Path, initiative: str) -> Path:
    folder = planning_store.initiative_dir(root, initiative)
    return folder / f"{folder.name}.md"


def _build(root: Path) -> None:
    tree = _TREES[root]
    kit.build_store(
        root,
        [
            kit.Initiative(
                name=name,
                frontmatter={"status": "ready"},
                body="## Requirements\n\n" + "\n".join(held["lines"]) + "\n\n## Constraints\n\n- none.\n",
            )
            for name, held in tree["initiatives"].items()
        ],
    )
    for name, held in tree["initiatives"].items():
        ticket = _ticket(root, name)
        text = ticket.read_text(encoding="utf-8")
        ticket.write_text(text.replace('status: "ready"', held["status"], 1), encoding="utf-8")
    _write(root, ID_MAP.as_posix(), yaml.safe_dump({"capabilities": tree["map"]}, sort_keys=False))


def _spec(root: Path, project: str, slug: str, body: str, status: str = "status: ready") -> str:
    """Put a Spec's capabilities into the fixture store: each is a requirement line of the project's initiative ticket
    and a row of the id map (its handle, its marker and its unprefixed ledger id). Returns the ticket's
    repository-relative path, the ``path`` of each of its rows."""
    tree = _TREES.setdefault(root, {"initiatives": {}, "map": []})
    initiative = _initiative(project)
    held = tree["initiatives"].setdefault(initiative, {"status": status, "lines": []})
    held["status"] = status
    for cap in capabilities(body):
        row_id = f"{PREFIX[(slug, cap.space)]}-CAP-{cap.n}"
        held["lines"].append(f"- {row_id}: {cap.handle} Success: it holds.")
        tree["map"].append(
            {
                "id": row_id,
                "spec": slug,
                "n": str(cap.n),
                "initiative": f"initiative-pyforge-{initiative}",
                "ledger": cap.ledger(slug),
                "handle": cap.handle,
                "marker": cap.marker,
            }
        )
    _build(root)
    return _ticket(root, initiative).relative_to(root).as_posix()


@pytest.fixture(autouse=True)
def _forget_trees() -> Any:
    yield
    _TREES.clear()


def _ledger(root: Path, rows: list[dict[str, Any]], **extra: Any) -> Path:
    doc: dict[str, Any] = {"schema": "pyforge.capability-ledger/v1", "capabilities": rows, **extra}
    return _write(root, LEDGER.as_posix(), yaml.safe_dump(doc, sort_keys=False))


def _rows(root: Path) -> dict[str, dict[str, Any]]:
    data = yaml.safe_load((root / LEDGER).read_text(encoding="utf-8"))
    return {row["id"]: row for row in data["capabilities"]}


def _regen(root: Path) -> LedgerReport:
    return regenerate(root, LEDGER, today=TODAY, source_sha=SHA)


ATLAS = (
    "- **CAP-1 — the DAG is the orchestrator.** (shipped 2026-09-09)\n"
    "- **CAP-2 — all IO is catalog-declared.** (ready 2026-10-18)\n"
)


# ---------------------------------------------------------------------------
# The named behaviours (Story 121.1 AC2)
# ---------------------------------------------------------------------------


def test_regenerate_is_idempotent_and_leaves_the_file_byte_identical(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    first = _regen(tmp_path)
    assert first.changed
    before = (tmp_path / LEDGER).read_bytes()
    again = regenerate(tmp_path, LEDGER, today=date(2027, 1, 1), source_sha="another-head")
    assert again == LedgerReport(changed=False)
    assert (tmp_path / LEDGER).read_bytes() == before


def test_append_is_idempotent_when_no_row_is_missing(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    _regen(tmp_path)
    before = (tmp_path / LEDGER).read_bytes()
    assert append(tmp_path, LEDGER, today=date(2027, 1, 1), source_sha="other") == LedgerReport(changed=False)
    assert (tmp_path / LEDGER).read_bytes() == before


def test_regenerate_adds_a_missing_row_defaulted_rebuild_planned(tmp_path: Path) -> None:
    rel = _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    _ledger(tmp_path, [{"id": "ATLAS-CAP-1", "mode": "A-only", "expiry": "steward:121.5"}])
    report = _regen(tmp_path)
    assert report.added == ("ATLAS-CAP-2",)
    rows = _rows(tmp_path)
    assert rows["ATLAS-CAP-2"] == {
        "id": "ATLAS-CAP-2",
        "spec": "pyforge-atlas",
        "station": "pyforge-atlas",
        "heading": "all IO is catalog-declared",
        "path": rel,
        "mode": "rebuild",
        "state": "planned",
        "defaulted": "2026-11-10",
    }
    assert rel == "/".join(
        ("_bmad-output", "program-pyforge", "tickets", "initiative-pyforge-atlas", "initiative-pyforge-atlas.md")
    )
    assert "defaulted" not in rows["ATLAS-CAP-1"]
    assert ("defaulted-row", "ATLAS-CAP-2") in report.events


def test_a_row_written_unprefixed_is_rekeyed_by_the_map_and_keeps_its_decided_fields(tmp_path: Path) -> None:
    """Story 165.7: a row keeps its Spec and its number, and only the written form of its id changes."""
    rel = _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    old_path = "gone/ticket.md"
    _ledger(
        tmp_path,
        [
            {"id": "pyforge-atlas:CAP-1", "path": old_path, "mode": "A-only", "expiry": "flip", "note": "kept"},
            {"id": "pyforge-atlas:CAP-2", "path": old_path, "mode": "B-only", "defaulted": "2026-11-01"},
        ],
    )
    report = _regen(tmp_path)
    assert (report.added, report.dropped, report.remoded) == ((), (), ())
    rows = _rows(tmp_path)
    assert list(rows) == ["ATLAS-CAP-1", "ATLAS-CAP-2"]
    assert rows["ATLAS-CAP-1"] == {
        "id": "ATLAS-CAP-1",
        "spec": "pyforge-atlas",
        "station": "pyforge-atlas",
        "heading": "the DAG is the orchestrator",
        "path": rel,
        "mode": "A-only",
        "expiry": "flip",
        "note": "kept",
    }
    assert rows["ATLAS-CAP-2"]["mode"] == "B-only" and rows["ATLAS-CAP-2"]["defaulted"] == "2026-11-01"
    assert _regen(tmp_path) == LedgerReport(changed=False)


def test_a_prefixed_row_wins_over_its_unprefixed_one(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    _ledger(
        tmp_path,
        [{"id": "ATLAS-CAP-1", "mode": "retire"}, {"id": "pyforge-atlas:CAP-1", "mode": "A-only", "expiry": "flip"}],
    )
    report = _regen(tmp_path)
    assert report.dropped == ("pyforge-atlas:CAP-1",)
    assert _rows(tmp_path)["ATLAS-CAP-1"]["mode"] == "retire"


def test_a_capability_of_an_id_space_takes_that_spaces_prefix(tmp_path: Path) -> None:
    body = (
        "- **pap:CAP-1 — The host renders from the accelerator shape.**\n"
        "- **CAP-1 — `django-pyforge`, the shared chrome.**\n"
    )
    _spec(tmp_path, "pyforge-steward", "pyforge-unifying-strategy", body)
    ids = [cap.id for cap in live_caps(tmp_path)]
    assert ids == ["PLTFRM-CAP-1", "UNIFY-CAP-1"]
    _regen(tmp_path)
    row = _rows(tmp_path)["PLTFRM-CAP-1"]
    assert row["spec"] == "pyforge-unifying-strategy"
    assert row["station"] == "pyforge-steward"
    assert row["heading"] == "The host renders from the accelerator shape"


def test_the_unprefixed_ledger_id_is_the_maps(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-steward", "pyforge-unifying-strategy", "- **CAP-20 — A start tool does the work.**\n")
    assert [(cap.id, cap.ledger) for cap in live_caps(tmp_path)] == [
        ("UNIFY-CAP-20", "pyforge-unifying-strategy:CAP-20")
    ]


def test_commented_status_reads_as_ready(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS, status="status: ready   # note")
    specs = live_specs(tmp_path)
    assert [(spec.slug, spec.status) for spec in specs] == [("pyforge-atlas", "ready")]
    _regen(tmp_path)
    assert set(_rows(tmp_path)) == {"ATLAS-CAP-1", "ATLAS-CAP-2"}


def test_quoted_expiry_and_dates_stay_quoted_strings(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    _write(
        tmp_path,
        LEDGER.as_posix(),
        "schema: pyforge.capability-ledger/v0\n"
        "updated: 2026-11-01\n"
        "capabilities:\n"
        "  - id: ATLAS-CAP-1\n"
        "    mode: A-only\n"
        '    expiry: "steward:44.10"\n'
        "  - id: ATLAS-CAP-2\n"
        "    mode: A-only\n"
        "    expiry: 2026-12-31\n",
    )
    _regen(tmp_path)
    text = (tmp_path / LEDGER).read_text(encoding="utf-8")
    assert 'expiry: "steward:44.10"' in text
    assert 'expiry: "2026-12-31"' in text
    assert 'updated: "2026-11-10"' in text
    assert f'source_sha: "{SHA}"' in text
    rows = _rows(tmp_path)
    assert rows["ATLAS-CAP-1"]["expiry"] == "steward:44.10"
    assert rows["ATLAS-CAP-2"]["expiry"] == "2026-12-31"


def test_retired_marker_remodes_a_row_to_retire(tmp_path: Path) -> None:
    body = (
        "- **CAP-18 — a never-built job.** ← spec-pyforge-atlas CAP-18 (retired 2026-11-10: never built)\n"
        "- **CAP-19 — RETIRED 2026-09-25 the legacy form.**\n"
        "- **CAP-20 — already retired.** (retired 2026-10-10)\n"
    )
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", body)
    _ledger(
        tmp_path,
        [
            {"id": "ATLAS-CAP-18", "mode": "rebuild", "state": "planned", "note": "kept"},
            {"id": "ATLAS-CAP-19", "mode": "A-only", "expiry": "flip", "pending_on": "x Q1"},
            {"id": "ATLAS-CAP-20", "mode": "retire"},
        ],
    )
    report = _regen(tmp_path)
    assert report.remoded == ("ATLAS-CAP-18", "ATLAS-CAP-19")
    rows = _rows(tmp_path)
    assert rows["ATLAS-CAP-18"]["mode"] == "retire"
    assert "state" not in rows["ATLAS-CAP-18"]
    assert rows["ATLAS-CAP-18"]["note"] == "kept"
    assert rows["ATLAS-CAP-19"]["mode"] == "retire"
    assert "expiry" not in rows["ATLAS-CAP-19"] and "pending_on" not in rows["ATLAS-CAP-19"]
    assert rows["ATLAS-CAP-20"]["mode"] == "retire"
    assert ("remoded-by-marker", "ATLAS-CAP-18") in report.events


def test_only_the_initiative_ticket_is_read_and_a_row_of_another_file_leaves(tmp_path: Path) -> None:
    """A copy of the ticket in a folder beside it holds no live capability."""
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    initiative = planning_store.initiative_dir(tmp_path, "atlas")
    copy = initiative / "kept" / f"{initiative.name}.md"
    copy.parent.mkdir()
    copy.write_text("---\nstatus: ready\n---\n\n## Requirements\n\n- ATLAS-CAP-9: old. Success: x.\n", "utf-8")
    rel = copy.relative_to(tmp_path).as_posix()
    _ledger(tmp_path, [{"id": "deck-lockstep:CAP-1", "path": rel, "mode": "rebuild"}])
    assert [spec.slug for spec in live_specs(tmp_path)] == ["pyforge-atlas"]
    assert [cap.id for cap in live_caps(tmp_path)] == ["ATLAS-CAP-1", "ATLAS-CAP-2"]
    report = _regen(tmp_path)
    assert report.dropped == ("deck-lockstep:CAP-1",)
    assert "kept" not in (tmp_path / LEDGER).read_text(encoding="utf-8")


def test_orphan_dropped_by_regenerate_but_kept_by_append(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    orphan = {"id": "ATLAS-CAP-99", "path": "gone/ticket.md", "mode": "rebuild", "state": "planned"}
    _ledger(tmp_path, [orphan])
    appended = append(tmp_path, LEDGER, today=TODAY, source_sha=SHA)
    assert appended.added == ("ATLAS-CAP-1", "ATLAS-CAP-2")
    assert appended.dropped == ()
    assert "ATLAS-CAP-99" in _rows(tmp_path)
    report = _regen(tmp_path)
    assert report.dropped == ("ATLAS-CAP-99",)
    assert ("orphan-dropped", "ATLAS-CAP-99") in report.events
    assert "ATLAS-CAP-99" not in _rows(tmp_path)


# ---------------------------------------------------------------------------
# The extract (extract.md)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("(ready 2026-11-10)", ("ready", "2026-11-10")),
        ("(ready 2026-11-10; not met: a run, DW-x-1)", ("ready", "2026-11-10")),
        ("(shipped 2026-09-09)", ("shipped", "2026-09-09")),
        ("(retired 2026-11-10: never built)", ("retired", "2026-11-10")),
        ("(retired 2026-08-21)", ("retired", "2026-08-21")),
        ("RETIRED 2026-09-25", ("retired", "2026-09-25")),
        ("(minted 2026-09-19 (evening); x) (shipped 2026-09-20)", ("shipped", "2026-09-20")),
    ],
)
def test_marker_reads_the_pinned_forms(text: str, expected: tuple[str, str]) -> None:
    assert marker(text) == expected


@pytest.mark.parametrize(
    ("text", "group"),
    [
        ("x (minted 2026-09-19 (evening); extends CAP-71)", "(minted 2026-09-19 (evening); extends CAP-71)"),
        ("(unbuilt)", "(unbuilt)"),
        ("(deleted 2026-10-01)", "(deleted 2026-10-01)"),
        ("(never built)", "(never built)"),
        ("(retired)", "(retired)"),
        ("(shipped; restored 2026-10-25: x)", "(shipped; restored 2026-10-25: x)"),
        ("(Shipped 2026-09-09)", "(Shipped 2026-09-09)"),
        ("(minted 2026-09-19 and never closed", "(minted 2026-09-19 and never closed"),
    ],
)
def test_marker_names_any_other_status_word_unknown(text: str, group: str) -> None:
    assert marker(text) == ("unknown", group)


@pytest.mark.parametrize("text", ["", "(Phase 0)", "2026-11-10 (The shared floor says what it is)"])
def test_marker_is_none_without_a_status(text: str) -> None:
    assert marker(text) is None


# ---------------------------------------------------------------------------
# The scope (extract.md § Scope)
# ---------------------------------------------------------------------------


def test_live_specs_keep_ready_and_in_progress_initiatives_in_roster_order(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-scribe", "pyforge-scribe", "- **CAP-1 — s.**\n", status="status: in-progress")
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    _spec(tmp_path, "pyforge-herald", "draft-one", "- **CAP-1 — d.**\n", status="status: draft")
    _spec(tmp_path, "pyforge-mason", "shipped-one", "- **CAP-1 — d.**\n", status="status: shipped")
    _spec(tmp_path, "pyforge-warden", "no-status", "- **CAP-1 — d.**\n", status="title: x")
    _spec(tmp_path, "pyforge-doctor", "listy", "- **CAP-1 — d.**\n", status="status: [ready]")
    _spec(tmp_path, "governance", "feature-flag-governance", "- **CAP-1 — g.**\n")
    for initiative, text in (
        ("marshal", "# no frontmatter\n\n## Requirements\n\n- MARSHL-CAP-1: n. Success: x.\n"),
        ("steward", "---\nstatus: ready\n## Requirements\n\n- STEWRD-CAP-1: n. Success: x.\n"),
    ):
        _write(tmp_path, _ticket(tmp_path, initiative).relative_to(tmp_path).as_posix(), text)
    specs = live_specs(tmp_path)
    assert [(spec.path.split("/")[-1], spec.station, spec.status) for spec in specs] == [
        ("initiative-pyforge-atlas.md", "pyforge-atlas", "ready"),
        ("initiative-pyforge-scribe.md", "pyforge-scribe", "in-progress"),
        ("initiative-pyforge-guild.md", "governance", "ready"),
    ]
    assert [cap.id for cap in live_caps(tmp_path)] == ["ATLAS-CAP-1", "ATLAS-CAP-2", "FTFLAG-CAP-1", "SCRIBE-CAP-1"]


def test_live_specs_refuse_a_frontmatter_that_is_not_yaml(tmp_path: Path) -> None:
    _write(tmp_path, _ticket(tmp_path, "guild").relative_to(tmp_path).as_posix(), "---\nstatus: [ready\n---\n")
    with pytest.raises(CutoverLedgerError, match="initiative-pyforge-guild.md: frontmatter is not YAML"):
        live_specs(tmp_path)


def test_live_caps_give_a_repeated_id_to_its_first_holder(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "a-spec", "- **pap:CAP-1 — first.**\n")
    _spec(tmp_path, "pyforge-steward", "b-spec", "- **pap:CAP-1 — second.**\n")
    (cap,) = live_caps(tmp_path)
    assert (cap.id, cap.spec, cap.heading, cap.station) == ("SHARED-CAP-1", "a-spec", "first", "pyforge-atlas")


def test_the_extract_joins_each_requirement_line_to_its_map_row(tmp_path: Path) -> None:
    rel = _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    first, second = live_caps(tmp_path)
    assert (first.id, first.spec, first.n, first.heading, first.path, first.marker, first.ledger) == (
        "ATLAS-CAP-1",
        "pyforge-atlas",
        1,
        "the DAG is the orchestrator",
        rel,
        ("shipped", "2026-09-09"),
        "pyforge-atlas:CAP-1",
    )
    assert (second.id, second.marker) == ("ATLAS-CAP-2", ("ready", "2026-10-18"))


def test_requirement_ids_read_only_the_requirements_section() -> None:
    text = (
        "---\nstatus: ready\n---\n\n# T\n\n- ATLAS-CAP-9: before the section. Success: x.\n\n"
        "## Requirements\n\n- ATLAS-REQ-1 (FR-1): an arrow ← ATLAS-CAP-1\n- ATLAS-CAP-1: one. Success: x.\n"
        "  - ATLAS-CAP-7: a sub-entry is not a line.\n- CAP-3: no prefix.\n- ATLAS-CAP-2 and ATLAS-CAP-1 are prose.\n"
        "- ATLAS-CAP-2: two. Success: y.\n\n### A sub-heading stays in the section\n\n- UNIFY-CAP-4: four.\n\n"
        "## Constraints\n\n- ATLAS-CAP-5: a constraint is not a requirement.\n"
    )
    assert requirement_ids(text) == ("ATLAS-CAP-1", "ATLAS-CAP-2", "UNIFY-CAP-4")


def test_unmapped_names_a_line_the_map_lacks_and_a_map_row_no_live_ticket_holds(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    _TREES[tmp_path]["initiatives"]["atlas"]["lines"].append("- ATLAS-CAP-3: not in the map. Success: x.")
    _TREES[tmp_path]["map"].append(
        {
            "id": "ATLAS-CAP-4",
            "spec": "pyforge-atlas",
            "n": "4",
            "initiative": "initiative-pyforge-atlas",
            "ledger": "pyforge-atlas:CAP-4",
            "handle": "held by no line",
            "marker": "",
        }
    )
    _build(tmp_path)
    assert [cap.id for cap in live_caps(tmp_path)] == ["ATLAS-CAP-1", "ATLAS-CAP-2"]
    assert unmapped(tmp_path) == (
        ("ATLAS-CAP-3", "a requirement line of initiative-pyforge-atlas.md the capability id map lacks"),
        ("ATLAS-CAP-4", "a capability id map row no live initiative ticket holds as a requirement line"),
    )


@pytest.mark.parametrize(
    ("text", "match"),
    [
        (None, "no capability id map"),
        ("capabilities: [\n", "not YAML"),
        ("capabilities: {id: x}\n", "capabilities is not a list"),
        ("capabilities:\n  - spec: x\n", "a row has no id"),
        ("capabilities:\n  - {id: ATLAS-CAP-1, n: one}\n", "ATLAS-CAP-1: n 'one' is not a number"),
    ],
)
def test_a_missing_or_unreadable_id_map_is_refused(tmp_path: Path, text: str | None, match: str) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    if text is None:
        (tmp_path / ID_MAP).unlink()
    else:
        _write(tmp_path, ID_MAP.as_posix(), text)
    with pytest.raises(CutoverLedgerError, match=match):
        live_caps(tmp_path)


def test_the_extract_path_names_the_companion_in_the_steward_initiative() -> None:
    assert cl.EXTRACT_PATH == "/".join(
        (
            "_bmad-output",
            "program-pyforge",
            "tickets",
            "initiative-pyforge-steward",
            "foundry-capability-ledger",
            "extract.md",
        )
    )
    assert cl.ID_MAP == ID_MAP


# ---------------------------------------------------------------------------
# The ledger file (modes.md § Schema v1)
# ---------------------------------------------------------------------------


def test_regenerate_rewrites_derived_fields_and_keeps_decided_ones(tmp_path: Path) -> None:
    rel = _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    decided = {
        "mode": "rebuild",
        "state": "rebuilding",
        "launch": True,
        "depends_on": ["CUTOVR-CAP-1"],
        "frozen_paths": ["src/x.py"],
        "note": "decided by hand",
        "zz_extra": "kept after the schema keys",
    }
    _ledger(
        tmp_path,
        [{"id": "ATLAS-CAP-1", "spec": "old", "station": "old", "heading": "stale", "path": "x", **decided}],
        never_move=True,
        story_44_1="blocked",
    )
    report = _regen(tmp_path)
    assert report.changed and report.added == ("ATLAS-CAP-2",)
    row = _rows(tmp_path)["ATLAS-CAP-1"]
    assert row == {
        "id": "ATLAS-CAP-1",
        "spec": "pyforge-atlas",
        "station": "pyforge-atlas",
        "heading": "the DAG is the orchestrator",
        "path": rel,
        **decided,
    }
    assert list(row)[-1] == "zz_extra"
    data = yaml.safe_load((tmp_path / LEDGER).read_text(encoding="utf-8"))
    assert list(data) == list(cl.HEADER_KEYS)
    assert data["schema"] == "pyforge.capability-ledger/v1"
    assert data["generated_by"] == "pyforge steward cutover plan"
    assert data["extract"] == cl.EXTRACT_PATH
    assert data["modes"] == list(cl.MODES)
    assert data["frozen_states"] == ["rebuilding"]


def test_regenerate_keeps_cells_and_the_leading_comments(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    cells = [
        {
            "id": "cell:conda-forge-expert/skill",
            "path": "/".join((".agents", "skills", "conda-forge-expert", "")),
            "mode": "A-only",
        },
        {"note": "n", "expiry": "mason:39.2", "mode": "A-only", "path": "p/", "id": "cell:conda-forge-expert/data"},
    ]
    path = _ledger(tmp_path, [], cells=cells)
    path.write_text("# Foundry capability ledger.\n# Second line\n" + path.read_text(encoding="utf-8"), "utf-8")
    _regen(tmp_path)
    text = (tmp_path / LEDGER).read_text(encoding="utf-8")
    assert text.startswith("# Foundry capability ledger.\n# Second line\nschema: pyforge.capability-ledger/v1\n")
    assert yaml.safe_load(text)["cells"] == cells
    assert 'expiry: "mason:39.2"' in text
    assert _regen(tmp_path) == LedgerReport(changed=False)


def test_regenerate_creates_a_missing_ledger_with_capabilities_in_order(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-steward", "python-foundry-cutover", "- **CAP-10 — ten.**\n- **CAP-9 — nine.**\n")
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    report = _regen(tmp_path)
    assert report.changed
    assert list(_rows(tmp_path)) == ["ATLAS-CAP-1", "ATLAS-CAP-2", "CUTOVR-CAP-9", "CUTOVR-CAP-10"]
    text = (tmp_path / LEDGER).read_text(encoding="utf-8")
    assert "capabilities:\n  - id: ATLAS-CAP-1\n" in text
    assert text.endswith("cells: []\n")


def test_regenerate_writes_an_absolute_ledger_path(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    target = tmp_path / "out" / "ledger.yaml"
    assert regenerate(tmp_path, target, today=TODAY, source_sha=SHA).changed
    assert target.is_file() and not (tmp_path / LEDGER).exists()


def test_regenerate_drops_a_repeated_row_and_keeps_the_first(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    _ledger(
        tmp_path,
        [
            {"id": "ATLAS-CAP-1", "mode": "A-only", "expiry": "flip"},
            {"id": "ATLAS-CAP-1", "mode": "retire"},
        ],
    )
    report = _regen(tmp_path)
    assert report.dropped == ("ATLAS-CAP-1",)
    assert _rows(tmp_path)["ATLAS-CAP-1"]["mode"] == "A-only"


def test_append_adds_a_retired_capability_as_retire_and_touches_no_other_row(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS + "- **CAP-3 — gone.** (retired 2026-11-10: never built)\n")
    _ledger(tmp_path, [{"id": "ATLAS-CAP-1", "heading": "stale on purpose", "mode": "rebuild"}])
    report = append(tmp_path, LEDGER, today=TODAY, source_sha=SHA)
    assert report.added == ("ATLAS-CAP-2", "ATLAS-CAP-3")
    assert report.remoded == ("ATLAS-CAP-3",)
    rows = _rows(tmp_path)
    assert rows["ATLAS-CAP-1"] == {
        "id": "ATLAS-CAP-1",
        "heading": "stale on purpose",
        "mode": "rebuild",
    }
    assert rows["ATLAS-CAP-3"]["mode"] == "retire"
    assert rows["ATLAS-CAP-3"]["defaulted"] == "2026-11-10"
    assert "state" not in rows["ATLAS-CAP-3"]


def test_append_adds_no_row_for_a_capability_held_in_the_form_of_before_the_move(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    _ledger(tmp_path, [{"id": "pyforge-atlas:CAP-1", "mode": "B-only"}])
    report = append(tmp_path, LEDGER, today=TODAY, source_sha=SHA)
    assert report.added == ("ATLAS-CAP-2",)
    assert set(_rows(tmp_path)) == {"pyforge-atlas:CAP-1", "ATLAS-CAP-2"}


def test_an_empty_ledger_file_is_an_empty_ledger(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    _write(tmp_path, LEDGER.as_posix(), "")
    assert _regen(tmp_path).added == ("ATLAS-CAP-1", "ATLAS-CAP-2")


@pytest.mark.parametrize(
    ("text", "match"),
    [
        ("capabilities: [\n", "not YAML"),
        ("- a list\n", "not a mapping"),
        ("capabilities: {id: x}\n", "capabilities is not a list of mappings"),
        ("cells: [one]\n", "cells is not a list of mappings"),
        ("capabilities:\n  - mode: rebuild\n", "a capabilities row has no id"),
    ],
)
def test_an_unreadable_ledger_is_refused_and_left_alone(tmp_path: Path, text: str, match: str) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    path = _write(tmp_path, LEDGER.as_posix(), text)
    for write_mode in (regenerate, append):
        with pytest.raises(CutoverLedgerError, match=match):
            write_mode(tmp_path, LEDGER, today=TODAY, source_sha=SHA)
    assert path.read_text(encoding="utf-8") == text


def test_source_sha_is_the_head_the_specs_were_read_at(tmp_path: Path) -> None:
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    git = ["git", "-C", str(tmp_path), "-c", "user.email=t@t", "-c", "user.name=t", "-c", "commit.gpgsign=false"]
    subprocess.run([*git, "init", "-q"], check=True)
    subprocess.run([*git, "add", "-A"], check=True)
    subprocess.run([*git, "commit", "-q", "--no-verify", "-m", "specs"], check=True)
    head = subprocess.run([*git, "rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
    regenerate(tmp_path, LEDGER, today=TODAY)
    assert yaml.safe_load((tmp_path / LEDGER).read_text(encoding="utf-8"))["source_sha"] == head


def test_source_sha_is_empty_off_a_git_checkout(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def no_git(*_args: Any, **_kwargs: Any) -> Any:
        raise ProcessError("git: not found")

    monkeypatch.setattr(cl.PosixProcess, "run", no_git)
    assert cl._head_sha(tmp_path) == ""
    monkeypatch.setattr(
        cl.PosixProcess,
        "run",
        lambda *a, **k: ProcessResult(returncode=128, stdout="", stderr="not a repo"),
    )
    _spec(tmp_path, "pyforge-atlas", "pyforge-atlas", ATLAS)
    append(tmp_path, LEDGER, today=TODAY)
    assert yaml.safe_load((tmp_path / LEDGER).read_text(encoding="utf-8"))["source_sha"] == ""


def test_the_report_names_each_row_it_moved() -> None:
    report = LedgerReport(changed=True, added=("a:CAP-1",), dropped=("b:CAP-2",), remoded=("c:CAP-3",))
    assert report.events == (
        ("defaulted-row", "a:CAP-1"),
        ("orphan-dropped", "b:CAP-2"),
        ("remoded-by-marker", "c:CAP-3"),
    )
    assert report.as_dict() == {"changed": True, "added": ["a:CAP-1"], "dropped": ["b:CAP-2"], "remoded": ["c:CAP-3"]}


def test_two_id_spaces_of_one_spec_are_two_capabilities(tmp_path: Path) -> None:
    """Operator ruling 2026-12-10 (bn): a ``daf:`` capability is a live one like any other."""
    body = (
        "- **pap:CAP-1 — The host renders from the accelerator shape.**\n- **daf:CAP-1 — the accelerator contract**\n"
    )
    _spec(tmp_path, "pyforge-steward", "pyforge-unifying-strategy", body)
    caps = live_caps(tmp_path)
    assert [cap.id for cap in caps] == ["ACCEL-CAP-1", "PLTFRM-CAP-1"]  # the extract sorts by path, prefix and number
    _regen(tmp_path)
    row = _rows(tmp_path)["ACCEL-CAP-1"]
    assert (row["spec"], row["station"], row["heading"]) == (
        "pyforge-unifying-strategy",
        "pyforge-steward",
        "the accelerator contract",
    )
