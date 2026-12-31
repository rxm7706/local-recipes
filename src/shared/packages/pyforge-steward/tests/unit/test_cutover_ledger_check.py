"""Story 121.6 (CAPBLT-CAP-1 and CAPBLT-CAP-2): the capability ledger's check refuses a row that contradicts its
capability or the written rules of ``modes.md``, and writes nothing.

Story 165.7 (STEWRD-CAP-198) moved the check to the v7 store: the fixture is a kit-built store whose atlas initiative
holds the requirement lines, a fixture id map, the archived v6 ``epics.md`` and the entries whose plans carry the
statuses; ``ATLAS`` still describes each capability as the v6 heading it was.

Every tree here is a fixture under ``tmp_path`` and every flag tree is passed by path: this module never reads the
repository, so it runs in steward's package half.
"""

from __future__ import annotations

import json
import re
from datetime import date
from pathlib import Path
from typing import Any

import pytest
import yaml
from pyforge.core import planning_store
from pyforge.core.cutover_root import CutoverRootError
from pyforge.testing_kit import ticket_store as kit

from pyforge.steward.cutover_ledger import (
    EXTRACT_PATH,
    FROZEN_STATES,
    MODES,
    STATES,
    CutoverLedgerError,
    cap_id,
    extract_caps,
)
from pyforge.steward.cutover_ledger_check import (
    CASE_LIST,
    FINDING_CODES,
    WARNING_CODES,
    CheckReport,
    case_ids,
    check,
    citing_stories,
    covering_stories,
    expiry_form_problem,
    why_not_shipped,
)


