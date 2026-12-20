---
title: '160.1: the station suites, the scripts suite and the CFE meta lane run four workers on CI'
type: chore
ticket: 1
created: '2026-12-04'
status: done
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
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/tickets/epic-the-full-cfe-net-runs-under-xdist-and-a-skip-it/tickets/story-the-full-cfe-net-runs-under-xdist-and-a-skip-it-plan.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** every CI job that runs a suite under pytest-xdist passes `-n auto`. With psutil installed, `-n auto` counts physical cores, which is two on a 4-vCPU `ubuntu-latest` runner, so those jobs ran on half their vCPUs. mason Story 51.1 found it on the full CFE net. Its run logged `created: 2/2 workers`, and four workers cut that suite from 93 s to 52 s (runs 47406463950 and 47409776619).

**Approach:** set `PYTEST_XDIST_AUTO_NUM_WORKERS: "4"` in the top-level `env` of `pyforge-station-tests.yml`, `detectors.yml` and `cfe-regression-net.yml`. This is the estate convention: a task keeps `-n auto` and its caller sizes it, as the local preflight does per lane. In `cfe-regression-net.yml` the variable moves from the full-net step to the workflow level, so `cfe-meta` takes it too. Platform CI passes its own `-n 4` and does not move.

Ledger key: `160-1-the-station-suites-the-scripts-suite-and-the-cfe-meta-lane-run-four-workers-on-ci`.

### Living CAP citations

