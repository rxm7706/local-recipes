---
title: "117.30: The preflight runs doctor's CPU speed-budget test with no other lane"
type: bugfix
ticket: 30
created: '2026-11-27'
status: done
story: 117-30-the-preflight-runs-doctor-s-cpu-speed-budget-test-with-no-other-lane
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_preflight_alone_tail.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_preflight_alone_tail_tasks.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/oracle-map.md'
  - 'docs/how-to/run-and-read-pr-preflight.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - src/shared/packages/pyforge-doctor/tests/unit/test_check_speed_budget.py
  - pixi.toml
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** On 2026-11-27, two full `pr-preflight --keep-going` runs went red on one test:
doctor's `test_doctor_check_completes_within_the_five_second_budget`. One run measured a median
of 5.05 s of CPU at a load average of 12.5. The other measured 5.03 s at 13.7. The budget is
5.0 s. Both times, `pyforge-doctor-live-test` passed when run alone.

The test already judges CPU, not wall time. It already runs as its own pytest call after the
lane's xdist segment, so no worker in its own lane competes with it. What it lacks is time away
from the preflight's other lanes. Their load raises the CPU a run spends, through shared SMT cores
and a lower clock. The preflight has mutexes, but no way to run a lane alone.

Measured on the 16-core reference laptop, the lane takes 47 s when run alone: 31 s for its xdist
segment and 11.5 s for the speed test. Running the whole lane alone would add about 47 s to every
full run that selects it. Running only its last segment alone adds about 12 s.

**Approach:** `ALONE_TAIL_TASKS` in `preflight.py` names each task whose last `&&` segment must run
alone. Today it names only `pyforge-doctor-live-test`.

1. `alone_tail_plan` splits such a task's `cmd` at `&&` into head segments and a tail. Each
   segment becomes one argv, and the plan keeps the task's own `env`.
2. The lane runs its head beside the other lanes. Each head segment runs as
   `pixi run --frozen -e <env> -- <argv>`.
3. When the head passes, the lane waits. The scheduler starts its tail only when admission leaves
   nothing in flight, which means no pending lane can start. While the tail runs, only the tail
   can finish, so no lane becomes ready and none starts.
4. When the tail finishes, the lane completes, and its dependents then run.

The journal keeps one row per lane. Its seconds are the head and tail summed. Its `alone_tail`
entry gives the tail's own seconds, start offset, exit code and status.

Because the tail runs once nothing else can start, a lane that waits on an alone-tail lane runs after its tail. At
`--jobs 1` that lane runs last instead of at its declared position. A runner injected as `run_lane`, which takes a
lane and not a part, is called once, at the head's turn, for the whole lane.

If the head fails, the tail never runs, as `&&` would not run it. If a stop or an interrupt comes
before the tail starts, the lane is recorded `cancelled`, like any unstarted lane.

A run refuses, with exit 2, before any install when a selected lane's declared task has no tail it
can run as argv.

Ledger key: `117-30-the-preflight-runs-doctor-s-cpu-speed-budget-test-with-no-other-lane`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change): the serial remainder a task
  names runs alone.
- A fix under spec-pyforge-steward STEWRD-CAP-159 / FR-32: concurrent lanes never decide each other's
  verdicts.
- No AD moves.

## Boundaries & Constraints

**Always:**
- The test, its median and its 5.0 s budget stay as they are.
- CI's jobs and `pixi.toml` stay as they are. CI runs the task whole on a runner of its own.
- A lane outside the declared set runs whole, as before.

**Never:**
- Never run a declared task whole when its tail cannot be split. Refuse the run instead.
- Never weaken an assertion to green a run.

## Acceptance Criteria

**Given** a run in which an alone-tail lane is selected beside other lanes
**When** its head passes
**Then** its tail starts only after every other lane has ended, no lane overlaps the tail, and
the journal keeps one row for the lane with `alone_tail` named.

- **AC1 — The scheduler and the subprocess parts.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_alone_tail.py -q
  ```

- **AC2 — The declared set holds a serial tail in the real `pixi.toml`.** Expected: exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/meta/test_preflight_alone_tail_tasks.py -q
  ```

- **AC3 — A full preflight that selects doctor's live half runs its tail last and passes.**
  Expected: the run exits 0. Its journal row for `pyforge-doctor-live-test` has
  `alone_tail.status == "ok"`, with a start offset after every other lane's end.

</intent-contract>

## Criteria from v6 epics.md (Story 117.30)

As the operator whose full preflight reds on a timing test that passes alone,
I want that test to run once every other lane has finished,
So that the preflight's own load never decides its verdict.

**Type:** fix • **Effort:** M • **Deps:** 117.3 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (realized, no text change), a fix under STEWRD-CAP-159 (FR-32); no AD moves • Dream 2026-11-27 (doctor's speed-budget test reds under the preflight's own load) • operator ruling 2026-11-27 "Do this task here: Preflight runs doctor's CPU speed-budget test alone"
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py`; `src/shared/packages/pyforge-steward/tests/unit/test_preflight_alone_tail.py` (new); `src/shared/packages/pyforge-steward/tests/meta/test_preflight_alone_tail_tasks.py` (new); `src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py` (at `--jobs 1` a lane that waits on an alone tail runs last); `planning-artifacts/specs/spec-pyforge-steward/oracle-map.md` (the STEWRD-CAP-159 and STEWRD-CAP-175 rows name the two new modules); `docs/how-to/run-and-read-pr-preflight.md`; `planning-artifacts/test-architecture.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-117-30-the-preflight-runs-doctor-s-cpu-speed-budget-test-with-no-other-lane.md`
**Given** a full `pr-preflight --keep-going` that went red twice on 2026-11-27 on doctor's `test_doctor_check_completes_within_the_five_second_budget` alone (a median of 5.05 s of CPU at a load average of 12.5, then 5.03 s at 13.7, against 5.0 s), while `pyforge-doctor-live-test` passed when run alone both times
**When** a lane's task is in the preflight's declared alone-tail set
**Then** the lane runs its command's segments before the last `&&` beside the other lanes, and its last segment only once no other lane is in flight or ready to start, and no lane starts while that segment runs; a lane whose earlier segment fails never runs its last, as `&&` would not
**And** the journal keeps one row for the lane, its seconds the two parts' sum and its `alone_tail` naming the last segment's own seconds, start and exit code; a stop or an interrupt before the last segment runs records the lane cancelled
**And** `pyforge-doctor-live-test` is the one declared task; a meta-test fails when a declared task's command has no `&&` or its last segment runs pytest under xdist, and the preflight refuses (exit 2) to run a selected lane whose declared task has no tail; the test, its median and its 5.0 s budget, and CI's jobs, are unchanged
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8315, the archived Story 117.30's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (realized, no text change), a fix under CAP-159 (FR-32); no AD moves • Dream 2026-11-27 (doctor's spee
