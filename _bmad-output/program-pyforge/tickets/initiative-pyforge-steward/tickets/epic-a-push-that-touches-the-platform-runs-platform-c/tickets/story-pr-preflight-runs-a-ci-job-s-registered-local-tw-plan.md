---
title: "153.2: pr-preflight runs a CI job's registered local twin as a lane"
type: bugfix
ticket: 2
created: '2026-11-29'
status: done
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
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - .github/workflows/platform-ci.yml
  - scripts/platform-ci-local.sh
  - docs/governance/ci-surfaces.yaml
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `pr-preflight` (STEWRD-CAP-159) selects a lane when a workflow step runs its task (`pixi run <task>`, or a task holding it in `depends-on`) or its own command line (`preflight_ci._step_matches`). Platform CI's steps call `ruff`, `mypy`, `python manage.py` and `pytest` directly, so no lane matches them, and `pr-preflight-lanes` lists no Platform CI lane at all. `docs/governance/ci-surfaces.yaml` already names `platform-ci-local --test` as the local twin of `platform-ci.checks`, and the preflight reads that registry, but only for the pause banner and paused lanes. So a full preflight that passes says nothing about Platform CI, which every flag story triggers through `src/platform/config/flags.json`.

**Approach:**

- **The lane.** A `platform-ci-local-test` task (`bash scripts/platform-ci-local.sh --test`) joins `pr-preflight-lanes`. The twin already takes a machine-wide lock and its own PostgreSQL port (15432), so it shares no service with another lane; it gets a service-mutex key only if the lane runner needs one to keep two runs of it apart.
- **The match.** A lane that a registry row of `kind: ci-job` names as its `local_twin` (the row's first word, the task) takes that row's workflow and job as its CI counterpart: it is selected when CI's own rules (the workflow's `on.pull_request.paths`, its `changes` job, the job's `if:`) would run that job for the diff, and not otherwise. The match reads the registry the pause code already reads; no second list. The Platform CI rows `platform-ci.checks` and `platform-ci.test` name `platform-ci-local-test` as their twin.
- **The guard.** A meta-test in steward's suite: every registry row of `kind: ci-job` whose workflow fires on `pull_request` and that names a `local_twin` must have that twin's task in the closure of `pr-preflight-lanes`, unless the row is one the not-covered list names (the container and guild-container jobs, which need Docker or podman; atlas's Chromium/DuckDB/WASM; herald's browser check; scribe's Postgres). It fails by name on a planted row whose twin no lane runs.
- **The pages.** `AGENTS.md` and the preflight how-to stop telling an agent to run the platform twin by hand beside the preflight; the preflight runs it.

Ledger key: `153-2-pr-preflight-runs-a-ci-job-s-registered-local-twin-as-a-lane`. Type / Effort / Deps: fix / M / 153.1.

### Living CAP citations

- `spec-pyforge-steward` STEWRD-CAP-159 (amended 2026-11-29, rendered), FR-32: a lane the registry names as a CI job's local twin runs when CI's rules would run that job; the twin-coverage meta-test.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none.

## Boundaries & Constraints

**Always:** select the twin lane only when CI would run its job, so a single-station branch keeps STEWRD-CAP-159's 60 s budget; keep each lane's verdict its exit code; keep `PYFORGE_PREFLIGHT_SKIP=1` the one opt-out.

**Never:** change `.github/workflows/platform-ci.yml` or `scripts/platform-ci-local.sh`'s stages; add a second hand-kept lane list; grow the not-covered list; `pixi add` or `pixi update`.

</intent-contract>

## Acceptance Criteria

- **AC1 — a platform diff selects the twin.** Fixture diffs: `src/platform/tests/test_openfeature_file_flags.py` alone, and `src/platform/config/flags.json` alone, each select `platform-ci-local-test`, and so does a steward-only diff (Platform CI's paths include `pyforge-steward/**`, `pyforge-core/**` and the `django-*` portals); a diff inside a station tree Platform CI does not watch (marshal) does not. In touched scope the twin is kept only when the diff touches its job's working directory (`src/platform`).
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
- 2026-11-29: implemented. AC2 read as: with no row naming the twin, no Platform CI job is the lane's counterpart, so it is judged as a lane no CI step runs (STEWRD-CAP-159's always-runs rule), never as Platform CI's twin. The guard's not-covered rows are the registry's own `trigger: main` rows (the three image builds, pinned); a twin site takes no service mutex; `oracle-map.md`'s STEWRD-CAP-159 row names the guard.
- 2026-11-29: review fixes. A touched run keeps a twin when the diff touches its CI job's `defaults.run.working-directory` (`src/platform`) and keeps the lint legs when it touches the tree `lint_types.py`'s `PLATFORM_DIR` names; a steward, core or django-* diff defers the twin. The rows declare `local_twin_environments` (new schema key), installed in the serial phase and pinned by a meta-test to the script's `_envs_for_stages`. The script's lock defaults to `/tmp/platform-ci-local.lock` whatever `TMPDIR` is (surface widened to `scripts/platform-ci-local.sh` and `docs/governance/ci-surfaces.schema.json`; no stage moves). A twin paused through its workflow row's switch is a paused lane (`_pause_row_for_lane` replaces `_registry_row_for_lane`).
- 2026-11-29: the review's verify pass found one new minor: a lock this user cannot open (another user's, or a protected `/tmp` under `fs.protected_regular`) printed `flock: 9: Bad file descriptor` and a false "lock held longer than". The script now refuses it at once by name (exit 2, naming `PLATFORM_CI_LOCAL_LOCK`), with `test_a_lock_this_user_cannot_open_is_refused_by_name` failing first; the 28 lock tests pass.
- 2026-11-29: done. An independent adversarial review read the branch's diff against the Spec (one blocker, four majors, four minors); the fixes landed, a verify pass by the same reviewer confirmed each, and the minors not fixed here are DW-steward-153-2-1 to -3. The full `pr-preflight` runs before the push.

## Criteria from v6 epics.md (Story 153.2)

As an agent running the merge bar before a push,
I want `pr-preflight` to run Platform CI's local twin whenever CI would run Platform CI for my diff,
So that a full preflight that passes means Platform CI passes too, and the next twin cannot fall out unnoticed.

**Type:** fix • **Effort:** M • **Deps:** 153.1 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-159 (amended 2026-11-29), FR-32; no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight_ci.py`, `src/shared/packages/pyforge-steward/src/pyforge/steward/preflight.py` (if lane selection moves there), `pixi.toml` (a `platform-ci-local-test` task in `pr-preflight-lanes`), `docs/governance/ci-surfaces.yaml` (the Platform CI rows' `local_twin`), the steward unit and meta tests of lane selection and the new twin-coverage meta-test, `AGENTS.md` and the preflight how-to where they list what the preflight covers
**Spec:** `planning-artifacts/specs/spec-153-2-pr-preflight-runs-a-ci-job-s-registered-local-twin-as-a-lane.md`
**Given** `pr-preflight` selects a lane only when a workflow step runs its task or its command line, so Platform CI, whose steps call `ruff`, `mypy` and `pytest` directly, never selects its twin `platform-ci-local --test`
**When** a lane that `docs/governance/ci-surfaces.yaml` names as a CI job's `local_twin` takes that job as its CI counterpart, and `pr-preflight-lanes` gains the Platform CI twin
**Then** a diff under `src/platform/` (or `src/platform/config/flags.json` alone) selects the Platform CI twin lane, and a diff inside a station tree Platform CI does not watch (marshal) does not
**And** a meta-test reds a pull-request CI job the registry gives a local twin that no preflight lane runs and the not-covered list does not name, and fails by name on a planted row
**And** steward's package and live-tree suites, `lint-types` and a full `pr-preflight` pass
**Status:** done
