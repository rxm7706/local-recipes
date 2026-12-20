---
title: "117.55: The subprocesses the heaviest preflight lanes' tests start are profiled"
type: chore
ticket: 55
created: '2026-12-05'
status: done
story: 117-55-the-subprocesses-the-heaviest-preflight-lanes-tests-start-are-profiled
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
surface: ["_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-55-the-subprocesses-the-heaviest-preflight-lanes-tests-start-are-profiled.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-preflight-and-a-pr-s-ci-answer-within-a-meas/tickets/story-every-pytest-preflight-lane-is-measured-for-test-plan.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Stories 117.49 (lane reuse) and 117.50 (test-level reuse) both stopped at their measurement. 117.50's
record shows where a follow-up commit's lane CPU goes instead:
- 68.9% of the measured lanes' recorded test time (2,494.7 of 3,621.2 seconds) is in tests that start a process,
  connect, or read past the tree.
- 23.6% of the follow-up lane work is outside any test.
- In each of the six lanes below, the tests that start a process, connect, or open a path past the tree, plus the
  lane's time outside tests, are 58% to 94% of its time (117.50's "Results per lane", must-rerun share).
- Six lanes hold 29,527.0 of the 46,259.2 CPU-seconds of follow-up lane work over 117.50's twenty pairs (63.8%):