- STEWRD-CAP-175 (the preflight and a PR's CI answer within a measured budget; realized, no text change).
- No AD moves.

## Boundaries & Constraints

**Always:**
- Judge each job from its own CI log and its step time, never from the workflow text. The log's evidence for the worker count is the step's `env` block, which shows `PYTEST_XDIST_AUTO_NUM_WORKERS`. The tasks pass `-q`, and xdist prints its `created: N/N workers` line only below that quiet level.
- Compare against the job's most recent green run before the change.

**Never:**
- Never change a task, a `run:` line, a trigger, a path filter or a shard count.
- Never keep four workers on a job that got slower or failed with them; that job keeps two and is named here.

## Acceptance Criteria

**Given** the xdist jobs start two workers
**When** each workflow sets `PYTEST_XDIST_AUTO_NUM_WORKERS: "4"`
**Then** each job that is not slower on four workers runs its step with that value on the pull request's CI and passes
**And** each job where no four-worker sample beat its two-worker median keeps two through a job-level override, and is named below

- **AC1: the four-worker jobs.** Expected: the test step's `env` in the job log shows `PYTEST_XDIST_AUTO_NUM_WORKERS: 4`, and the job concludes `success`.
- **AC2: the two-worker jobs.** Expected: for each job named in § Result, the test step's `env` shows `PYTEST_XDIST_AUTO_NUM_WORKERS: 2`, and the job concludes `success`.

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

## Result (2026-12-04)

Single-run baselines vary widely between runs, so each job is judged against its median over recent two-worker runs: 25 runs per workflow, 4 to 25 samples per job. Two four-worker samples come from PR #2488, run 47411167117 and its rerun for the station jobs, and runs 47411167086 and its rerun for the scripts suite. For a sharded job the time is the sum over its shards, with the slowest shard in brackets.

| Job | Two-worker median (range) | Four workers, two samples | Keeps |
|---|---|---|---|
| steward-live-test | 232 s (214–244) | 207, 208 s | 4 |
| steward-test | 85 s (64–93) | 69, 71 s | 4 |
| warden-test | 62 s (46–72) | 48, 38 s | 4 |
| herald-live-test | 229 s (179–266) | 214, 166 s | 4 |
| herald-test | 30 s (20–33) | 33, 22 s | 4 |
| doctor-live-test | 73 s (64–85) | 58, 72 s | 4 |
| doctor-test | 43 s (33–46) | 38, 43 s | 4 |
| scripts-suite (library) | 58 s (51–67) | 40, 39 s | 4 |
| cfe-regression-net (full net, mason Story 51.1) | 93 s (one run) | 52 s | 4 |
| atlas-live-test | 119 s (101–126) | 152, 149 s | 2 |
| atlas-test | 172 s (156–184) [60 s] | 174, 185 s [74, 67 s] | 2 |
| marshal-test | 210 s (183–230) [76 s] | 230, 217 s [83, 83 s] | 2 |
| marshal-live-test (one shard) | 41, 45 s | 43, 50 s | 2 |
| scripts-suite (stdlib) | 57 s (46–62) | 65, 64 s | 2 |
| cfe-meta | 36 s (30–45) | 43, 44 s | 2 |

The full CFE net is CPU-bound in its tests and gains from the hyperthreads. The six jobs that keep two workers run suites whose cost is per-worker setup, or whose tests contend for memory and I/O (the atlas suites drive DuckDB, Chromium and a WASM build). An extra worker on the hyperthread sibling slows them.

**The rule.** A job keeps two workers when neither four-worker sample beat its two-worker median; otherwise it takes four. Two samples cannot tell a within-range difference from runner noise. atlas-test (174 s), marshal-test (217 and 230 s) and cfe-meta (43 and 44 s) sit inside their two-worker ranges. For those jobs, keeping two is the conservative choice, because two workers is what they ran before. marshal-live-test has only two single-shard two-worker samples (41 and 45 s, median 43 s). Its four-worker samples were 43 and 50 s, so neither beat the median. doctor-test (38 and 43 s against a median of 43 s) beat it once and takes four. The sums also mix shard counts: herald-live and steward-live ran four shards in some two-worker runs and three in both four-worker samples. Summing over shards favours fewer shards, which biases those two jobs toward four.

The workflow-level `"4"` stays, and each two-worker job sets `PYTEST_XDIST_AUTO_NUM_WORKERS: "2"` in its own `env`. The `scripts-suite` matrix sets it from `matrix.part`, because adding a matrix key would rename its check.

**Evidence on the final head.** Run 47415152929 (head ed1c6ff726) shows `PYTEST_XDIST_AUTO_NUM_WORKERS: 2` in the test step `env` of atlas-test, atlas-live-test, marshal-test and marshal-live-test, and `4` in every other station job. Run 47415152666 shows `2` for `scripts-suite (stdlib)` and `4` for `scripts-suite (library)`; run 47415152722 shows `2` for cfe-meta. All three concluded `success`. The full-net job is skipped on pull requests, so a branch dispatch checks its workflow-level `4`.

## Spec Change Log (2026-12-04)

- AC1 and AC2 now name two outcomes: four workers where they are not slower, two where no four-worker sample beat the two-worker median. The story's own HARD boundary already said a slower job keeps two. After the independent review, the evidence is the step's `env` value, not a `created:` line the quiet tasks never print, and the rule is stated once, in § Result. The story title still reads "run four workers on CI"; renaming it would rename its ledger key, so the table above records which jobs do.

## Review round (2026-12-04)

An independent review at ed1c6ff726 found no blocking defect. It confirmed:
- the variable reaches every `-n auto` call in a workflow;
- a job-level `env` overrides the workflow's;
- the matrix expression is valid;
- no check name moves;
- nothing that reads these workflows breaks.

Two should-fix findings, both fixed:
- The acceptance criteria named a `created: N/N workers` line that the quiet tasks never print. They now name the step `env` value.
- The marshal-live note claimed "slower in both samples" when its first sample equalled the median. The workflow notes and § Result now state one rule: neither sample beat the median.

Four nits, also fixed:
- the shard-count bias is noted;
- "required check" is now "check";
- the workflow comment says every xdist task;
- the full net's workflow-level value gets a branch dispatch.

## Criteria from v6 epics.md (Story 160.1)

As the operator waiting on a pull request's CI,
I want every CI job that runs a suite under `-n auto` to start one worker per vCPU,
So that the station jobs stop running on half their runner.

**Type:** chore • **Effort:** S • **Deps:** mason 51.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-175 (realized; no text change); no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `.github/workflows/pyforge-station-tests.yml`, `.github/workflows/detectors.yml`, `.github/workflows/cfe-regression-net.yml`, `docs/reference/github-workflows.md` (if its render moves)
**Spec:** `planning-artifacts/specs/spec-160-1-the-station-suites-the-scripts-suite-and-the-cfe-meta-lane-run-four-workers-on-ci.md`
**Given** `pyforge-station-tests.yml` (twelve xdist jobs across atlas, doctor, herald, marshal, steward and warden, both halves), `detectors.yml` (`scripts-suite`) and the `cfe-meta` job pass `-n auto`, which starts two workers on the 4-vCPU runner
**When** each workflow sets `PYTEST_XDIST_AUTO_NUM_WORKERS: "4"` in its top-level `env`
**Then** each job that is not slower on four workers runs its test step with `PYTEST_XDIST_AUTO_NUM_WORKERS: 4` in its `env` on the pull request's CI, and passes
**And** each job where no four-worker sample beat its two-worker median keeps two through a job-level override and is named in the story spec, with its median and both samples
**Status:** done
