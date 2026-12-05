---
title: "117.55: The subprocesses the heaviest preflight lanes' tests start are profiled"
type: 'spike'
created: '2026-12-05'
status: 'backlog'
story: 117-55-the-subprocesses-the-heaviest-preflight-lanes-tests-start-are-profiled
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: true
surface: ["_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-55-the-subprocesses-the-heaviest-preflight-lanes-tests-start-are-profiled.md"]
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-50-the-seven-heaviest-preflight-lanes-are-measured-for-test-level-reuse.md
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

- spec-pyforge-steward CAP-175 / FR-49 (measured, no text change).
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

- `test -z "$(git diff --name-only origin/main...HEAD | grep -v -e '^_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-117-55-' -e '^\.claude/memory/' -e '^_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/\.memlog\.md$' -e '^_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger\.md$' -e '^scripts/\.spec-surface-baseline\.json$')"`
  (the list in the Approach's "Tracked files")

</intent-contract>
