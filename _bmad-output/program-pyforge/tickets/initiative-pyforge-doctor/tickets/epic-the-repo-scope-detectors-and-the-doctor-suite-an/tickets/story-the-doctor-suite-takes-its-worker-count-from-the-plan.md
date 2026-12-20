---
title: "55.3: The doctor suite takes its worker count from the caller, not its own cmd"
type: chore
ticket: 3
created: '2026-10-27'
status: done
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/dreams/pyforge-doctor.md
  - docs/dreams/pyforge-steward.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/hygiene.py
  - scripts/chain_currency_sweep_check.py
  - pixi.toml
---

<intent-contract>

## Intent

**Problem:** Story 71.6 made the doctor suite xdist but pinned four workers in the task's own cmd; the preflight then cannot hand the lane its share (steward `preflight.py:1040-1042` sets the variable the cmd overrides), and a laptop with sixteen cores runs the suite on four.

**Approach:** Drop the `env …=4` prefix; `-n auto` takes `PYTEST_XDIST_AUTO_NUM_WORKERS` from the environment when set (the preflight sets it) and the CPU count otherwise. CI's runner has four vCPUs, so the CI job's worker count is unchanged without a pin; the description names the new contract.

Ledger key: `55-3-the-doctor-suite-takes-its-worker-count-from-the-caller-not-its-own-cmd`.
Type / Effort / Deps: chore / XS / none.

### Living CAP citations

- **spec-pyforge-steward:STEWRD-CAP-175 (relay: the preflight hands each xdist lane its share; Story 71.6 made the suite xdist) — no doctor CAP.**
- **`spec-pyforge-steward:STEWRD-CAP-175`** — the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves; doctor's part of its fleet, measured and ruled 2026-10-27 (D1–D4 in that Spec's `.memlog.md`).
- **`spec-pyforge-doctor` AD-1, AD-2, AD-5** — a Doctor source is a library call; the exit-code space is closed; `run_git` is the one subprocess site.

## Acceptance Criteria

- **AC1 — The cmd.** `pixi.toml`'s `pyforge-doctor-test` cmd carries no `PYTEST_XDIST_AUTO_NUM_WORKERS`; `-n auto --dist loadgroup` and the `--ignore` + alone-run of the speed budget stay.
- **AC2 — Share applies.** In a touched-scope preflight on a doctor-only diff, the journal's `pyforge-doctor-test` lane ran with the preflight's share (the lane env the `test_preflight_workers.py` fixture reads), not four.
- **AC3 — Green everywhere.** `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` passes locally with the same collected count; the `doctor-test` CI job passes.

## Boundaries & Constraints

**Always:**
- Keep every finding's shape and verdict; read every verdict from an exit code, never through a pipe.
- Keep `run_git` the one subprocess site for `git grep`; keep the exit-code space `{0, 2, 130}`.

**Never:**
- Never delete, skip or re-mark a test to meet a time; never narrow `doctor_paths` by hand (Story 98.1, rulings 2026-10-12); never hand-edit `SPEC.md`; never reimplement a Doctor source as a subprocess.

</intent-contract>

## Binding

- Parent capability: spec-pyforge-steward:STEWRD-CAP-175.

Parent: spec-pyforge-steward:STEWRD-CAP-175

- Dream: `docs/dreams/pyforge-doctor.md` § *Realization log*, the 2026-10-27 (the repo-scope detectors and the doctor suite answer in seconds) entry.
- Epic: Epic 55, minted with this story.
- Ledger key: `55-3-the-doctor-suite-takes-its-worker-count-from-the-caller-not-its-own-cmd`.
- Deps: none.
- Surface: `marshal-policy.toml` `[epic_surfaces]."55"`.
- Minted 2026-10-27 in one chain commit beside steward Epic 117 (the preflight and CI budget effort).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — expected: pass.
- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_preflight_workers.py -q` — expected: pass.

**Run before the push:**
- `pixi run -e pyforge-guild detectors-ci` — expected: exit 0.
- `pixi run -e pyforge-guild chain-completeness-check`, `story-status-check`, `flag-gate-check`, `spec-surface-check` — expected: exit 0 each.

## Auto Run Result

Status: done

Summary: built in PR #2331 (2026-10-27): the `env PYTEST_XDIST_AUTO_NUM_WORKERS=4` prefix left `pyforge-doctor-test`; the description names the contract. The full doctor suite measured 38.9 s on 16 workers locally (390 s on four).

## Spec Change Log

- 2026-10-27: minted from the station Dream's entry of 2026-10-27 beside steward Epic 117 (spec-pyforge-steward:STEWRD-CAP-175).

## Review Triage Log

- (none yet)

## Criteria from v6 epics.md (Story 55.3)

As the operator whose pre-push preflight and PR CI wait on Doctor's lanes,
I want the doctor suite takes its worker count from the caller, not its own cmd,
So that Doctor's verdicts arrive in seconds with nothing judged less.

**Type:** chore • **Effort:** XS • **Deps:** — • **FR/AD:** spec-pyforge-steward:STEWRD-CAP-175 (relay: the preflight hands each xdist lane its share; Story 71.6 made the suite xdist) — no doctor CAP; AD-1 (library, not subprocess), AD-2 (closed exit-code space), AD-5 (one narrow, typed subprocess site)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `pixi.toml` (`[feature.pyforge-doctor.tasks.pyforge-doctor-test]`: the `env PYTEST_XDIST_AUTO_NUM_WORKERS=4` prefix goes; description updated), `.github/workflows/pyforge-station-tests.yml` (`doctor-test` job env, if a pin is still wanted on the 4-vCPU runner), steward `tests/unit/test_preflight_workers.py` (reads the share)
**Spec:** `planning-artifacts/specs/spec-55-3-the-doctor-suite-takes-its-worker-count-from-the-caller-not-its-own-cmd.md`
**Given** `pyforge-doctor-test` hard-codes `env PYTEST_XDIST_AUTO_NUM_WORKERS=4` inside its cmd, so the preflight's per-lane share (`preflight_xdist.lane_xdist_worker_map`) is overridden locally and a 16-core laptop runs the 3881-test suite on four workers (487 s in a full preflight; 62 s on 2026-09-27)
**When** the task is `pytest … -q -n auto --dist loadgroup --ignore=…/test_check_speed_budget.py && pytest …/test_check_speed_budget.py -q` with no env prefix, `-n auto` reads `PYTEST_XDIST_AUTO_NUM_WORKERS` from the caller (the preflight's share; CI's four cores; a laptop's sixteen), and the speed-budget test still runs alone afterwards
**Then** `pyforge-doctor-test` passes on 16 workers locally, on the preflight's share inside `pr-preflight`, and on four in CI with the same collected count; the lane's journal seconds drop below 200 s in a full preflight
**And** `test_preflight_workers.py` and `coverage_gates_ci._pytest_first_run_flags` (which mirrors `-n/--dist/--ignore`) stay green; no test is re-marked
**Status:** done