| Lane | Weight at 117.50's `R` (CPU-s) | Follow-up work over the twenty pairs (CPU-s) |
|---|---|---|
| `pyforge-herald-live-test@pyforge-herald` | 492.8 | 8,378.2 |
| `pyforge-steward-live-test@pyforge-steward` | 438.9 | 7,900.2 |
| `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 3,613.1 |
| `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 3,421.0 |
| `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 3,248.4 |
| `scripts-lib-test@pyforge-guild` | 148.3 | 2,966.1 |

No record says which subprocesses those tests start, or what each costs. The one data point is Story 117.52's: the
`pixi run ... python -m pytest` processes that `prove_row.run_node` starts used at least 43.5 of the prove-row
module's 116 CPU-seconds. A cut is not minted until the profile exists (the operator's ruling of 2026-12-05, "mint the
profiling spike"; the station Dream's entry of that date).

**Approach:** measure only. Write the record's commit as `R`, the full SHA of `origin/main` when the spike starts; the
report names it.
- **The lanes:** the six `task@environment` labels above. Each lane's command is its task's own, from
  `pyforge.steward.preflight.list_preflight_lanes` over `pixi.toml` at `R`.
- **The runs:** three runs of each lane at `R`, one lane at a time, each as
  `pixi run --frozen --skip-deps -e <environment> <task>` in its own `systemd-run --user --wait -p CPUAccounting=yes`
  unit, with `PYTEST_XDIST_AUTO_NUM_WORKERS=4` and `TMPDIR` on disk:
  - two without the recorder, for the lane's CPU and its spread;
  - one with it, for the subprocesses.

  Before each run, list the running user units (`systemctl --user list-units --type=service --state=running`) and
  read the 1-minute load average. Wait while a `pr-preflight` unit or another lane run is active, or the load is above
  6. A run during which such a unit was active, as listed again at its end, is discarded and repeated. The report
  gives each kept run's load at its start and end.
- **Loading the recorder:** a pytest plugin in the run's scratch.
  - A `.pth` file in each of the six environments' site-packages adds the scratch directory to `sys.path` and does
    nothing else.
  - The plugin loads only through `PYTEST_ADDOPTS="-p <module>"`, set for the recorded run alone. Lane tasks set their
    own `PYTHONPATH`, so that route is not used.
  - The `.pth` files are deleted when the runs end, and the report says so.
- **Where it records:** every pytest controller and xdist worker writes its own record file.
  - The first controller to load sets an environment marker holding its pid.
  - A recorder records when no marker is set, or when it runs in an xdist worker (`config.workerinput` is set) whose
    parent pid is the marked controller. Otherwise, as in a pytest a test itself starts, it records nothing.
  - The processes a controller starts to run its xdist workers are harness, not subprocesses. They are listed with
    their count and left out of every subprocess figure, as 117.50 did, since each worker's own CPU is counted as a
    test process.
- **Seeing a process start:** the `subprocess.Popen`, `os.system`, `os.posix_spawn`, `os.exec`, `os.fork` and
  `os.spawn` audit events. The recorder also notes each child's pid when its start returns: `Popen.pid`,
  `os.posix_spawn`'s return value, or `os.fork`'s. A `multiprocessing` child does not raise those events. Any pid the
  `os.waitpid` wrapper reaps that no recorded start returned is listed as an unrecorded child, with its CPU.
- **Measuring a subprocess's CPU:** with every descendant it reaped. Linux `wait4` resource usage includes them.
  - The recorder wraps `os.waitpid` globally with a call to `os.wait4` that stores the resource usage by pid and
    returns `os.waitpid`'s 2-tuple. `subprocess.Popen` and asyncio reap through `os.waitpid`.
  - It wraps `subprocess._del_safe.waitpid` the same way, since that is bound at import.
  - For `os.system`, whose child is reaped inside C, the recorder takes the change in `RUSAGE_CHILDREN` around the
    call. It does so only when the wrapper saw no other reap during the call; otherwise that child's CPU is unknown.
  - A child with no resource usage (never reaped, or reaped some other way) is listed with its wall time as CPU
    unknown and left out of every share.
- **For each subprocess, the record notes:**
  - its argv: the first eight words, with a path under the checkout written relative to it;
  - the test node id it ran under, or the phase outside any test (collection, a fixture wider than one function, a
    plugin hook);
  - its wall time, and its CPU with its reaped descendants.
- **The test processes' own CPU:** each controller and worker writes its `RUSAGE_SELF` at session finish. A unit's
  CPU, less those and less the subprocesses' CPU, is reported as unattributed.
- **Categories,** by the argv:
  - `pixi`;
  - `python`, with a subcategory for `-m <module>`, a script path or `-c`;
  - `git`; `node`, `npm` and `npx`; `docker`;
  - a shell (`bash`, `sh`), named with the command it ran;
  - `other`.

  A child is also flagged as a nested test run when its argv holds the word `pytest` or `py.test` (as the program, or
  after `-m`), or when it is `pixi run` of a task whose command at `R` runs pytest. Its CPU stays in the subprocess
  total and is reported on its own line, and it is kept out of every ceiling: it is test work, not spawning
  overhead.
- **Per lane, the report states:**
  - the unit CPU of each run;
  - the subprocesses' CPU, in total, inside tests and outside them, as a share of the recorded run's unit CPU;
  - each category's CPU, count and share;
  - nested test runs, unknown-CPU children and unattributed CPU, each on its own line;
  - the fifteen tests and the fifteen commands that use the most subprocess CPU.
- **The ceiling, per top-level category:**
  - A lane's category share is the category's subprocess CPU in the recorded run over that run's unit CPU, nested
    test runs excluded.
  - The ceiling is that share times the lane's follow-up work in the table above, summed over the six lanes, as a
    share of 46,259.2.
  - Subcategories are reported but never summed into a ceiling.
  - The ceiling bounds what removing that category's cost in these six lanes could save. The other 16,732.2
    CPU-seconds (36%) of follow-up work are in lanes this spike does not profile, so it says nothing about them.
  - A category whose ceiling reaches 5% is named as a candidate for a cut story; minting one is the operator's call.
- **Scratch only.** The recorder, the scripts and every file they write live in the run's scratch. The `.pth` files,
  the one exception, are deleted at the end. A scratch git clone, if one is made, lives outside the worktree, where
  the detectors do not scan it.
- **Tracked files:** only this story spec changes, plus the bookkeeping marshal writes for a dispatched run: team
  memory under `.claude/memory/`, the steward Spec's memlog, the steward deferred-work ledger and the spec-surface
  baseline.

Ledger key: `117-55-the-subprocesses-the-heaviest-preflight-lanes-tests-start-are-profiled`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (measured, no text change).
- No AD moves.

### Notes for the run (from 117.50)

- `systemd-run --wait` prints CPU time as `2min 13.456s` once a unit passes a minute. Parse every unit (h, min, s,
  ms, us), and never pass `-q`, which hides the summary.
- Check that the recorder loaded in every lane, by its record files, before reading any number.
- A dispatch worktree can be left on a detached HEAD. Attach its branch before pushing a fix-forward.

## Boundaries & Constraints

**Always:**
- Report per lane and per category, with the method, `R`, every run's CPU and load, and the spread of the two
  unrecorded runs, here.
- Leave nested test runs and unknown-CPU children out of every share and ceiling, and say how much each holds.

**Never:**
- Never commit the recorder, a plugin, a `conftest.py`, a script, a task or a budget change, or change a tracked file
  outside the list in the Approach; never leave a `.pth` file behind.
- Never propose a cut whose category ceiling the report does not state.

## Acceptance Criteria

**Given** the six lanes above, at a named `origin/main` commit `R`
**When** each runs twice without and once with the recorder
**Then** this spec reports every subprocess their tests start, by category, test and command, with its CPU
**And** it states each top-level category's ceiling as a share of 117.50's follow-up lane work

- **AC1: the record.**
  - Every controller and worker of each lane's recorded run has a record file.
  - Each subprocess has its argv, its test or phase, its wall time, and its CPU with its reaped descendants, or is
    marked CPU unknown.
  - A lane the run could not record is named with the reason.
- **AC2: the breakdown.** Per lane:
  - the unit CPU of all three runs, with the load at each run's start and end;
  - the subprocesses' CPU, in total, inside and outside tests and per category, with counts and shares;
  - nested test runs, unknown-CPU children and unattributed CPU;
  - the fifteen tests and the fifteen commands with the most subprocess CPU.
- **AC3: the accounting.** Per lane, the recorded run's unit CPU is split into three parts: the test processes' own
  CPU (controllers and workers); the subprocesses' CPU, nested test runs included and shown on their own; and the
  unattributed rest. The xdist worker starts are listed as harness and kept out of the subprocess part. The recorder's
  overhead over the mean of the two unrecorded runs is also stated.
- **AC4: the ceilings.** Each top-level category's ceiling over the six lanes, as a share of 46,259.2 CPU-seconds,
  with every category at 5% or more named as a candidate.

## Verification

- `test -z "$(git diff --name-only origin/main...HEAD | grep -v -e '^_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/specs/spec-117-55-' -e '^\.claude/memory/' -e '^_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/spec-pyforge-steward/\.memlog\.md$' -e '^_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger\.md$' -e '^scripts/\.spec-surface-baseline\.json$')"`
  (the list in the Approach's "Tracked files")

</intent-contract>

## Auto Run Result

**Status:** done. **Result:** four kinds of subprocess reach the 5% candidate line, and three stand on many tests:

| Category | Projected ceiling (share of 117.50's follow-up work) | Spread across tests |
|---|---|---|
| `node` | 14.8% | Spread |
| `python` | 8.2% | Spread |
| `git` | 7.0% | Spread |
| `shell` | 6.7% | One test; 3.0% without it, below the 5% line |

Together the four project a 36.7% saving of 117.50's follow-up lane work, if all their cost in these six lanes went.
The Approach calls the ceiling a bound; it is a projection, for the reason under "The ceilings".
A fix that runs a script in-process, shares a build or narrows a test saves less. Minting a cut story is the
operator's call.

- **`node`** (`pyforge-herald-live-test`, 268.1 CPU-seconds):
  - 116.9 run outside any test, in the module fixtures that build copies of the docs site (Astro) under `TMPDIR`.
  - The rest spreads over 394 test ids (146 tests once parameters are set aside, in 20 files). 485 short
    `node --experimental-strip-types` script calls use about 106 CPU-seconds.
- **`python`:**
  - In `pyforge-doctor-scripts-test`, 717 launches of `.claude/hooks/pre-shell.py` across 61 tests use 53.1
    CPU-seconds.
  - In `scripts-lib-test`, two `flag_inventory.py` runs use 20.8, and eight real `hunk-survival` detector runs use
    18.1.
- **`git`:**
  - In `pyforge-doctor-scripts-test`, 10,267 calls (mostly `-C`, `commit`, `init` and `config`, `init` alone in 900
    tests) use 37.4 CPU-seconds.
  - In `pyforge-doctor-live-test`, 134 `git --no-pager -c …` calls use 43.0, from nine test files: chiefly
    `tests/unit/test_check_speed_budget.py` (60 calls), `test_live_sources_capability_effect_caller_reach.py` (41) and
    `test_live_sources_hygiene.py` (16).
- **`shell`:** `pyforge-steward-live-test`'s 632 `bash -e -c` calls use 69.0 CPU-seconds.
  - One test, `test_station_tests_trigger_map.py::test_every_read_and_declared_glob_fires_its_job`, runs 562 of them,
    plus 567 `git` calls (61.9 CPU-seconds of `bash`/`sh`). Each body is the workflow's own shell step (`set -euo
    pipefail` and a `pull_request` check), so this is the test's own logic, not spawning overhead.
  - Without that test, shell's ceiling is 3.0%.
  - Another 19.9 CPU-seconds go to 39 runs of `platform-ci-local.sh --test`.

### How it was run

The operator asked for the spike to run in this session rather than by dispatch ("Run it here"), after 117.50's
dispatched run halted without a usable measurement.

- **`R`:** `b5d5fb5a7617cad60d3b1404e2e1258b643e2760`, in a steward workspace whose six environments and the
  docs-site's npm packages were installed before any run.
- **Runs:** each lane ran three times, one lane at a time: two passes without the recorder, then one with it. All
  18 runs exited 0 at their first attempt.
  - Each ran as `pixi run --frozen --skip-deps -e <environment> <task>` in its own
    `systemd-run --user --wait -p CPUAccounting=yes` unit, with `PYTEST_XDIST_AUTO_NUM_WORKERS=4` and `TMPDIR` on disk.
  - Before each run, the runner waited for no `pr-preflight` or other measuring unit and a 1-minute load at most 6.
    No run was discarded, and the loads stayed between 1.9 and 5.2.
- **The recorder:** loaded through a `.pth` file in each of the six environments and `PYTEST_ADDOPTS="-p spike55_rec"`.
  The `.pth` files were deleted after the runs.
  - It wraps `subprocess.Popen.__init__`, `os.posix_spawn`, `os.posix_spawnp`, `os.fork` and `os.system` to see each
    start.
  - It wraps `os.waitpid` and `subprocess._del_safe.waitpid` with `os.wait4` to read each child's CPU with its reaped
    descendants. `os.system`'s CPU comes from the `RUSAGE_CHILDREN` change around the call, taken only with no other
    reap in the window.
  - It writes each process's own `RUSAGE_SELF` at session finish. A pid marker kept pytest runs that a test starts
    from recording.
- **Classification:** nested test runs are found from argv words. A `bash -lc "pytest …"` string is a shell by this
  rule. Its 12 starts use 3.5 CPU-seconds, about 0.2 points of shell's ceiling.
- **Checks on the record:**
  - Every controller and worker has a record. `pyforge-atlas-live-test` runs three pytest sessions, hence 15 files
    and 12 workers.
  - Each lane's subprocess starts plus its xdist worker starts match the `subprocess.Popen` audit count, with two
    exceptions:
    - `pyforge-steward-live-test` has two starts whose children could not launch. They were reaped as unrecorded
      children with no CPU, from `tests/unit/test_keys_ghe_credentials.py::test_exec_reports_a_child_that_cannot_launch`
      and `tests/unit/test_upgrade_apply.py::test_apply_custom_module_own_installer_oserror_is_reported`.
    - `pyforge-doctor-scripts-test` has two audited starts with no record, both in worker `gw1`. The recorder counts
      audit events but not the test they fire in, so they cannot be traced. They are most likely `Popen` calls that
      raised before a child existed, so no CPU is lost, but this was not confirmed.
  - The recorder would drop a start silently on a repeated pid or an error after `Popen.__init__`. The audit count
    bounds any such drop to the four starts above. No child was left with unknown CPU.
- **Unattributed CPU:** each recorded run's unit CPU splits into test processes, subprocesses and an unattributed rest.
  That rest runs from 2.2 CPU-seconds (`scripts-lib-test`) to 20.2 (`pyforge-atlas-live-test`) and is not
  decomposed. It may be work after each process's `RUSAGE_SELF` snapshot (teardown), the outer `bash` and `pixi`
  processes, or descendants reparented away from their parent. If all of it were the last, the `git` ceiling could
  rise by up to about 1.0 point (from `pyforge-atlas-live-test`) and `node`'s by about 0.8 (from herald).
- **Phase attribution:** finalizers of module- and session-scoped fixtures run inside the next test's window and are
  credited to it. This moves the inside/outside split and the per-test rankings, not the category totals or the
  ceilings.
- **Overhead and spread:** the recorder's overhead over the mean of the two unrecorded runs is −2.3% to +3.9%. The two
  unrecorded runs differ by 1.4% to 8.2%.

## Results

### Per lane

CPU-seconds. The test processes are the pytest controllers and xdist workers, each from its own `RUSAGE_SELF`.
Subprocesses include nested test runs; the share beside them leaves nested test runs out and is of the recorded
run's unit CPU.

| Lane | Unrecorded 1 | Unrecorded 2 | Spread | Recorded | Overhead | Test processes | Subprocesses | Inside tests | Outside tests | Nested test runs | Unattributed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `pyforge-herald-live-test@pyforge-herald` | 325.6 | 321.0 | 1.4% | 328.1 | +1.5% | 36.2 | 277.8 (84.6%) | 160.9 | 116.9 | 0.4 (1) | 14.0 |
| `pyforge-steward-live-test@pyforge-steward` | 300.2 | 276.9 | 8.1% | 287.0 | -0.5% | 145.8 | 132.5 (44.5%) | 131.1 | 1.5 | 4.9 (11) | 8.7 |
| `pyforge-doctor-scripts-test@pyforge-ci` | 133.8 | 136.0 | 1.7% | 140.1 | +3.9% | 24.4 | 113.4 (80.9%) | 113.3 | 0.1 | 0.0 (0) | 2.3 |
| `pyforge-doctor-live-test@pyforge-doctor` | 124.6 | 121.7 | 2.3% | 125.6 | +2.0% | 75.8 | 46.1 (36.7%) | 46.1 | 0.0 | 0.0 (0) | 3.7 |
| `pyforge-atlas-live-test@pyforge-atlas` | 157.2 | 144.9 | 8.2% | 147.6 | -2.3% | 106.8 | 20.5 (13.9%) | 18.4 | 2.1 | 0.0 (0) | 20.2 |
| `scripts-lib-test@pyforge-guild` | 107.5 | 110.3 | 2.6% | 113.0 | +3.7% | 37.7 | 73.1 (62.8%) | 52.3 | 20.8 | 2.2 (3) | 2.2 |

| Lane | Loads, unrecorded 1 | Loads, unrecorded 2 | Loads, recorded | Exits | Record files (workers) | xdist worker starts (harness) | Subprocesses | Audit `subprocess.Popen` | Unrecorded children | CPU unknown |
|---|---|---|---|---|---|---|---|---|---|---|
| `pyforge-herald-live-test` | 1.89→5.21 | 3.84→4.01 | 3.4→3.68 | 0/0/0 | 6 (4) | 4 | 1,014 | 1,018 | 0 (0.0 CPU-s) | 0 |
| `pyforge-steward-live-test` | 5.21→4.41 | 4.01→3.43 | 3.68→3.51 | 0/0/0 | 6 (4) | 4 | 4,815 | 4,821 | 2 (0.0 CPU-s) | 0 |
| `pyforge-doctor-scripts-test` | 4.41→4.39 | 3.43→4.14 | 3.51→3.91 | 0/0/0 | 5 (4) | 4 | 11,119 | 11,125 | 0 (0.0 CPU-s) | 0 |
| `pyforge-doctor-live-test` | 4.39→4.41 | 4.14→3.59 | 3.91→3.45 | 0/0/0 | 6 (4) | 4 | 326 | 330 | 0 (0.0 CPU-s) | 0 |
| `pyforge-atlas-live-test` | 4.41→3.62 | 3.59→3.35 | 3.45→3.39 | 0/0/0 | 15 (12) | 12 | 1,584 | 1,596 | 0 (0.0 CPU-s) | 0 |
| `scripts-lib-test` | 3.62→3.84 | 3.35→3.4 | 3.39→3.77 | 0/0/0 | 5 (4) | 4 | 2,805 | 2,809 | 0 (0.0 CPU-s) | 0 |

### Per lane and category

Nested test runs are left out of these rows. A subcategory is the command after the program (for `python`, the
module, script or `-c`).

| Lane | Category | CPU-s | Wall-s (summed) | Count | Share of lane | Largest subcategories (CPU-s) |
|---|---|---|---|---|---|---|
| `pyforge-herald-live-test` | node | 268.1 | 191.9 | 541 | 81.7% | `.pixi/envs/pyforge-herald/bin/node ~/.cache/pyfo` 157.1; `.pixi/envs/pyforge-herald/bin/node --experimental-strip-type` 106.3; `node --experimental-strip-types` 3.7; `.pixi/envs/pyforge-herald/bin/node src/shared/packages/pyfor` 1.0 |
| `pyforge-herald-live-test` | python | 3.6 | 3.6 | 34 | 1.1% | `docs-site/scripts/verify_claims.py` 2.2; `scripts/deck_currency.py` 0.8; `scripts/docs_roadmap.py` 0.5; `docs-site/scripts/origin_check.py` 0.1 |
| `pyforge-herald-live-test` | shell | 3.2 | 3.2 | 48 | 1.0% | `bash --noprofile --norc` 3.2 |
| `pyforge-herald-live-test` | git | 2.4 | 2.2 | 385 | 0.7% | `-c` 1.3; `--no-optional-locks` 0.3; `diff` 0.2; `rev-parse` 0.2 |
| `pyforge-herald-live-test` | other | 0.1 | 0.1 | 5 | 0.0% | `uv` 0.1; `uname` 0.0 |
| `pyforge-steward-live-test` | shell | 106.5 | 187.1 | 959 | 37.1% | `bash -e -c` 69.0; `bash scripts/platform-ci-local.sh --test` 19.9; `bash --noprofile --norc` 12.7; `bash -lc pytest --collect-only -q src/shared/packages/pyforg` 2.0 |
| `pyforge-steward-live-test` | git | 14.1 | 13.4 | 3,426 | 4.9% | `-c` 6.8; `status` 1.4; `rev-parse` 1.0; `diff` 0.8 |
| `pyforge-steward-live-test` | python | 3.3 | 3.3 | 81 | 1.2% | `scripts/pages_changes.py` 1.3; `scripts/pages_build_stamp.py` 0.5; `-c` 0.5; `~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-19` 0.5 |
| `pyforge-steward-live-test` | other | 2.3 | 41.2 | 334 | 0.8% | `fake-bmad-method` 0.9; `age` 0.5; `fake-skill-forge` 0.4; `age-keygen` 0.3 |
| `pyforge-steward-live-test` | pixi | 1.3 | 8.5 | 4 | 0.4% | `run --frozen -e` 1.3; `--version` 0.0 |
| `pyforge-steward-live-test` | unrecorded | 0.0 | 0.0 | 2 | 0.0% |  |
| `pyforge-doctor-scripts-test` | python | 74.1 | 69.6 | 815 | 52.8% | `.claude/hooks/pre-shell.py` 53.1; `scripts/detectors.py` 13.8; `scripts/mason_cfe_surface_check.py` 1.7; `~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-19` 1.7 |
| `pyforge-doctor-scripts-test` | git | 37.4 | 35.6 | 10,267 | 26.7% | `-C` 8.9; `commit` 6.3; `init` 3.9; `config` 3.3 |
| `pyforge-doctor-scripts-test` | shell | 1.9 | 1.8 | 27 | 1.3% | `bash scripts/platform-ci-local.sh --test` 0.7; `/bin/bash scripts/platform-golden-path-promotion.sh` 0.6; `bash -c source "~/UserLocal/Projects/Github/rxm7` 0.2; `bash ~/.cache/pyforge-preflight-tmp/pytest-of-rx` 0.2 |
| `pyforge-doctor-scripts-test` | docker | 0.1 | 0.5 | 4 | 0.1% | `image inspect` 0.1 |
| `pyforge-doctor-scripts-test` | other | 0.0 | 0.4 | 6 | 0.0% | `uname` 0.0; `sleepy2.sh` 0.0; `sleepy.sh` 0.0 |
| `pyforge-doctor-live-test` | git | 44.7 | 19.4 | 304 | 35.6% | `--no-pager` 43.0; `log` 1.5; `commit` 0.0; `ls-files` 0.0 |
| `pyforge-doctor-live-test` | other | 0.7 | 0.6 | 16 | 0.6% | `deptry` 0.4; `osv-scanner` 0.2; `uname` 0.0 |
| `pyforge-doctor-live-test` | python | 0.7 | 0.7 | 6 | 0.5% | `-c` 0.6; `.claude/skills/shared/scripts/skf-validate-frontmatter.py` 0.0; `.claude/skills/shared/scripts/skf-rebuild-managed-sections.py` 0.0; `.claude/skills/shared/scripts/skf-validate-output.py` 0.0 |
| `pyforge-atlas-live-test` | git | 12.7 | 11.1 | 1,556 | 8.6% | `-C` 5.1; `status` 2.3; `commit` 1.7; `clone` 1.1 |
| `pyforge-atlas-live-test` | python | 7.7 | 4.3 | 12 | 5.2% | `scripts/conda-forge-packaging-inventory-operations_ot_identity.` 6.2; `-c` 1.2; `scripts/conda-forge-packaging-inventory-operations_metrics.py` 0.1; `src/shared/packages/pyforge-atlas/tools/viz_build_check.py` 0.1 |
| `pyforge-atlas-live-test` | other | 0.1 | 0.1 | 16 | 0.1% | `uname` 0.0; `file` 0.0 |
| `scripts-lib-test` | python | 56.9 | 56.9 | 128 | 50.4% | `-m pyforge.doctor.sources` 27.0; `scripts/flag_inventory.py` 20.8; `~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-19` 3.6; `-c` 1.8 |
| `scripts-lib-test` | git | 13.1 | 12.6 | 2,635 | 11.6% | `-C` 6.1; `init` 0.8; `clone` 0.8; `--no-optional-locks` 0.8 |
| `scripts-lib-test` | shell | 0.9 | 0.8 | 34 | 0.8% | `bash hook.sh` 0.6; `bash --noprofile --norc` 0.2; `bash ~/.cache/pyforge-preflight-tmp/pytest-of-rx` 0.1; `bash -c set -euo pipefail
_every_word_matches() {
  local -a` 0.0 |
