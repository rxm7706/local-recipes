"""Doctor Story 84.6 (STEWRD-CAP-200, operator ruling 2026-12-18 (dm)): the capability readers read a capability's
former text from its initiative's capabilities companion.

The rewrite of converted history shortens a capability line of an initiative ticket to one intent clause and moves its
former text, ``<intent>. Success: <success>``, into ``capabilities-<slug>/capabilities-<slug>.md`` beside the ticket
(``<slug>`` the initiative folder's name without ``initiative-``), under a ``## <PREFIX>-CAP-n`` heading. Both readers
that split a capability line at ``Success:`` -- ``capability_ledger.iter_live_specs`` and ``one_chain._SpecIndex`` --
read that section when the initiative has the companion and the section exists, and the line as before otherwise.

A capability's ``verified:`` records move with it (ruling (dm)): they follow the former-text paragraph in the same
section, after one blank line, as list items, and ``capability_effect`` reads them there when the section exists and
from the line's indented sub-lines otherwise.

Each tree is a v7 program store built under ``tmp_path`` by the testing kit's builder (marshal Story 139.3), beside a
one-Spec id map and a capability ledger written here in the tracked files' shapes.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus
from pyforge.doctor.sources import capability_effect, capability_ledger, one_chain, store

_INTENT = "Doctor reads one store"
_SUCCESS = "every source reaches it through the adapter"
#: The text a capability line held before the rewrite, after its ``- DOCTOR-CAP-1: `` prefix.
_FORMER = f"{_INTENT}. Success: {_SUCCESS}"

_COMPANION_PATH = "capabilities-pyforge-doctor/capabilities-pyforge-doctor.md"
_COMPANION_HEAD = """\
---
title: "pyforge-doctor: the former text of each capability line"
type: companion
parent: initiative-pyforge-doctor
created: '2026-12-18'
---

"""

#: A one-clause line (what the rewrite leaves) and the line as it stood (what an initiative with no companion holds).
_ONE_CLAUSE_BODY = f"## Requirements\n\n- DOCTOR-CAP-1: {_INTENT}\n- DOCTOR-CAP-2: Doctor names a retired path\n"
_FORMER_BODY = f"## Requirements\n\n- DOCTOR-CAP-1: {_FORMER}\n- DOCTOR-CAP-2: Doctor names a retired path\n"
_GUILD_BODY = (
    "## Requirements\n\n- CHNSTN-CAP-1: Every station's planning reads as one chain. Success: one Dream, one Spec\n"
)

#: An FR whose words meet the capability's success text and neither its title nor its intent clause.
_PRD = """\
# PRD

## Functional Requirements

### FR-1: Every source reaches the adapter ← DOCTOR-CAP-1
"""

_ID_MAP = """\
schema: "pyforge.capability-id-map/v1"
prefixes:
  - {prefix: "DOCTOR", spec: "pyforge-doctor", space: "CAP", initiative: "initiative-pyforge-doctor",
     companions: ".", cited_by: ["spec-pyforge-doctor"], ledger_prefix: "pyforge-doctor"}
  - {prefix: "CHNSTN", spec: "one-chain-per-station", space: "CAP", initiative: "initiative-pyforge-guild",
     companions: "one-chain-per-station", cited_by: ["spec-one-chain-per-station"],
     ledger_prefix: "one-chain-per-station"}
capabilities:
  - {id: "DOCTOR-CAP-1", handle: "Doctor reads one store"}
  - {id: "DOCTOR-CAP-2", handle: "Doctor names a retired path"}
  - {id: "CHNSTN-CAP-1", handle: "one chain per station"}