@pytest.fixture(autouse=True)
def _legacy_shared_registries(monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 243.1: this module still holds the flag-OFF fallback, one shared ledger file."""
    monkeypatch.setattr("pyforge.steward.capability_registries.flag_on", lambda: False)


# Story 124.2: tracked paths are spelled as joins here -- steward's trigger-map scan counts a bare
# tracked-path literal as a read of the live tree, and this module reads none.
LEDGER = Path("docs", "foundry", "capability-ledger.yaml")
ID_MAP = Path("docs", "foundry", "capability-id-map.yaml")
PROJECT = "pyforge-atlas"
INITIATIVE = "atlas"
#: The prefix the fixture map gives a heading of the atlas Spec: its own, or the one of a `daf:` heading.
PREFIXES = {"": "ATLAS", "daf": "ADAF"}
ARCHIVED_EPICS = Path("archive-v6", "epics.md")
CASE = "k-core-cutover-default"
_STATUS_WORD = re.compile(r"\((?:ready|shipped|retired|minted|unbuilt|deleted|never built)\b[^)]*\)?", re.IGNORECASE)
_LEGACY = re.compile(r"RETIRED \d{4}-\d{2}-\d{2}")
#: The fold's marker: a line's first pinned group wins over any other status word (bmad_v7_fold.status_marker).
_PINNED = re.compile(r"\((?:ready|shipped|retired) \d{4}-\d{2}-\d{2}[^)]*\)")


def _ticket_path(root: Path) -> Path:
    folder = planning_store.initiative_dir(root, INITIATIVE)
    return folder / f"{folder.name}.md"


TICKET_PATH = _ticket_path(Path()).as_posix()

ATLAS = (
    "- **CAP-1 — the DAG is the orchestrator.** (shipped 2026-09-09)\n"
    "- **CAP-2 — all IO is catalog-declared.** (ready 2026-10-18)\n"
    "- **CAP-3 — the old board.** (retired 2026-11-10: never built)\n"
)
HEADINGS = {1: "the DAG is the orchestrator", 2: "all IO is catalog-declared", 3: "the old board"}

EPICS = (
    "# Epics\n\n## Epic 2: Catalog IO\n\n### Story 2.1: The catalog declares the IO\n\n"
    "**Type:** feature • **Effort:** S • **FR/AD:** spec-pyforge-atlas CAP-2 (FR-1) • AD-1\n"
    "**Flag:** none\n"
)
SPRINT = {"2-1-the-catalog-declares-the-io": "done"}

CELL = {
    "id": "cell:conda-forge-expert/skill",
    "path": "/".join((".agents", "skills", "conda-forge-expert", "")),
    "mode": "A-only",
    "expiry": "mason:39.2",
}

_DROP = object()


def _write(root: Path, rel: str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _row(n: int, mode: str = "rebuild", **decided: Any) -> dict[str, Any]:
    row: dict[str, Any] = {
        "id": f"ATLAS-CAP-{n}",
        "spec": PROJECT,
        "station": PROJECT,
        "heading": HEADINGS.get(n, f"capability {n}"),
        "path": TICKET_PATH,
        "mode": mode,
    }
    if mode == "rebuild":
        row["state"] = "planned"
    row.update(decided)
    return {key: value for key, value in row.items() if value is not _DROP}


def _rows() -> list[dict[str, Any]]:
    return [_row(1), _row(2), _row(3, "retire")]


def _ledger(
    root: Path,
    rows: list[dict[str, Any]] | None = None,
    cells: list[dict[str, Any]] | None = None,
    **header: Any,
) -> Path:
    doc: dict[str, Any] = {
        "schema": "pyforge.capability-ledger/v1",
        "generated_by": "pyforge steward cutover plan",
        "updated": "2026-11-10",
        "source_sha": "0123abcd",
        "extract": EXTRACT_PATH,
        "modes": list(MODES),
        "states": list(STATES),
        "frozen_states": list(FROZEN_STATES),
        "capabilities": _rows() if rows is None else rows,
        "cells": [dict(CELL)] if cells is None else cells,
    }
    for key, value in header.items():
        if value is _DROP:
            doc.pop(key, None)
        else:
            doc[key] = value
    return _write(root, LEDGER.as_posix(), yaml.safe_dump(doc, sort_keys=False, allow_unicode=True))


def _tree(
    root: Path,
    *,
    rows: list[dict[str, Any]] | None = None,
    cells: list[dict[str, Any]] | None = None,
    body: str = ATLAS,
    epics: str = EPICS,
    sprint: dict[str, str] | None = None,
    **header: Any,
) -> Path:
    _store(root, body, epics, SPRINT if sprint is None else sprint)
    _write(
        root,
        CASE_LIST.as_posix(),
        f"| id | slice | argv / nodeid |\n|---|---|---|\n| {CASE} | core | `…/test_cutover_root.py` |\n",
    )
    return _ledger(root, rows, cells, **header)


def _marker_text(line: str) -> str:
    hit = _PINNED.search(line) or _STATUS_WORD.search(line) or _LEGACY.search(line)
    return hit.group(0) if hit else ""


def _epics_of(sprint: dict[str, str]) -> list[kit.Epic]:
    """One entry for each v6 key, in the epic its key's first number names; its plan carries the status (a
    ``backlog`` one is a story file with no status, as the conversion leaves an unstarted Story; a ``planned`` one has
    neither a story file nor a plan, which the ticket tree reads as ``planned``)."""
    epics: dict[int, list[kit.Entry]] = {}
    for n, (key, status) in enumerate(sprint.items()):
        hit = re.match(r"^(\d+)-(\d+)-", key)
        epic = int(hit.group(1)) if hit else 2
        used = {entry.id for entry in epics.get(epic, [])}
        number = int(hit.group(2)) if hit and int(hit.group(2)) not in used else 100 + n
        held = kit.Entry(
            id=number,
            title=key,
            v6_key=key,
            story={} if status == "backlog" else None,
            plan=None if status in ("backlog", "planned") else kit.Plan(status=status),
        )
        epics.setdefault(epic, []).append(held)
    return [kit.Epic(id=epic, title=f"Epic {epic}", entries=tuple(held)) for epic, held in sorted(epics.items())]


def _covering(n: int, ids: tuple[str, ...], status: str | None) -> kit.Entry:
    plan = None if status is None else kit.Plan(status=status)
    return kit.Entry(id=n, title=f"covers {n}", covers=ids, plan=plan)


def _store(
    root: Path,
    body: str,
    epics: str | None,
    sprint: dict[str, str],
    covers: dict[int, list[str]] | None = None,
    statuses: dict[int, str | None] | None = None,
    others: tuple[kit.Initiative, ...] = (),
    requirements: tuple[str, ...] = (),
) -> None:
    """The atlas initiative of a kit-built store: its requirement lines and the id map from ``body``'s v6 headings,
    the archived ``epics.md`` (``None`` writes none) and the entries ``sprint`` gives; ``covers`` adds an epic 7 whose
    entry ``n`` covers the ids given, its plan ``done`` or as ``statuses`` gives it (``None``: no plan, which the
    ticket tree reads as ``planned``). ``others`` are further initiatives of the store, and ``requirements`` lines
    written after the capability lines."""
    caps = extract_caps(body)
    lines = [
        f"- {PREFIXES[cap.prefix]}-CAP-{cap.n}: {cap.heading or 'a capability'}. Success: it holds." for cap in caps
    ]
    lines.extend(requirements)
    rows = [
        {
            "id": f"{PREFIXES[cap.prefix]}-CAP-{cap.n}",
            "spec": PROJECT,
            "n": str(cap.n),
            "initiative": f"initiative-{PROJECT}",
            "ledger": cap_id(PROJECT, cap.n, cap.prefix),
            "handle": cap.heading,
            "marker": _marker_text(cap.line),
        }
        for cap in caps
    ]
    epic_list = _epics_of(sprint)
    if covers:
        entries = tuple(_covering(n, tuple(ids), (statuses or {}).get(n, "done")) for n, ids in covers.items())
        epic_list.append(kit.Epic(id=7, title="Epic 7", entries=entries))
    kit.build_store(
        root,
        [
            kit.Initiative(
                name=INITIATIVE,
                frontmatter={"status": "ready"},
                body="## Requirements\n\n" + "\n".join(lines) + "\n",
                epics=tuple(epic_list),
                files={} if epics is None else {ARCHIVED_EPICS.as_posix(): epics},
            ),
            *others,
        ],
    )
    _write(root, ID_MAP.as_posix(), yaml.safe_dump({"capabilities": rows}, sort_keys=False))


def _flags(directory: Path, root_of_record: str) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "flags.json"
    entry = {
        "state": "ENABLED",
        "variants": {"local-recipes": "local-recipes", "foundry": "foundry"},
        "defaultVariant": root_of_record,
    }
    path.write_text(json.dumps({"flags": {"pyforge.cutover_root": entry}}), encoding="utf-8")
    return path


def _codes(issues: tuple[tuple[str, str, str], ...]) -> list[tuple[str, str]]:
    return [(code, item) for code, item, _ in issues]


def _findings(root: Path, **kwargs: Any) -> list[tuple[str, str]]:
    return _codes(check(root, LEDGER, **kwargs).findings)


@pytest.fixture(autouse=True)
def _no_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PYFORGE_ENVIRONMENT", raising=False)
    monkeypatch.delenv("PYFORGE_FLAGS_PATH", raising=False)


# ---------------------------------------------------------------------------
# The contract: a clean ledger, nothing written, the closed code lists
# ---------------------------------------------------------------------------


def test_a_clean_ledger_has_no_finding_and_no_warning(tmp_path: Path) -> None:
    _tree(tmp_path)
    report = check(tmp_path, LEDGER)
    assert report == CheckReport()
    assert report.ok


def test_check_writes_nothing(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1), _row(2, "retire"), _row(9)])
    before = {path: path.read_bytes() for path in sorted(tmp_path.rglob("*")) if path.is_file()}
    report = check(tmp_path, LEDGER)
    assert not report.ok
    after = {path: path.read_bytes() for path in sorted(tmp_path.rglob("*")) if path.is_file()}
    assert after == before


def test_an_absolute_ledger_path_is_read_as_given(tmp_path: Path) -> None:
    _tree(tmp_path)
    assert check(tmp_path, tmp_path / LEDGER) == CheckReport()


def test_the_codes_are_the_written_set() -> None:
    assert len(FINDING_CODES) == len(set(FINDING_CODES)) == 28
    assert len(WARNING_CODES) == len(set(WARNING_CODES)) == 3
    assert not set(FINDING_CODES) & set(WARNING_CODES)


def test_findings_and_warnings_are_sorted_code_id_message_triples(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, heading="x"), _row(2, mode="move"), _row(3, "retire")])
    report = check(tmp_path, LEDGER)
    assert list(report.findings) == sorted(report.findings)
    assert all(len(issue) == 3 and all(isinstance(part, str) for part in issue) for issue in report.findings)


@pytest.mark.parametrize(
    ("text", "message"),
    [
        (None, "no capability ledger"),
        ("capabilities: [unclosed\n", "not YAML"),
        ("- a list\n", "not a mapping"),
    ],
)
def test_an_unreadable_ledger_is_a_named_error(tmp_path: Path, text: str | None, message: str) -> None:
    _tree(tmp_path)
    if text is None:
        (tmp_path / LEDGER).unlink()
    else:
        _write(tmp_path, LEDGER.as_posix(), text)
    with pytest.raises(CutoverLedgerError, match=message):
        check(tmp_path, LEDGER)


def test_an_unreadable_ticket_tree_is_a_named_error(tmp_path: Path) -> None:
    _tree(tmp_path)
    breakdown = planning_store.initiative_dir(tmp_path, INITIATIVE) / "tickets" / "tickets.toml"
    breakdown.write_text("[[epic]\n", encoding="utf-8")
    with pytest.raises(CutoverLedgerError, match="not TOML"):
        check(tmp_path, LEDGER)


# ---------------------------------------------------------------------------
# rebuild-never-built: ruling 3 as modes.md rule 7 writes it
# ---------------------------------------------------------------------------


def test_rebuild_never_built_fires_when_the_only_citing_story_is_blocked(tmp_path: Path) -> None:
    _tree(tmp_path, sprint={"2-1-the-catalog-declares-the-io": "blocked"})
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("rebuild-never-built", "ATLAS-CAP-2")]
    message = report.findings[0][2]
    assert "2.1 (blocked)" in message
    assert "B-only (carried by 2.1)" in message


def test_rebuild_never_built_is_silent_when_one_citing_story_is_done(tmp_path: Path) -> None:
    epics = EPICS + (
        "\n### Story 2.2: The catalog checks the IO\n\n**Type:** feature • **FR/AD:** spec-pyforge-atlas CAP-2 • AD-1\n"
    )
    sprint = {"2-1-the-catalog-declares-the-io": "blocked", "2-2-the-catalog-checks-the-io": "done"}
    _tree(tmp_path, epics=epics, sprint=sprint)
    assert check(tmp_path, LEDGER) == CheckReport()


def test_rebuild_never_built_settles_b_only_when_a_backlog_story_carries_it(tmp_path: Path) -> None:
    # modes.md rule 7: a backlog Story is live, as a blocked one is, so it carries the row to B-only.
    _tree(tmp_path, sprint={"2-1-the-catalog-declares-the-io": "backlog"})
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("rebuild-never-built", "ATLAS-CAP-2")]
    message = report.findings[0][2]
    assert "2.1 (backlog)" in message
    assert "B-only (carried by 2.1)" in message


def test_rebuild_never_built_settles_b_only_when_a_planned_story_carries_it(tmp_path: Path) -> None:
    """DW-steward-165-7-4: a story waiting as `planned` is live as a blocked or a backlog one is; only the finding's
    message changes with it."""
    _tree(tmp_path, sprint={"2-1-the-catalog-declares-the-io": "planned"})
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("rebuild-never-built", "ATLAS-CAP-2")]
    message = report.findings[0][2]
    assert "2.1 (planned)" in message
    assert "B-only (carried by 2.1)" in message


def test_rebuild_never_built_settles_retire_when_no_live_story_carries_it(tmp_path: Path) -> None:
    _tree(tmp_path, sprint={"2-1-the-catalog-declares-the-io": "in-progress"})
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("rebuild-never-built", "ATLAS-CAP-2")]
    assert "retire, marker (retired <date>: never built)" in report.findings[0][2]


def test_rebuild_never_built_fires_when_no_story_cites_the_capability(tmp_path: Path) -> None:
    _tree(tmp_path, epics="# Epics\n")
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("rebuild-never-built", "ATLAS-CAP-2")]
    assert "citing: none" in report.findings[0][2]


def test_rebuild_never_built_names_a_story_with_no_ledger_key(tmp_path: Path) -> None:
    _tree(tmp_path, sprint={})
    message = check(tmp_path, LEDGER).findings[0][2]
    assert "2.1 (no ticket)" in message


def test_rebuild_never_built_reads_done_among_several_keys_of_one_story(tmp_path: Path) -> None:
    # Two ledger keys share the 2-1- prefix; the first one read is blocked, the other done: done wins. An epic key
    # names no story and is skipped.
    sprint = {"2-1-a-stale-slug": "blocked", "2-1-the-catalog-declares-the-io": "done", "epic-2": "in-progress"}
    _tree(tmp_path, sprint=sprint)
    assert check(tmp_path, LEDGER) == CheckReport()


def test_rebuild_never_built_judges_each_ready_row_of_one_station(tmp_path: Path) -> None:
    body = ATLAS + "- **CAP-4 — a second ready capability.** (ready 2026-10-18)\n"
    epics = EPICS.replace("CAP-2 (FR-1)", "CAP-2 and CAP-4 (FR-1)")
    rows = [*_rows(), _row(4, heading="a second ready capability")]
    _tree(tmp_path, body=body, epics=epics, rows=rows, sprint={"2-1-the-catalog-declares-the-io": "backlog"})
    assert _findings(tmp_path) == [
        ("rebuild-never-built", "ATLAS-CAP-2"),
        ("rebuild-never-built", "ATLAS-CAP-4"),
    ]


def test_rebuild_never_built_names_a_citing_story_when_the_initiative_has_no_ticket_for_it(tmp_path: Path) -> None:
    _tree(tmp_path, sprint={"9-9-another-story": "done"})
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("rebuild-never-built", "ATLAS-CAP-2")]
    assert "2.1 (no ticket)" in report.findings[0][2]


def test_rebuild_never_built_reads_an_initiative_with_no_archived_epics_or_entries(tmp_path: Path) -> None:
    _tree(tmp_path, epics=None, sprint={})
    assert _findings(tmp_path) == [("rebuild-never-built", "ATLAS-CAP-2")]


def test_rebuild_never_built_reads_an_entry_that_covers_the_capability(tmp_path: Path) -> None:
    """Story 165.7: a Story minted after the move cites a capability by its entry's ``covers``."""
    _tree(tmp_path, epics="# Epics\n")
    assert _findings(tmp_path) == [("rebuild-never-built", "ATLAS-CAP-2")]
    _store(tmp_path, ATLAS, "# Epics\n", SPRINT, covers={3: ["ATLAS-CAP-2"]})
    assert "rebuild-never-built" not in {code for code, _ in _findings(tmp_path)}


