"""The capability-ledger source: Stories 55.2, 35.1 and 56.2.

``CAPBLT-CAP-2``'s extract, ``DOCTOR-CAP-87``'s post-PIN rule and
``DOCTOR-CAP-95``'s row checks (Spec, heading, path, mode and the expiry clock). Every test builds
the tree it reads under ``tmp_path``: a v7 program store written by the testing kit's builder (marshal Story 139.3),
an id map in the tracked map's shape and a ledger, with made-up Spec names and an injected clock, so this module runs
in the package half on any root (doctor Story 83.3 restated the trees, which were v6 ``SPEC.md`` files and sprint
ledgers). The one read of this repository's own case list lives in ``test_live_capability_ledger_case_list.py``.
"""

from __future__ import annotations

import inspect
import json
from datetime import date, timedelta
from pathlib import Path

import pytest
import yaml
from pyforge.core import planning_store
from pyforge.core.cutover_root import CUTOVER_FLAG, LOCAL_DEV_RELATIVE
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import DoctorStatus, Finding, Source
from pyforge.doctor.sources import capability_ledger
from pyforge.doctor.sources.capability_ledger import (
    UNIQUE_WHY_FIXTURE_SENTENCE,
    extract_caps,
    gather,
    iter_live_specs,
    parse_case_list_ids,
)

_TODAY = date(2026, 11, 11)

_FIXTURE_SPEC = f"""---
spec: fixture-ledger-spec
status: ready
---

# SPEC — fixture

## Why

**A pain to solve.** {UNIQUE_WHY_FIXTURE_SENTENCE}

## Capabilities

- **CAP-9 — Example capability.**
  - **intent:** classify this heading extract only
  - **success:** CAP-9 is visible and Why is not stored
"""

# Made-up Spec names: nothing here names a tracked path. The row's path is the form the ledger's rows hold: the
# initiative ticket the Spec was folded into.
_SPEC_REL = "_bmad-output/program-pyforge/tickets/initiative-pyforge-fixture/initiative-pyforge-fixture.md"
_ROW_ID = "fixture-ledger-spec:CAP-9"
_HEADING = "Example capability"
#: The fixture Spec's capability line, in the form the fold writes it, and the id map's heading for it.
_CAP_LINE = "- FIXLED-CAP-9: classify this heading extract only. Success: CAP-9 is visible and Why is not stored"

#: The prefix table: the fixture Spec (in the station initiative ``doctor``), a cutover-shaped Spec whose ledger rows
#: carry a short prefix, a governance Spec in the guild's initiative, the ``daf`` id space, and the Spec whose
#: companions hold the 54.1 case list.
_PREFIXES: tuple[dict[str, str], ...] = (
    {"prefix": "FIXLED", "spec": "fixture-ledger-spec", "initiative": "doctor", "ledger_prefix": "fixture-ledger-spec"},
    {"prefix": "FIXCUT", "spec": "fixture-cutover", "initiative": "steward", "ledger_prefix": "fxc"},
    {"prefix": "FIXGOV", "spec": "fixture-governance", "initiative": "guild", "ledger_prefix": "fixture-governance"},
    {"prefix": "ACCEL", "spec": "fixture-unifying", "space": "daf", "initiative": "steward", "ledger_prefix": "daf"},
    {
        "prefix": "REGEN",
        "spec": "foundry-regenerate-not-fold",
        "initiative": "steward",
        "companions": "foundry-regenerate-not-fold",
        "ledger_prefix": "fnr",
    },
)
_HEADINGS = {
    "FIXLED-CAP-9": "Example capability.",
    "FIXCUT-CAP-2": "A cutover capability",
    "FIXGOV-CAP-5": "A governance capability",
    "ACCEL-CAP-1": "the accelerator contract",
    "REGEN-CAP-1": "the oracle",
}
#: What each test's tree holds, by root: each initiative's capability lines and each station's entry statuses.
_STATE: dict[Path, dict[str, dict[str, object]]] = {}


def _state(root: Path) -> dict[str, dict[str, object]]:
    return _STATE.setdefault(root, {"lines": {"doctor": [_CAP_LINE]}, "stations": {}, "specs": {"FIXLED": None}})


def _specs(root: Path, *prefixes: str) -> None:
    """Put the Specs of ``prefixes`` in the tree's prefix table (``FIXLED`` is always there)."""
    _state(root)["specs"].update(dict.fromkeys(prefixes))


def _lines(root: Path, initiative: str, *lines: str, replace: bool = False) -> None:
    """Give ``initiative``'s ticket ``lines`` (after its own, or instead with ``replace``) before ``_build``; the Spec
    of each prefixed capability id among them joins the prefix table."""
    held = _state(root)["lines"]
    held[initiative] = [*([] if replace else held.get(initiative, [])), *lines]
    _specs(root, *(line.split()[1].split("-")[0] for line in lines if line.split()[1].count("-") >= 2))


