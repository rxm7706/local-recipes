"""Doctor Story 83.3 (DOCTOR-CAP-92, DOCTOR-CAP-18, DOCTOR-CAP-87, DOCTOR-CAP-95): the capability and requirement
readers read the nine initiative tickets and the prefixed ids they hold.

The package half: each tree is a v7 program store built under ``tmp_path`` by the testing kit's builder (marshal
Story 139.3), beside a two-Spec id map and a capability ledger written here in the tracked files' shapes. Each test
is the Story's Then over a tree the source passes and one it reds; each failed against the sources as they stood
(they read ``SPEC.md`` files and PRDs under the v6 planning folders, which a converted tree does not hold).
"""

from __future__ import annotations

import importlib.util
import json
from datetime import date
from pathlib import Path
from types import ModuleType

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import DoctorStatus, Finding
from pyforge.doctor.sources import capability_effect, capability_ledger, chain, one_chain

_TODAY = date(2026, 12, 16)

_DOCTOR_BODY = """\
## Requirements

- DOCTOR-CAP-1: Doctor reads one store. Success: every source reaches it through the adapter
- DOCTOR-CAP-2: Doctor names a retired path. Success: the guard reds it
- DOCTOR-REQ-1 (FR-1): Every source reads the store through one adapter ← DOCTOR-CAP-1
- DOCTOR-REQ-2 (FR-2): A retired path is named ← DOCTOR-CAP-99
"""

_GUILD_BODY = """\
## Requirements

- CHNSTN-CAP-1: Every station's planning reads as one chain. Success: one Dream, one Spec
- FTFLAG-CAP-1: Every capability ships behind a flag. Success: a flag per capability
"""

_PRD = """\
# PRD

## Functional Requirements

### FR-1: Every source reads the store through one adapter ← DOCTOR-CAP-1

### FR-2: A retired path is named ← DOCTOR-CAP-99
"""

_ID_MAP = """\
schema: "pyforge.capability-id-map/v1"
prefixes:
  - {{prefix: "DOCTOR", spec: "pyforge-doctor", space: "CAP", initiative: "{doctor}", companions: ".",
     cited_by: ["spec-pyforge-doctor"], ledger_prefix: "pyforge-doctor"}}
  - {{prefix: "CHNSTN", spec: "one-chain-per-station", space: "CAP", initiative: "{guild}",
     companions: "one-chain-per-station", cited_by: ["spec-one-chain-per-station"],
     ledger_prefix: "one-chain-per-station"}}
  - {{prefix: "FTFLAG", spec: "feature-flag-governance", space: "CAP", initiative: "{guild}",
     companions: "feature-flag-governance", cited_by: ["spec-feature-flag-governance"],
     ledger_prefix: "feature-flag-governance"}}
capabilities:
  - {{id: "DOCTOR-CAP-1", handle: "Doctor reads one store"}}
  - {{id: "DOCTOR-CAP-2", handle: "Doctor names a retired path"}}
  - {{id: "CHNSTN-CAP-1", handle: "one chain per station"}}
  - {{id: "FTFLAG-CAP-1", handle: "a flag per capability"}}
"""

#: The ledger rows every capability of the tree needs, each in the ledger's form, with the map's heading.
_ROWS: tuple[dict[str, object], ...] = (
    {"id": "pyforge-doctor:CAP-1", "heading": "Doctor reads one store", "mode": "rebuild"},
    {"id": "pyforge-doctor:CAP-2", "heading": "Doctor names a retired path", "mode": "rebuild"},
    {"id": "one-chain-per-station:CAP-1", "heading": "one chain per station", "mode": "rebuild"},
    {"id": "feature-flag-governance:CAP-1", "heading": "a flag per capability", "mode": "rebuild"},
)

_EPIC = kit.Epic(
    id=7,
    title="Doctor's capability readers",
    entries=(
        kit.Entry(id=1, title="A story that is done", plan=kit.Plan(status="done")),
        kit.Entry(id=2, title="A story that is blocked", plan=kit.Plan(status="blocked")),
    ),
)