def test_an_archived_citation_is_read_through_the_map(tmp_path: Path) -> None:
    """The v6 FR/AD line names `ATLAS-CAP-2`; the map gives it ATLAS-CAP-2, whose citing story is done."""
    _tree(tmp_path, sprint={"2-1-the-catalog-declares-the-io": "done"})
    assert check(tmp_path, LEDGER) == CheckReport()
    rows = yaml.safe_load((tmp_path / ID_MAP).read_text(encoding="utf-8"))["capabilities"]
    for row in rows:
        row["ledger"] = ""
    _write(tmp_path, ID_MAP.as_posix(), yaml.safe_dump({"capabilities": rows}, sort_keys=False))
    assert _findings(tmp_path) == [("rebuild-never-built", "ATLAS-CAP-2")]


def test_rebuild_never_built_reads_only_a_ready_heading(tmp_path: Path) -> None:
    # ATLAS-CAP-1 reads (shipped and no story cites it: a shipped capability was built.
    _tree(tmp_path, epics="# Epics\n", rows=[_row(1), _row(2, "B-only"), _row(3, "retire")])
    assert check(tmp_path, LEDGER) == CheckReport()


def test_rebuild_never_built_reads_a_parent_line(tmp_path: Path) -> None:
    epics = "### Story 2.1: The catalog declares the IO\n\nParent: spec-pyforge-atlas CAP-2\n"
    _tree(tmp_path, epics=epics, sprint={"2-1-the-catalog-declares-the-io": "blocked"})
    assert "B-only (carried by 2.1)" in check(tmp_path, LEDGER).findings[0][2]


# ---------------------------------------------------------------------------
# stale-ready-marker (Story 179.1, STEWRD-REQ-87)
# ---------------------------------------------------------------------------


def _covered(root: Path, *stories: str | None, marker: str = "(ready 2026-10-18)", steward: str | None = None) -> None:
    """A clean ledger tree whose ATLAS-CAP-2 carries ``marker``; atlas entry 7.n covers it with the n-th of ``stories``
    as its status, and with ``steward`` steward's entry 4.1 covers it with that one."""
    body = ATLAS.replace("(ready 2026-10-18)", marker)
    _tree(root, body=body)
    others = ()
    if steward is not None:
        epic = kit.Epic(id=4, title="Epic 4", entries=(_covering(1, ("ATLAS-CAP-2",), steward),))
        others = (kit.Initiative(name="steward", epics=(epic,)),)
    statuses = dict(enumerate(stories, start=1))
    _store(root, body, EPICS, SPRINT, {n: ["ATLAS-CAP-2"] for n in statuses}, statuses, others)