def _write_id_map(root: Path) -> None:
    prefixes = [
        {
            "prefix": row["prefix"],
            "spec": row["spec"],
            "space": row.get("space", "CAP"),
            "initiative": planning_store.initiative_dir(root, row["initiative"]).name,
            "companions": row.get("companions", "."),
            "cited_by": [f"spec-{row['spec']}"],
            "ledger_prefix": row["ledger_prefix"],
        }
        for row in _PREFIXES
        if row["prefix"] in _state(root)["specs"]
    ]
    capabilities = [{"id": ident, "handle": handle} for ident, handle in _HEADINGS.items()]
    path = root / "docs" / "foundry" / "capability-id-map.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump({"prefixes": prefixes, "capabilities": capabilities}), encoding="utf-8")


def _build(root: Path) -> Path:
    """Write the program store of ``root``'s state through the kit, and the id map beside it."""
    state = _state(root)
    names = ["doctor", "steward", "guild", *(name for name in state["stations"] if name not in ("doctor", "steward"))]
    initiatives = []
    for name in names:
        lines = state["lines"].get(name, [])
        statuses = state["stations"].get(name, {})
        by_epic: dict[int, list[kit.Entry]] = {}
        for ref, status in statuses.items():
            epic, entry = (int(part) for part in ref.split("."))
            by_epic.setdefault(epic, []).append(
                kit.Entry(id=entry, title=f"Story {epic}.{entry} of {name}", plan=kit.Plan(status=str(status)))
            )
        epics = tuple(
            kit.Epic(id=epic, title=f"Epic {epic} of {name}", entries=tuple(rows)) for epic, rows in by_epic.items()
        )
        body = "## Requirements\n\n" + "\n".join(lines) + "\n" if lines else ""
        initiatives.append(kit.Initiative(name=name, epics=epics, body=body))
    kit.build_store(root, initiatives)
    _write_id_map(root)
    return root


def _write_ledger(
    root: Path,
    capabilities: list[dict],
    source_sha: str = "",
    *,
    cells: list[dict] | None = None,
) -> None:
    path = root / "docs" / "foundry" / "capability-ledger.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    payload: dict = {
        "schema": "pyforge.capability-ledger/v1",
        "source_sha": source_sha,
        "capabilities": capabilities,
    }
    if cells is not None:
        payload["cells"] = cells
    path.write_text(yaml.safe_dump(payload, sort_keys=False), encoding="utf-8")


def _write_ledger_text(root: Path, text: str) -> None:
    path = root / "docs" / "foundry" / "capability-ledger.yaml"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _row(**extra: object) -> dict:
    row: dict = {
        "id": _ROW_ID,
        "spec": "fixture-ledger-spec",
        "station": "fixture-station",
        "heading": _HEADING,
        "path": _SPEC_REL,
        "mode": "rebuild",
    }
    row.update(extra)
    return row


def _a_only(expiry: object, **extra: object) -> dict:
    return _row(mode="A-only", expiry=expiry, **extra)


def _cell(expiry: object) -> dict:
    return {"id": "cell:fixture/skill", "path": ".fixture/skill/", "mode": "A-only", "expiry": expiry}


def _tree(root: Path, rows: list[dict], *, cells: list[dict] | None = None) -> Path:
    if "REGEN" in _state(root)["specs"]:
        rows = [*rows, {"id": "fnr:CAP-1", "heading": "the oracle", "path": _SPEC_REL, "mode": "rebuild"}]
    _build(root)
    _write_ledger(root, rows, cells=cells)
    return root


def _write_station_ledger(root: Path, station: str, statuses: dict[str, str]) -> None:
    """Give ``station``'s initiative an entry per v6 key (``<E>-<S>-<slug>``), its plan at the key's status; the tree
    is written by ``_tree``."""
    held = _state(root)["stations"].setdefault(station, {})
    for key, status in statuses.items():
        epic, story, _rest = key.split("-", 2)
        held[f"{epic}.{story}"] = status


def _write_flags(root: Path, variant: str) -> None:
    path = root / LOCAL_DEV_RELATIVE
    path.parent.mkdir(parents=True, exist_ok=True)
    flag = {
        "state": "ENABLED",
        "variants": {"local-recipes": "local-recipes", "foundry": "foundry"},
        "defaultVariant": variant,
    }
    path.write_text(json.dumps({"flags": {CUTOVER_FLAG: flag}}), encoding="utf-8")


def _judge(root: Path, today: date = _TODAY) -> tuple[Finding, ...]:
    return gather(root, today=today)


def _not_ok(findings: tuple[Finding, ...]) -> list[Finding]:
    return [f for f in findings if f.status is not DoctorStatus.OK]


def _kinds(findings: tuple[Finding, ...]) -> list[tuple[DoctorStatus, str]]:
    return [(f.status, f.evidence.get("kind", "")) for f in _not_ok(findings)]


def _only_ok(findings: tuple[Finding, ...]) -> bool:
    return [f.status for f in findings] == [DoctorStatus.OK]