"""

_ROWS: tuple[dict[str, object], ...] = (
    {"id": "pyforge-doctor:CAP-1", "heading": "Doctor reads one store", "mode": "rebuild"},
    {"id": "pyforge-doctor:CAP-2", "heading": "Doctor names a retired path", "mode": "rebuild"},
    {"id": "one-chain-per-station:CAP-1", "heading": "one chain per station", "mode": "rebuild"},
)

_EPIC = kit.Epic(id=7, title="Doctor's capability readers", entries=(kit.Entry(id=1, title="A story"),))


def _section(ident: str, text: str) -> str:
    return f"## {ident}\n\n{text}\n\n"


def _build(root: Path, *, body: str, companion: str | None = None, status: str = "in-progress") -> Path:
    """A checkout root holding the doctor and guild initiatives, the id map, a ledger of ``_ROWS`` and the FR baseline;
    ``companion`` is the text of doctor's capabilities companion, ``None`` writing none."""
    files = {"prd-pyforge-doctor-2026-07-25/prd-pyforge-doctor-2026-07-25.md": _PRD}
    if companion is not None:
        files[_COMPANION_PATH] = companion
    kit.build_store(
        root,
        (
            kit.Initiative(name="doctor", epics=(_EPIC,), frontmatter={"status": status}, body=body, files=files),
            kit.Initiative(name="guild", frontmatter={"status": "in-progress"}, body=_GUILD_BODY),
        ),
    )
    foundry = root / "docs" / "foundry"
    foundry.mkdir(parents=True, exist_ok=True)
    (foundry / "capability-id-map.yaml").write_text(_ID_MAP, encoding="utf-8")
    ledger = {"schema": "pyforge.capability-ledger/v1", "source_sha": "", "capabilities": list(_ROWS)}
    (foundry / "capability-ledger.yaml").write_text(json.dumps(ledger), encoding="utf-8")
    governance = root / "docs" / "governance"
    governance.mkdir(parents=True, exist_ok=True)
    (governance / "fr-baseline.json").write_text(json.dumps({"projects": {"pyforge-doctor": []}}), encoding="utf-8")
    return root


def _ledger_text(root: Path, ident: str) -> tuple[str, str]:
    cap = next(cap for cap in capability_ledger.iter_live_specs(root) if cap.cite_id == ident)
    return cap.intent, cap.success


def _chain_text(root: Path, ident: str) -> tuple[str, str]:
    prefix, _, number = ident.rpartition("-CAP-")
    cap, reason = one_chain._SpecIndex(root).resolve("pyforge-doctor", (prefix, int(number)))
    assert cap is not None, reason
    return cap.intent, cap.success


_READERS: tuple[Callable[[Path, str], tuple[str, str]], ...] = (_ledger_text, _chain_text)
_READER_IDS = ("capability_ledger", "one_chain")


def _no_overlap_warnings(root: Path) -> list[str]:
    """The FRs the ``fr-arrow-no-title-overlap`` advisory names for doctor over ``root``."""
    return [
        fr
        for finding in one_chain.gather_fr_without_cap(root)
        if finding.check == "fr-arrow-no-title-overlap" and finding.evidence["station"] == "doctor"
        for fr in finding.evidence["frs"]
    ]


def _make_unreadable(root: Path) -> None:
    """Replace doctor's companion with bytes that are not UTF-8, so the adapter cannot read it."""
    folder = store.initiative_folder(root, "doctor")
    (folder / _COMPANION_PATH).write_bytes(b"\xff\xfe\x00 not utf-8")


# -- the adapter ----------------------------------------------------------------------------------------------------


def test_the_adapter_returns_each_section_of_a_companion_by_id(tmp_path: Path) -> None:
    companion = (
        _COMPANION_HEAD
        + _section("DOCTOR-CAP-1", _FORMER)
        + _section("DOCTOR-CAP-2", "Doctor names a retired path. Success: the guard reds it")
    )
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=companion)
    assert dict(store.capability_companion(root, "doctor")) == {
        "DOCTOR-CAP-1": _FORMER,
        "DOCTOR-CAP-2": "Doctor names a retired path. Success: the guard reds it",
    }


def test_the_adapter_reads_the_first_section_of_an_id_and_its_first_paragraph_only(tmp_path: Path) -> None:
    companion = (
        _COMPANION_HEAD
        + f"## DOCTOR-CAP-1\n\n{_INTENT}.\nSuccess: {_SUCCESS}\n\nA later note, which is no rule.\n\n"
        + _section("DOCTOR-CAP-1", "A second section of the same id")
    )
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=companion)
    assert dict(store.capability_companion(root, "doctor")) == {"DOCTOR-CAP-1": f"{_INTENT}. Success: {_SUCCESS}"}


def test_an_initiative_with_no_companion_gives_an_empty_mapping(tmp_path: Path) -> None:
    root = _build(tmp_path, body=_FORMER_BODY)
    assert dict(store.capability_companion(root, "doctor")) == {}
    assert dict(store.capability_companion(root, "guild")) == {}