def test_a_ready_marker_whose_covering_stories_all_read_done_is_a_finding(tmp_path: Path) -> None:
    _covered(tmp_path, "done", "done")
    (found,) = check(tmp_path, LEDGER).findings
    assert found[:2] == ("stale-ready-marker", "ATLAS-CAP-2")
    assert "atlas 7.1, atlas 7.2" in found[2] and "--ship ATLAS-CAP-2" in found[2]


@pytest.mark.parametrize("status", ["built", "in-review", "blocked", "dropped", None])
def test_a_covering_story_that_is_not_done_leaves_the_marker_ready(tmp_path: Path, status: str | None) -> None:
    _covered(tmp_path, "done", status)
    assert check(tmp_path, LEDGER) == CheckReport()


def test_a_covering_story_of_another_initiative_counts(tmp_path: Path) -> None:
    _covered(tmp_path, "done", steward="in-progress")
    assert dict(covering_stories(tmp_path)["ATLAS-CAP-2"]) == {"atlas 7.1": "done", "steward 4.1": "in-progress"}
    assert check(tmp_path, LEDGER) == CheckReport()
    _covered(tmp_path, "done", steward="done")
    assert _findings(tmp_path) == [("stale-ready-marker", "ATLAS-CAP-2")]


def test_a_ready_capability_no_entry_covers_keeps_the_marker_its_spec_gave_it(tmp_path: Path) -> None:
    """Its archived citing Story 2.1 reads ``done`` (``EPICS``), and an archived citation is not a covering Story."""
    _covered(tmp_path)
    assert covering_stories(tmp_path) == {}
    assert check(tmp_path, LEDGER) == CheckReport()


@pytest.mark.parametrize(
    "marker",
    [
        "(ready 2026-10-18; not met: the second run, DW-atlas-1)",
        "(ready 2026-10-18; operator act open, DW-atlas-2)",
        "(ready 2026-10-18; extends CAP-1; not met: the second run, DW-atlas-1)",
        "(shipped 2026-10-19)",
    ],
)
def test_a_marker_that_says_why_it_reads_ready_or_reads_shipped_is_not_stale(tmp_path: Path, marker: str) -> None:
    _covered(tmp_path, "done", marker=marker)
    assert check(tmp_path, LEDGER) == CheckReport()


def test_a_ready_marker_with_other_text_after_its_date_is_stale(tmp_path: Path) -> None:
    _covered(tmp_path, "done", marker="(ready 2026-10-18; amended 2026-11-01; superseded by CAP-1)")
    assert _findings(tmp_path) == [("stale-ready-marker", "ATLAS-CAP-2")]


def test_a_covering_status_is_read_by_the_entrys_own_reference(tmp_path: Path) -> None:
    """Entry 7.1 is in progress. Entry 2.1, given a v6 key that opens ``7-1-``, is done and is another Story."""
    _covered(tmp_path, "in-progress")
    (toml,) = [path for path in tmp_path.rglob("tickets.toml") if 'v6_key = "2-1-' in path.read_text(encoding="utf-8")]
    toml.write_text(toml.read_text(encoding="utf-8").replace('v6_key = "2-1-', 'v6_key = "7-1-'), encoding="utf-8")
    assert covering_stories(tmp_path) == {"ATLAS-CAP-2": (("atlas 7.1", "in-progress"),)}
    assert "stale-ready-marker" not in {code for code, _ in _findings(tmp_path)}


def _covered_through(root: Path, status: str, *lines: str, steward: str = "") -> None:
    """A clean ledger tree whose ready ATLAS-CAP-2 is named by the ``covers`` of the done entry 7.1; entry 7.2, of
    ``status``, covers ATLAS-REQ-1 alone. ``lines`` are written under atlas's ``## Requirements``, and ``steward`` under
    steward's."""
    _tree(root)
    covers, statuses = {1: ["ATLAS-CAP-2"], 2: ["ATLAS-REQ-1"]}, {1: "done", 2: status}
    others = (kit.Initiative(name="steward", body=f"## Requirements\n\n{steward}\n"),) if steward else ()
    _store(root, ATLAS, EPICS, SPRINT, covers, statuses, others, lines)


def test_a_story_that_covers_a_requirement_whose_line_names_the_capability_covers_it(tmp_path: Path) -> None:
    line = "- ATLAS-REQ-1 (FR-1): All IO shall be declared. ← ATLAS-CAP-2"
    _covered_through(tmp_path, "in-progress", line)
    assert covering_stories(tmp_path)["ATLAS-CAP-2"] == (("atlas 7.1", "done"), ("atlas 7.2", "in-progress"))
    assert check(tmp_path, LEDGER) == CheckReport()
    _covered_through(tmp_path, "done", line)
    (found,) = check(tmp_path, LEDGER).findings
    assert found[:2] == ("stale-ready-marker", "ATLAS-CAP-2") and "atlas 7.1, atlas 7.2" in found[2]


@pytest.mark.parametrize(
    ("line", "named"),
    [
        ("- ATLAS-REQ-1: IO is declared. ← ATLAS-CAP-1, ATLAS-CAP-2", {"ATLAS-CAP-1", "ATLAS-CAP-2"}),
        ("- ATLAS-REQ-1: IO is declared. ← ATLAS-CAP-1, spec-pyforge-core:CORE-CAP-2", {"ATLAS-CAP-1", "CORE-CAP-2"}),
        ("- ATLAS-REQ-1 ← ATLAS-CAP-1: IO is declared.", {"ATLAS-CAP-1"}),
        ("- ATLAS-REQ-1: IO is declared. <- ATLAS-CAP-1", {"ATLAS-CAP-1"}),
        ("- ATLAS-REQ-1: IO is declared, as ATLAS-CAP-2 says. ← ATLAS-CAP-1", {"ATLAS-CAP-1"}),
        ("- ATLAS-REQ-1: IO is declared, as ATLAS-CAP-1 says.", set()),
        ("- ATLAS-REQ-11: IO is declared. ← ATLAS-CAP-1", set()),
        ("\n## Notes\n\n- ATLAS-REQ-1: IO is declared. ← ATLAS-CAP-1", set()),
    ],
    ids=[
        "two",
        "of-another-spec",
        "arrow-first",
        "ascii",
        "text-before",
        "no-arrow",
        "another-id",
        "not-a-requirement",
    ],
)
def test_a_requirement_line_names_the_capabilities_after_its_arrow(tmp_path: Path, line: str, named: set[str]) -> None:
    _covered_through(tmp_path, "in-progress", line)
    held = covering_stories(tmp_path)
    assert {cap for cap, stories in held.items() if "-CAP-" in cap and ("atlas 7.2", "in-progress") in stories} == named


def test_a_requirement_line_of_another_initiative_counts(tmp_path: Path) -> None:
    """Steward's ticket holds the line of the requirement that atlas's entry 7.2 covers."""
    _covered_through(tmp_path, "in-progress")
    assert _findings(tmp_path) == [("stale-ready-marker", "ATLAS-CAP-2")]
    _covered_through(tmp_path, "in-progress", steward="- ATLAS-REQ-1: IO is declared. ← ATLAS-CAP-2")
    assert dict(covering_stories(tmp_path)["ATLAS-CAP-2"]) == {"atlas 7.1": "done", "atlas 7.2": "in-progress"}
    assert check(tmp_path, LEDGER) == CheckReport()