# --- the extract (extract.md) ---------------------------------------------------------------------------------


def test_extract_sees_cap_9_not_unique_why_sentence():
    rows = extract_caps(_FIXTURE_SPEC)
    assert [(cap.n, cap.heading) for cap in rows] == [(9, "Example capability")]
    blob = "\n".join(f"{cap.heading}\n{cap.intent}\n{cap.success}" for cap in rows)
    assert UNIQUE_WHY_FIXTURE_SENTENCE not in blob
    assert "classify this heading extract only" in blob
    assert "CAP-9 is visible and Why is not stored" in blob


def test_extract_reads_the_three_heading_forms():
    # extract.md § Heading forms: the title inside the bold, the title after the dash, the `pap:` prefix; the dash
    # an em dash, an en dash or a hyphen; the marker and anything after the bold are not the heading.
    text = (
        "- **CAP-1 — Tracked ledger.** (shipped 2026-09-09)\n"
        "* **CAP-2 – en dash title** (ready 2026-10-01)\n"
        "  - **CAP-3 - hyphen title.***\n"
        "- **CAP-4** — plain title ← spec-x CAP-4 (shipped 2026-09-09)\n"
        "- **CAP-5** — plain with marker (retired 2026-11-10: never built)\n"
        "- **CAP-6** (shipped 2026-09-09)\n"
        "- **pap:CAP-1 — The host renders from the accelerator shape.**\n"
    )
    assert [(cap.prefix, cap.n, cap.heading) for cap in extract_caps(text)] == [
        ("", 1, "Tracked ledger"),
        ("", 2, "en dash title"),
        ("", 3, "hyphen title"),
        ("", 4, "plain title"),
        ("", 5, "plain with marker"),
        ("", 6, ""),
        ("pap", 1, "The host renders from the accelerator shape"),
    ]


def test_extract_ignores_bold_that_is_not_a_heading():
    text = (
        "- **CAP-62:** which duty moves the row?\n"
        "- **CAP-81 keeps the refusal semantics** of Story 17-1.\n"
        "- **CAP-5 (tasks move, never duplicate):** a task name exists once.\n"
        "Prose naming **CAP-9 — not at the line start**.\n"
    )
    assert extract_caps(text) == []


def test_extract_keeps_the_first_heading_of_a_number_and_prefix():
    text = "- **CAP-1 — first.**\n- **CAP-1 — second.**\n- **pap:CAP-1 — prefixed.**\n"
    assert [(cap.prefix, cap.n, cap.heading) for cap in extract_caps(text)] == [
        ("", 1, "first"),
        ("pap", 1, "prefixed"),
    ]


def test_extract_takes_intent_and_success_before_the_next_heading_or_section():
    text = (
        "- **CAP-1 — one.**\n"
        "  - **intent:** the first intent.\n"
        "  - **success:** the first success.\n"
        "  - **intent:** a second intent is not taken.\n"
        "- **CAP-2 — two.**\n"
        "  - **intent:** the second intent.\n"
        "\n## Constraints\n\n"
        "- **success:** a Constraint bullet is not CAP-2's success.\n"
    )
    first, second = extract_caps(text)
    assert (first.intent, first.success) == ("the first intent.", "the first success.")
    assert (second.intent, second.success) == ("the second intent.", "")


@pytest.mark.parametrize(
    ("row_id", "line", "expected"),
    [
        ("fixture-ledger-spec:CAP-9", None, "FIXLED-CAP-9"),
        ("FIXLED-CAP-9", None, "FIXLED-CAP-9"),
        ("fxc:CAP-2", "- FIXCUT-CAP-2: A cutover capability", "FIXCUT-CAP-2"),
        ("daf:CAP-1", "- ACCEL-CAP-1: the accelerator contract", "ACCEL-CAP-1"),
    ],
)
def test_a_row_id_resolves_through_the_prefix_table(tmp_path: Path, row_id: str, line: str | None, expected: str):
    """Doctor Story 83.3: the prefix table replaces the id rule (``fnd``/``fnr``/``fcl``, ``pap``/``daf``)."""
    if line is not None:
        _lines(tmp_path, "steward", line)
    heading = _HEADINGS[expected].rstrip(".")
    rows = [_row(id=row_id, heading=heading)] + ([_row()] if expected != "FIXLED-CAP-9" else [])
    _tree(tmp_path, rows)
    assert expected in [cap.cite_id for cap in iter_live_specs(tmp_path)]
    assert _only_ok(_judge(tmp_path))


def test_every_capability_line_of_every_initiative_is_live(tmp_path: Path):
    _lines(tmp_path, "guild", "- FIXGOV-CAP-5: A governance capability", "- FIXGOV-REQ-1 (FR-1): no capability")
    _build(tmp_path)
    assert [cap.cite_id for cap in iter_live_specs(tmp_path)] == ["FIXLED-CAP-9", "FIXGOV-CAP-5"]
    assert [cap.heading for cap in iter_live_specs(tmp_path)] == [_HEADING, "A governance capability"]


