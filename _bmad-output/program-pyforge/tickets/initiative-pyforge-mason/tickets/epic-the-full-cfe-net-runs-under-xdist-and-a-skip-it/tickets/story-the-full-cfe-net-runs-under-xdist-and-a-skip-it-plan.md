---
title: '51.1: The full CFE net runs under xdist, and a skip it does not expect fails it'
type: chore
ticket: 1
created: '2026-12-04'
status: done
story: 51-1-the-full-cfe-net-runs-under-xdist-and-a-skip-it-does-not-expect-fails-it
spec: spec-pyforge-mason
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'pixi.toml'
  - '.github/workflows/cfe-regression-net.yml'
  - '.claude/skills/conda-forge-expert/tests/_skip_guard.py'
  - '.claude/skills/conda-forge-expert/tests/conftest.py'
  - '.claude/skills/conda-forge-expert/tests/meta/test_skip_guard.py'
  - '.claude/skills/conda-forge-expert/scripts/conda_forge_atlas.py'
  - '.claude/skills/conda-forge-expert/tests/unit/test_conda_forge_atlas_build.py'
  - '.claude/skills/conda-forge-expert/CHANGELOG.md'
  - '.claude/skills/conda-forge-expert/SKILL.md'
  - '.claude/skills/conda-forge-expert/MANIFEST.yaml'
  - '.claude/skills/conda-forge-expert/config/skill-config.yaml'
  - 'docs/how-to/pixi-tasks.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/archive-v6/epics.md
  - docs/dreams/pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** the full CFE net, `test-ci`, is one pytest process. Steward Epic 159 moved it into `cfe` and removed the disk step, so the `cfe-regression-net` job fell from 594 s (run 47082094341) to 140 to 165 s, but 97 to 129 s of that is the serial suite. The move also showed a gap: when an environment loses a tool, the tests that need it skip, and a skip does not fail the job.

**Approach:** pass `-n auto --dist loadgroup` in the `test-ci` task (the `cfe` environment already has `pytest-xdist`), and set `CFE_NET_SKIP_GUARD=1` in the task's environment. A small pytest plugin, `tests/_skip_guard.py`, loaded from the suite's conftest, reads every skip report on the controlling process (xdist forwards test and collection skips there) and, under that variable, fails the session when a skip's reason matches none of the net's expected reasons: the absent `cf_atlas.db`, a script without `--help`, the absent dashboard page, and a worktree with no `.git/info/exclude`.

Ledger key: `51-1-the-full-cfe-net-runs-under-xdist-and-a-skip-it-does-not-expect-fails-it`.

### Living CAP citations