def test_an_unreadable_companion_raises_store_unavailable_naming_its_path(tmp_path: Path) -> None:
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion="placeholder")
    folder = store.initiative_folder(root, "doctor")
    (folder / _COMPANION_PATH).write_bytes(b"\xff\xfe\x00 not utf-8")
    with pytest.raises(store.StoreUnavailable, match="capabilities-pyforge-doctor.md"):
        store.capability_companion(root, "doctor")


def test_a_section_inside_an_html_comment_is_not_read(tmp_path: Path) -> None:
    companion = (
        _COMPANION_HEAD
        + _section("DOCTOR-CAP-1", _FORMER)
        + "<!--\n## DOCTOR-CAP-9\n\nA commented-out section. Success: nothing\n-->\n"
    )
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=companion)
    assert dict(store.capability_companion(root, "doctor")) == {"DOCTOR-CAP-1": _FORMER}


@pytest.mark.parametrize("fence", ["```", "~~~"])
def test_a_section_inside_a_fenced_code_block_is_not_read(tmp_path: Path, fence: str) -> None:
    companion = (
        _COMPANION_HEAD
        + _section("DOCTOR-CAP-1", _FORMER)
        + f"{fence}\n## DOCTOR-CAP-9\n\nA fenced example. Success: nothing\n{fence}\n"
    )
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=companion)
    assert dict(store.capability_companion(root, "doctor")) == {"DOCTOR-CAP-1": _FORMER}


def test_a_heading_below_level_two_is_no_section_and_ends_the_one_before_it(tmp_path: Path) -> None:
    companion = _COMPANION_HEAD + "## DOCTOR-CAP-1\n\n" + f"{_FORMER}\n### DOCTOR-CAP-9\n\nA sub-heading's text.\n"
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=companion)
    assert dict(store.capability_companion(root, "doctor")) == {"DOCTOR-CAP-1": _FORMER}


# -- capability_ledger ----------------------------------------------------------------------------------------------


def test_the_ledger_reader_takes_intent_and_success_from_the_companion_section(tmp_path: Path) -> None:
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=_COMPANION_HEAD + _section("DOCTOR-CAP-1", _FORMER))
    assert _ledger_text(root, "DOCTOR-CAP-1") == (_INTENT, _SUCCESS)
    findings = capability_ledger.gather(root)
    ok = [f for f in findings if f.status is DoctorStatus.OK]
    assert [f.status for f in findings] == [DoctorStatus.OK]
    assert f"DOCTOR-CAP-1:{_INTENT}:{_SUCCESS}" in ok[0].evidence["stored"]


def test_the_ledger_reader_reads_the_line_when_the_initiative_has_no_companion(tmp_path: Path) -> None:
    root = _build(tmp_path, body=_FORMER_BODY)
    assert _ledger_text(root, "DOCTOR-CAP-1") == (_INTENT, _SUCCESS)
    findings = capability_ledger.gather(root)
    assert [f.status for f in findings] == [DoctorStatus.OK]
    assert f"DOCTOR-CAP-1:{_INTENT}:{_SUCCESS}" in findings[0].evidence["stored"]


def test_the_ledger_reader_gives_one_unevaluable_warn_naming_an_unreadable_companion(tmp_path: Path) -> None:
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=_COMPANION_HEAD + _section("DOCTOR-CAP-1", _FORMER))
    _make_unreadable(root)
    findings = capability_ledger.gather(root)
    assert [(f.check, f.status) for f in findings] == [("capability-ledger-unevaluable", DoctorStatus.WARN)]
    assert findings[0].evidence[UNEVALUABLE_EVIDENCE_KEY] is True
    assert "capabilities-pyforge-doctor.md" in findings[0].message


# -- one_chain ------------------------------------------------------------------------------------------------------


def test_the_chain_reader_takes_intent_and_success_from_the_companion_section(tmp_path: Path) -> None:
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=_COMPANION_HEAD + _section("DOCTOR-CAP-1", _FORMER))
    assert _chain_text(root, "DOCTOR-CAP-1") == (_INTENT, _SUCCESS)
    # FR-1 shares words with the success text alone, which the advisory reads from the companion.
    assert _no_overlap_warnings(root) == []