| `scripts-lib-test` | other | 0.0 | 0.0 | 5 | 0.0% | `uname` 0.0; `broken-cli` 0.0 |

### The ceilings

A category's ceiling is its share of each lane's recorded CPU, times the lane's follow-up work over 117.50's twenty
pairs, summed over the six lanes, as a share of 46,259.2 CPU-seconds. Nested test runs are left out.

- It is a projection from one recorded run per lane, assuming 117.50's follow-up runs of a lane spent their CPU in
  the same mix; two unrecorded runs of the same lane differed by 1.4% to 8.2%.
- A category carries its children's CPU: `git` or `node` run by a shell, a `pixi run` or a Python script is billed to
  that parent's category.
- It projects what removing a category's subprocess cost in these six lanes entirely could save, and says nothing
  about the other 16,732.2 CPU-seconds (36%) of follow-up work.

| Category | Ceiling (CPU-s of follow-up work) | Share of 46,259.2 | Candidate (5% or more) |
|---|---|---|---|
| node | 6,846.7 | 14.8% | yes |
| python | 3,776.5 | 8.2% | yes |
| git | 3,254.8 | 7.0% | yes |
| shell | 3,087.0 | 6.7% | yes |
| other | 87.9 | 0.2% | no |
| pixi | 34.8 | 0.1% | no |
| docker | 2.9 | 0.0% | no |
| unrecorded | 0.0 | 0.0% | no |
| **All** | **17,090.6** | **36.9%** | |