def test_a_story_that_covers_the_capability_both_ways_is_named_once(tmp_path: Path) -> None:
    _tree(tmp_path)
    line = "- ATLAS-REQ-1: IO is declared. ← ATLAS-CAP-2"
    _store(tmp_path, ATLAS, EPICS, SPRINT, {1: ["ATLAS-REQ-1", "ATLAS-CAP-2"]}, requirements=(line,))
    assert covering_stories(tmp_path)["ATLAS-CAP-2"] == (("atlas 7.1", "done"),)


def test_an_entry_whose_id_the_ticket_tree_spells_another_way_does_not_read_done(tmp_path: Path) -> None:
    """The ticket tree reads the entry id ``"02"`` as ``2``, so no status answers the reference ``7.02``."""
    _covered(tmp_path, "done", "done")
    (toml,) = [path for path in tmp_path.rglob("tickets.toml") if "ATLAS-CAP-2" in path.read_text(encoding="utf-8")]
    held = toml.read_text(encoding="utf-8")
    assert held.count("\nid = 2\n") == 1
    toml.write_text(held.replace("\nid = 2\n", '\nid = "02"\n'), encoding="utf-8")
    assert covering_stories(tmp_path)["ATLAS-CAP-2"] == (("atlas 7.1", "done"), ("atlas 7.02", "no ticket"))
    assert check(tmp_path, LEDGER) == CheckReport()


def test_a_ticket_tree_core_refuses_is_a_named_error(tmp_path: Path) -> None:
    """Every file parses, and two plans name one Story, which ``pyforge.core.ticket_tree`` refuses."""
    _covered(tmp_path, "done")
    (plan,) = (path for path in tmp_path.rglob("*-plan.md") if "epic-7" in path.as_posix())
    (plan.parent / "second-plan.md").write_text(plan.read_text(encoding="utf-8"), encoding="utf-8")
    with pytest.raises(CutoverLedgerError, match="the ticket tree cannot be read .*are both plans for ticket"):
        covering_stories(tmp_path)


def test_an_unreadable_tree_of_another_initiative_is_a_named_error(tmp_path: Path) -> None:
    _covered(tmp_path, "done", steward="done")
    folder = planning_store.initiative_dir(tmp_path, "steward")
    (folder / "tickets" / "tickets.toml").write_text("[[epic]\n", encoding="utf-8")
    with pytest.raises(CutoverLedgerError):
        check(tmp_path, LEDGER)


@pytest.mark.parametrize(
    ("marker", "stories", "why"),
    [
        ("(ready 2026-10-18)", (("atlas 7.1", "done"),), None),
        ("(ready 2026-10-18; amended)", (("atlas 7.1", "done"), ("steward 4.2", "done")), None),
        ("(ready 2026-10-18)", (("atlas 7.1", "done"), ("atlas 7.2", "built")), "atlas 7.2 (built)"),
        ("(ready 2026-10-18)", (), "no Story of the live ticket tree covers it"),
        ("(ready 2026-10-18; not met: x, DW-a-1)", (("atlas 7.1", "done"),), "says not met"),
        ("(ready 2026-10-18; operator act open, DW-a-1)", (("atlas 7.1", "done"),), "says operator act open"),
        ("(shipped 2026-10-18)", (("atlas 7.1", "done"),), "reads shipped, not ready"),
        ("(retired 2026-10-18: gone)", (("atlas 7.1", "done"),), "reads retired, not ready"),
        ("(unbuilt)", (("atlas 7.1", "done"),), "reads unknown, not ready"),
        ("", (("atlas 7.1", "done"),), "carries no marker"),
    ],
)
def test_why_not_shipped(marker: str, stories: tuple[tuple[str, str], ...], why: str | None) -> None:
    said = why_not_shipped(marker, stories)
    if why is None:
        assert said is None
    else:
        assert said is not None and why in said


# ---------------------------------------------------------------------------
# Citing stories: the FR/AD or Parent line of a `### Story E.S` block
# ---------------------------------------------------------------------------


def test_citing_stories_reads_prefixes_specs_ranges_and_the_station_default() -> None:
    epics = (
        "### Story 121.6: The check\n\n"
        "**Type:** feature • **FR/AD:** spec-foundry-capability-ledger fcl:CAP-1 and fcl:CAP-2 • fnd:AD-25\n"
        "### Story 121.7: The modes\n\n"
        "**FR/AD:** spec-pyforge-atlas CAP-18..CAP-20 and spec-pyforge-mason CAP-8 to CAP-9 • pap:CAP-1\n"
        "### Story 121.8: The station's own\n\n"
        "**Parent:** CAP-4–5 and spec-pyforge-core:CAP-13\n"
    )
    cites = citing_stories(epics, "pyforge-steward")
    assert cites == {
        "fcl:CAP-1": ("121.6",),
        "fcl:CAP-2": ("121.6",),
        "pyforge-atlas:CAP-18": ("121.7",),
        "pyforge-atlas:CAP-19": ("121.7",),
        "pyforge-atlas:CAP-20": ("121.7",),
        "pyforge-mason:CAP-8": ("121.7",),
        "pyforge-mason:CAP-9": ("121.7",),
        "pap:CAP-1": ("121.7",),
        "pyforge-steward:CAP-4": ("121.8",),
        "pyforge-steward:CAP-5": ("121.8",),
        "pyforge-core:CAP-13": ("121.8",),
    }


def test_citing_stories_reads_past_a_bullet_inside_the_label() -> None:
    epics = (
        "### Story 9.1: A fix\n\n"
        "**Type:** fix • **FR/AD:** — (a `fix`, so no new CAP) • spec-pyforge-atlas CAP-8 (the read surface) • AD-11\n"
    )
    assert citing_stories(epics, PROJECT) == {"pyforge-atlas:CAP-8": ("9.1",)}


def test_citing_stories_reads_only_the_fr_ad_and_parent_labels() -> None:
    epics = (
        "### Story 3.1: Elsewhere\n\n"
        "**Type:** feature • **Surface:** CAP-7 • **FR/AD:** spec-pyforge-atlas CAP-2 • **Flag:** CAP-8\n"
        "**Given** CAP-9 has no judge\n"
        "## Epic 4\n\n**FR/AD:** spec-pyforge-atlas CAP-10\n"
    )
    assert citing_stories(epics, PROJECT) == {"pyforge-atlas:CAP-2": ("3.1",)}


def test_citing_stories_continues_a_wrapped_label() -> None:
    epics = "### Story 3.1: Wrapped\n\n**FR/AD:** spec-pyforge-atlas CAP-2 and\n  CAP-3 (the rest)\n\n**Flag:** none\n"
    assert citing_stories(epics, PROJECT) == {"pyforge-atlas:CAP-2": ("3.1",), "pyforge-atlas:CAP-3": ("3.1",)}


def test_citing_stories_keeps_file_order_and_names_a_story_once() -> None:
    epics = "### Story 5.2: Second\n\n**FR/AD:** CAP-1 • **Parent:** CAP-1\n### Story 5.1: First\n\n**FR/AD:** CAP-1\n"
    assert citing_stories(epics, PROJECT) == {"pyforge-atlas:CAP-1": ("5.2", "5.1")}


def test_citing_stories_reads_a_bare_cap_only_after_a_spec_off_station() -> None:
    epics = "### Story 1.1: Governance\n\n**FR/AD:** CAP-1 and spec-one-chain-per-station CAP-5\n"
    assert citing_stories(epics, "governance") == {"one-chain-per-station:CAP-5": ("1.1",)}


