"""Story 121.7 (CAPBLT-CAP-1): the capability ledger holds against the live capabilities.

``docs/foundry/capability-ledger.yaml`` is written by ``pyforge steward cutover plan --regenerate`` (Story 121.1) from
the live capabilities, its decided fields settled by ``modes.md``'s rules, and judged by ``cutover_ledger_check.check``
(Story 121.6). This module holds the committed ledger to both:

* ``check`` returns no finding on the repository but the one exemption below;
* every row id resolves to a live capability: the id is a requirement line of an initiative ticket the id map holds,
  and the row's ``heading`` and ``path`` are that capability's;
* (Story 165.7, STEWRD-CAP-198) the rows for the store's Specs are the id map's rows, the guild's among them, with no
  exception, each row id is the map's prefixed id, and every row's ``path`` exists.

**The one exemption.** ``STEWRD-CAP-181``'s building Story 123.1 depends on Story 121.7 (its oracle map names
this module), so while 123.1 is not ``done`` the capability's heading reads ``(ready`` and no citing story reads
``done``: ``check`` reports ``rebuild-never-built`` on it. It is not a never-built capability (123.1 builds it on A and
steward Story 122.5 flips its marker to shipped), so its row stays ``rebuild``, and that one finding is excused by id
and code only while the steward ledger key of Story 123.1 is not ``done``. The exemption lapses by itself once it is;
Story 122.5 runs the check with no exemption.

The module reads the ledger, the id map, the nine initiative tickets, their archived ``epics.md`` and their ticket
trees, so it is a live-tree test; the repository root is found inside a function, never at import.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
import yaml
from pyforge.core import ticket_tree
from pyforge.testing_kit import ticket_store as kit

from pyforge.steward.cutover_ledger import DEFAULT_LEDGER, ID_MAP, LiveCap, live_caps
from pyforge.steward.cutover_ledger_check import CheckReport, Issue, check

pytestmark = pytest.mark.live_tree

# The one exemption (story spec 121.7, § The one exemption): the id, the finding code and the reason.
EXEMPT_ID = "STEWRD-CAP-181"
EXEMPT_CODE = "rebuild-never-built"
EXEMPT_REASON = (
    "Story 123.1 builds STEWRD-CAP-181 on A in this PR and depends on Story 121.7, so no citing story reads "
    "done when 121.7 runs; the row stays rebuild, and Story 122.5 runs the check with no exemption"
)
# The exemption applies only while this steward ledger key is not `done`.
EXEMPT_UNTIL_DONE = "123-1-every-steward-capability-names-the-modules-that-realize-it-and-the-tests-that-prove-it"
STATION_PACKAGES = Path("src/shared/packages")
DONE = "done"


def _repo_root() -> Path:
    """The checkout this test reads, resolved inside a function and never at import (the live-tree split rule)."""
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / STATION_PACKAGES).is_dir():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml beside src/shared/packages)")


def exemptions(root: Path) -> frozenset[tuple[str, str]]:
    """The ``(code, id)`` findings excused: the STEWRD-CAP-181 one while the steward ticket whose ``v6_key`` is
    ``EXEMPT_UNTIL_DONE`` does not read ``done`` in the ticket tree under ``root``."""
    rows = ticket_tree.read_statuses(root, "steward")
    if any(row.v6_key == EXEMPT_UNTIL_DONE and row.status == DONE for row in rows):
        return frozenset()
    return frozenset({(EXEMPT_CODE, EXEMPT_ID)})


def unexcused(report: CheckReport, excused: frozenset[tuple[str, str]]) -> list[Issue]:
    return [finding for finding in report.findings if (finding[0], finding[1]) not in excused]


def exempt_mode_problem(rows: list[dict[str, Any]], excused: frozenset[tuple[str, str]]) -> str | None:
    """While the exemption holds, the exempt row must read ``rebuild``, whether or not ``check`` reports it.

    ``check`` judges never-built only on rebuild rows, so a B-only ``EXEMPT_ID`` row draws no finding at all: the mode
    is asserted on its own, not only when the excused finding is present.
    """
    if not excused:
        return None
    mode = {row.get("id"): row.get("mode") for row in rows}.get(EXEMPT_ID)
    if mode == "rebuild":
        return None
    return f"{EXEMPT_ID} is excused only as a rebuild row ({EXEMPT_REASON}); it reads {mode!r}"


@pytest.fixture(scope="module")
def repo_root() -> Path:
    return _repo_root()


@pytest.fixture(scope="module")
def ledger_rows(repo_root: Path) -> list[dict[str, Any]]:
    data = yaml.safe_load((repo_root / DEFAULT_LEDGER).read_text(encoding="utf-8"))
    rows = data.get("capabilities") if isinstance(data, dict) else None
    assert isinstance(rows, list) and rows, f"{DEFAULT_LEDGER}: no capabilities rows"
    return rows


def test_the_ledger_has_no_finding_but_the_exemption(repo_root: Path, ledger_rows: list[dict[str, Any]]) -> None:
    excused = exemptions(repo_root)
    report = check(repo_root, DEFAULT_LEDGER)
    assert unexcused(report, excused) == []
    assert exempt_mode_problem(ledger_rows, excused) is None


@pytest.mark.parametrize(
    ("mode", "excused", "fires"),
    [
        ("rebuild", frozenset({(EXEMPT_CODE, EXEMPT_ID)}), False),
        ("B-only", frozenset({(EXEMPT_CODE, EXEMPT_ID)}), True),
        (None, frozenset({(EXEMPT_CODE, EXEMPT_ID)}), True),
        ("B-only", frozenset(), False),
    ],
)
def test_the_exempt_row_must_read_rebuild_while_excused(
    mode: str | None, excused: frozenset[tuple[str, str]], fires: bool
) -> None:
    rows: list[dict[str, Any]] = [{"id": "ATLAS-CAP-68", "mode": "B-only"}]
    if mode is not None:
        rows.append({"id": EXEMPT_ID, "mode": mode})
    assert (exempt_mode_problem(rows, excused) is not None) is fires


def test_every_row_id_resolves_to_a_live_spec_heading(repo_root: Path, ledger_rows: list[dict[str, Any]]) -> None:
    caps: dict[str, LiveCap] = {cap.id: cap for cap in live_caps(repo_root)}
    problems: list[str] = []
    for row in ledger_rows:
        cap = caps.get(row["id"])
        if cap is None:
            problems.append(f"{row['id']}: no initiative ticket holds this capability")
        elif (row.get("heading"), row.get("path")) != (cap.heading, cap.path):
            problems.append(
                f"{row['id']}: row reads {row.get('heading')!r} at {row.get('path')}, the map {cap.heading!r}"
            )
    assert problems == []


def test_the_ledger_rows_are_the_map_rows_by_their_prefixed_ids(
    repo_root: Path, ledger_rows: list[dict[str, Any]]
) -> None:
    """Story 165.7: the ledger's rows for the store's Specs equal the map's rows, with no exception (operator ruling
    2026-12-10 (bn)); each row id is the map's prefixed id, never the form of before the move."""
    mapped = yaml.safe_load((repo_root / ID_MAP).read_text(encoding="utf-8"))["capabilities"]
    assert map_row_problems([row["id"] for row in mapped], [row["id"] for row in ledger_rows]) == []
    guild = {row["id"] for row in mapped if row.get("initiative") == "initiative-pyforge-guild"}
    assert len(guild) == 30 and guild <= {row["id"] for row in ledger_rows}