def test_parse_case_list_ids_reads_the_first_column():
    text = (
        "| id | slice | argv / nodeid | expected row | A-only expiry |\n"
        "|---|---|---|---|---|\n"
        "| k-core-cutover-default | core | node | pass | — |\n"
        "| k-steward-help | steward | node | pass | — |\n"
        "| not-a-case | x | y | z | — |\n"
    )
    assert parse_case_list_ids(text) == frozenset({"k-core-cutover-default", "k-steward-help"})


def test_module_never_calls_node_from_text_file():
    source = inspect.getsource(capability_ledger)
    assert "_node_from_text_file" not in source
    assert "20000" not in source


# --- DOCTOR-CAP-87 and the HARD findings it keeps -----------------------------------------------


def test_unclassified_cap_is_hard(tmp_path: Path):
    _tree(tmp_path, [])
    findings = _judge(tmp_path)
    fails = [f for f in findings if f.status is DoctorStatus.FAIL]
    assert fails
    assert any("unclassified" in f.message for f in fails)
    assert all(f.source is Source.CAPABILITY_LEDGER for f in findings)


def test_a_only_without_expiry_is_hard(tmp_path: Path):
    row = _row(mode="A-only")
    _tree(tmp_path, [row])
    findings = _judge(tmp_path)
    assert _kinds(findings) == [(DoctorStatus.FAIL, "undated-a-only")]
    assert "A-only without expiry" in findings[0].message


def test_classified_a_only_with_expiry_is_ok(tmp_path: Path):
    _tree(tmp_path, [_a_only("2026-12-31")])
    assert _only_ok(_judge(tmp_path))


def _write_case_list(root: Path, ids: tuple[str, ...] = ("k-core-cutover-default",)) -> None:
    """The case list, in the companions folder of the Spec that holds it; that Spec joins the tree with its one
    capability, and ``_tree`` gives it its row."""
    _lines(root, "steward", "- REGEN-CAP-1: the oracle")
    path = planning_store.initiative_dir(root, "steward") / "foundry-regenerate-not-fold" / "case-list.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = "\n".join(f"| {cid} | core | node | pass | — |" for cid in ids)
    path.write_text(
        "# Thin oracle\n\n| id | slice | argv / nodeid | expected row | A-only expiry |\n"
        "|---|---|---|---|---|\n"
        f"{rows}\n",
        encoding="utf-8",
    )


def test_verified_without_case_id_is_hard(tmp_path: Path):
    _write_case_list(tmp_path)
    _tree(tmp_path, [_row(state="verified-in-foundry")])
    findings = _judge(tmp_path)
    fails = [f for f in findings if f.status is DoctorStatus.FAIL]
    assert any("without a case-list id" in f.message for f in fails)


def test_verified_with_listed_id_is_not_hard_for_this_reason(tmp_path: Path):
    _write_case_list(tmp_path)
    _tree(tmp_path, [_row(state="verified-in-foundry", case_id="k-core-cutover-default")])
    findings = _judge(tmp_path)
    assert not any(f.evidence.get("kind", "").startswith("verified-") for f in findings)
    assert _only_ok(findings)


def test_verified_frame_preflight_is_hard(tmp_path: Path):
    _write_case_list(tmp_path)
    # A made-up Frame path: a Frame pre-flight is never a case-list id.
    _tree(tmp_path, [_row(state="verified-in-foundry", case_id="docs/foundry/frames/fixture.frame.md")])
    findings = _judge(tmp_path)
    fails = [f for f in findings if f.status is DoctorStatus.FAIL]
    assert any("not a 54.1 case-list id" in f.message for f in fails)


def test_a_capability_the_id_map_does_not_carry_without_a_row_is_append(tmp_path: Path):
    """Post-PIN on the converted store: the id map carries every capability the fold carried, so a capability line
    it does not carry was minted after the PIN (doctor Story 83.3)."""
    _lines(tmp_path, "doctor", "- FIXLED-CAP-11: a capability minted after the fold")
    findings = _judge(_tree(tmp_path, [_row()]))
    warns = [f for f in findings if f.status is DoctorStatus.WARN]
    fails = [f for f in findings if f.status is DoctorStatus.FAIL]
    assert not fails
    assert [f.message for f in warns] == ["FIXLED-CAP-11: post-PIN unclassified --append"]
    assert warns[0].evidence["kind"] == "append"


@pytest.mark.parametrize(
    "line",
    [
        "- FIXLED-REQ-1 (FR-1): a PRD-derived requirement",
        "- R2 (FR-2): the fold's fall-back form",
        "- FIXLED-NFR-3: a non-functional line",
        "- FIXLED-INV-4: an invariant",
    ],
)
def test_a_requirement_line_that_is_no_capability_reports_nothing(tmp_path: Path, line: str):
    _lines(tmp_path, "doctor", line)
    assert _only_ok(_judge(_tree(tmp_path, [_row()])))


