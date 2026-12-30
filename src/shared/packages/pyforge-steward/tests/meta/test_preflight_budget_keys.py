"""Story 117.54 (STEWRD-CAP-175): the tracked preflight budgets name exactly the lanes a full run runs.

``docs/governance/preflight-budgets.toml`` keys each row of its ``[lanes]`` (wall seconds) and ``[work]`` (CPU
seconds) tables ``task@environment``, as the journal keys a lane. A run reads both tables to order and size the lanes
its journal has no green run of (``preflight.budget_seed_seconds`` and ``preflight.budget_seed_work``), and
``preflight-budget`` judges each lane against its ``[lanes]`` row. Nothing reports a key that matches no lane: a row
whose key names no lane is never read, and a lane with no row is ordered at ``preflight.UNKNOWN_LANE_SECONDS``, sized
from those seconds if it runs under xdist, and judged against the ``[defaults]`` budget. So on 2026-12-05 the file still keyed the CFE
net ``test-ci@local-recipes``, the lane Story 117.8 took out of a full run, while the lane Story 117.48 brought back is
``test-ci@cfe``; it kept a row for ``lint-types@pyforge-guild``, an aggregate whose tasks are lanes of their own; and
``platform-ci-local-test`` and ``preflight-prove-rows`` had no row.

The lanes are what ``preflight.list_preflight_lanes`` finds under ``pr-preflight-lanes`` in ``pixi.toml``, invoked
from the session environment. A row may also name a fast-core lane, which a touched run runs in place of
``detectors-ci``; a fast-core lane needs no row.
"""

from __future__ import annotations

import tomllib
from pathlib import Path

import pytest

from pyforge.steward import preflight
from pyforge.steward.narrowed_gates import remaining_checks_narrowed

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-steward-live-test) and fires on what it reads.
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
PIXI = REPO_ROOT / "pixi.toml"
# Written out, not read from preflight.BUDGETS_RELATIVE: the station-tests trigger map derives this module's reads
# from its string literals (test_station_tests_trigger_map.py). The first test holds the two equal.
BUDGETS = REPO_ROOT / "docs/governance/preflight-budgets.toml"
TABLES = ("lanes", "work")


def _full_run_lanes() -> set[str]:
    pixi = tomllib.loads(PIXI.read_text(encoding="utf-8"))
    lanes = preflight.list_preflight_lanes(pixi, invoking_env=preflight.DEFAULT_INVOKING_ENV)
    return {preflight.lane_label(lane.task, lane.environment) for lane in lanes}


def _fast_core_lanes() -> set[str]:
    return {preflight.lane_label(task, preflight.DEFAULT_INVOKING_ENV) for task in preflight.FAST_CORE_TASKS}


def _rows(table: str) -> set[str]:
    data = tomllib.loads(BUDGETS.read_text(encoding="utf-8"))
    rows = data.get(table)
    assert isinstance(rows, dict), f"{BUDGETS.relative_to(REPO_ROOT)} has no [{table}] table"
    return set(rows)


def test_this_module_reads_the_budgets_file_the_run_reads() -> None:
    assert BUDGETS == REPO_ROOT / preflight.BUDGETS_RELATIVE


@pytest.mark.parametrize("table", TABLES)
def test_every_budget_row_names_a_lane(table: str) -> None:
    unknown = sorted(_rows(table) - _full_run_lanes() - _fast_core_lanes())
    assert not unknown, (
        f"[{table}] rows of docs/governance/preflight-budgets.toml that name no lane of a full pr-preflight: "
        f"{unknown}; re-key or drop each one (list_preflight_lanes over pixi.toml names the lanes)"
    )


@pytest.mark.parametrize("table", TABLES)
def test_every_full_run_lane_has_a_budget_row(table: str) -> None:
    missing = sorted(_full_run_lanes() - _rows(table))
    if remaining_checks_narrowed():
        return
    assert not missing, (
        f"lanes of a full pr-preflight with no [{table}] row in docs/governance/preflight-budgets.toml: {missing}; "
        "add each one from a measured full run (its seconds for [lanes], its cpu_seconds for [work])"
    )