### The fifteen tests and commands with the most subprocess CPU, per lane

**`pyforge-herald-live-test@pyforge-herald`**

| Test | Subprocess CPU-s |
|---|---|
| `tests/meta/test_one_generator.py::test_42_2_with_the_exports_present_the_mounts_their_redirect_and_their_sections_appear` | 13.4 |
| `tests/meta/test_build_cache.py::test_a_real_build_is_built_once_and_copied` | 12.3 |
| `tests/meta/test_one_generator.py::test_the_csp_decision_every_page_carries_one_policy` | 8.8 |
| `tests/meta/test_one_generator.py::test_43_5_two_builds_two_days_runs_and_commits_apart_differ_only_in_the_built_from_line` | 6.8 |
| `tests/meta/test_site_shell.py::test_53_1_pages_check_passes_and_names_a_page_without_the_header` | 4.8 |
| `tests/meta/test_one_generator.py::test_69_2_the_history_build_passes_pages_check_and_names_no_cdn` | 4.0 |
| `tests/meta/test_preflight_pages_lane.py::test_the_install_runs_before_herald_s_suite_in_one_slot_and_many` | 3.4 |
| `tests/meta/test_one_generator.py::test_109_3_the_marketplace_mounts_and_is_linked_only_with_its_flag` | 2.7 |
| `tests/meta/test_one_generator.py::test_ac7_the_artifact_holds_every_url_and_passes_pages_check` | 2.6 |
| `tests/meta/test_one_generator.py::test_51_1_the_build_refuses_a_typed_stat_naming_its_section_and_label[herald-dossier stat "Stories / epics done" in ` | 2.6 |
| `tests/meta/test_one_generator.py::test_43_5_the_build_refuses_a_section_without_a_date_and_an_unknown_check[drop-measured-dossier section "herald" has` | 2.6 |
| `tests/meta/test_one_generator.py::test_43_5_the_build_refuses_a_section_without_a_date_and_an_unknown_check[unknown-check-unknown check 'moons' in sec` | 2.4 |
| `tests/meta/test_one_generator.py::test_51_1_the_build_refuses_a_typed_stat_naming_its_section_and_label[hero-dossier stat "Stations" in the hero has n` | 2.3 |
| `tests/meta/test_dossier_golden.py::test_ac2_fourteen_block_sequence` | 1.8 |
| `tests/meta/test_site_shell.py::test_53_3_pages_check_names_a_mounted_kedro_viz_with_no_framed_page` | 1.7 |

