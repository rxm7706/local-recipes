---
title: "139.28: the overlap guard and the cross-station advisory read an in-flight ticket's declaration from the ticket tree"
type: chore
ticket: 28
created: '2026-12-17'
status: done
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_re_preflight.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_station_guard.py", "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_re_preflight.py", "src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py", "src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py", "src/shared/packages/pyforge-marshal/tests/unit/test_drain_reads_the_ticket_tree.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/tickets.toml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
warnings: []
deferred: []
---

# 139.28: the overlap guard and the cross-station advisory read an in-flight ticket's declaration from the ticket tree

## Intent

The parallel-dispatch overlap guard (`MRS-DISP-034`), the cross-station advisory (`MRS-DISP-022`), the drain's
block facts, the `--stories` preflight, `drain --plan`'s environment check and the re-preflight fingerprint each
read a ticket's declaration, or its run's status, where the ticket tree keeps it.

## What holds

- **One resolver, no process.** `dispatch_core.ticket_row` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py:266`) gives the row
  `pyforge.core.ticket_tree.read_statuses` holds for a story: a ledger key resolves through the initiative's
  `ledger_key`, any other form is read as the reference it normalizes to, as the launch resolves it.
- **The declaration.** `story_declared_text` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:5617`) reads the text a story declares its
  `surface`, `difficulty` and flag block in, from the file the launch reads: the story file first, the plan where
  the story file declares no surface.
- **The guard and the advisory.** `station_in_flight_conflict` reads the in-flight ticket's declaration through it
  (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:2535`) and returns `MRS-DISP-034` when the effective surfaces intersect;
  `cross_station_surface_overlap_advisories` does the same across stations (`:2676`) and emits `MRS-DISP-022`.
- **A run's status.** `_story_spec_in_worktree` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:5630`) names the ticket's plan in its
  dispatch worktree, where the build writes it; `station_story_block_facts` reads `status: blocked` and the
  blocking condition from it.
- **The `--stories` preflight.** `_preflight_explicit_story_specs` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:4739`) refuses only a
  story with nothing to declare it.
- **`drain --plan`.** `_ticket_declared_text` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py:841`) gives the environment check its first
  story's declared text; `evaluate_story` refuses a ticket the feed does not list as startable with the launch's
  own code, `MRS-DISP-070` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py:329`).
- **The fingerprint.** `spec_fingerprint` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_re_preflight.py:103`) of a ticket is
  `ticket:<ref>:story:<stamp>:plan:<stamp>`, each stamp the file's name, mtime and size; a story no ticket answers
  reads `spec:missing`.

## Boundaries & Constraints

- No `MRS-DISP` code and no exit code is this Story's; the registered codes keep their classes.
- For a project with no ticket breakdown (`ticket_initiative` is `None`) each reader reads the project's story file.

## Acceptance Criteria

As the entry's `verify` (`tickets.toml`, entry 28).

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal python -m pytest -q "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_station_guard.py::test_a_ticket_whose_surface_overlaps_an_in_flight_ticket_is_refused_mrs_disp_034" "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_station_guard.py::test_two_stations_tickets_with_overlapping_surfaces_give_one_mrs_disp_022"` -- expected: exit 0.
- `pixi run --frozen -e pyforge-marshal python -m pytest -q "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_re_preflight.py::test_a_ticket_s_fingerprint_reads_its_story_file_and_its_plan" "src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py::test_a_ticket_whose_worktree_plan_reads_blocked_blocks_its_station_naming_the_condition" "src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py::test_check_env_reads_the_difficulty_the_ticket_declares"` -- expected: exit 0.
- `pixi run --frozen -e pyforge-marshal python -m pytest -q src/shared/packages/pyforge-marshal/tests/unit/test_drain_reads_the_ticket_tree.py` -- expected: exit 0.

**Manual checks:**

- none

## Result

Closed `done` on 2026-12-17 after two review rounds by one separate session (`review_loop_iteration: 2`), with no
deferral. The tests that hold it: `test_a_ticket_whose_surface_overlaps_an_in_flight_ticket_is_refused_mrs_disp_034`
(`src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_station_guard.py:1440`) and
`test_two_stations_tickets_with_overlapping_surfaces_give_one_mrs_disp_022` (`:1456`);
`test_a_ticket_s_fingerprint_reads_its_story_file_and_its_plan` (`src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_re_preflight.py:180`);
`test_a_ticket_whose_worktree_plan_reads_blocked_blocks_its_station_naming_the_condition`
(`src/shared/packages/pyforge-marshal/tests/unit/test_ticket_dispatch_readers.py:344`); `test_check_env_reads_the_difficulty_the_ticket_declares`
(`src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py:2215`); and the three `--stories` tests of
`src/shared/packages/pyforge-marshal/tests/unit/test_drain_reads_the_ticket_tree.py` (`:190`, `:244` and `:342`).

## Covers

`MARSHL-CAP-163`, `MARSHL-CAP-274` and `MARSHL-CAP-307`.
