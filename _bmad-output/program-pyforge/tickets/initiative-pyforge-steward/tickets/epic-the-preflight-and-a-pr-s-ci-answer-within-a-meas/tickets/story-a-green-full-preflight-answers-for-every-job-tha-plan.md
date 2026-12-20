---
title: '117.48: A green full preflight answers for every job that runs only on main'
type: chore
ticket: 48
created: '2026-12-04'
status: done
story: 117-48-a-green-full-preflight-answers-for-every-job-that-runs-only-on-main
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py'
  - 'pixi.toml'
  - 'docs/governance/ci-surfaces.yaml'
  - 'docs/governance/ci-surfaces.schema.json'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_ci_twin_coverage.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_pull_request_exempt_surfaces.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_preflight_main_only.py'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-a-push-that-touches-the-platform-runs-platform-c/tickets/story-pr-preflight-runs-a-ci-job-s-registered-local-tw-plan.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** the full CFE net's `TestReadPixiConfig` failure sat on `main` through five pushes (fixed in PR #2471) while
every local preflight was green. Under ruling D1 the net's job (`cfe-regression-net.cfe-regression-net`) runs on the
push to `main` and never on a pull request. Its registry row named no local twin, `pr-preflight-lanes` ran
`test-ci-meta` and never `test-ci`, and the twin guard of Story 153.2 skipped every `trigger: main` row. So a green
preflight said nothing about a job that only `main` runs. Read from the workflows on 2026-12-04, ten jobs run on the
push to main and never on a pull request. Four of them had no `trigger: main` mark, because the mark is typed by hand:
`pages.deploy`, `kedro-viz-publish.changes`, `.publish` and `.vizro`.

**Approach:** keep D1, and close the gap locally.
- `preflight_ci.job_can_run` reads whether a job can run on a pull request or on the push to main from the workflow
  alone: its trigger, its `if:` in three values (with `vars.*`, `inputs.*` and `needs.*` unknown) and its `needs`.
  `main_only_jobs` is the set that can run on that push and never on a pull request.
- A twin whose row says `trigger: main` is judged as the push to main: the workflow's `on.push` paths, and the job's
  `if:` read with `github.event_name` `push` and `github.ref` `refs/heads/main`. A touched run keeps it on the same
  rule, since CI cannot arbitrate it before the merge.
- `test-ci` in `cfe` becomes the full net's twin and a lane of `pr-preflight-lanes`. `test-ci-meta` stays: it runs the
  meta tests in the Guild environment, with its own skips.
- The registry marks `trigger: main` on exactly the derived set. Each such row names a twin some lane runs, or a
  `local_twin_waived` reason (a container engine it needs, or something it publishes).

Ledger key: `117-48-a-green-full-preflight-answers-for-every-job-that-runs-only-on-main`.

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-159 (amended 2026-12-04: the twin rule reaches the jobs that run only on main).
- spec-pyforge-steward STEWRD-CAP-175 / FR-49 (ruling D1; realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Read which jobs run only on main from the workflow files, never from a list kept here.
- A lane is selected only where the push to main would run its job.

**Never:**
- Never change a workflow, trigger, path filter or `if:`.
- Never add a container build to the preflight.
- Never change the CFE suite or the `test-ci` task.
- Never drop `test-ci-meta`.

## Acceptance Criteria

**Given** a job that runs on the push to main and never on a pull request
**When** a diff would make that push run it
**Then** the preflight runs its local twin, in a full run and a touched run alike
**And** a job with no twin a lane runs names why in its registry row

- **AC1: the full net is a lane.** `pr-preflight-lanes` runs `{ task = "test-ci", environment = "cfe" }` beside
  `test-ci-meta` in the Guild.
- **AC2: it is selected as the push.** A CFE script or `pixi.lock` diff selects `test-ci`, with a reason naming the
  push to main, and a touched run keeps it. A docs-only diff selects it in neither. With the row's `trigger: main`
  removed the lane is never selected, because the job's `if:` is false on a pull request.
- **AC3: the marks follow the workflows.** The registry's `trigger: main` rows equal `main_only_jobs` over the live
  workflows. Dropping `pages.deploy`'s mark, or marking `cfe-meta`, fails by name.
- **AC4: each main-only job is answered for.** Each `trigger: main` row names a twin in `pr-preflight-lanes`' closure,
  or a `local_twin_waived` reason. A planted row with neither fails by name. Dropping `test-ci` from the lanes names
  the full net's row.
- **AC5: the lane runs as the preflight runs it.** `test-ci` passes under the lane's environment (its scratch
  `TMPDIR`, `--basetemp` and cache dir) with the skip guard on. Its skips are all expected reasons. Its time is recorded
  here.

## Verification

- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_main_only.py src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py src/shared/packages/pyforge-steward/tests/meta/test_ci_twin_coverage.py src/shared/packages/pyforge-steward/tests/meta/test_pull_request_exempt_surfaces.py -q`
- `pixi run --frozen -e pyforge-guild python scripts/ci_surface_gates.py --check`

</intent-contract>

## Red first (2026-12-04)

With the fix reverted on the tree (the main-only branch of `sites_for` emptied, the registry's new marks, waivers and
twin removed, and the `test-ci` lane dropped from `pr-preflight-lanes`), the new tests ran 13 failed and 11 passed.
With only the push judging reverted, the three selection tests of AC2 failed. Both trees were restored from copies,
and the tests pass on the fix.

## The ten jobs that run only on main

| Row | Twin | Answered by |
|---|---|---|
| `cfe-regression-net.cfe-regression-net` | `test-ci` | the `test-ci` lane in `cfe` |
| `station-tests.guild-container` | `pyforge-steward-guild-image-build` | waived: needs Docker or podman; the nightly canary builds it |
| `platform-ci.container` | `platform-ci-local --images --container` | waived: needs a container engine; the nightly canary builds it |
| `platform-ci.container-dbgpt` | `platform-ci-local --images` | waived: needs a container engine; the nightly canary builds it |
| `platform-ci.golden-path-promotion` | none | waived: builds images and uploads the promotion's candidate record |
| `platform-ci.golden-path-gate` | none | waived: publishes the promotion's record; builds and tests nothing |
| `pages.deploy` | none | waived: publishes the site; `pages-check` builds the same site |
| `kedro-viz-publish.changes` | none | waived: routes by the push's own `before` commit |
| `kedro-viz-publish.publish` | none | waived: uploads the kedro-viz export; atlas's suite tests its build |
| `kedro-viz-publish.vizro` | none | waived: builds the public atlas data from live sources, over an hour |

## The lane under the preflight's environment (2026-12-04, AC5)

`test-ci` ran once in `cfe` with the lane environment `pr-preflight` builds (`_lane_scratch_env`: a scratch `TMPDIR`,
`--basetemp` and `-o cache_dir` in `PYTEST_ADDOPTS`, its own `COVERAGE_FILE`, `PYTHONDONTWRITEBYTECODE` unset), with
`PYTEST_XDIST_AUTO_NUM_WORKERS=8` and `-rs` added to read the skips. Result: 9,700 passed, 30 skipped, 1 xpassed, exit
0, 28.2 s of wall on the 16-core laptop. The skip guard (`CFE_NET_SKIP_GUARD=1`, mason Story 51.1) found no unexpected
skip: every skip carries one of its expected reasons (24 `cf_atlas.db missing or empty`, 4 scripts without `--help`,
1 `docs/dashboard/index.html not present`, 1 `no .git/info/exclude in this checkout`). The `cfe` environment (2.0 GB)
installed from the pixi cache in 1.9 s; the preflight installs every lane's environment before any lane starts, so
the install is not part of the lane's time.

This worktree, made by `steward workspace start`, carries no `.claude/data/conda-forge-expert/`. A checkout that has
the atlas runs the 24 atlas tests instead of skipping them, as `test-ci` always has there.

The `pixi.toml` edit adds a lane to a task's `depends-on` and no dependency, so `steward estate reconcile` left
`environment.yaml` unchanged; it regenerated the pages that list `pixi.toml` and the unifying-strategy Dream's
environment matrix, stale against `pixi.lock` since Epic 159.

## Review round (2026-12-04)

An independent review of `4b058d9f01` found nothing blocking. It ran the touched modules (157 passed), ten nearby
preflight modules (259 passed), probed `main_only_jobs` over the live workflows (the ten marked rows exactly), and
checked every prose fact and waiver reason against its source. Its findings, and what was done:

- **Should-fix, fixed.** Main-only twins matched on the twin's first word and ignored the waiver, so a bare
  `platform-ci-local` lane would have been judged as the image builds' push. `main_only_twin_jobs` now leaves out a
  waived row, and the twin guard accepts a lane only for a bare-task twin: a twin with arguments
  (`platform-ci-local --images --container`) is one no lane passes. The Platform CI `if:` test runs on the real registry
  again, and a new test pins that only `test-ci` is a main-only twin.
- **Should-fix, fixed.** STEWRD-CAP-159's intent and the Constraints entry said the not-covered list "does not grow"; both
  now name the `local_twin_waived` rows. Six of the nine waived jobs were never covered by any lane before.
- **Should-fix, fixed.** STEWRD-CAP-175, this story's first memlog decision and two registry comments said the nightly canary
  runs the full net and the golden-path promotion. It builds the `cost: high` rows alone. STEWRD-CAP-175 is corrected and a
  second memlog decision supersedes the first one's parenthesis. Both SPEC.md renders are script-rendered with the
  operator's approval.
- **Nits, fixed.** `job_can_run` now models `pull_request.branches` and `branches-ignore`, `pull_request_target`, a push
  that ignores `main` or filters tags alone, and `failure()` (which needs a job that ran); fixture tests pin each. A
  job judged as the push whose `if:` reads `needs` outputs or that has a matrix is now unknown, so its lane runs,
  since those outputs are computed as a pull request's. Two stale comments are corrected. The trigger meta-test reads
  the workflows with its own oracle again, not with `job_can_run`.
- **Nit, noted.** `steward estate verify --full` asks which lanes a `pixi.toml` diff selects, so it now runs `test-ci`
  in `cfe` too, as `main` would. In a full preflight `test-ci` and `test-ci-meta` both run the skill's `tests/meta`
  at once in one tree; the review found no write to a fixed repository path there, and the full run below is the
  first with both lanes.

## Criteria from v6 epics.md (Story 117.48)

As the operator who merges on a green local preflight,
I want each CI job that runs only on the push to main to have a local twin the preflight runs, or a written reason it cannot,
So that a merge never meets a failure on main that no local run could have shown.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-159 (amended 2026-12-04: the twin rule reaches the jobs that run only on main) and STEWRD-CAP-175 / FR-49 (ruling D1, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py` (`main_only_jobs`, `job_can_run`, a `trigger: main` twin judged as the push to main, the touched rule), `preflight.py` (the touched cut reads it), `pixi.toml` (`pr-preflight-lanes` gains `{ task = "test-ci", environment = "cfe" }`; `environment.yaml` regenerates unchanged, a task-only edit), `docs/governance/ci-surfaces.yaml` (the full net's `local_twin: test-ci`; `trigger: main` on `pages.deploy` and the three `kedro-viz-publish` jobs; `local_twin_waived` on nine rows), `docs/governance/ci-surfaces.schema.json` (`local_twin_waived`), steward's `tests/meta/test_ci_twin_coverage.py`, `tests/meta/test_pull_request_exempt_surfaces.py`, `tests/meta/test_station_tests_trigger_map.py`, `tests/unit/test_preflight_selection.py`, `tests/unit/test_preflight_main_only.py` (new), the docs pages that describe the twin rule
**Spec:** `planning-artifacts/specs/spec-117-48-a-green-full-preflight-answers-for-every-job-that-runs-only-on-main.md`
**Given** the full CFE net's `TestReadPixiConfig` failure sat on `main` through five pushes (fixed in PR #2471) while every local preflight was green, because the net's job runs on the push to main and never on a pull request (ruling D1), its registry row named no local twin, and the twin guard skipped every `trigger: main` row; and ten jobs run only on main, four of them with no `trigger: main` mark (`pages.deploy`, `kedro-viz-publish.changes`, `.publish`, `.vizro`)
**When** `test-ci` in `cfe` becomes the full net's local twin and a lane of `pr-preflight-lanes`, a `trigger: main` twin is judged as the push to main (its workflow's `on.push` paths and its job's `if:` read for that push) in a full run and a touched run alike, the registry's `trigger: main` marks are held to the jobs the workflows run only on main, and each such row names a twin some lane runs or a `local_twin_waived` reason
**Then** a diff the push to main would run the full net for (a CFE script, `pixi.toml`, `pixi.lock`) runs `test-ci` locally, a diff it would not leaves it out, and a meta-test reds a main-only job with neither a twin some lane runs nor a waiver, an unmarked main-only job, and a mark the workflow does not bear out
**And** pull requests still run only `test-ci-meta` from the CFE net (D1 holds), no workflow, trigger, path filter or `if:` moves, no container build joins the preflight, and the `test-ci` task and the CFE suite do not change
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-48` (FR-49). Restored on the evidence of `archive-v6/epics.md` line 8604, the archived Story 117.48's `**FR/AD:**` field: spec-pyforge-steward CAP-159 (amended 2026-12-04: the twin rule reaches the jobs that run only on main) and CAP-175 / FR-49 (ruling D1, no 
