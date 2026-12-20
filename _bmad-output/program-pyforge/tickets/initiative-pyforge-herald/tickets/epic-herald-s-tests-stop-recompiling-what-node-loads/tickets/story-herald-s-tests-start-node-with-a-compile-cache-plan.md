---
title: "73.1: Herald's tests start node with a compile cache"
type: chore
ticket: 1
created: '2026-12-05'
status: done
story: 73-1-herald-s-tests-start-node-with-a-compile-cache
spec: spec-pyforge-herald
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-herald/tests/conftest.py", "src/shared/packages/pyforge-herald/tests/meta/herald_build_cache.py", "src/shared/packages/pyforge-herald/tests/meta/test_node_compile_cache.py", "src/shared/packages/pyforge-herald/tests/meta/test_build_temp_root.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - docs/dreams/pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/tickets/story-the-subprocesses-the-heaviest-preflight-lanes-te-plan.md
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
- **The temporary root (amended 2026-12-05).** Building this story found a fault that was already on main. With
  `TMPDIR` unset on a machine whose `/tmp` shares no directory with the checkout (here a tmpfs `/tmp` and the checkout
  under `/home`; the review showed `/var/tmp`, on the checkout's own ext4, fails the same way, so the path is the
  cause, not the filesystem), 55 of the live half's built-site tests fail with `No cached compile metadata found`. Each process's copy
  of `docs-site/` sits under `TMPDIR`, beside the tests' temporary directories (Story 117.13), and links its
  `node_modules/` entries to the checkout's install, which Vite loads by real path. Astro's `isPathInRoot` (astro
  7.3.2) reads a path that shares only `/` with the project root as relative to the root, so it misses its own
  compile metadata. The operator asked for the fix in this story ("so you are going to fix this next in 73.1").
  - The conftest's `pytest_configure` checks, before any temporary directory is made, whether the session's temporary
    root shares a directory with the checkout.
  - If not, it moves `TMPDIR` to `~/.cache/pyforge-preflight-tmp`, the laptop path Story 117.13 names, when that one
    does; xdist workers and every child inherit it.
  - The full preflight's documented `TMPDIR` and CI's `runner.temp` on the built-site step already share one, so
    they are left as they are; a CI job with `TMPDIR` unset (`herald-test`) moves to the runner's own `~/.cache`.

Ledger key: `73-1-herald-s-tests-start-node-with-a-compile-cache`.

### Living CAP citations