| Command | Subprocess CPU-s | Starts |
|---|---|---|
| `node --experimental-strip-types --no-warnings` | 106.0 | 485 |
| `node ~/.cache/pyforge-preflight-tmp/herald-site-rtwbghny/repo/docs-site/node_modules/ast` | 48.0 | 6 |
| `node ~/.cache/pyforge-preflight-tmp/herald-site-91i4dfyu/repo/docs-site/node_modules/ast` | 39.7 | 5 |
| `node ~/.cache/pyforge-preflight-tmp/herald-site-o6lg4orz/repo/docs-site/node_modules/ast` | 38.9 | 5 |
| `node ~/.cache/pyforge-preflight-tmp/herald-site-40r9iakt/repo/docs-site/node_modules/ast` | 30.5 | 3 |
| `node --experimental-strip-types -e` | 3.7 | 29 |
| `bash --noprofile --norc` | 3.2 | 48 |
| `python3.14 docs-site/scripts/verify_claims.py --emit` | 2.1 | 17 |
| `git -c core.fsmonitor=false` | 1.1 | 85 |
| `node src/shared/packages/pyforge-herald/src/pyforge/herald/node/pptx_native.mjs ~/.cache` | 1.0 | 6 |
| `python3.14 scripts/deck_currency.py --root` | 0.8 | 3 |
| `python -m pytest -q` | 0.4 | 1 |
| `node --experimental-strip-types --input-type=module` | 0.3 | 2 |
| `git --no-optional-locks -c` | 0.3 | 46 |
| `git diff --name-only` | 0.2 | 49 |

**`pyforge-steward-live-test@pyforge-steward`**

