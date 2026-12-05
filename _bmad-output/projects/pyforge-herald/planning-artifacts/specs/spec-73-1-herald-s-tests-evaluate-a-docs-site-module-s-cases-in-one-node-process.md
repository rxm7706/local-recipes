---
title: "73.1: Herald's tests evaluate a docs-site module's cases in one node process"
type: 'chore'
created: '2026-12-05'
status: 'backlog'
story: 73-1-herald-s-tests-evaluate-a-docs-site-module-s-cases-in-one-node-process
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-herald/tests/meta/pages_astro.py", "src/shared/packages/pyforge-herald/tests/meta/test_ts_evaluator.py"]
context:
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-pyforge-herald/SPEC.md
  - _bmad-output/projects/pyforge-herald/planning-artifacts/epics.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-55-the-subprocesses-the-heaviest-preflight-lanes-tests-start-are-profiled.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** steward Story 117.55 profiled the subprocesses the tests of the six heaviest preflight lanes start
(2026-12-05, `b5d5fb5a76`).
- In `pyforge-herald-live-test`, 516 short `node --experimental-strip-types` calls used 109.9 of the recorded run's
  328.1 CPU-seconds, about 0.21 CPU-seconds each.
- 484 of them (105.8 CPU-seconds) go through `ts()` in `tests/meta/pages_astro.py`. Each starts node, imports one
  docs-site module as `m`, binds the case's inputs as `inp`, evaluates one expression, and prints `{"value": …}`, or
  `{"error": name, "message": …}` for a thrown error.
- The modules with the most calls are `docs-site/scripts/pages.mts` (167 calls, 57.1 CPU-seconds),
  `src/lib/marketplace.ts` (88, 12.3) and `src/lib/artifact.ts` (46, 8.8).
- The other 32 calls come from `test_dossier_golden.py`, `test_docsite_zero_origin.py` and
  `test_agent_surface_and_changes.py`, each with its own command. They stay as they are.
- Removing the 516 calls' cost entirely projects at most 6.1% of the follow-up lane work steward Story 117.50 measured
  over twenty pairs.

**Approach:** `ts()` sends each case to one long-lived node evaluator per test process.
- **The evaluator:** started on first use with the same node, flags, environment (`node_env()`) and working directory
  (`DOCS_SITE`) `ts()` uses today.
  - It reads one JSON request per line: the module's URL, the expression and the inputs.
  - It imports the module under a URL unique to the case (the module's URL plus a query string naming the case), so
    each case gets a fresh instance of the module itself.
  - It evaluates the expression as today and writes one JSON reply per line, in the shape `ts()` returns today.
  - It ends when the test process exits.
- **Shared dependencies:** a module the evaluated module imports is loaded once per evaluator, not per case. The
  whole-suite parity check below is what holds the results to today's.
- **Falling back:** a case the evaluator cannot answer runs in a fresh process exactly as today, and the evaluator is
  restarted for the next case. That covers the evaluator crashing, exceeding a timeout, or replying with no
  parseable result.
- **The switch:** an environment variable, `HERALD_TS_FRESH_PROCESS=1`, makes `ts()` use the fresh-process path for
  every case.

Ledger key: `73-1-herald-s-tests-evaluate-a-docs-site-module-s-cases-in-one-node-process`.

### Living CAP citations

- spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Return the value or error shape `ts()` returns today, for every case.
- Run a case in a fresh process whenever the evaluator cannot answer it.

**Never:**
- Never change a docs-site module, the Pages build, the Astro builds or the three other node call sites.
- Never remove or weaken an assertion, skip or re-mark a test, or change a coverage report or floor.

## Acceptance Criteria

**Given** the live half's `ts()` cases
**When** they run through the evaluator
**Then** each returns what it returns from a fresh process
**And** the live half spends less CPU, with no step longer

- **AC1: one evaluator, fresh modules.** In a new test, two cases evaluate the same module, and the first changes a
  module-level value. The second still sees the module's initial value. Both run through one evaluator process: the
  test counts the node processes started. On main's file the process count is two, which is the red first.
- **AC2: errors keep their shape.** A case whose expression throws returns `{"error": name, "message": …}` with the
  same name and message as the fresh-process path.
- **AC3: falling back.** A case sent to an evaluator that has exited returns the fresh-process result, and the next
  case is answered by a new evaluator.
- **AC4: whole-suite parity.** For one run of the live half, record every `ts()` case's (module, expression, inputs)
  and result through the evaluator. Then run the same cases with `HERALD_TS_FRESH_PROCESS=1`. Every result is equal.
  This spec records the case count and any difference.
- **AC5: the lane is faster.** Run `pyforge-herald-live-test` three times on main's files and three times on the branch,
  the same day and machine. Record each run's wall and CPU, and the number of `node --experimental-strip-types`
  processes in one run of each. The branch's median CPU is lower by at least 50 CPU-seconds, the branch run starts no
  more such processes than its evaluators plus the 32 calls outside `ts()`, and no step's median grows by more than
  10% and 2 seconds.

## Verification

- `pixi run --frozen -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_ts_evaluator.py -q`
- `pixi run --frozen -e pyforge-herald pyforge-herald-live-test`

</intent-contract>