def test_a_spec_with_no_capability_line_or_row_is_one_append_warn(tmp_path: Path):
    _specs(tmp_path, "FIXCUT", "FIXGOV", "ACCEL")
    findings = _judge(_tree(tmp_path, [_row()]))
    assert [(f.status, f.evidence) for f in findings] == [
        (DoctorStatus.WARN, {"kind": "append", "spec": "fixture-cutover", "prefix": "FIXCUT"}),
        (DoctorStatus.WARN, {"kind": "append", "spec": "fixture-governance", "prefix": "FIXGOV"}),
        (DoctorStatus.WARN, {"kind": "append", "spec": "fixture-unifying", "prefix": "ACCEL"}),
    ]
    assert "post-PIN Spec without a ledger row --append" in findings[0].message


def test_a_spec_with_a_row_but_no_capability_line_reports_no_append(tmp_path: Path):
    _specs(tmp_path, "FIXCUT", "FIXGOV", "ACCEL")
    rows = [
        _row(),
        _row(id="fxc:CAP-1"),
        _row(id="fixture-governance:CAP-1"),
    ]
    rows.append(_row(id="daf:CAP-1", heading="the accelerator contract"))
    findings = _judge(_tree(tmp_path, rows))
    # Each row names its Spec, so the post-PIN rule says nothing; none holds a capability line (DOCTOR-CAP-95).
    assert _kinds(findings) == [(DoctorStatus.FAIL, "orphan-row")] * 3


def test_an_initiative_ticket_that_cannot_be_read_is_one_unevaluable_warn(tmp_path: Path):
    _tree(tmp_path, [_row()])
    ticket = (
        planning_store.initiative_dir(tmp_path, "doctor")
        / f"{planning_store.initiative_dir(tmp_path, 'doctor').name}.md"
    )
    ticket.write_text("---\ntitle: [unclosed\n---\n", encoding="utf-8")
    findings = _judge(tmp_path)
    assert [f.status for f in findings] == [DoctorStatus.WARN]
    assert findings[0].evidence.get("unevaluable") is True


# --- DOCTOR-CAP-95: each row is true to its Spec, its heading, its path and its mode -------------


@pytest.mark.parametrize(
    "row",
    [
        _row(mode="rebuild", state="planned"),
        _row(mode="retire"),
        _row(mode="B-only"),
        _a_only("2027-06-30"),
    ],
    ids=["rebuild", "retire", "B-only", "A-only"],
)
def test_the_four_modes_are_silent(tmp_path: Path, row: dict):
    _tree(tmp_path, [row])
    assert _only_ok(_judge(tmp_path))


def test_heading_drift_is_a_fail(tmp_path: Path):
    _tree(tmp_path, [_row(heading="Example capability, as the ledger once read it")])
    findings = _not_ok(_judge(tmp_path))
    assert [(f.status, f.evidence["kind"]) for f in findings] == [(DoctorStatus.FAIL, "heading-drift")]
    assert findings[0].evidence["spec_heading"] == _HEADING
    assert findings[0].evidence["heading"] == "Example capability, as the ledger once read it"


def test_heading_drift_on_a_missing_heading_is_a_fail(tmp_path: Path):
    row = _row()
    del row["heading"]
    _tree(tmp_path, [row])
    assert _kinds(_judge(tmp_path)) == [(DoctorStatus.FAIL, "heading-drift")]


def test_archived_spec_row_is_a_fail(tmp_path: Path):
    archived = "archive/_bmad-output/program-pyforge/tickets/initiative-pyforge-fixture/initiative-pyforge-gone.md"
    _tree(tmp_path, [_row(), _row(id="fixture-gone:CAP-1", spec="fixture-gone", path=archived)])
    findings = _not_ok(_judge(tmp_path))
    assert [(f.status, f.evidence["kind"]) for f in findings] == [(DoctorStatus.FAIL, "archived-spec-row")]
    assert findings[0].evidence["path"] == archived


def test_orphan_row_is_a_fail(tmp_path: Path):
    _tree(tmp_path, [_row(), _row(id="fixture-ledger-spec:CAP-10", heading="No such capability")])
    findings = _not_ok(_judge(tmp_path))
    assert [(f.status, f.evidence["kind"], f.evidence["id"]) for f in findings] == [
        (DoctorStatus.FAIL, "orphan-row", "fixture-ledger-spec:CAP-10")
    ]


def test_orphan_row_whose_capability_line_is_gone_is_a_fail(tmp_path: Path):
    _lines(tmp_path, "doctor", replace=True)
    _tree(tmp_path, [_row()])
    assert _kinds(_judge(tmp_path)) == [(DoctorStatus.FAIL, "orphan-row")]