def test_the_chain_reader_reads_the_line_when_the_initiative_has_no_companion(tmp_path: Path) -> None:
    root = _build(tmp_path, body=_FORMER_BODY)
    assert _chain_text(root, "DOCTOR-CAP-1") == (_INTENT, _SUCCESS)
    assert _no_overlap_warnings(root) == []
    # The same FR over a one-clause line and no companion shares no word with what is left, as it did before.
    bare = _build(tmp_path / "one-clause", body=_ONE_CLAUSE_BODY)
    assert _chain_text(bare, "DOCTOR-CAP-1") == (_INTENT, "")
    assert _no_overlap_warnings(bare) == ["FR-1"]


def test_the_chain_reader_skips_the_initiative_whose_companion_is_unreadable(tmp_path: Path) -> None:
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=_COMPANION_HEAD + _section("DOCTOR-CAP-1", _FORMER))
    _make_unreadable(root)
    index = one_chain._SpecIndex(root)
    assert index.resolve("pyforge-doctor", ("DOCTOR", 1)) == (None, "cap-not-defined")
    guild, reason = index.resolve("pyforge-doctor", ("CHNSTN", 1))
    assert guild is not None, reason
    assert guild.success == "one Dream, one Spec"


# -- both readers ---------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("reader", _READERS, ids=_READER_IDS)
def test_a_companion_with_no_section_for_the_id_leaves_the_line_read(
    tmp_path: Path, reader: Callable[[Path, str], tuple[str, str]]
) -> None:
    root = _build(
        tmp_path, body=_FORMER_BODY, companion=_COMPANION_HEAD + _section("DOCTOR-CAP-2", "Other. Success: x")
    )
    assert reader(root, "DOCTOR-CAP-1") == (_INTENT, _SUCCESS)
    assert reader(root, "DOCTOR-CAP-2") == ("Other", "x")


@pytest.mark.parametrize("reader", _READERS, ids=_READER_IDS)
def test_a_companion_is_read_for_its_own_initiatives_lines_only(
    tmp_path: Path, reader: Callable[[Path, str], tuple[str, str]]
) -> None:
    """Doctor's companion holds a section for the guild's capability; the guild's line is read as written."""
    companion = _COMPANION_HEAD + _section("CHNSTN-CAP-1", "Not the guild's text. Success: nor its success")
    root = _build(tmp_path, body=_FORMER_BODY, companion=companion)
    assert reader(root, "CHNSTN-CAP-1") == ("Every station's planning reads as one chain", "one Dream, one Spec")


@pytest.mark.parametrize("reader", _READERS, ids=_READER_IDS)
def test_a_section_without_success_gives_an_empty_success(
    tmp_path: Path, reader: Callable[[Path, str], tuple[str, str]]
) -> None:
    root = _build(tmp_path, body=_FORMER_BODY, companion=_COMPANION_HEAD + _section("DOCTOR-CAP-1", "Only an intent."))
    assert reader(root, "DOCTOR-CAP-1") == ("Only an intent.", "")


# -- capability_effect: a capability's verified records ---------------------------------------------------------------

_VERIFIED = "2026-12-16 `tests/unit/test_sources_store.py` holds it"
#: The forms a ``verified:`` sub-line takes in an initiative ticket, as the companion keeps them (each a list item).
_VERIFIED_ITEMS = (f"- **verified:** {_VERIFIED}", f"- verified: {_VERIFIED}", f"  - **verified:** {_VERIFIED}")


def _with_records(*items: str) -> str:
    """A section's text: the former-text paragraph, one blank line, then ``items``."""
    return _FORMER + "\n\n" + "\n".join(items)


def _verified_texts(root: Path) -> dict[str, str | None]:
    return {row.cap: row.verified_text for row in capability_effect.iter_capability_verified_rows(root)}


def _unverified(root: Path) -> list[str]:
    return [f.evidence["cap"] for f in capability_effect.gather_verified_line(root)]


def test_the_adapter_returns_the_lines_after_a_sections_paragraph_as_its_detail(tmp_path: Path) -> None:
    companion = _COMPANION_HEAD + _section("DOCTOR-CAP-1", _with_records(*_VERIFIED_ITEMS[:1], "", _VERIFIED_ITEMS[2]))
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=companion)
    section = store.capability_sections(root, "doctor")["DOCTOR-CAP-1"]
    assert section.text == _FORMER
    assert section.detail == (f"- **verified:** {_VERIFIED}", f"- **verified:** {_VERIFIED}")
    assert dict(store.capability_companion(root, "doctor")) == {"DOCTOR-CAP-1": _FORMER}


