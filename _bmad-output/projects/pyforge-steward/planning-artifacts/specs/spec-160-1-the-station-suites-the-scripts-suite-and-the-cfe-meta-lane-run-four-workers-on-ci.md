---
title: '160.1: the station suites, the scripts suite and the CFE meta lane run four workers on CI'
type: 'chore'
created: '2026-12-04'
status: 'in-progress'
story: 160-1-the-station-suites-the-scripts-suite-and-the-cfe-meta-lane-run-four-workers-on-ci
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - '.github/workflows/pyforge-station-tests.yml'
  - '.github/workflows/detectors.yml'
  - '.github/workflows/cfe-regression-net.yml'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-160-1-the-station-suites-the-scripts-suite-and-the-cfe-meta-lane-run-four-workers-on-ci.md'
context:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-51-1-the-full-cfe-net-runs-under-xdist-and-a-skip-it-does-not-expect-fails-it.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** every CI job that runs a suite under pytest-xdist passes `-n auto`. With psutil installed, `-n auto` counts physical cores, which is two on a 4-vCPU `ubuntu-latest` runner, so those jobs ran on half their vCPUs. mason Story 51.1 found it on the full CFE net. Its run logged `created: 2/2 workers`, and four workers cut that suite from 93 s to 52 s (runs 47406463950 and 47409776619).

**Approach:** set `PYTEST_XDIST_AUTO_NUM_WORKERS: "4"` in the top-level `env` of `pyforge-station-tests.yml`, `detectors.yml` and `cfe-regression-net.yml`. This is the estate convention: a task keeps `-n auto` and its caller sizes it, as the local preflight does per lane. In `cfe-regression-net.yml` the variable moves from the full-net step to the workflow level, so `cfe-meta` takes it too. Platform CI passes its own `-n 4` and does not move.

Ledger key: `160-1-the-station-suites-the-scripts-suite-and-the-cfe-meta-lane-run-four-workers-on-ci`.

### Living CAP citations

- CAP-175 (the preflight and a PR's CI answer within a measured budget; realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Judge each job from its own CI log (`created: N/N workers`) and its step time, never from the workflow text.
- Compare against the job's most recent green run before the change.

**Never:**
- Never change a task, a `run:` line, a trigger, a path filter or a shard count.
- Never keep four workers on a job that got slower or failed with them; that job keeps two and is named here.

## Acceptance Criteria

**Given** the xdist jobs start two workers
**When** each workflow sets `PYTEST_XDIST_AUTO_NUM_WORKERS: "4"`
**Then** each logs `created: 4/4 workers` on the pull request's CI and passes
**And** no job's test step is slower than its baseline below

- **AC1 — every xdist job runs four workers and passes.** Expected: each job in the baseline table logs `created: 4/4 workers` and concludes `success` on the pull request's CI.
- **AC2 — no job is slower.** Expected: each job's test step takes no longer than its baseline.

</intent-contract>

## Baseline (2026-12-04, two workers)

The longest step of each job in its most recent green run. Runs: pyforge-station-tests 47346740965, 47339089964 and 47348548722; detectors 47348548411.

| Job | Job time | Test step |
|---|---|---|
| atlas-test (1) / (2) / (3) | 93 / 109 / 117 s | 60 / 61 / 57 s |
| atlas-live-test (1) / (2) | 89 / 108 s | 53 / 61 s |
| doctor-test | 73 s | 45 s |
| doctor-live-test (1) / (2) | 91 / 59 s | 74 / 33 s |
| herald-test (1) | 66 s | 29 s |
| herald-live-test (1) / (2) / (3) / (4) | 102 / 112 / 106 / 91 s | 53 / 70 / 56 / 45 s |
| marshal-test (1) / (2) / (3) | 76 / 93 / 84 s | 56 / 71 / 56 s |
| marshal-live-test (1) / (2) | 69 / 61 s | 39 / 36 s |
| steward-test (1) | 112 s | 64 s |
| steward-live-test (1) / (2) / (3) / (4) | 121 / 96 / 79 / 78 s | 93 / 60 / 61 / 52 s |
| warden-test (1) | 104 s | 72 s |
| scripts-suite (library) / (stdlib) | 126 / 101 s | 54 / 61 s |
| cfe-meta | 88 s | 42 s |

The warden live job ran no suite in its baseline run (its longest step was the checkout).