@pytest.mark.parametrize("mode", ["move", None, "rebuilding", ["rebuild"]])
def test_bad_mode_is_a_fail(tmp_path: Path, mode: object):
    _tree(tmp_path, [_row(mode=mode)])
    findings = _not_ok(_judge(tmp_path))
    assert [(f.status, f.evidence["kind"]) for f in findings] == [(DoctorStatus.FAIL, "bad-mode")]
    assert findings[0].evidence["mode"] == mode


def test_pending_mode_is_one_warn(tmp_path: Path):
    _tree(tmp_path, [_row(mode="pending", pending_on="fixture Q1")])
    findings = _judge(tmp_path)
    assert [(f.status, f.evidence["kind"]) for f in findings] == [(DoctorStatus.WARN, "mode-pending")]
    assert findings[0].evidence["pending_on"] == "fixture Q1"


def test_governance_spec_row_resolves(tmp_path: Path):
    _lines(tmp_path, "guild", "- FIXGOV-CAP-5: A governance capability")
    row = _row(
        id="fixture-governance:CAP-5",
        spec="fixture-governance",
        station="governance",
        heading=_HEADINGS["FIXGOV-CAP-5"],
    )
    _tree(tmp_path, [_row(), row])
    assert _only_ok(_judge(tmp_path))


def test_governance_spec_row_with_a_drifted_heading_is_a_fail(tmp_path: Path):
    _lines(tmp_path, "guild", "- FIXGOV-CAP-5: A governance capability")
    row = _row(id="fixture-governance:CAP-5", spec="fixture-governance", heading="Another title")
    _tree(tmp_path, [_row(), row])
    fails = [f for f in _judge(tmp_path) if f.status is DoctorStatus.FAIL]
    assert [f.evidence["kind"] for f in fails] == ["heading-drift"]


@pytest.mark.parametrize(
    ("status", "expected"),
    [("done", [(DoctorStatus.FAIL, "a-only-expiry-lapsed")]), ("blocked", [])],
)
def test_cells_entry_expiry_is_judged_like_a_row(tmp_path: Path, status: str, expected: list):
    _write_station_ledger(tmp_path, "mason", {"39-2-fixture-conda-forge-expert-gets-its-own-spec": status})
    _tree(tmp_path, [_row()], cells=[_cell("mason:39.2")])
    assert _kinds(_judge(tmp_path)) == expected


def test_cells_entry_without_expiry_is_hard(tmp_path: Path):
    _tree(tmp_path, [_row()], cells=[_cell(None)])
    assert _kinds(_judge(tmp_path)) == [(DoctorStatus.FAIL, "undated-a-only")]


def test_no_ledger_is_unevaluable(tmp_path: Path):
    _build(tmp_path)
    findings = _judge(tmp_path)
    assert [f.status for f in findings] == [DoctorStatus.WARN]
    assert findings[0].evidence["unevaluable"] is True
    assert findings[0].check == "capability-ledger-unevaluable"
    assert not any(f.status is DoctorStatus.OK for f in findings)


@pytest.mark.parametrize(
    "text",
    [
        "schema: pyforge.capability-ledger/v1\n",
        "schema: pyforge.capability-ledger/v1\ncapabilities:\n  id: not-a-list\n",
        "- a list, not a mapping\n",
        "capabilities: [unclosed\n",
    ],
    ids=["no-key", "not-a-list", "not-a-mapping", "not-yaml"],
)
def test_no_capabilities_is_unevaluable(tmp_path: Path, text: str):
    _build(tmp_path)
    _write_ledger_text(tmp_path, text)
    findings = _judge(tmp_path)
    assert [f.status for f in findings] == [DoctorStatus.WARN]
    assert findings[0].evidence["unevaluable"] is True
    assert findings[0].check == "capability-ledger-unevaluable"


# --- DOCTOR-CAP-95: the expiry clock (modes.md § Expiry) ------------------------------------------


def _date_expiry_kinds(tmp_path: Path, days: int) -> list[tuple[DoctorStatus, str]]:
    _tree(tmp_path, [_a_only((_TODAY + timedelta(days=days)).isoformat())])
    return _kinds(_judge(tmp_path))


def test_date_expiry_31_days_out_is_silent(tmp_path: Path):
    assert _date_expiry_kinds(tmp_path, 31) == []


def test_date_expiry_30_days_out_warns_a_only_expiring(tmp_path: Path):
    assert _date_expiry_kinds(tmp_path, 30) == [(DoctorStatus.WARN, "a-only-expiring")]


def test_date_expiry_today_warns_a_only_expiring(tmp_path: Path):
    assert _date_expiry_kinds(tmp_path, 0) == [(DoctorStatus.WARN, "a-only-expiring")]


def test_date_expiry_yesterday_fails_a_only_expired(tmp_path: Path):
    assert _date_expiry_kinds(tmp_path, -1) == [(DoctorStatus.FAIL, "a-only-expired")]


def test_date_expiry_reads_the_real_clock_when_none_is_injected(tmp_path: Path):
    _tree(tmp_path, [_a_only((date.today() - timedelta(days=1)).isoformat())])
    assert _kinds(gather(tmp_path)) == [(DoctorStatus.FAIL, "a-only-expired")]


