---
title: "73.1: Herald's tests start node with a compile cache"
type: 'chore'
created: '2026-12-05'
status: 'backlog'
story: 73-1-herald-s-tests-start-node-with-a-compile-cache
spec: spec-pyforge-herald
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-herald/tests/conftest.py", "src/shared/packages/pyforge-herald/tests/meta/herald_build_cache.py", "src/shared/packages/pyforge-herald/tests/meta/test_node_compile_cache.py"]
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
(2026-12-05, `b5d5fb5a76`). In `pyforge-herald-live-test`, `node` subprocesses used 268.1 of the recorded run's 328.1
CPU-seconds:
- 516 short `node --experimental-strip-types` calls used 109.9 CPU-seconds. 453 of them (101.2) go through `ts()` in
  `tests/meta/pages_astro.py`, which starts node for each case, imports one docs-site module, evaluates one expression
  and prints the result. The other 63 (8.7) come from three other call sites: `_ts` in
  `test_agent_surface_and_changes.py` (32), `test_dossier_golden.py` (29) and `test_docsite_zero_origin.py` (2).
- The Astro builds in module fixtures used about 158 CPU-seconds, with Story 72.1's run-wide build cache already in
  place.
- Counted from each call's argv (the module URL it imports) in the recorded run's raw records, the modules loaded most
  are `docs-site/scripts/pages.mts` (167
  calls, 57.1 CPU-seconds), `src/lib/marketplace.ts` (88, 12.3) and `src/lib/artifact.ts` (46, 8.8).

Timed by hand the same day (node 24.22.3, ten calls each):

| A `pages.mts` case run as | CPU per call |
|---|---|
| A fresh node process, as today | 0.183 s |
| A bare node start, nothing imported | 0.058 s |
| A `worker_threads` Worker in one long-lived node | 0.120 s |
| A fresh node process with a warm `NODE_COMPILE_CACHE` | 0.083 s |

Loading and type-stripping the module, not starting node, is most of the cost. Node's own compile cache keeps the
compiled module on disk and cuts a call by 55%. Each case still runs in a fresh process, so no module state is shared
between cases. That matters because some modules, such as `src/loaders/herald-pages-loader.ts`, keep memos at module
scope.

**Approach:** every node process herald's tests start uses one compile cache for the run.
- **The cache:** herald's session fixture in `tests/conftest.py`, the one that sets `HERALD_BUILD_CACHE_ROOT`, also sets
  `NODE_COMPILE_CACHE` to a directory under the worker's own base temporary directory.
  - Each xdist worker has its own directory, so no two processes write one directory at once. Node's behaviour with
    concurrent writers was not checked, and this avoids the question. The cost is one cold compile of each module per
    worker.
  - `pytest_sessionfinish` removes the directory, so the cache lives one run.
  - `node_env()` and the call sites that inherit the environment pass it on.
  - It reaches the Astro builds, `ts()` and the three other call sites alike.
- **The build cache:** Story 72.1's build-cache key leaves `NODE_COMPILE_CACHE` out of the child's environment
  (`ENV_IGNORE` in `tests/meta/herald_build_cache.py`), since it changes no build output. Builds keep sharing a key.
- **The switch:** `HERALD_NODE_COMPILE_CACHE=0` removes `NODE_COMPILE_CACHE` from the environment, whether set by the
  fixture or inherited, for the parity check.
- **The expected saving:** module calls save about 0.06 to 0.10 CPU-seconds each. That is the load share the cache
  removes: 0.100 measured for `pages.mts`; less for lighter modules. Over 516 calls, that is about 31 to 52
  CPU-seconds, less one cold compile per module per worker. What the builds save is measured, not projected. The
  gate in AC4 is the low end.

Ledger key: `73-1-herald-s-tests-start-node-with-a-compile-cache`.

### Living CAP citations

- spec-pyforge-steward:CAP-175 (realized here; no text change in this station's Spec).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Start a fresh node process for each case, as today.
- Keep each worker's cache to one run, under that worker's base temporary directory.

**Never:**
- Never change a docs-site module, the Pages build, `ts()`'s result shape or any node call site's arguments.
- Never remove or weaken an assertion, skip or re-mark a test, or change a coverage report or floor.

## Acceptance Criteria

**Given** the live half's node processes
**When** they run with the run's compile cache
**Then** each returns what it returns without the cache
**And** the live half spends less CPU, with no step longer

- **AC1: the cache is set.** A new test calls `ts()` twice on one module and reads the child's environment. Both
  children see `NODE_COMPILE_CACHE` naming the worker's directory, and the directory holds cache entries after the
  calls. On main's files the variable is unset, which is the red first. A second test checks that the session's finish
  removes the directory.
- **AC2: builds keep their key.** A new test computes the build-cache key for one build twice, with two different
  `NODE_COMPILE_CACHE` values, and gets the same key. On main's files the keys differ.
- **AC3: whole-suite parity.** Run the live half twice: once as shipped, once with `HERALD_NODE_COMPILE_CACHE=0`.
  Record every `ts()` result keyed by test id and call index, and every test's outcome. The other three call sites
  are covered through their tests' outcomes. Every result and outcome is equal. This spec records the counts and any
  difference.
- **AC4: the lane is faster.** Run `pyforge-herald-live-test` three times on main's files and three times on the
  branch, the same day and machine, and record each run's wall and CPU. The branch's median CPU is lower by at least
  20 CPU-seconds, and no median grows by more than 10% and 2 seconds.

## Verification

- `pixi run --frozen -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_node_compile_cache.py -q`
- `pixi run --frozen -e pyforge-herald pyforge-herald-live-test`

</intent-contract>