- spec-pyforge-steward:STEWRD-CAP-175 (realized here; no text change in this station's Spec).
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
- **AC5: the built-site tests run without a `TMPDIR` (amended 2026-12-05).** A new test checks the choice of temporary
  root, and that the session's temporary files share a directory with the checkout; with `TMPDIR` unset on this
  machine it fails on main's files. With `TMPDIR` unset, `test_a_real_build_is_built_once_and_copied` fails on main's
  files with `No cached compile metadata found` and passes on the branch, and the whole live half passes.

## Verification

- `pixi run --frozen -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_node_compile_cache.py -q`
- `pixi run --frozen -e pyforge-herald pytest src/shared/packages/pyforge-herald/tests/meta/test_build_temp_root.py -q`
- `pixi run --frozen -e pyforge-herald pyforge-herald-live-test`

</intent-contract>

## Measurements (interactive build, 2026-12-05)

Built interactively on branch `node-compile-cache-2026-12-05` from `a754280e49`; the code is commits `39f882b971`,
`2cae4dda0a` and `6cadd09d4b` (the review's fixes, below; they add no work to a run that measured), and `8eda683770`
(AC5, below). AC1 to AC4 were measured before `8eda683770`; with `TMPDIR` on disk, as every run here had, it changes
nothing. Main's files are `origin/main`'s `tests/conftest.py` and `tests/meta/herald_build_cache.py` at
`a754280e49`, without `tests/meta/test_node_compile_cache.py`, copied into the same worktree for their runs. Every run
has `TMPDIR` on disk (`~/.cache/pyforge-preflight-tmp`), as the full preflight has, and `HERALD_DOCS_SITE_REQUIRED=1`.
node is 24.22.3.

**AC1 (met).** On main's files, `test_each_node_child_reads_the_processs_own_compile_cache` fails (`[None, None] ==
['…/node-compile-cache', …]`) and `test_the_sessions_finish_removes_its_compile_cache` fails (the directory is still
there). Both pass on the branch. The first test also holds the switch: under `HERALD_NODE_COMPILE_CACHE=0` the
children see no `NODE_COMPILE_CACHE` and no directory is made.

**AC2 (met).** `test_a_builds_key_leaves_the_compile_cache_out` fails on main's files (two different keys) and passes
on the branch.

**AC3 (met).** The live half's two commands, run as `pyforge-herald-live-test` runs them (less `--cov`), with a
recorder wrapping `pages_astro.ts` before collection; once as shipped and once with `HERALD_NODE_COMPILE_CACHE=0`:

- Each run: 860 tests under xdist plus 5 in the second command, all passed; 2,595 reports (setup, call, teardown),
  each with the same outcome in both runs.
- `ts()` was called 455 times in each run: the 453 that 117.55 counted plus this story's two. Keyed by test id and
  call index, with each run's temporary paths written as placeholders, 453 results are equal. The other two are this
  story's own test reading `NODE_COMPILE_CACHE`, which differs by design. The most-called modules are `pages.mts`
  (169), `marketplace.ts` (88) and `artifact.ts` (46).
- Every process that called `ts()` saw `NODE_COMPILE_CACHE` set as shipped, and unset with the switch.
- A first pair of runs differed in one outcome: this story's test, which then asserted the cache was set, failed with
  the switch. `2cae4dda0a` made it hold the switch, and the pair above is the rerun.

**AC4 (met).** `pixi run --frozen -e pyforge-herald pyforge-herald-live-test`, three runs each, alternating:

| Files | Runs: wall, CPU | Medians: wall, CPU | Tests |
|---|---|---|---|
| main's | 56.7 s, 568.5; 60.2 s, 602.4; 63.1 s, 655.3 | 60.2 s, 602.4 | 857 passed, then 5 passed |
| the branch | 54.8 s, 515.6; 55.5 s, 561.6; 62.6 s, 604.6 | 55.5 s, 561.6 | 860 passed, then 5 passed |

- The branch's median CPU is 40.8 CPU-seconds lower (-6.8%), inside the projected 31 to 52. Within each pair the
  branch ran 52.9, 40.8 and 50.7 CPU-seconds lower.
- Both arms' CPU rose from run to run, by about 90 CPU-seconds over the three pairs; the pairs alternate, so the
  rise falls on both.
- The median wall is 4.7 s lower. The second command's median grew from 0.91 to 0.93 s, inside the bound.

**AC5 (met).** On this machine `/tmp` is a tmpfs and the checkout is under `/home`. With `TMPDIR` unset:

- `test_build_temp_root.py`: on main's conftest, both tests fail. One fails because the choice of temporary root does
  not exist yet. The other fails because the session's temporary root, `/tmp`, shares only `/` with the checkout. On
  the branch, both pass.
- `test_a_real_build_is_built_once_and_copied` fails on main's files (`No cached compile metadata found for
  "…/@astrojs/starlight/dist/user-components/Steps.astro?astro&type=style…"`) and passes on the branch.
- `pyforge-herald-live-test` on main's files: 6 failed, 805 passed, 49 errors, all 55 with that message. On the
  branch: 860 and 5 passed. `pyforge-herald-test` on the branch: 1,187 passed, 3 skipped.

## Review (2026-12-05)

An independent reviewer read `2cae4dda0a` and returned PASS. It reran the three new tests red on main's files and
green on the branch, ran the whole lane (860 and 5 passed), and checked that node rejects a stale compile-cache entry
for a module rewritten at the same path (`code hash mismatch`). Its findings, all fixed in `6cadd09d4b`:

- **Should-fix.** The new test found `tests/conftest.py` by comparing its resolved path with pytest's unresolved
  `__file__`, so a checkout reached through a symlink failed it. Both are resolved now.
- **Nit.** `pytest_sessionfinish` made a base temporary directory for an xdist worker that ran no tests. It returns
  early when none was made.
- **Nits left as they are.** The AC1 test checks the switched-off case when `HERALD_NODE_COMPILE_CACHE=0` is set,
  which is what lets the AC3 parity run pass.

A second independent reviewer read the AC5 amendment (`8eda683770`, `a9a9309e4c`) and returned PASS. It confirmed
the root cause by calling Astro's `normalizeFilename` directly and by building with `TMPDIR` under `/var/tmp` on the
checkout's own filesystem, and reran the red on main's conftest and the whole live and package halves. Its findings,
fixed in the next commit:

- **Should-fix.** The guard test ran in the npm-free package half, which builds nothing, so it would fail that half on
  a host where no candidate shares a directory with the checkout. It is now marked `live_tree`.
- **Nits.** The conftest and this spec said CI is left as it is; a CI job with `TMPDIR` unset moves to the runner's
  own `~/.cache`. The cause is the path, not tmpfs. Two more known limits are listed below.

The first full preflight of the amended branch failed in `pyforge-steward-live-test`. Steward's trigger-map meta-test
(`test_station_tests_trigger_map.py`) found that the conftest and the guard test computed the repo root
(`parents[5]`, `parents[4]`) and handed it to a call, which breaks the package half's rule of reading nothing outside
its package. Both now compare against the tests' own directory instead. Because that directory is inside the checkout,
a temporary root shares a directory below `/` with it exactly when it shares one with the checkout and its install.

### Known limits

- Each xdist worker compiles each module once before its cache helps; the saving grows with the calls per worker.
- Where neither the session's `TMPDIR` nor `~/.cache/pyforge-preflight-tmp` shares a directory with the checkout (a
  Codespace's `/workspaces/<repo>`, a container's `/workspace` with `HOME=/root`), `TMPDIR` is left as it is.
  `test_this_sessions_temporary_files_share_a_directory_with_the_checkout`, marked `live_tree` so the npm-free package
  half is untouched, then fails beside the built-site tests, naming both paths.
- `--basetemp`, `PYTEST_DEBUG_TEMPROOT`, or a herald conftest first loaded during collection under xdist (not at
  start) bypass the move; the guard test fails loudly in each. No repo task does any of these.
- A crashed run's `herald-site-*` copies now stay under `~/.cache/pyforge-preflight-tmp` instead of a tmpfs `/tmp`
  that a reboot clears.
- The fault is Astro's: an absolute path outside the project root is read as relative to it. This story works around
  it in herald's tests; no upstream report was filed.

## Criteria from v6 epics.md (Story 73.1)

As the operator whose PR waits on herald's live half,
I want every node process herald's tests start to share one compile cache for the run,
So that herald's live half stops compiling the same docs-site modules and Astro code again in each process.

**Type:** chore • **Effort:** S • **Deps:** herald 72.1, steward 117.55 • **FR/AD:** spec-pyforge-steward:STEWRD-CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/conftest.py` (the session fixture sets `NODE_COMPILE_CACHE`), `src/shared/packages/pyforge-herald/tests/meta/herald_build_cache.py` (`ENV_IGNORE` leaves it out of the build key), `src/shared/packages/pyforge-herald/tests/meta/test_node_compile_cache.py` (new), `src/shared/packages/pyforge-herald/tests/meta/test_build_temp_root.py` (new; amended 2026-12-05)
**Spec:** `planning-artifacts/specs/spec-73-1-herald-s-tests-start-node-with-a-compile-cache.md`
**Given** 117.55's profile: 516 short `node --experimental-strip-types` calls (109.9 CPU-seconds, 453 of them through `ts()`) and the Astro builds (about 158) in `pyforge-herald-live-test`; and a hand timing of a `pages.mts` case at 0.183 CPU-seconds in a fresh process, 0.058 for a bare node start, 0.120 in a Worker and 0.083 in a fresh process with a warm `NODE_COMPILE_CACHE`
**When** herald's session fixture sets `NODE_COMPILE_CACHE` to a directory under each worker's own base temporary directory, removed when the session finishes, and Story 72.1's build-cache key leaves that variable out
**Then** every node child the tests start sees the cache, builds keep sharing their keys, and a whole-suite run with `HERALD_NODE_COMPILE_CACHE=0` gives every `ts()` result and test outcome the default run gives
**And** `pyforge-herald-live-test`'s median CPU, three runs each on main's files and the branch the same day, falls by at least 20 CPU-seconds (the low end of a 31 to 52 CPU-second estimate for the module calls, less each worker's cold compiles), and no median grows by more than 10% and 2 seconds
**And** (amended 2026-12-05 at the operator's ask, "so you are going to fix this next in 73.1") with `TMPDIR` unset on a machine whose `/tmp` shares no directory with the checkout, the built-site tests pass: the conftest moves such a session's `TMPDIR` to `~/.cache/pyforge-preflight-tmp`, so Astro's `isPathInRoot` no longer reads the install's real paths as relative to the copy's root
**Status:** done