- spec-pyforge-steward:STEWRD-CAP-175 (every pytest lane goes under xdist where its tests allow; realized here, no text change in this station's Spec).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read every verdict from its exit code, never through a pipe.
- Measure before and after with the same command on the same machine.
- Write the guard's test first and run it red before the guard exists.
- Invoke the `conda-forge-expert` skill before the edit and close with its retro and a CHANGELOG entry.

**Never:**
- Never delete, skip or re-mark a test to gain time.
- Never widen the expected-skip list to hide a tool the net needs.
- Never move the PR lane (`test-ci-meta`) or the net's triggers.

## Acceptance Criteria

**Given** the net as one process
**When** the task runs it under xdist with the skip guard on
**Then** it passes with the same passed and skipped counts
**And** an unexpected skip fails the run, serial and under xdist

- **AC1 — The net passes with the counts it had, under xdist.** Expected: exit 0, `9689 passed, 30 skipped` in a worktree (29 skipped in CI, which has `.git/info/exclude`) plus the tests this story adds.

  ```bash
  pixi run --frozen -e cfe test-ci
  ```

- **AC2 — The guard's test passes.** Expected: exit 0.

  ```bash
  pixi run --frozen -e cfe pytest .claude/skills/conda-forge-expert/tests/meta/test_skip_guard.py -q
  ```

- **AC3 — The job meets the budget.** Expected: the `cfe-regression-net` job, dispatched on the branch, concludes `success` in under 119 s.

</intent-contract>

## Spec Change Log (2026-12-04)

Added to the surface during implementation: `scripts/conda_forge_atlas.py` and `tests/unit/test_conda_forge_atlas_build.py`. Two test files wrote the real `.claude/data/conda-forge-expert/cf_atlas.db` and `cf_atlas_meta.json`, because `open_db(path=DB_PATH)` bound its default at import and the build tests left `META_PATH` alone. Under xdist that is one database file shared by workers. `open_db()` now reads `DB_PATH` when called; `test_build_writes_only_the_patched_paths` fails without the fix.

## Evidence (2026-12-04)

Main `e82256c05f`, a 16-thread machine, the `cfe` environment: serial 153.7 s, `-n 4 --dist loadgroup` 54.7 s, `-n auto --dist loadgroup` 35.8 s, each `9689 passed, 30 skipped, 1 xpassed`. The slowest tests serially: `test_all_recipe_yaml_parse` 15.0 s, `test_30_requests_at_3rps_takes_at_least_10s` 6.7 s, `test_hard_timeout_raises_when_runner_blocks` 5.5 s; none sets the wall under xdist. CI's 29 skips (run 47227835580): 13 and 11 for the absent `cf_atlas.db`, 4 scripts without `--help`, 1 absent dashboard page.

## CI run and worker count (2026-12-04)

The first branch dispatch (run 47406463950, head 27d3298921) passed with `9701 passed, 29 skipped` but took 136 s against AC3's 119 s, with a 93 s suite. The runner has 4 vCPU, but `-n auto` started two workers, because with psutil installed it counts physical cores; the local `-n auto` evidence above is likewise eight workers, not sixteen. On two cores and their hyperthread siblings (CPUs 0-3, taskset), the suite took 97 s on two workers and 75 s on four. On one physical core, three or four workers gained nothing. The workflow step therefore sets `PYTEST_XDIST_AUTO_NUM_WORKERS=4` (the estate convention: tasks keep `-n auto` and the caller sizes it, as the preflight does per lane). The `run:` line and the task are unchanged. `.github/workflows/cfe-regression-net.yml` joins the surface for this one env key.

## AC3 result (2026-12-04)

Met. Run 47409776619 (head 894d7ba91c, `workflow_dispatch` on the branch) logged `created: 4/4 workers`. Its suite gave `9701 passed, 29 skipped, 1 xpassed` in 52.07 s, and the `cfe-regression-net` job took 100 s: checkout 17 s, setup-pixi 22 s, suite 54 s. That is 83% under the 594 s of run 47082094341. Steward Story 160.1 then moved `PYTEST_XDIST_AUTO_NUM_WORKERS` from this job's step to the workflow level, with the same value; the next push to `main` runs the net with that placement.

AC1 (`pixi run --frozen -e cfe test-ci`) exits 0 in the worktree, and AC2 (the guard's test file) exits 0.

## Review round (2026-12-04)

An independent review at 28dfc3f00e found no blocking or should-fix defect and six nits. Four are fixed: the guard records skips from its own report hooks (it no longer needs the terminal reporter, and an xfail never counts); the local atlas skip "cf_atlas.db has no dependency edges" is expected; the guard tests add a fixture-setup skip, a run without the terminal reporter, and a quiet xdist run (xfail, xpass, an expected skipif, a deselected skip); and the atlas build test checks the real atlas files are untouched, in place of an assert that could not fail. Two are recorded as limits in the guard docstring: the summary line still counts passes when the guard fires, and a test that returns early or calls `pytest.xfail` is not a skip. The reviewer also confirmed the task turns the guard on (a probe through `pixi run -e cfe test-ci` exited 1), a four-worker full run green with the data directory untouched, and the PR lane green in pyforge-guild.

## Criteria from v6 epics.md (Story 51.1)

As the operator waiting on the `cfe-regression-net` job,
I want `test-ci` to run under xdist and to fail on a skip the net does not expect,
So that the job answers in under two minutes, and a tool a slimmer environment drops cannot hide as a skip.

**Type:** chore • **Effort:** S • **Deps:** steward 159.4, mason 48.1 • **FR/AD:** spec-pyforge-steward:STEWRD-CAP-175 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `pixi.toml` (the `test-ci` task), `.github/workflows/cfe-regression-net.yml` (comments, the worker count), `.claude/skills/conda-forge-expert/tests/_skip_guard.py` (new), `.claude/skills/conda-forge-expert/tests/conftest.py`, `.claude/skills/conda-forge-expert/tests/meta/test_skip_guard.py` (new), `.claude/skills/conda-forge-expert/scripts/conda_forge_atlas.py`, `.claude/skills/conda-forge-expert/tests/unit/test_conda_forge_atlas_build.py`, `.claude/skills/conda-forge-expert/CHANGELOG.md`, `.claude/skills/conda-forge-expert/SKILL.md`, `.claude/skills/conda-forge-expert/MANIFEST.yaml`, `.claude/skills/conda-forge-expert/config/skill-config.yaml`, `docs/how-to/pixi-tasks.md` (regenerated)
**Spec:** `planning-artifacts/specs/spec-51-1-the-full-cfe-net-runs-under-xdist-and-a-skip-it-does-not-expect-fails-it.md`
**Given** main `e82256c05f`, where `pixi run -e cfe test-ci` is one process: 154 s on a 16-thread machine for `9689 passed, 30 skipped`, and 125 s of the 165 s job in run 47227835580
**When** the task passes `-n auto --dist loadgroup` and sets `CFE_NET_SKIP_GUARD=1`, the workflow sizes `-n auto` to the runner's vCPUs, and the suite's conftest fails the session on a skip whose reason is not on the net's expected list
**Then** the suite passes with the same passed and skipped counts, under 60 s with `-n 4`, and the `cfe-regression-net` job dispatched on the branch takes under 119 s (80% under the 594 s of run 47082094341)
**And** a test holds that an unexpected skip fails a run, serial and under xdist, and that an expected one does not
**Status:** done