def _build(
    root: Path,
    *,
    doctor_body: str = _DOCTOR_BODY,
    doctor_frontmatter: dict[str, object] | None = None,
    rows: tuple[dict[str, object], ...] = _ROWS,
    prd: str = _PRD,
) -> Path:
    """A checkout root holding a two-initiative store, the id map, a capability ledger of ``rows`` and the
    requirement baseline."""
    initiatives = (
        kit.Initiative(
            name="doctor",
            epics=(_EPIC,),
            frontmatter=doctor_frontmatter or {"status": "in-progress"},
            body=doctor_body,
            files={"prd-pyforge-doctor-2026-07-25/prd-pyforge-doctor-2026-07-25.md": prd},
        ),
        kit.Initiative(
            name="guild",
            frontmatter={"status": "in-progress", "owner-dream": {"one-chain-per-station": "docs/dreams/chain.md"}},
            body=_GUILD_BODY,
        ),
    )
    kit.build_store(root, initiatives)
    foundry = root / "docs" / "foundry"
    foundry.mkdir(parents=True, exist_ok=True)
    (foundry / "capability-id-map.yaml").write_text(
        _ID_MAP.format(
            doctor=planning_store.initiative_dir(root, "doctor").name,
            guild=planning_store.initiative_dir(root, "guild").name,
        ),
        encoding="utf-8",
    )
    ledger = {"schema": "pyforge.capability-ledger/v1", "source_sha": "", "capabilities": list(rows)}
    (foundry / "capability-ledger.yaml").write_text(json.dumps(ledger), encoding="utf-8")
    governance = root / "docs" / "governance"
    governance.mkdir(parents=True, exist_ok=True)
    (governance / "fr-baseline.json").write_text(json.dumps({"projects": {"pyforge-doctor": []}}), encoding="utf-8")
    return root


def _ledger_kinds(findings: tuple[Finding, ...]) -> list[tuple[str, str]]:
    return sorted(
        (str(f.evidence.get("kind")), str(f.evidence.get("id"))) for f in findings if f.status is not DoctorStatus.OK
    )


# -- fr-without-cap -------------------------------------------------------------------------------------------------


def test_an_arrow_that_names_no_capability_line_fails_and_a_resolving_one_passes(tmp_path: Path) -> None:
    findings = one_chain.gather_fr_without_cap(_build(tmp_path))
    unresolved = [f for f in findings if f.check == "fr-cap-unresolved"]
    assert unresolved and all(f.status is DoctorStatus.FAIL for f in unresolved)
    assert {f.evidence["fr"] for f in unresolved} == {"FR-2"}
    assert {tuple(f.evidence["unresolved"]) for f in unresolved} == {("DOCTOR-CAP-99",)}
    assert not [f for f in findings if f.evidence.get("fr") == "FR-1" and f.status is DoctorStatus.FAIL]


def test_an_arrow_on_a_prd_derived_ticket_line_is_read_when_the_prd_resolves(tmp_path: Path) -> None:
    """The ticket's ``DOCTOR-REQ-3 (FR-3)`` line carries its own arrow, read apart from the PRD's: the PRD's FR-3
    resolves, the ticket's names a capability no line holds, and the finding is the ticket's alone."""
    body = _DOCTOR_BODY + "- DOCTOR-REQ-3 (FR-3): A third requirement is named ← DOCTOR-CAP-98\n"
    prd = _PRD + "\n### FR-3: A third requirement is named ← DOCTOR-CAP-1\n"
    root = _build(tmp_path, doctor_body=body, prd=prd)
    ticket = planning_store.initiative_dir(root, "doctor") / f"{planning_store.initiative_dir(root, 'doctor').name}.md"
    unresolved = [
        f
        for f in one_chain.gather_fr_without_cap(root)
        if f.check == "fr-cap-unresolved" and f.evidence["fr"] == "FR-3"
    ]
    assert [(f.status, f.evidence["prd"], tuple(f.evidence["unresolved"])) for f in unresolved] == [
        (DoctorStatus.FAIL, ticket.relative_to(root).as_posix(), ("DOCTOR-CAP-98",))
    ]


# -- capability-ledger ----------------------------------------------------------------------------------------------