| Test | Subprocess CPU-s |
|---|---|
| `tests/meta/test_station_tests_trigger_map.py::test_every_read_and_declared_glob_fires_its_job` | 63.5 |
| `tests/unit/test_preflight_selection.py::test_unreadable_changes_output_runs_its_workflow_s_lanes` | 3.3 |
| `tests/meta/test_flag_provider_leak_order.py::test_the_scope_flag_reads_true_in_dev_after_the_paused_lane_tests` | 3.1 |
| `tests/meta/test_station_tests_trigger_map.py::test_no_trigger_the_workflow_had_before_is_lost` | 2.9 |
| `tests/unit/test_platform_ci_local_killed_holder.py::test_platform_ci_local_reclaims_a_postgres_left_by_an_older_preflight_scratch` | 1.4 |
| `tests/unit/test_platform_ci_local_concurrency.py::test_two_overlapping_runs_with_lock_both_pass` | 1.4 |
| `tests/unit/test_platform_ci_local_killed_holder.py::test_never_signals_reused_pid` | 1.3 |
| `tests/unit/test_platform_ci_local_concurrency.py::test_one_run_fails_other_passes_under_lock` | 1.3 |
| `tests/unit/test_ci_status.py::test_ac6_consumers_read_master_fixture` | 1.3 |
| `tests/unit/test_platform_ci_local_killed_holder.py::test_normal_run_cleans_up` | 1.2 |
| `tests/meta/test_station_tests_trigger_map.py::test_every_django_package_fires_steward_and_its_own_station` | 1.2 |
| `tests/unit/test_platform_ci_local_killed_holder.py::test_killed_run_never_blocks_next[pg_sigterm]` | 1.2 |
| `tests/unit/test_preflight_suite_reduction.py::test_reduced_and_gate_collections_partition_task[pytest {tests} -q]` | 1.2 |
| `tests/unit/test_platform_ci_local_killed_holder.py::test_killed_run_never_blocks_next[shell_sigkill]` | 1.2 |
| `tests/unit/test_platform_ci_local_killed_holder.py::test_killed_run_never_blocks_next[pg_sigkill]` | 1.2 |

| Command | Subprocess CPU-s | Starts |
|---|---|---|
| `bash -e -c` | 69.0 | 632 |
| `bash scripts/platform-ci-local.sh --test` | 19.9 | 39 |
| `bash --noprofile --norc` | 12.7 | 226 |
| `git -c commit.gpgsign=false` | 4.9 | 868 |
| `python -m pytest -p` | 3.1 | 1 |
| `git -c user.name=t` | 1.9 | 656 |
| `git status --porcelain` | 1.4 | 198 |
| `python3.14 scripts/pages_changes.py --repo` | 1.3 | 26 |
| `pixi run --frozen` | 1.3 | 3 |
| `bash -lc pytest --collect-only -q ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytes` | 1.2 | 4 |
| `fake-bmad-method install --action` | 0.9 | 38 |
| `bash -lc pytest --collect-only -q src/shared/packages/pyforge-alphatest/tests/unit src/shared/packag` | 0.9 | 3 |
| `git diff --name-only` | 0.8 | 294 |
| `git commit -m` | 0.7 | 87 |
| `git rev-parse --verify` | 0.7 | 322 |

**`pyforge-doctor-scripts-test@pyforge-ci`**

| Test | Subprocess CPU-s |
|---|---|
| `tests/scripts/test_detectors_jobs.py::test_jobs_one_matches_parallel_repo_scope` | 13.6 |
| `tests/scripts/test_pre_shell_hook.py::test_157_4_push_to_main_forms_denied_with_its_reason` | 6.5 |
| `tests/scripts/test_pre_shell_hook.py::test_157_4_pushes_that_write_nothing_or_another_branch_stay_allowed` | 6.2 |
| `tests/scripts/test_pre_shell_hook.py::test_157_3_skips_pre_push_hook_denied_with_its_reason` | 3.7 |
| `tests/scripts/test_pre_shell_hook.py::test_157_4_negated_dry_run_and_matching_default_pushes_denied_with_its_reason` | 3.6 |
| `tests/scripts/test_pre_shell_hook.py::test_157_3_review_included_config_moved_home_attr_source_and_exports_are_denied` | 3.2 |
| `tests/scripts/test_pre_shell_hook.py::test_157_4_review_option_values_repo_abbreviations_and_heads_spellings_are_read_as_git_reads_them` | 2.8 |
| `tests/scripts/test_pre_shell_hook.py::test_157_3_sanctioned_receipt_and_push_forms_stay_allowed` | 2.5 |
| `tests/scripts/test_pre_shell_hook.py::test_157_3_review_runner_prefixed_or_glued_skips_of_the_pre_push_hook_are_denied` | 2.3 |
| `tests/scripts/test_pre_shell_hook.py::test_157_3_review_look_alikes_of_the_skips_stay_allowed` | 2.3 |
| `tests/scripts/test_pre_shell_hook.py::test_157_3_receipt_hand_post_denied_with_its_reason` | 2.1 |
| `tests/scripts/test_pre_shell_hook.py::test_157_4_review_eval_function_and_conda_run_routes_are_denied` | 1.8 |
| `tests/scripts/test_mason_cfe_surface_check.py::test_cli_against_live_repo_exits_zero` | 1.7 |
| `tests/scripts/test_pre_shell_hook.py::test_158_1_submission_tool_denied_in_every_spelling_and_envelope_with_its_reason` | 1.7 |
| `tests/scripts/test_mason_cfe_surface_check.py::test_live_repo_today_is_clean` | 1.5 |

| Command | Subprocess CPU-s | Starts |
|---|---|---|
| `python .claude/hooks/pre-shell.py` | 53.1 | 717 |
| `python scripts/detectors.py --scope` | 13.6 | 2 |
| `git commit -q` | 6.1 | 816 |
| `git init -q` | 3.9 | 892 |
| `git add -A` | 3.2 | 799 |
| `python scripts/mason_cfe_surface_check.py` | 1.7 | 1 |
| `git remote add` | 1.7 | 762 |
| `git config user.email` | 1.6 | 801 |
| `git config user.name` | 1.6 | 801 |
| `git rev-parse --show-toplevel` | 1.5 | 810 |
| `git symbolic-ref HEAD` | 1.4 | 698 |
| `python scripts/run_named_tests.py ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytes` | 1.3 | 6 |
| `git diff-tree --no-commit-id` | 1.1 | 139 |
| `git clone -q` | 1.0 | 105 |
| `git rev-parse --verify` | 0.9 | 495 |

**`pyforge-doctor-live-test@pyforge-doctor`**

