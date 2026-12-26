---
title: "139.26: the drain reads the ticket tree only, and a station with no ticket breakdown is reported"
type: chore
ticket: 26
created: '2026-12-17'
status: done
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/land.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_prelaunch.py", "src/shared/packages/pyforge-marshal/tests/meta/test_ticket_status_literals_stay_in_the_table.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py", "src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py", "src/shared/packages/pyforge-marshal/tests/unit/test_vcs_git.py", "tests/durations/pyforge-marshal.json"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/tickets.toml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py
warnings: []
deferred:
  - summary: "On the ticket tree a follow-up review never joins a parallel wave and is not dispatchable: the feed declares ready tickets only, so a done ticket's surface is unknown to the wave, and the launch refuses a ticket that is not startable. A follow-up Story should let the feed declare the surface of a closed ticket the campaign selected for a follow-up review, and let the launch take a follow-up review of a done ticket."
    evidence: "2026-12-17, the build of Story 139.26. `read_station_ticket_feed` builds `declarations` from the `ready_to_start` rows alone (`cli/dispatch.py:5809`), and the wave loop of `plan_station_cycle` reads a member's surface from `feed.declarations`, so a follow-up (a `done` ticket) has none and the wave admits it nowhere; `resolve_dispatch_ticket` refuses a ticket not in `feed.startable` with `MRS-DISP-070` (`cli/dispatch.py:5771`), which a `done` ticket never is. The follow-up tests of `test_dispatch_fleet.py` pass through the test double `ticket_feed_from`, which declares a closed row's surface, and through `dispatch_once`'s route for a checkout with no initiative (`cli/dispatch.py:3173`)."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:5809"
    severity: medium
---

# 139.26: the drain reads the ticket tree only, and a station with no ticket breakdown is reported

## Intent

The drain reads one feed, the ticket tree. A station whose initiative holds no ticket breakdown is reported, and
the drain reads nothing in its place.

## What holds

- `station_feed_path` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:5555`) returns the station's initiative folder; when the initiative
  holds no ticket breakdown it returns the breakdown file it looked for and the reason, which ends "the drain reads
  the ticket tree only".
- `plan_station_cycle` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:5813`) returns for such a station a `StationCyclePlan` whose
  `ledger_error` is that reason (`:5853`), with no status and no backlog. For every other station its feed is
  `read_station_ticket_feed` (`:5782`), the only feed. `factory drain --plan` calls the same function, so the plan
  reads what a cycle reads.
- `factory drain --station <slug> --stories <keys>` on such a station refuses with `MRS-DRAIN-015`, naming the
  missing breakdown (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:6928`), and provisions nothing.
- `git grep -n -e _station_ledger_statuses -e _parse_sprint_ledger_statuses -e station_ledger_path -e stage_index_paths -- src/shared/packages/pyforge-marshal`
  prints nothing.

## Boundaries & Constraints

- No exit code and no finding code is this Story's: the missing breakdown is the drain's feed finding,
  `MRS-DRAIN-015` under `--stories` and `MRS-DRAIN-003` in a cycle.

## Acceptance Criteria

As the entry's `verify` (`tickets.toml`, entry 26).

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal python -m pytest -q "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py::test_a_station_with_no_ticket_breakdown_is_reported_and_nothing_else_is_read" "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py::test_the_drain_names_the_missing_breakdown_for_stories_on_a_station"` -- expected: exit 0.
- `git grep -n -e _station_ledger_statuses -e _parse_sprint_ledger_statuses -e station_ledger_path -e stage_index_paths -- src/shared/packages/pyforge-marshal` -- expected: no match.

**Manual checks:**

- none

## Result

Closed `done` on 2026-12-17 after two review rounds by one separate session (`review_loop_iteration: 2`). The
tests that hold it are `test_a_station_with_no_ticket_breakdown_is_reported_and_nothing_else_is_read`
(`src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py:4473`) and
`test_the_drain_names_the_missing_breakdown_for_stories_on_a_station` (`:4508`). The one `deferred:` item of this
plan is the open row `DW-marshal-139-26` of the station's deferred-work ledger.

## Covers

`MARSHL-CAP-229` and `MARSHL-CAP-307`.