def test_impossible_date_expiry_is_unresolved(tmp_path: Path):
    _tree(tmp_path, [_a_only("2026-02-30")])
    assert _kinds(_judge(tmp_path)) == [(DoctorStatus.FAIL, "a-only-expiry-unresolved")]


def test_story_expiry_done_fails_a_only_expiry_lapsed(tmp_path: Path):
    _write_station_ledger(tmp_path, "steward", {"44-8-the-working-set": "done"})
    _tree(tmp_path, [_a_only("steward:44.8")])
    assert _kinds(_judge(tmp_path)) == [(DoctorStatus.FAIL, "a-only-expiry-lapsed")]


@pytest.mark.parametrize("status", ["blocked", "backlog", "in-progress"])
def test_story_expiry_not_done_is_silent(tmp_path: Path, status: str):
    _write_station_ledger(tmp_path, "steward", {"44-8-the-working-set": status})
    _tree(tmp_path, [_a_only("steward:44.8")])
    assert _only_ok(_judge(tmp_path))


def test_story_expiry_absent_key_fails_a_only_expiry_unresolved(tmp_path: Path):
    _write_station_ledger(tmp_path, "steward", {"44-9-mason-submits": "blocked"})
    _tree(tmp_path, [_a_only("steward:44.8")])
    assert _kinds(_judge(tmp_path)) == [(DoctorStatus.FAIL, "a-only-expiry-unresolved")]


def test_story_expiry_prefix_needs_its_dash(tmp_path: Path):
    # `44.1` resolves to the key prefix `44-1-`, never to `44-14-...`.
    _write_station_ledger(tmp_path, "steward", {"44-14-rebuild-harness-and-oracle-gate": "done"})
    _tree(tmp_path, [_a_only("steward:44.1")])
    assert _kinds(_judge(tmp_path)) == [(DoctorStatus.FAIL, "a-only-expiry-unresolved")]


def test_story_expiry_of_a_station_with_no_ledger_is_unresolved(tmp_path: Path):
    _tree(tmp_path, [_a_only("nowhere:1.1")])
    assert _kinds(_judge(tmp_path)) == [(DoctorStatus.FAIL, "a-only-expiry-unresolved")]


def test_mason_row_steward_story_expiry_resolves_in_stewards_ledger(tmp_path: Path):
    # A mason row naming steward's 44.8: the station in the expiry, not the row's own, holds the key.
    _write_station_ledger(tmp_path, "steward", {"44-8-the-working-set": "done"})
    _write_station_ledger(tmp_path, "mason", {"44-8-a-mason-story-of-the-same-number": "backlog"})
    _tree(tmp_path, [_a_only("steward:44.8", station="pyforge-mason")])
    findings = _not_ok(_judge(tmp_path))
    assert [(f.status, f.evidence["kind"]) for f in findings] == [(DoctorStatus.FAIL, "a-only-expiry-lapsed")]
    assert findings[0].evidence["expiry"] == "steward:44.8"


@pytest.mark.parametrize(
    ("status", "expected"),
    [("done", [(DoctorStatus.FAIL, "a-only-expiry-lapsed")]), ("backlog", [])],
)
def test_qualified_story_expiry_resolves_in_its_own_stations_ledger(tmp_path: Path, status: str, expected: list):
    _write_station_ledger(tmp_path, "mason", {"39-2-conda-forge-expert-gets-its-own-spec": status})
    _write_station_ledger(tmp_path, "steward", {"39-2-a-steward-story-of-the-same-number": "done"})
    _tree(tmp_path, [_a_only("mason:39.2")])
    assert _kinds(_judge(tmp_path)) == expected


def test_bare_story_expiry_is_unresolved_never_a_steward_key(tmp_path: Path):
    _write_station_ledger(tmp_path, "steward", {"44-8-the-working-set": "done"})
    _tree(tmp_path, [_a_only("44.8")])
    assert _kinds(_judge(tmp_path)) == [(DoctorStatus.FAIL, "a-only-expiry-unresolved")]


def test_unknown_form_expiry_is_unresolved(tmp_path: Path):
    _tree(tmp_path, [_a_only("when the platform moves")])
    assert _kinds(_judge(tmp_path)) == [(DoctorStatus.FAIL, "a-only-expiry-unresolved")]


def test_float_expiry_fails_a_only_expiry_unquoted(tmp_path: Path):
    # YAML reads an unquoted 44.10 as the number 44.1: the Story it meant cannot be recovered.
    _build(tmp_path)
    row = yaml.safe_dump([_row(mode="A-only")], sort_keys=False)
    _write_ledger_text(tmp_path, "capabilities:\n" + row.replace("mode: A-only\n", "mode: A-only\n  expiry: 44.10\n"))
    findings = _not_ok(_judge(tmp_path))
    assert [(f.status, f.evidence["kind"]) for f in findings] == [(DoctorStatus.FAIL, "a-only-expiry-unquoted")]
    assert findings[0].evidence["expiry"] == 44.1