| Test | Subprocess CPU-s |
|---|---|
| `tests/unit/test_live_sources_hygiene.py::test_live_repo_gather_reports_no_finding_naming_warden` | 15.8 |
| `tests/unit/test_live_sources_hygiene.py::test_live_repo_the_orphans_story_30_4_cited_stay_cited_by_their_records` | 15.1 |
| `tests/unit/test_live_sources_capability_effect_caller_reach.py::test_live_fleet_proves_capability_effect_no_caller_finding` | 10.8 |
| `tests/unit/test_check_speed_budget.py::test_doctor_check_completes_within_the_five_second_budget` | 1.7 |
| `tests/unit/test_live_sources_board_chain_layers_audit.py::test_root_agents_md_is_dated_by_the_git_index` | 1.3 |
| `tests/unit/test_check_speed_budget.py::test_wall_and_cpu_counts_a_waited_child_process` | 0.3 |
| `tests/unit/test_sources_burn_down_audit_detectors_row.py::test_row_detectors_ci_runs_burn_down_audit_as_its_own_row` | 0.3 |
| `tests/unit/test_live_checks_env_hygiene.py::test_discovery_walk_reaches_this_packages_own_source` | 0.2 |
| `tests/unit/test_live_sources_board_chain_layers_audit.py::test_batch_audit_equals_each_project_alone_and_scans_the_fleet_once` | 0.1 |
| `tests/unit/test_live_sources_one_chain_fr_arrows.py::test_a_key_the_script_forced_is_admitted_and_an_owners_row_is_not` | 0.1 |
| `tests/meta/test_skf_domain_skill.py::test_compiled_skill_is_agentskills_compliant_with_provenance` | 0.1 |
| `tests/meta/test_skf_domain_skill.py::test_context_files_not_hand_edited` | 0.0 |
| `tests/unit/test_live_sources_board_chain_layers_audit.py::test_full_applicable_layers_reports_ok` | 0.0 |
| `tests/unit/test_fleet_scan_currency_feeds.py::test_memlog_contract_date_uses_blame_when_trailing_bookkeeping` | 0.0 |
| `tests/unit/test_live_sources_chain_spec_surface.py::test_stamp_script_tracked_files_reads_non_ascii_paths_literally` | 0.0 |

| Command | Subprocess CPU-s | Starts |
|---|---|---|
| `git --no-pager -c` | 43.0 | 134 |
| `git log --format=%x00%ad` | 1.5 | 111 |
| `deptry --version` | 0.4 | 6 |
| `python3.14 -c import time start = time.process_time() while time.process_time() - start < 0.3:     p` | 0.3 | 1 |
| `osv-scanner --version` | 0.2 | 6 |
| `python3.14 -c  import json import sys from pathlib import Path  sys.path.insert(0, str(Path("scripts` | 0.2 | 1 |
| `python3.14 .claude/skills/shared/scripts/skf-validate-frontmatter.py .claude/skills/pyforge-doctor/0` | 0.0 | 1 |
| `git ls-files` | 0.0 | 4 |
| `git diff --name-only` | 0.0 | 3 |
| `git commit -q` | 0.0 | 3 |
| `git rev-parse HEAD` | 0.0 | 12 |
| `python3.14 .claude/skills/shared/scripts/skf-rebuild-managed-sections.py CLAUDE.md` | 0.0 | 1 |
| `python3.14 .claude/skills/shared/scripts/skf-validate-output.py .claude/skills/pyforge-doctor/0.1.8/` | 0.0 | 1 |
| `python3.14 .claude/skills/shared/scripts/skf-rebuild-managed-sections.py AGENTS.md` | 0.0 | 1 |
| `git init -q` | 0.0 | 3 |

**`pyforge-atlas-live-test@pyforge-atlas`**

| Test | Subprocess CPU-s |
|---|---|
| `tests/packaging/test_ot_handoffs.py::test_create_issues_flag_is_wired_into_argparse` | 2.1 |
| `tests/packaging/test_ot_handoffs.py::test_dead_flags_removed_from_argparse` | 2.0 |
| `tests/packaging/test_ot_handoffs.py::test_identity_canvas_help_names_the_real_setting` | 2.0 |
| `tests/unit/test_vizro_static_boards.py::test_flag_off_never_imports_the_dashboard_or_vizro` | 1.2 |
| `tests/unit/datasets/test_dependency_history.py::test_a_run_killed_before_its_state_write_never_skips_later` | 0.5 |
| `tests/unit/datasets/test_dependency_history.py::test_a_default_branch_switch_is_followed` | 0.4 |
| `tests/unit/datasets/test_dependency_history.py::test_a_changed_origin_is_followed_fork_to_canonical` | 0.4 |
| `tests/unit/datasets/test_dependency_history.py::test_a_partial_partition_is_never_served_for_an_older_head` | 0.4 |
| `tests/unit/datasets/test_dependency_history.py::test_amended_upstream_is_followed_not_stale` | 0.4 |
| `tests/unit/datasets/test_dependency_history.py::test_ac4_unchanged_head_not_rewalked` | 0.4 |
| `tests/unit/datasets/test_dependency_history.py::test_partial_clone_inside_an_enclosing_checkout_never_touches_it` | 0.4 |
| `tests/unit/datasets/test_dependency_history.py::test_repo_locating_git_variables_are_not_inherited` | 0.4 |
| `tests/unit/datasets/test_dependency_history.py::test_a_remote_head_naming_no_branch_keeps_the_last_good_history` | 0.4 |
| `tests/unit/datasets/test_dependency_history.py::test_repos_dropped_from_the_list_are_pruned` | 0.3 |
| `tests/unit/datasets/test_dependency_history.py::test_ac2_scanned_repo_untouched_and_no_database_left` | 0.3 |

| Command | Subprocess CPU-s | Starts |
|---|---|---|
| `python3.14 scripts/conda-forge-packaging-inventory-operations_ot_identity.py --help` | 6.2 | 3 |
| `git status --short` | 2.3 | 9 |
| `git commit -q` | 1.7 | 244 |
| `python3.14 -c import sys sys.path.insert(0, '~/UserLocal/Projects/Github/rxm7706/local-r` | 1.2 | 1 |
| `git pkgs --version` | 1.0 | 40 |
| `git clone --quiet` | 0.8 | 64 |
| `git add pyproject.toml` | 0.5 | 184 |
| `git -C ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-1904/popen-gw0/test_a_run` | 0.3 | 35 |
| `git -C ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-1904/popen-gw1/test_parti` | 0.3 | 28 |
| `git clone -q` | 0.3 | 25 |
| `git -C ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-1904/popen-gw0/test_a_par` | 0.3 | 33 |
| `git -C ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-1904/popen-gw1/test_ac4_u` | 0.2 | 30 |
| `git -C ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-1904/popen-gw3/test_a_def` | 0.2 | 21 |
| `git -C ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-1904/popen-gw2/test_a_clo` | 0.2 | 36 |
| `git -C ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-1904/popen-gw1/test_a_cha` | 0.2 | 24 |

**`scripts-lib-test@pyforge-guild`**

