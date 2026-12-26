"""Story 121.7 (CAPBLT-CAP-1): the capability ledger holds against the live capabilities.

``docs/foundry/capability-ledger.yaml`` is written by ``pyforge steward cutover plan --regenerate`` (Story 121.1) from
the live capabilities, its decided fields settled by ``modes.md``'s rules, and judged by ``cutover_ledger_check.check``
(Story 121.6). This module holds the committed ledger to both:

* ``check`` returns no finding on the repository;
* every row id resolves to a live capability: the id is a requirement line of an initiative ticket the id map holds,
  and the row's ``heading`` and ``path`` are that capability's;
* (Story 165.7, STEWRD-CAP-198) the rows for the store's Specs are the id map's rows, the guild's among them, with no
  exception, each row id is the map's prefixed id, and every row's ``path`` exists.

The module reads the ledger, the id map, the nine initiative tickets and their ticket trees, so it is a live-tree
test; the repository root is found inside a function, never at import.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
import yaml

from pyforge.steward.cutover_ledger import DEFAULT_LEDGER, ID_MAP, LiveCap, live_caps
from pyforge.steward.cutover_ledger_check import check

pytestmark = pytest.mark.live_tree

STATION_PACKAGES = Path("src/shared/packages")


def _repo_root() -> Path:
    """The checkout this test reads, resolved inside a function and never at import (the live-tree split rule)."""
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / STATION_PACKAGES).is_dir():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml beside src/shared/packages)")


@pytest.fixture(scope="module")
def repo_root() -> Path:
    return _repo_root()


@pytest.fixture(scope="module")
def ledger_rows(repo_root: Path) -> list[dict[str, Any]]:
    data = yaml.safe_load((repo_root / DEFAULT_LEDGER).read_text(encoding="utf-8"))
    rows = data.get("capabilities") if isinstance(data, dict) else None
    assert isinstance(rows, list) and rows, f"{DEFAULT_LEDGER}: no capabilities rows"
    return rows


def test_the_ledger_has_no_finding(repo_root: Path) -> None:
    assert check(repo_root, DEFAULT_LEDGER).findings == ()


def test_every_row_id_resolves_to_a_live_capability(repo_root: Path, ledger_rows: list[dict[str, Any]]) -> None:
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
    2026-12-10 (bn)); each row id is the map's prefixed id."""
    mapped = yaml.safe_load((repo_root / ID_MAP).read_text(encoding="utf-8"))["capabilities"]
    assert map_row_problems([row["id"] for row in mapped], [row["id"] for row in ledger_rows]) == []
    guild = {row["id"] for row in mapped if row.get("initiative") == "initiative-pyforge-guild"}
    assert len(guild) == 30 and guild <= {row["id"] for row in ledger_rows}


def map_row_problems(map_ids: list[str], ledger_ids: list[str]) -> list[str]:
    """Each map row the ledger lacks and each ledger row the map lacks (a row written without its prefix among them)."""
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