def test_unquoted_date_expiry_fails_a_only_expiry_unquoted(tmp_path: Path):
    _build(tmp_path)
    row = yaml.safe_dump([_row(mode="A-only")], sort_keys=False)
    _write_ledger_text(
        tmp_path, "capabilities:\n" + row.replace("mode: A-only\n", "mode: A-only\n  expiry: 2027-01-31\n")
    )
    assert _kinds(_judge(tmp_path)) == [(DoctorStatus.FAIL, "a-only-expiry-unquoted")]


def test_expiry_on_a_row_that_is_not_a_only_is_not_judged(tmp_path: Path):
    # The form of a row is the control-plane validator's (`bad-expiry-form`); this source judges A-only time.
    _tree(tmp_path, [_row(mode="rebuild", expiry="2000-01-01")])
    assert _only_ok(_judge(tmp_path))


def test_flip_expiry_is_silent_under_local_recipes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.delenv("PYFORGE_ENVIRONMENT", raising=False)
    _write_flags(tmp_path, "local-recipes")
    _tree(tmp_path, [_a_only("flip")], cells=[_cell("flip")])
    assert _only_ok(_judge(tmp_path))


def test_flip_expiry_fails_a_only_expiry_flipped_under_foundry(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.delenv("PYFORGE_ENVIRONMENT", raising=False)
    _write_flags(tmp_path, "foundry")
    _tree(tmp_path, [_a_only("flip")], cells=[_cell("flip")])
    findings = _not_ok(_judge(tmp_path))
    assert [(f.status, f.evidence["kind"], f.evidence["id"]) for f in findings] == [
        (DoctorStatus.FAIL, "a-only-expiry-flipped", _ROW_ID),
        (DoctorStatus.FAIL, "a-only-expiry-flipped", "cell:fixture/skill"),
    ]


def test_flip_expiry_on_an_unreadable_flag_tree_is_one_unevaluable_warn(tmp_path: Path):
    # No flag tree under the target: CutoverRootError, one cannot-evaluate WARN for the flip rows only.
    _tree(tmp_path, [_a_only("flip"), _row(id="fixture-ledger-spec:CAP-10", heading="x")], cells=[_cell("flip")])
    findings = _not_ok(_judge(tmp_path))
    unevaluable = [f for f in findings if f.evidence.get("unevaluable") is True]
    assert len(unevaluable) == 1
    assert unevaluable[0].status is DoctorStatus.WARN
    assert unevaluable[0].check == "capability-ledger-unevaluable"
    assert unevaluable[0].evidence["ids"] == [_ROW_ID, "cell:fixture/skill"]
    # Every other row is still judged.
    assert [f.evidence.get("kind") for f in findings if f not in unevaluable] == ["orphan-row"]


def test_flip_expiry_absent_reads_no_flag_tree(tmp_path: Path):
    # No flip row, no flag tree: nothing to read, nothing to report.
    _tree(tmp_path, [_a_only("2027-06-30")])
    assert not (tmp_path / LOCAL_DEV_RELATIVE).exists()
    assert _only_ok(_judge(tmp_path))


# --- the `daf:` heading form (steward Story 164.4, operator ruling 2026-12-10 (bn)) ------------------------------

_DAF_SPEC = _FIXTURE_SPEC + "\n## Absorbed\n\n### `daf:CAP-1` — the accelerator contract\n\n*Intent.* one shape.\n"


def test_a_daf_heading_is_listed_under_its_daf_id_with_its_title():
    assert [(cap.prefix, cap.n, cap.heading) for cap in extract_caps(_DAF_SPEC)] == [
        ("", 9, "Example capability"),
        ("daf", 1, "the accelerator contract"),
    ]


def test_a_daf_heading_with_no_ledger_row_is_unclassified(tmp_path: Path):
    _lines(tmp_path, "steward", "- ACCEL-CAP-1: the accelerator contract")
    _tree(tmp_path, [_row()])
    fails = [f for f in _not_ok(_judge(tmp_path)) if f.status is DoctorStatus.FAIL]
    assert [(f.evidence.get("kind"), f.message) for f in fails] == [("unclassified", "ACCEL-CAP-1: unclassified CAP-N")]


def test_a_daf_row_that_no_heading_defines_is_an_orphan_row(tmp_path: Path):
    _lines(tmp_path, "steward", "- ACCEL-CAP-1: the accelerator contract")
    daf_row = _row(id="daf:CAP-1", heading="the accelerator contract")
    _tree(tmp_path, [_row(), daf_row, _row(id="daf:CAP-2", heading="x")])
    findings = [f for f in _not_ok(_judge(tmp_path)) if f.status is DoctorStatus.FAIL]
    assert [(f.status, f.evidence["kind"], f.evidence["id"]) for f in findings] == [
        (DoctorStatus.FAIL, "orphan-row", "daf:CAP-2")
    ]
