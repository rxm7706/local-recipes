---
title: '117.54: The preflight budget rows match the lanes a full run runs'
type: chore
ticket: 54
created: '2026-12-05'
status: done
story: 117-54-the-preflight-budget-rows-match-the-lanes-a-full-run-runs
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["docs/governance/preflight-budgets.toml", "src/shared/packages/pyforge-steward/tests/meta/test_preflight_budget_keys.py", "_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/tickets/story-a-full-preflight-reuses-a-lane-s-green-verdict-f-plan.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `docs/governance/preflight-budgets.toml` keys each row of its `[lanes]` (wall seconds) and `[work]` (CPU
seconds) tables `task@environment`, as the journal keys a lane. A full run reads both tables to order and size every
lane its journal has no green run of (`preflight.budget_seed_seconds`, `preflight.budget_seed_work`; Story 117.15),
which in a fresh worktree is every lane; `preflight-budget` judges each lane against its `[lanes]` row (Story 117.5).
Both key a row by its text and report nothing that matches no lane. Story 117.49's ceiling check (2026-12-05) compared
the keys with a full run's 53 lanes, `preflight.list_preflight_lanes(pixi.toml, invoking_env="pyforge-guild")`:
- Two rows name no lane. `test-ci@local-recipes` (986 s) is the CFE net's lane before Story 117.8 took it out of
  `pr-preflight-lanes` (2026-10-27); the file's header has said since 2026-11-26 that it keeps its earlier value.
  `lint-types@pyforge-guild` (87 s) is an aggregate: `ruff`, `ruff-format`, `mypy` and the other checks it runs are
  lanes with rows of their own.
- Three lanes have no row in either table: `test-ci@cfe`, which Story 117.48 added on 2026-12-04 in the environment
  Story 159.2 made; `platform-ci-local-test@pyforge-guild` (Story 153.2); and `preflight-prove-rows@pyforge-guild`
  (Story 157.2).
- So a fresh worktree orders those three at `UNKNOWN_LANE_SECONDS` (30 s), sizes the xdist one (`test-ci@cfe`) from
  those 30 s, and `preflight-budget` judges them against the 240 s full-run default.

**Approach:**
- Drop the two dead rows, and the header sentence that explains them.
- Give the three lanes a row in both tables, each from one measured full run (below), and say so in the header.
- Add `tests/meta/test_preflight_budget_keys.py`, a live-tree meta-test. For each table, one test fails when a row
  names no lane of a full run, and one fails when a lane of a full run has no row. Each failure names every key. A row
  may also name a fast-core lane (`preflight.FAST_CORE_TASKS` in the session environment), which a touched run runs in
  place of `detectors-ci`; a fast-core lane needs no row.
- The module writes the budgets path as a literal, so the station-tests trigger map
  (`test_station_tests_trigger_map.py`) derives the read; a test holds the literal equal to `preflight.BUDGETS_RELATIVE`.
  `steward_live_paths` already carries `docs/governance` and `pixi.toml`, so a change to either runs the module.

Ledger key: `117-54-the-preflight-budget-rows-match-the-lanes-a-full-run-runs`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Take each new value from a measured full run, and name the run.
- Keep the budgets advisory: they order and size lanes and feed `preflight-budget`'s warning, and never move a verdict.

**Never:**
- Never change another row's value, `[defaults]`, or the code that reads the file.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** the full run's lanes, `list_preflight_lanes` over `pixi.toml` invoked from `pyforge-guild`
**When** the meta-test reads `[lanes]` and `[work]`
**Then** every row names a lane of a full run or a fast-core lane, and every lane of a full run has a row in both
**And** on main's file the test fails, naming the five keys

- **AC1: the rows match the lanes.** `test_preflight_budget_keys.py` passes on the branch: no row in either table
  names no lane, and no lane of a full run is missing from either table.
- **AC2: red first, by name.** On main's budgets file the module fails three tests. The `[lanes]` "names a lane" test
  names `lint-types@pyforge-guild` and `test-ci@local-recipes` (`[work]` has neither, so its test passes). Both "has a
  row" tests name `platform-ci-local-test@pyforge-guild`, `preflight-prove-rows@pyforge-guild` and `test-ci@cfe`.
- **AC3: measured values.** Each new row's value is the lane's `seconds` (for `[lanes]`) or `cpu_seconds` (for
  `[work]`), rounded to the nearest second and at least 1, from one measured full-scope run, and this spec and the
  file's header name the run.
- **AC4: nothing else moves.** `git diff` of the budgets file shows only the two rows dropped, the three lanes' six rows
  added and the header's comment lines; `[defaults]` and every other row are unchanged.

## Verification

- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/meta/test_preflight_budget_keys.py -q`
- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_budget.py -q`

</intent-contract>

## The measured run (2026-12-05, AC3)

No journal held a green run of the three lanes: the primary checkout's `.steward/preflight-runs.jsonl` has two runs
(2026-10-16, red; 2026-12-04, 10 s) and no other worktree keeps a journal. A full-scope run selects a lane only when
the diff fires its workflow, and a branch that changes the budgets file and a steward test fires neither
`cfe-regression-net.yml` nor, through it, `test-ci@cfe`. So the values come from one measured run on `bd879d4d63`
with one uncommitted comment line appended to `pixi.toml`, which every workflow but the site ones watches; the line
was removed after the run and is in no commit.

