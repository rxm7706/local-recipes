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
- 68.9% of the measured lanes' recorded test time is in tests that start a process, connect, or read past the tree.
  In most heavy lanes, process starts are the larger part: 64% to 93% of test time.
- 23.6% of the follow-up lane work is outside any test.
- Six lanes hold 29,527.0 of the 46,259.2 CPU-seconds of follow-up lane work over 117.50's twenty pairs (63.8%):

| Lane | Weight at 117.50's `R` (CPU-s) | Follow-up work over the twenty pairs (CPU-s) |
|---|---|---|
| `pyforge-herald-live-test@pyforge-herald` | 492.8 | 8,378.2 |
| `pyforge-steward-live-test@pyforge-steward` | 438.9 | 7,900.2 |
| `pyforge-doctor-scripts-test@pyforge-ci` | 180.7 | 3,613.1 |
| `pyforge-doctor-live-test@pyforge-doctor` | 190.1 | 3,421.0 |
| `pyforge-atlas-live-test@pyforge-atlas` | 203.0 | 3,248.4 |
| `scripts-lib-test@pyforge-guild` | 148.3 | 2,966.1 |

No record says which subprocesses those tests start, or what each costs. A cut is not minted until it does (the
operator's ruling of 2026-12-05, "mint the profiling spike"; the station Dream's entry of that date).

**Approach:** measure only. Write the record's commit as `R`, the full SHA of `origin/main` when the spike starts; the
report names it.
- **Two runs of each lane at `R`**, one lane at a time, each as
  `pixi run --frozen --skip-deps -e <environment> <task>` in its own `systemd-run --user --wait -p CPUAccounting=yes`
  unit, with `PYTEST_XDIST_AUTO_NUM_WORKERS=4` and `TMPDIR` on disk:
  - one without the recorder, for the lane's CPU;
  - one with it, for the subprocesses.
- **The recorder:** a pytest plugin in the run's scratch, loaded as `PYTEST_ADDOPTS="-p <module>"` through a `.pth`
  file in each lane environment's site-packages (lane tasks set their own `PYTHONPATH`). It records in every xdist
  worker, each worker writing its own file, and records nothing in a pytest that a test itself starts. For each
  subprocess a test process starts, it notes:
  - its argv (the first eight words; a path under the checkout written relative to it);
  - the test node id it ran under, or the phase outside any test (collection, a fixture wider than one function, a
    plugin hook);
  - its wall time;
  - its CPU seconds with every descendant it reaped, from its resource usage when Python reaps it (for example
    `os.wait4` in place of `os.waitpid`).

  A subprocess Python never reaps (left running, or killed by a timeout) is listed with its wall time and no CPU.
- **Categories,** by the argv: `pixi`; `python`, with a subcategory for `-m <module>`, a script path, or `-c`; `git`;
  `node`, `npm` and `npx`; `docker`; a shell (`bash`, `sh`), named with the command it ran; everything else as
  `other`.
- **Per lane, the report states:**
  - the lane's CPU in each run;
  - the subprocesses' CPU in total, inside tests and outside them, and as a share of the lane's recorded CPU;
  - each category's CPU, count and share;
  - the fifteen tests and the fifteen commands that use the most subprocess CPU.
- **The ceiling, per category:** the follow-up lane work its subprocesses hold. That is the category's share of each
  lane's recorded CPU times the lane's follow-up work in the table above, summed over the six lanes, as a share of
  46,259.2.
  - This bounds what removing that category's subprocess cost entirely could save; it is not a projection of a fix.
  - A category whose ceiling reaches 5% of the follow-up lane work is named as a candidate for a cut story.
  - Minting one is the operator's call.
- **Scratch only.** The recorder, the scripts and every file they write live in the run's scratch. No tracked file
  changes except this story spec. A scratch git clone, if one is made, lives outside the worktree, where the
  detectors do not scan it.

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
- Report per lane and per category, with the method, `R` and both runs' CPU, here.
- State how much of each lane's recorded CPU the record accounts for: the subprocesses' CPU plus the test processes'
  own CPU, against the unit's CPU.

**Never:**
- Never commit the recorder, a plugin, a `conftest.py`, a script, a task or a budget change.
- Never propose a cut whose category ceiling the report does not state.

## Acceptance Criteria

**Given** the six lanes above, at a named `origin/main` commit `R`
**When** each runs once without and once with the recorder
**Then** this spec reports every subprocess their tests start, by category, test and command, with its CPU
**And** it states each category's ceiling as a share of 117.50's follow-up lane work

- **AC1: the record.** Every worker of each of the six lanes has a record file. Each subprocess has its argv, its test
  or phase, its wall time and its CPU with its reaped descendants, or is listed as unreaped. A lane the run could not
  record is named with the reason.
- **AC2: the breakdown.** Per lane: the CPU of both runs; the subprocesses' CPU in total, inside and outside tests,
  and per category, with counts and shares; the fifteen tests and fifteen commands with the most subprocess CPU.
- **AC3: the accounting.** Per lane, the share of the recorded unit's CPU that the subprocesses and the test
  processes together account for, and the recorder's overhead over the unrecorded run.
- **AC4: the ceilings.** Each category's ceiling over the six lanes, as a share of 46,259.2 CPU-seconds, with every
  category at 5% or more named as a candidate.

## Verification

- `test -z "$(git diff --name-only origin/main...HEAD | grep -v -e '^_bmad-output/' -e '^\.claude/memory/')"`

</intent-contract>
