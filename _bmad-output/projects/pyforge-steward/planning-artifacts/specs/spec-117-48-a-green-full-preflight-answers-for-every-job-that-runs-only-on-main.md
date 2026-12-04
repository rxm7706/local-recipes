---
title: '117.48: A green full preflight answers for every job that runs only on main'
type: 'chore'
created: '2026-12-04'
status: 'in-progress'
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
  - 'environment.yaml'
  - 'docs/governance/ci-surfaces.yaml'
  - 'docs/governance/ci-surfaces.schema.json'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_ci_twin_coverage.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_pull_request_exempt_surfaces.py'
  - 'src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_preflight_selection.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_preflight_main_only.py'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-153-2-pr-preflight-runs-a-ci-job-s-registered-local-twin-as-a-lane.md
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

- spec-pyforge-steward CAP-159 (amended 2026-12-04: the twin rule reaches the jobs that run only on main).
- spec-pyforge-steward CAP-175 / FR-49 (ruling D1; realized, no text change).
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