- Run `2aba248a-d562-4dde-9452-411a169686fa`, started 2026-12-05T19:01:13Z, `PYFORGE_PREFLIGHT_SCOPE=full`,
  `--keep-going`, default jobs on sixteen threads, `TMPDIR` on disk, as its own `systemd-run --user` unit. The CFE data
  copied into the worktree (`vdb/`, `cf_atlas.db`) was set aside, as CI's checkout has none. Verdict `ok`: 48 of 53
  lanes, 435 s. The five lanes not selected are the site build and validation lanes (`pages-build`, `pages-check` and
  the three `docs-site-validate-*`), whose workflows do not watch `pixi.toml`.

| Lane | `seconds` | `cpu_seconds` | xdist workers | `[lanes]` | `[work]` |
|---|---|---|---|---|---|
| `test-ci@cfe` | 103.0 | 171.4 | 2 | 103 | 171 |
| `platform-ci-local-test@pyforge-guild` | 124.2 | 269.7 | — | 124 | 270 |
| `preflight-prove-rows@pyforge-guild` | 1.4 | 1.2 | — | 1 | 1 |

- `test-ci@cfe` ran on two xdist workers, as several lanes with rows did in the same run. With its row the next fresh
  run sizes it from 171 CPU-seconds.
- `preflight-prove-rows` proved no fixed deferred-work row, since the run's diff resolves none. A branch that resolves
  rows takes longer: the value is the common case, not a bound.

## Red first (2026-12-05)

On main's budgets file (`bd879d4d63`) the new module ran 3 failed, 2 passed:

- `test_every_budget_row_names_a_lane[lanes]`: `['lint-types@pyforge-guild', 'test-ci@local-recipes']`.
- `test_every_full_run_lane_has_a_budget_row[lanes]` and `[work]`: `['platform-ci-local-test@pyforge-guild',
  'preflight-prove-rows@pyforge-guild', 'test-ci@cfe']`.

With the fix, the module and `tests/unit/test_preflight_budget.py` pass (18 passed).

## Review round (2026-12-05)

An independent review of the branch found nothing blocking. It ran the module with the trigger map (69 passed),
pointed the module at `origin/main`'s budgets file (three failures naming the five keys), checked the six values
against run `2aba248a` and each Story's commit, and found no page that cites the removed keys. Its findings, and what
was done:

- **Should-fix, fixed.** The budgets header and the Dream entry said every workflow fired in the measured run;
  `pages.yml`'s five site lanes were not selected. Both now say every workflow that watches `pixi.toml` fired, 48 of
  53 lanes.
- **Should-fix, fixed.** `tests/unit/test_preflight.py::test_the_tracked_budgets_seed_real_lanes` said "a renamed lane
  cannot keep a dead row", but checks only that a row's task and environment exist, which both dead rows passed. Its
  comment now says so and names this story's meta-test.
- **Nits, fixed.** "Has no row in either table" now reads "is missing from either table" where it describes what the
  test fails on; the failure hint no longer says "median"; the xdist claims name only the xdist lane, and the record
  no longer says two workers is the share of a lane with no row (lanes with rows ran on two that day too).

## Auto Run Result

**Status:** done. Built in one session with the chain, not dispatched. The first full preflight of the branch
(`fb2d3e183d`, 28 lanes) was red on `pyforge-steward-live-test`: `test_oracle_map.py` found the new module named by no
row of `../../../pyforge-steward/oracle-map.md`. STEWRD-CAP-175's row now names it, and both steward halves pass (2,697 and
2,096 passed). The budgets file drops the two dead rows and
the header sentence about them, adds the three lanes' six rows and names the measured run; `[defaults]` and every
other row are unchanged (AC4). AC1 to AC4 are met.

## Criteria from v6 epics.md (Story 117.54)

As the operator whose fresh worktree orders and sizes its first full preflight from the tracked budgets,
I want every row of `docs/governance/preflight-budgets.toml` to name a lane a full run runs, and every such lane to have a row,
So that the CFE net and the other lanes the file missed are ordered, sized and judged by their measured time, not the defaults.

**Type:** chore • **Effort:** S • **Deps:** 117.15, 117.48, 153.2, 157.2 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `docs/governance/preflight-budgets.toml` (two dead rows dropped, three lanes given rows in both tables), `src/shared/packages/pyforge-steward/tests/meta/test_preflight_budget_keys.py` (new), `planning-artifacts/specs/spec-pyforge-steward/oracle-map.md` (STEWRD-CAP-175's row names it)
**Spec:** `planning-artifacts/specs/spec-117-54-the-preflight-budget-rows-match-the-lanes-a-full-run-runs.md`
**Given** a full run's 53 lanes (`list_preflight_lanes` over `pixi.toml`, invoked from `pyforge-guild`), where the budgets carry rows for `test-ci@local-recipes` and `lint-types@pyforge-guild`, which name no lane, and none for `test-ci@cfe`, `platform-ci-local-test@pyforge-guild` and `preflight-prove-rows@pyforge-guild`
**When** the two dead rows go and the three lanes get `[lanes]` and `[work]` rows from a measured full run
**Then** a live-tree meta-test passes that fails, naming each key, when a `[lanes]` or `[work]` row names no lane of a full run (a fast-core lane excepted) or a lane of a full run is missing from either table; it fails on main's file, naming the five keys
**And** no other row's value moves, and the budgets still never move a verdict
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8700, the archived Story 117.54's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change); no AD moves