@pytest.mark.parametrize("item", _VERIFIED_ITEMS)
def test_the_verified_reader_takes_a_capabilitys_record_from_the_companion_section(tmp_path: Path, item: str) -> None:
    companion = _COMPANION_HEAD + _section("DOCTOR-CAP-1", _with_records(item))
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=companion, status="done")
    assert _verified_texts(root)["DOCTOR-CAP-1"] == _VERIFIED
    # CAP-2 has no section and no sub-line: it alone is a terminal Spec's capability with no record.
    assert _unverified(root) == ["DOCTOR-CAP-2"]


def test_the_verified_reader_reads_the_indented_sub_lines_when_the_initiative_has_no_companion(tmp_path: Path) -> None:
    body = _FORMER_BODY.replace(_FORMER + "\n", _FORMER + f"\n  - **verified:** {_VERIFIED}\n", 1)
    root = _build(tmp_path, body=body, status="done")
    assert _verified_texts(root)["DOCTOR-CAP-1"] == _VERIFIED
    assert _unverified(root) == ["DOCTOR-CAP-2"]


def test_the_verified_reader_reads_the_sub_lines_when_the_companion_has_no_section_for_the_id(tmp_path: Path) -> None:
    body = _FORMER_BODY.replace(_FORMER + "\n", _FORMER + f"\n  - **verified:** {_VERIFIED}\n", 1)
    companion = _COMPANION_HEAD + _section("DOCTOR-CAP-2", "Doctor names a retired path. Success: the guard reds it")
    root = _build(tmp_path, body=body, companion=companion, status="done")
    assert _verified_texts(root)["DOCTOR-CAP-1"] == _VERIFIED
    assert _unverified(root) == ["DOCTOR-CAP-2"]


def test_a_section_without_a_record_is_read_as_having_none_whatever_the_line_holds(tmp_path: Path) -> None:
    """The section is the capability's record once it exists: a sub-line left on the ticket is not read beside it."""
    body = _ONE_CLAUSE_BODY.replace(_INTENT + "\n", _INTENT + f"\n  - **verified:** {_VERIFIED}\n", 1)
    root = _build(tmp_path, body=body, companion=_COMPANION_HEAD + _section("DOCTOR-CAP-1", _FORMER), status="done")
    assert _verified_texts(root)["DOCTOR-CAP-1"] is None
    assert _unverified(root) == ["DOCTOR-CAP-1", "DOCTOR-CAP-2"]


def test_the_last_record_of_a_section_is_the_one_read(tmp_path: Path) -> None:
    items = ("- **verified:** 2026-09-11 — an earlier reading", f"- **verified:** {_VERIFIED}")
    root = _build(
        tmp_path,
        body=_ONE_CLAUSE_BODY,
        companion=_COMPANION_HEAD + _section("DOCTOR-CAP-1", _with_records(*items)),
        status="done",
    )
    assert _verified_texts(root)["DOCTOR-CAP-1"] == _VERIFIED


def test_a_sections_records_stay_inside_its_section(tmp_path: Path) -> None:
    """The second section holds no record: it reads none, though the section before it holds one."""
    companion = (
        _COMPANION_HEAD
        + _section("DOCTOR-CAP-1", _with_records(_VERIFIED_ITEMS[0]))
        + _section("DOCTOR-CAP-2", "Doctor names a retired path. Success: the guard reds it")
    )
    root = _build(tmp_path, body=_ONE_CLAUSE_BODY, companion=companion, status="done")
    sections = store.capability_sections(root, "doctor")
    assert sections["DOCTOR-CAP-1"].detail == (_VERIFIED_ITEMS[0],)
    assert sections["DOCTOR-CAP-2"].detail == ()
    assert _verified_texts(root)["DOCTOR-CAP-2"] is None
    assert _unverified(root) == ["DOCTOR-CAP-2"]


def test_the_verified_reader_gives_no_row_for_an_initiative_whose_companion_is_unreadable(tmp_path: Path) -> None:
    root = _build(
        tmp_path,
        body=_ONE_CLAUSE_BODY,
        companion=_COMPANION_HEAD + _section("DOCTOR-CAP-1", _with_records(_VERIFIED_ITEMS[0])),
        status="done",
    )
    _make_unreadable(root)
    assert set(_verified_texts(root)) == {"CHNSTN-CAP-1"}