def map_row_problems(map_ids: list[str], ledger_ids: list[str]) -> list[str]:
    """Each map row the ledger lacks and each ledger row the map lacks (a row of before the move among them)."""
    held, mapped = set(ledger_ids), set(map_ids)
    return [f"{row_id}: a map row with no ledger row" for row_id in map_ids if row_id not in held] + [
        f"{row_id}: a ledger row whose id the map lacks" for row_id in ledger_ids if row_id not in mapped
    ]


@pytest.mark.parametrize(
    ("map_ids", "ledger_ids", "problems"),
    [
        (["STEWRD-CAP-1"], ["STEWRD-CAP-1"], []),
        (["STEWRD-CAP-1", "STEWRD-CAP-2"], ["STEWRD-CAP-1"], ["STEWRD-CAP-2: a map row with no ledger row"]),
        (
            ["STEWRD-CAP-1"],
            ["pyforge-steward:CAP-1"],
            [
                "STEWRD-CAP-1: a map row with no ledger row",
                "pyforge-steward:CAP-1: a ledger row whose id the map lacks",
            ],
        ),
        (["STEWRD-CAP-1"], ["STEWRD-CAP-1", "NOMAP-CAP-9"], ["NOMAP-CAP-9: a ledger row whose id the map lacks"]),
    ],
)
def test_a_planted_map_or_ledger_row_is_named(map_ids: list[str], ledger_ids: list[str], problems: list[str]) -> None:
    assert map_row_problems(map_ids, ledger_ids) == problems


def test_every_row_path_exists(repo_root: Path, ledger_rows: list[dict[str, Any]]) -> None:
    assert [row["id"] for row in ledger_rows if not (repo_root / str(row.get("path") or "")).is_file()] == []


@pytest.mark.parametrize(
    ("status", "excused"),
    [
        ("blocked", frozenset({(EXEMPT_CODE, EXEMPT_ID)})),
        ("in-review", frozenset({(EXEMPT_CODE, EXEMPT_ID)})),
        (DONE, frozenset()),
    ],
)
def test_the_exemption_lapses_when_story_123_1_is_done(
    tmp_path: Path, status: str, excused: frozenset[tuple[str, str]]
) -> None:
    entry = kit.Entry(id=1, title="the capability map", v6_key=EXEMPT_UNTIL_DONE, plan=kit.Plan(status=status))
    kit.build_store(tmp_path, [kit.Initiative(name="steward", epics=(kit.Epic(id=123, title="E", entries=(entry,)),))])
    assert exemptions(tmp_path) == excused
    finding: Issue = (EXEMPT_CODE, EXEMPT_ID, "reads (ready")
    other: Issue = (EXEMPT_CODE, "STEWRD-CAP-182", "reads (ready")
    report = CheckReport(findings=(finding, other))
    assert unexcused(report, exemptions(tmp_path)) == ([other] if excused else [finding, other])