def test_two_specs_of_one_initiative_that_share_a_number_are_two_capabilities(tmp_path: Path) -> None:
    root = _build(tmp_path)
    assert _ledger_kinds(capability_ledger.gather(root, today=_TODAY)) == []
    caps = {cap.cite_id: cap for cap in capability_ledger.iter_live_specs(root)}
    assert {"CHNSTN-CAP-1", "FTFLAG-CAP-1"} <= caps.keys()
    assert (caps["CHNSTN-CAP-1"].spec, caps["FTFLAG-CAP-1"].spec) == (
        "one-chain-per-station",
        "feature-flag-governance",
    )
    without_flag = tuple(row for row in _ROWS if row["id"] != "feature-flag-governance:CAP-1")
    rebuilt = _build(tmp_path / "one-row-short", rows=without_flag)
    assert _ledger_kinds(capability_ledger.gather(rebuilt, today=_TODAY)) == [("unclassified", "FTFLAG-CAP-1")]


@pytest.mark.parametrize("row_id", ["pyforge-doctor:CAP-404", "DOCTOR-CAP-404"])
def test_a_row_naming_a_capability_no_initiative_holds_is_an_orphan_in_either_form(tmp_path: Path, row_id: str) -> None:
    rows = (*_ROWS, {"id": row_id, "heading": "nobody holds it", "mode": "rebuild"})
    assert _ledger_kinds(capability_ledger.gather(_build(tmp_path, rows=rows), today=_TODAY)) == [
        ("orphan-row", row_id)
    ]


def test_a_governance_specs_capability_is_read_from_the_guilds_initiative(tmp_path: Path) -> None:
    root = _build(tmp_path)
    caps = {cap.cite_id: cap for cap in capability_ledger.iter_live_specs(root)}
    guild_ticket = planning_store.initiative_dir(root, "guild")
    assert Path(root / caps["CHNSTN-CAP-1"].path).parent == guild_ticket
    drifted = tuple(dict(row, heading="another heading") if row["id"].startswith("one-chain") else row for row in _ROWS)
    kinds = _ledger_kinds(capability_ledger.gather(_build(tmp_path / "drifted", rows=drifted), today=_TODAY))
    assert kinds == [("heading-drift", "one-chain-per-station:CAP-1")]