@pytest.mark.parametrize("span", ["CAP-9..CAP-3", "CAP-1..CAP-500"])
def test_citing_stories_reads_an_impossible_range_as_its_start(span: str) -> None:
    epics = f"### Story 1.1: Range\n\n**FR/AD:** {span}\n"
    start = span.split("..")[0]
    assert citing_stories(epics, PROJECT) == {f"pyforge-atlas:{start}": ("1.1",)}


# ---------------------------------------------------------------------------
# The rows against the live Specs
# ---------------------------------------------------------------------------


def test_unclassified_live_capability_with_no_row(tmp_path: Path) -> None:
    _tree(tmp_path, body=ATLAS + "- **CAP-4 — a new capability.** (shipped 2026-11-01)\n")
    assert _findings(tmp_path) == [("unclassified", "ATLAS-CAP-4")]


def test_orphan_row_with_no_live_capability(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[*_rows(), _row(9)])
    assert _findings(tmp_path) == [("orphan-row", "ATLAS-CAP-9")]


def test_archived_spec_row_is_refused_not_orphaned(tmp_path: Path) -> None:
    archived = _row(1, id="hub:CAP-1", path="archive/_bmad-output/projects/pyforge-old/specs/spec-hub/SPEC.md")
    _tree(tmp_path, rows=[*_rows(), archived])
    assert _findings(tmp_path) == [("archived-spec-row", "hub:CAP-1")]


def test_heading_drift_from_the_spec_title(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, heading="the DAG orchestrates"), _row(2), _row(3, "retire")])
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("heading-drift", "ATLAS-CAP-1")]
    assert "'the DAG is the orchestrator'" in report.findings[0][2]


@pytest.mark.parametrize("where", ["rows", "cells"])
def test_duplicate_cap_id_across_rows_and_cells(tmp_path: Path, where: str) -> None:
    twin = _row(1, mode="A-only", state=_DROP, expiry="steward:121.5")
    if where == "rows":
        _tree(tmp_path, rows=[*_rows(), twin])
    else:
        _tree(tmp_path, cells=[dict(CELL), {**CELL, "id": "ATLAS-CAP-1"}])
    assert ("duplicate-cap-id", "ATLAS-CAP-1") in _findings(tmp_path)


# ---------------------------------------------------------------------------
# The header: schema v1, every key, in order
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("header", "detail"),
    [
        ({"move": []}, "'move' is not in schema v1"),
        ({"source_sha": _DROP}, "'source_sha' is missing"),
        ({"schema": "pyforge.capability-ledger/v2"}, "schema is"),
        ({"modes": ["rebuild", "retire", "A-only", "B-only"]}, "modes is"),
        ({"updated": date(2026, 11, 10)}, "not a quoted YYYY-MM-DD"),
        ({"source_sha": 123}, "not a quoted string"),
        ({"capabilities": {"id": "x"}}, "capabilities is not a list"),
        ({"cells": ["cell:loose"]}, "not a mapping with an id"),
    ],
)
def test_bad_header(tmp_path: Path, header: dict[str, Any], detail: str) -> None:
    _tree(tmp_path, **header)
    report = check(tmp_path, LEDGER)
    bad = [message for code, _, message in report.findings if code == "bad-header"]
    assert any(detail in message for message in bad), report.findings


def test_bad_header_names_keys_out_of_order(tmp_path: Path) -> None:
    _tree(tmp_path)
    data = yaml.safe_load((tmp_path / LEDGER).read_text(encoding="utf-8"))
    reordered = {"generated_by": data.pop("generated_by"), **data}
    _write(tmp_path, LEDGER.as_posix(), yaml.safe_dump(reordered, sort_keys=False, allow_unicode=True))
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("bad-header", "header")]
    assert "out of the schema v1 order" in report.findings[0][2]


def test_a_ledger_with_no_capability_list_reads_every_capability_unclassified(tmp_path: Path) -> None:
    _tree(tmp_path, capabilities=None)
    findings = _findings(tmp_path)
    assert ("unclassified", "ATLAS-CAP-1") in findings
    assert ("unclassified", "ATLAS-CAP-3") in findings


# ---------------------------------------------------------------------------
# Modes, states and the decided keys
# ---------------------------------------------------------------------------


def test_bad_mode_on_a_row_and_on_a_cell(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, mode="move"), _row(2), _row(3, "retire")], cells=[{**CELL, "mode": "rebuild"}])
    findings = _findings(tmp_path)
    assert ("bad-mode", "ATLAS-CAP-1") in findings
    assert ("bad-mode", "cell:conda-forge-expert/skill") in findings


@pytest.mark.parametrize(
    ("row", "detail"),
    [
        (_row(1, state="shipped"), "is not one of"),
        (_row(1, mode="B-only", state="planned"), "a state is for rebuild rows only"),
    ],
)
def test_bad_state(tmp_path: Path, row: dict[str, Any], detail: str) -> None:
    _tree(tmp_path, rows=[row, _row(2), _row(3, "retire")])
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("bad-state", "ATLAS-CAP-1")]
    assert detail in report.findings[0][2]


def test_rebuild_without_state(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, state=_DROP), _row(2), _row(3, "retire")])
    assert _findings(tmp_path) == [("rebuild-without-state", "ATLAS-CAP-1")]


def test_a_only_without_expiry(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, mode="A-only", state=_DROP), _row(2), _row(3, "retire")])
    assert _findings(tmp_path) == [("a-only-without-expiry", "ATLAS-CAP-1")]


@pytest.mark.parametrize("expiry", [None, ""])
def test_cell_without_expiry(tmp_path: Path, expiry: str | None) -> None:
    _tree(tmp_path, cells=[{**CELL, "expiry": expiry}])
    assert _findings(tmp_path) == [("cell-without-expiry", "cell:conda-forge-expert/skill")]


@pytest.mark.parametrize("expiry", ["steward:121.5", "mason:39.2", "2026-12-01", "flip"])
def test_the_three_expiry_forms_are_accepted(expiry: str) -> None:
    assert expiry_form_problem(expiry) is None


@pytest.mark.parametrize(
    ("expiry", "detail"),
    [
        (44.1, "not a quoted string"),
        (date(2026, 12, 1), "not a quoted string"),
        ("44.10", "none of"),
        ("steward:44", "none of"),
        ("pyforge-steward:44.10", "none of"),
        ("nobody:1.2", "none of"),
        ("2026-02-30", "not a calendar date"),
        ("soon", "none of"),
    ],
)
def test_bad_expiry_form(tmp_path: Path, expiry: Any, detail: str) -> None:
    problem = expiry_form_problem(expiry)
    assert problem is not None and detail in problem
    _tree(tmp_path, rows=[_row(1, mode="A-only", state=_DROP, expiry=expiry), _row(2), _row(3, "retire")])
    assert _findings(tmp_path) == [("bad-expiry-form", "ATLAS-CAP-1")]


def test_bad_expiry_form_on_a_row_that_is_not_a_only(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, expiry="steward:121.5"), _row(2), _row(3, "retire")])
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("bad-expiry-form", "ATLAS-CAP-1")]
    assert "an expiry is for A-only rows only" in report.findings[0][2]