| Test | Subprocess CPU-s |
|---|---|
| `tests/scripts/test_detectors_blocking_steps.py::test_detectors_blocking_hunk_survival_step_reds_the_burn_down_range` | 15.0 |
| `tests/scripts/test_detectors_blocking_steps.py::test_detectors_blocking_step_is_green_on_this_branch[deferred-work]` | 7.0 |
| `tests/scripts/test_detectors_blocking_steps.py::test_detectors_blocking_hunk_survival_step_reds_the_pilot_repeated_line_probes` | 2.3 |
| `tests/scripts/test_detectors_blocking_steps.py::test_detectors_blocking_step_is_green_on_this_branch[burn-down-audit]` | 1.6 |
| `tests/scripts/test_detectors_blocking_steps.py::test_detectors_blocking_hunk_survival_step_reds_the_pilot_citation_probes` | 1.1 |
| `tests/scripts/test_deck_facts.py::test_collected_scan_is_reversed_so_a_later_summary_wins` | 0.7 |
| `tests/scripts/test_deck_facts.py::test_collected_regex_matches_real_deselected_summary` | 0.7 |
| `tests/scripts/test_deck_facts.py::test_collected_regex_matches_real_pytest_summary` | 0.7 |
| `tests/scripts/test_bmad_estate_check.py::test_committed_catalog_matches_its_sources` | 0.4 |
| `tests/scripts/test_detectors_blocking_steps.py::test_detectors_blocking_step_is_green_on_this_branch[hunk-survival]` | 0.4 |
| `tests/scripts/test_docs_bmad_estate.py::test_the_committed_catalog_is_current_in_this_checkout` | 0.3 |
| `tests/scripts/test_bmad_estate_check.py::test_missing_sources_are_could_not_run_never_green` | 0.3 |
| `tests/scripts/test_worktree_sweep.py::test_remote_execute_keeps_a_dated_branch_whose_twin_name_the_grammar_refuses` | 0.3 |
| `tests/scripts/test_worktree_sweep.py::test_a_real_refused_delete_reaches_both_paths_as_a_confirmed_refusal` | 0.3 |
| `tests/scripts/test_sbom_laptop_gate.py::test_planted_missing_dependency_exits_nonzero_and_names_gap` | 0.3 |

| Command | Subprocess CPU-s | Starts |
|---|---|---|
| `python scripts/flag_inventory.py --out-dir` | 20.8 | 2 |
| `python -m pyforge.doctor.sources hunk-survival` | 18.1 | 8 |
| `python -m pyforge.doctor.sources deferred-work` | 7.2 | 2 |
| `python -m pytest --collect-only` | 2.2 | 3 |
| `python -m pyforge.doctor.sources burn-down-audit` | 1.7 | 2 |
| `python scripts/ci_surface_gates.py --check` | 1.6 | 12 |
| `python -B -c` | 0.8 | 20 |
| `git init -q` | 0.7 | 161 |
| `git -C ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-1907/popen-gw0/test_pre_p` | 0.6 | 86 |
| `git --no-optional-locks status` | 0.6 | 53 |
| `git clone -q` | 0.6 | 61 |
| `bash hook.sh` | 0.6 | 16 |
| `git commit -q` | 0.5 | 77 |
| `git -C ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-1907/popen-gw1/test_remot` | 0.5 | 69 |
| `git -C ~/.cache/pyforge-preflight-tmp/pytest-of-rxm7706/pytest-1907/popen-gw0/test_remot` | 0.4 | 56 |

### Acceptance criteria

- AC1: partly met. The record is complete: every controller and worker of each lane's recorded run has a record file
  in the run's scratch. Each of the 21,663 subprocesses in it has its argv, its test or phase, its start and reap
  times, and its CPU with its reaped descendants. None is CPU unknown. The unrecorded children are named above.
  - This spec reports those subprocesses aggregated by category, test and command, with CPU and summed wall time. It
    does not list each one, as the Then clause's "every subprocess" could be read to ask; the per-subprocess record
    stays in scratch, as the Approach requires.
- AC2: met (the tables above).
- AC3: met. Each recorded run's unit CPU is split into the test processes, the subprocesses (nested test runs shown on
  their own) and the unattributed rest, with the recorder's overhead over the mean of the two unrecorded runs. The
  xdist worker starts are listed as harness.
- AC4: met. `node` (14.8%), `python` (8.2%), `git` (7.0%) and `shell` (6.7%) are named as candidates. `shell` rests on
  one test, as stated above.

## Criteria from v6 epics.md (Story 117.55)

As the operator choosing the next preflight cut,
I want every subprocess the six heaviest lanes' tests start recorded with its command, its CPU and the test that started it,
So that a cut is minted only for a kind of subprocess whose cost is known.

**Type:** spike • **Effort:** M • **Deps:** 117.50 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 / FR-49 (measured, no text change); no AD moves
**Flag:** none (`type: spike`; no product code ships)
**Surface:** the story spec's own report; the recorder and the scripts live in the run's scratch, never in a tracked file
**Spec:** `planning-artifacts/specs/spec-117-55-the-subprocesses-the-heaviest-preflight-lanes-tests-start-are-profiled.md`
**Given** lane reuse (117.49) and test-level reuse (117.50) both stopped at their measurement; 68.9% of the measured lanes' recorded test time is in tests that start a process, connect or read past the tree; and six lanes (`pyforge-herald-live-test`, `pyforge-steward-live-test`, `pyforge-doctor-scripts-test`, `pyforge-doctor-live-test`, `pyforge-atlas-live-test`, `scripts-lib-test`) hold 63.8% of 117.50's follow-up lane work (the station Dream's entry of 2026-12-05; operator ruling "mint the profiling spike")
**When** each of the six runs twice without and once with a recorder from the run's scratch, loaded through a `.pth` file (deleted afterwards) and `PYTEST_ADDOPTS`, that notes for every subprocess a test process starts its argv, its test or phase, its wall time and its CPU with every descendant it reaped (a global `os.waitpid` wrapper calling `os.wait4`, and `RUSAGE_CHILDREN` around `os.system`), plus each test process's own CPU
**Then** the story spec reports, per lane and per spawner category (`pixi`, `python` by module or script, `git`, `node`, `docker`, shell, other), the subprocesses' CPU, counts and shares, nested test runs and unknown-CPU children on their own lines, the fifteen tests and commands that use the most, and how each lane's recorded CPU splits into test processes, subprocesses and the unattributed rest
**And** it states each top-level category's ceiling over the six lanes as a share of 117.50's follow-up lane work (46,259.2 CPU-seconds), nested test runs excluded, and names every category at 5% or more as a candidate for a cut story, which the operator mints; no tracked file changes but the story spec and marshal's own bookkeeping (team memory, the steward memlog, the deferred-work ledger, the spec-surface baseline)
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8716, the archived Story 117.55's `**FR/AD:**` field: spec-pyforge-steward CAP-175 / FR-49 (measured, no text change); no AD moves