def _guard() -> ModuleType:
    path = Path(__file__).resolve().parents[1] / "meta" / "test_no_source_reads_a_retired_planning_path.py"
    spec = importlib.util.spec_from_file_location("doctor_retired_path_guard", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_a_planted_reader_of_the_governance_spec_folders_fails_the_guard(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    guard = _guard()
    planted = tmp_path / "root" / guard.PACKAGE_SRC / "sources" / "planted.py"
    planted.parent.mkdir(parents=True)
    planted.write_text('"""A planted reader."""\n\nGOVERNANCE = "docs/governance/spec-one-chain-per-station"\n')
    baseline = tmp_path / "baseline.json"
    baseline.write_text(json.dumps({"about": "planted", "offenders": []}), encoding="utf-8")
    code = guard.main(["--root", str(tmp_path / "root"), "--baseline", str(baseline)])
    rel = f"{guard.PACKAGE_SRC.as_posix()}/sources/planted.py"
    assert code == 1
    assert (
        f"retired-planning-path: {rel}:3: 1 string constant(s) hold 'docs/governance/spec-'" in capsys.readouterr().out
    )


@pytest.mark.parametrize(("expiry", "expected"), [("doctor:7.1", [("a-only-expiry-lapsed", "x")]), ("doctor:7.2", [])])
def test_a_story_expiry_naming_a_done_entry_fails_and_a_blocked_one_is_silent(
    tmp_path: Path, expiry: str, expected: list[tuple[str, str]]
) -> None:
    rows = (*_ROWS, {"id": "x", "path": "", "mode": "A-only", "expiry": expiry})
    findings = capability_ledger.gather(_build(tmp_path, rows=rows), today=_TODAY)
    kinds = [(kind, ident) for kind, ident in _ledger_kinds(findings) if kind != "orphan-row"]
    assert kinds == expected


def test_a_story_expiry_naming_no_entry_is_unresolved(tmp_path: Path) -> None:
    rows = (*_ROWS, {"id": "x", "path": "", "mode": "A-only", "expiry": "doctor:7.9"})
    kinds = _ledger_kinds(capability_ledger.gather(_build(tmp_path, rows=rows), today=_TODAY))
    assert ("a-only-expiry-unresolved", "x") in kinds


@pytest.mark.parametrize("line", ["- R5 (CAP-5): a line the fold left unrepaired", "- CAP-6: a line with no prefix"])
def test_a_capability_line_left_unrepaired_fails(tmp_path: Path, line: str) -> None:
    findings = capability_ledger.gather(_build(tmp_path, doctor_body=_DOCTOR_BODY + line + "\n"), today=_TODAY)
    assert [kind for kind, _ in _ledger_kinds(findings)] == ["unrepaired-capability-line"]


# -- dream-chain ----------------------------------------------------------------------------------------------------


def _dream(root: Path, slug: str, owner: str) -> None:
    path = root / "docs" / "dreams" / f"{slug}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\ntitle: {slug}\nowner: {owner}\nstatus: specified\n---\n\n# {slug}\n", encoding="utf-8")


def test_a_dream_no_initiative_ticket_owns_is_the_dream_chain_gap(tmp_path: Path) -> None:
    root = _build(tmp_path)
    _dream(root, "chain", "guild")
    _dream(root, "unowned", "doctor")
    gaps = [f for f in chain.gather_dream_chain(root) if f.check == "dream-without-spec"]
    assert [f.evidence["subject"] for f in gaps] == ["unowned"]
    assert all(f.status is DoctorStatus.FAIL for f in gaps)


# -- capability-effect ----------------------------------------------------------------------------------------------


def test_a_capability_line_with_a_verified_line_under_it_reports_nothing(tmp_path: Path) -> None:
    body = _DOCTOR_BODY.replace(
        "the adapter\n", "the adapter\n  verified: 2026-12-16 `tests/unit/test_sources_store.py` holds it\n", 1
    )
    root = _build(tmp_path, doctor_body=body, doctor_frontmatter={"status": "done"})
    findings = capability_effect.gather_verified_line(root)
    assert [(f.check, f.evidence["cap"]) for f in findings] == [("capability-effect-verified", "DOCTOR-CAP-2")]
    assert all(f.status is DoctorStatus.WARN for f in findings)


def test_the_orphan_index_names_only_the_project_of_an_unowned_dream(tmp_path: Path) -> None:
    """The lead's note from the review of doctor Story 83.10: ``dream_chain_orphan_index``, which
    ``chain-completeness --layers`` reads, takes its Specs from the initiative tickets, so a Dream an initiative owns
    is no orphan of its station's project."""
    owner = {"status": "in-progress", "owner-dream": {"pyforge-doctor": "docs/dreams/owned.md"}}
    root = _build(tmp_path, doctor_frontmatter=owner)
    _dream(root, "chain", "guild")
    _dream(root, "owned", "doctor")
    _dream(root, "unowned", "herald")
    index = chain.dream_chain_orphan_index(root)
    assert "dream-without-spec" not in index.get("pyforge-doctor", [])
    assert index["pyforge-herald"] == ["dream-without-spec"]


def test_a_plan_surface_item_keeps_its_annotation_outside_the_path(tmp_path: Path) -> None:
    """An annotated document in a plan's ``surface`` is a document surface, not an absent code path."""
    epic = kit.Epic(
        id=7,
        title="Doctor's capability readers",
        entries=(
            kit.Entry(
                id=1,
                title="A story that is done",
                covers=("DOCTOR-CAP-1",),
                plan=kit.Plan(status="done", frontmatter={"surface": ["install-matrix.md (caveat retired)"]}),
            ),
        ),
    )
    kit.build_store(tmp_path, (kit.Initiative(name="doctor", epics=(epic,), body=_DOCTOR_BODY),))
    findings = capability_effect.gather_caller_reach(tmp_path)
    assert [f.check for f in findings] == ["capability-effect-document-surface"]