def test_bad_expiry_form_on_a_cell(tmp_path: Path) -> None:
    _tree(tmp_path, cells=[{**CELL, "expiry": "39.2"}])
    assert _findings(tmp_path) == [("bad-expiry-form", "cell:conda-forge-expert/skill")]


def test_verified_without_case(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, state="verified-in-foundry"), _row(2), _row(3, "retire")])
    assert _findings(tmp_path) == [("verified-without-case", "ATLAS-CAP-1")]


@pytest.mark.parametrize("case", ["k-not-on-the-list", "docs/foundry/frames/x.frame.md", ""])
def test_unknown_case(tmp_path: Path, case: str) -> None:
    _tree(tmp_path, rows=[_row(1, case_id=case), _row(2), _row(3, "retire")])
    assert _findings(tmp_path) == [("unknown-case", "ATLAS-CAP-1")]


def test_a_verified_row_with_a_listed_case_passes(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, state="verified-in-foundry", case_id=CASE), _row(2), _row(3, "retire")])
    assert check(tmp_path, LEDGER) == CheckReport()


def test_case_ids_read_the_first_column_of_the_case_list(tmp_path: Path) -> None:
    assert case_ids(tmp_path) == frozenset()
    _write(
        tmp_path,
        CASE_LIST.as_posix(),
        "| id | slice |\n|---|---|\n| k-one | core |\n|k-two|core|\n| not-a-case | core |\nk-three in prose\n",
    )
    assert case_ids(tmp_path) == frozenset({"k-one", "k-two"})


@pytest.mark.parametrize("frozen", [_DROP, [], [""], "src/x"])
def test_rebuilding_without_frozen_paths(tmp_path: Path, frozen: Any) -> None:
    _tree(tmp_path, rows=[_row(1, state="rebuilding", frozen_paths=frozen), _row(2), _row(3, "retire")])
    assert _findings(tmp_path) == [("rebuilding-without-frozen-paths", "ATLAS-CAP-1")]


def test_a_rebuilding_row_with_frozen_paths_passes(tmp_path: Path) -> None:
    row = _row(1, state="rebuilding", frozen_paths=["/".join(("src", "shared", "packages", "pyforge-atlas", ""))])
    _tree(tmp_path, rows=[row, _row(2), _row(3, "retire")])
    assert check(tmp_path, LEDGER) == CheckReport()


def test_launch_not_rebuild(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, launch=True), _row(2, "B-only", launch=True), _row(3, "retire")])
    assert _findings(tmp_path) == [("launch-not-rebuild", "ATLAS-CAP-2")]


def test_pending_without_question(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, mode="pending", state=_DROP), _row(2), _row(3, "retire")])
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("pending-without-question", "ATLAS-CAP-1")]
    assert report.warnings == ()


@pytest.mark.parametrize("question", ["", "   "])
def test_pending_without_question_when_the_question_is_blank(tmp_path: Path, question: str) -> None:
    _tree(tmp_path, rows=[_row(1, mode="pending", state=_DROP, pending_on=question), _row(2), _row(3, "retire")])
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("pending-without-question", "ATLAS-CAP-1")]
    assert report.warnings == ()


def test_mode_pending_with_a_question_is_a_warning(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, mode="pending", state=_DROP, pending_on="steward Q3"), _row(2), _row(3, "retire")])
    report = check(tmp_path, LEDGER)
    assert report.ok
    assert _codes(report.warnings) == [("mode-pending", "ATLAS-CAP-1")]
    assert "'steward Q3'" in report.warnings[0][2]


def test_defaulted_row_is_a_warning_every_run(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, defaulted="2026-11-10"), _row(2), _row(3, "retire")])
    for _ in range(2):
        report = check(tmp_path, LEDGER)
        assert report.ok
        assert _codes(report.warnings) == [("defaulted-row", "ATLAS-CAP-1")]


# ---------------------------------------------------------------------------
# Dependencies
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("deps", [["ATLAS-CAP-99"], [7], "ATLAS-CAP-2"])
def test_unresolved_dependency(tmp_path: Path, deps: Any) -> None:
    _tree(tmp_path, rows=[_row(1, depends_on=deps), _row(2), _row(3, "retire")])
    assert _findings(tmp_path) == [("unresolved-dependency", "ATLAS-CAP-1")]


def test_a_dependency_on_a_row_or_a_cell_resolves(tmp_path: Path) -> None:
    row = _row(1, depends_on=["ATLAS-CAP-2", "cell:conda-forge-expert/skill"])
    _tree(tmp_path, rows=[row, _row(2), _row(3, "retire")])
    assert check(tmp_path, LEDGER) == CheckReport()


def test_dependency_cycle_is_named_once(tmp_path: Path) -> None:
    rows = [
        _row(1, depends_on=["ATLAS-CAP-2"]),
        _row(2, depends_on=["ATLAS-CAP-1"]),
        _row(3, "retire", depends_on=["ATLAS-CAP-3"]),
    ]
    _tree(tmp_path, rows=rows)
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [
        ("dependency-cycle", "ATLAS-CAP-1"),
        ("dependency-cycle", "ATLAS-CAP-3"),
    ]
    assert report.findings[0][2] == "ATLAS-CAP-1 -> ATLAS-CAP-2 -> ATLAS-CAP-1"


def test_a_dependency_chain_without_a_cycle_passes(tmp_path: Path) -> None:
    rows = [
        _row(1, depends_on=["ATLAS-CAP-2", "ATLAS-CAP-3"]),
        _row(2, depends_on=["ATLAS-CAP-3"]),
        _row(3, "retire", depends_on=[]),
    ]
    _tree(tmp_path, rows=rows)
    assert check(tmp_path, LEDGER) == CheckReport()


# ---------------------------------------------------------------------------
# The flip expiry: lapses only when the root of record is foundry
# ---------------------------------------------------------------------------


def _flip_tree(root: Path) -> None:
    rows = [_row(1, mode="A-only", state=_DROP, expiry="flip"), _row(2), _row(3, "retire")]
    _tree(root, rows=rows, cells=[{**CELL, "expiry": "flip"}])


def test_flip_expiry_lapses_when_the_root_of_record_is_foundry(tmp_path: Path) -> None:
    _flip_tree(tmp_path)
    flags = _flags(tmp_path / "flags", "foundry")
    assert _findings(tmp_path, flags_path=flags) == [
        ("flip-expiry-lapsed", "ATLAS-CAP-1"),
        ("flip-expiry-lapsed", "cell:conda-forge-expert/skill"),
    ]


def test_flip_expiry_holds_while_the_root_of_record_is_local_recipes(tmp_path: Path) -> None:
    _flip_tree(tmp_path)
    flags = _flags(tmp_path / "flags", "local-recipes")
    assert check(tmp_path, LEDGER, flags_path=flags) == CheckReport()


def test_flip_expiry_reads_no_flag_tree_when_no_row_carries_one(tmp_path: Path) -> None:
    _tree(tmp_path)
    assert check(tmp_path, LEDGER, flags_path=tmp_path / "absent" / "flags.json") == CheckReport()


def test_flip_expiry_with_an_unreadable_flag_tree_is_a_named_error(tmp_path: Path) -> None:
    _flip_tree(tmp_path)
    with pytest.raises(CutoverRootError):
        check(tmp_path, LEDGER, flags_path=tmp_path / "absent" / "flags.json")


