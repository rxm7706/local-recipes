---
title: "153.2: pr-preflight runs a CI job's registered local twin as a lane"
type: 'fix'
created: '2026-11-29'
status: 'in-progress'
difficulty: 'medium'
story: 153-2-pr-preflight-runs-a-ci-job-s-registered-local-twin-as-a-lane
spec: spec-pyforge-steward
surface:
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py
  - src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py
  - pixi.toml
  - docs/governance/ci-surfaces.yaml
  - src/shared/packages/pyforge-steward/tests/**
  - AGENTS.md
  - docs/how-to/**
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-153-2-pr-preflight-runs-a-ci-job-s-registered-local-twin-as-a-lane.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md
  - .github/workflows/platform-ci.yml
  - scripts/platform-ci-local.sh
  - docs/governance/ci-surfaces.yaml
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `pr-preflight` (CAP-159) selects a lane when a workflow step runs its task (`pixi run <task>`, or a task holding it in `depends-on`) or its own command line (`preflight_ci._step_matches`). Platform CI's steps call `ruff`, `mypy`, `python manage.py` and `pytest` directly, so no lane matches them, and `pr-preflight-lanes` lists no Platform CI lane at all. `docs/governance/ci-surfaces.yaml` already names `platform-ci-local --test` as the local twin of `platform-ci.checks`, and the preflight reads that registry, but only for the pause banner and paused lanes. So a full preflight that passes says nothing about Platform CI, which every flag story triggers through `src/platform/config/flags.json`.

**Approach:**

- **The lane.** A `platform-ci-local-test` task (`bash scripts/platform-ci-local.sh --test`) joins `pr-preflight-lanes`. The twin already takes a machine-wide lock and its own PostgreSQL port (15432), so it shares no service with another lane; it gets a service-mutex key only if the lane runner needs one to keep two runs of it apart.
- **The match.** A lane that a registry row of `kind: ci-job` names as its `local_twin` (the row's first word, the task) takes that row's workflow and job as its CI counterpart: it is selected when CI's own rules (the workflow's `on.pull_request.paths`, its `changes` job, the job's `if:`) would run that job for the diff, and not otherwise. The match reads the registry the pause code already reads; no second list. The Platform CI rows `platform-ci.checks` and `platform-ci.test` name `platform-ci-local-test` as their twin.
- **The guard.** A meta-test in steward's suite: every registry row of `kind: ci-job` whose workflow fires on `pull_request` and that names a `local_twin` must have that twin's task in the closure of `pr-preflight-lanes`, unless the row is one the not-covered list names (the container and guild-container jobs, which need Docker or podman; atlas's Chromium/DuckDB/WASM; herald's browser check; scribe's Postgres). It fails by name on a planted row whose twin no lane runs.
- **The pages.** `AGENTS.md` and the preflight how-to stop telling an agent to run the platform twin by hand beside the preflight; the preflight runs it.

Ledger key: `153-2-pr-preflight-runs-a-ci-job-s-registered-local-twin-as-a-lane`. Type / Effort / Deps: fix / M / 153.1.

### Living CAP citations

- `spec-pyforge-steward` CAP-159 (amended 2026-11-29, rendered), FR-32: a lane the registry names as a CI job's local twin runs when CI's rules would run that job; the twin-coverage meta-test.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none.

## Boundaries & Constraints

**Always:** select the twin lane only when CI would run its job, so a single-station branch keeps CAP-159's 60 s budget; keep each lane's verdict its exit code; keep `PYFORGE_PREFLIGHT_SKIP=1` the one opt-out.

**Never:** change `.github/workflows/platform-ci.yml` or `scripts/platform-ci-local.sh`'s stages; add a second hand-kept lane list; grow the not-covered list; `pixi add` or `pixi update`.

</intent-contract>

## Acceptance Criteria

- **AC1 — a platform diff selects the twin.** Fixture diffs: `src/platform/tests/test_openfeature_file_flags.py` alone, and `src/platform/config/flags.json` alone, each select `platform-ci-local-test`; a diff inside one `src/shared/packages/pyforge-<station>/` tree does not.
- **AC2 — the match reads the registry.** A planted registry whose Platform CI row names no twin selects no twin lane for the same diff; the selection code holds no Platform CI path or job name of its own.
- **AC3 — the guard fails by name.** The twin-coverage meta-test passes on the real registry and `pixi.toml`, and fails naming the row on a planted `kind: ci-job` row with a `pull_request` workflow and a `local_twin` no lane runs.
- **AC4 — the real run.** A full `pr-preflight` on the branch, which touches `src/platform/`, runs the twin lane and exits 0.
- **AC5 — the suites pass.** Steward's package and live-tree suites and `lint-types` pass.

## Verification

**Commands:**
- `pixi run -e pyforge-steward pyforge-steward-test` and `pyforge-steward-live-test` -- expected: exit 0.
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight -- --keep-going` -- expected: exit 0, the lane list naming `platform-ci-local-test`.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "a push that touches the platform runs Platform CI's checks first" and the operator's rulings of the same date.