# ---------------------------------------------------------------------------
# Markers: the Spec heading against the row's mode
# ---------------------------------------------------------------------------


def test_retire_without_marker(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, "retire"), _row(2), _row(3, "retire")])
    assert _findings(tmp_path) == [("retire-without-marker", "ATLAS-CAP-1")]


def test_retire_without_marker_accepts_the_legacy_retired_form(tmp_path: Path) -> None:
    body = ATLAS + "- **CAP-4 — RETIRED 2026-11-10 the old export.**\n"
    _tree(tmp_path, body=body, rows=[*_rows(), _row(4, "retire", heading="RETIRED 2026-11-10 the old export")])
    assert check(tmp_path, LEDGER) == CheckReport()


@pytest.mark.parametrize("mode", ["rebuild", "A-only", "B-only"])
def test_marker_contradicts_mode(tmp_path: Path, mode: str) -> None:
    row = _row(3, mode, **({"expiry": "steward:121.5"} if mode == "A-only" else {}))
    _tree(tmp_path, rows=[_row(1), _row(2), row])
    assert _findings(tmp_path) == [("marker-contradicts-mode", "ATLAS-CAP-3")]


@pytest.mark.parametrize(
    "token",
    ["(minted 2026-09-19)", "(unbuilt)", "(deleted 2026-10-01)", "(never built)", "(retired)", "(ready)"],
)
def test_unknown_marker_is_a_finding(tmp_path: Path, token: str) -> None:
    body = ATLAS + f"- **CAP-4 — a capability with a stray token.** {token}\n"
    _tree(tmp_path, body=body, rows=[*_rows(), _row(4, heading="a capability with a stray token")])
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("unknown-marker", "ATLAS-CAP-4")]
    assert token.rstrip(")") in report.findings[0][2]
    assert report.warnings == ()


def test_unknown_marker_is_not_read_where_a_pinned_marker_wins(tmp_path: Path) -> None:
    body = ATLAS + "- **CAP-4 — a capability.** (minted 2026-09-19) (shipped 2026-10-01)\n"
    _tree(tmp_path, body=body, rows=[*_rows(), _row(4, heading="a capability")])
    assert check(tmp_path, LEDGER) == CheckReport()


def test_no_marker_is_a_warning_not_a_finding(tmp_path: Path) -> None:
    body = ATLAS + "- **CAP-4 — a capability with no status.**\n"
    _tree(tmp_path, body=body, rows=[*_rows(), _row(4, heading="a capability with no status")])
    report = check(tmp_path, LEDGER)
    assert report.ok
    assert _codes(report.warnings) == [("no-marker", "ATLAS-CAP-4")]


def test_no_marker_on_a_retire_row_is_also_retire_without_marker(tmp_path: Path) -> None:
    body = ATLAS + "- **CAP-4 — a capability with no status.**\n"
    _tree(tmp_path, body=body, rows=[*_rows(), _row(4, "retire", heading="a capability with no status")])
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("retire-without-marker", "ATLAS-CAP-4")]
    assert _codes(report.warnings) == [("no-marker", "ATLAS-CAP-4")]


# steward Story 164.4 (operator ruling 2026-12-10 (bn)): a `daf:` heading is a live capability like any other.
DAF = "\n## Absorbed\n\n### `daf:CAP-1` — the accelerator contract\n\n*Intent.* one shape.\n"


def _daf_row(n: int) -> dict[str, Any]:
    return _row(n, "A-only", id=f"ADAF-CAP-{n}", heading="the accelerator contract", expiry="steward:121.5")


def test_a_daf_heading_with_no_row_is_unclassified(tmp_path: Path) -> None:
    _tree(tmp_path, body=ATLAS + DAF)
    assert _findings(tmp_path) == [("unclassified", "ADAF-CAP-1")]


def test_a_daf_row_that_no_heading_defines_is_an_orphan_row(tmp_path: Path) -> None:
    _tree(tmp_path, body=ATLAS + DAF, rows=[*_rows(), _daf_row(1), _daf_row(2)])
    assert _findings(tmp_path) == [("orphan-row", "ADAF-CAP-2")]


# ---------------------------------------------------------------------------
# Story 165.7: the rows against the id map
# ---------------------------------------------------------------------------


def test_a_row_id_in_the_form_of_before_the_move_is_unprefixed(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[_row(1, id="pyforge-atlas:CAP-1"), _row(2), _row(3, "retire")])
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("unclassified", "ATLAS-CAP-1"), ("unprefixed-id", "pyforge-atlas:CAP-1")]
    assert "the capability id map gives ATLAS-CAP-1" in report.findings[1][2]


def test_a_row_whose_path_is_not_the_ticket_drifts(tmp_path: Path) -> None:
    gone = "/".join(("_bmad-output", "projects", PROJECT, "x", "SPEC.md"))
    _tree(tmp_path, rows=[_row(1, path=gone), _row(2), _row(3, "retire")])
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("path-drift", "ATLAS-CAP-1")]
    assert TICKET_PATH in report.findings[0][2]


def test_a_requirement_line_the_map_lacks_is_unmapped(tmp_path: Path) -> None:
    _tree(tmp_path)
    ticket = _ticket_path(tmp_path)
    ticket.write_text(ticket.read_text(encoding="utf-8") + "- ATLAS-CAP-8: no map row. Success: x.\n", "utf-8")
    report = check(tmp_path, LEDGER)
    assert _codes(report.findings) == [("unmapped-capability", "ATLAS-CAP-8")]
    assert "the capability id map lacks" in report.findings[0][2]


def test_a_map_row_whose_ledger_row_is_missing_fails(tmp_path: Path) -> None:
    """A map row with a requirement line and no ledger row is unclassified; one no ticket holds is unmapped."""
    _tree(tmp_path)
    rows = yaml.safe_load((tmp_path / ID_MAP).read_text(encoding="utf-8"))["capabilities"]
    planted = {**rows[0], "id": "ATLAS-CAP-8", "n": "8", "ledger": "pyforge-atlas:CAP-8", "handle": "eight"}
    _write(tmp_path, ID_MAP.as_posix(), yaml.safe_dump({"capabilities": [*rows, planted]}, sort_keys=False))
    assert _findings(tmp_path) == [("unmapped-capability", "ATLAS-CAP-8")]
    ticket = _ticket_path(tmp_path)
    ticket.write_text(ticket.read_text(encoding="utf-8") + "- ATLAS-CAP-8: eight. Success: x.\n", "utf-8")
    assert _findings(tmp_path) == [("unclassified", "ATLAS-CAP-8")]


def test_a_ledger_row_whose_id_the_map_lacks_is_an_orphan_row(tmp_path: Path) -> None:
    _tree(tmp_path, rows=[*_rows(), _row(1, id="NOMAP-CAP-1")])
    assert _findings(tmp_path) == [("orphan-row", "NOMAP-CAP-1")]


def test_a_row_under_an_archive_v6_folder_is_an_archived_row(tmp_path: Path) -> None:
    archived = _row(1, id="ATLAS-CAP-9", path=f"{TICKET_PATH.rsplit('/', 1)[0]}/archive-v6/specs/spec-x/SPEC.md")
    _tree(tmp_path, rows=[*_rows(), archived])
    assert _findings(tmp_path) == [("archived-spec-row", "ATLAS-CAP-9")]
