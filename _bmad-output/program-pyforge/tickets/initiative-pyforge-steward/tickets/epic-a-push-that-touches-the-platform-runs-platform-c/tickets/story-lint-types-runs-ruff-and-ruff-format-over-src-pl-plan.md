---
title: "153.1: lint-types runs ruff and ruff format over src/platform"
type: bugfix
ticket: 1
created: '2026-11-29'
status: done
difficulty: 'easy'
story: 153-1-lint-types-runs-ruff-and-ruff-format-over-src-platform
spec: spec-pyforge-steward
surface:
  - scripts/lint_types.py
  - .github/workflows/lint-types.yml
  - pixi.toml
  - src/shared/packages/pyforge-steward/tests/**
  - AGENTS.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-153-1-lint-types-runs-ruff-and-ruff-format-over-src-platform.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - src/platform/pyproject.toml
  - .github/workflows/platform-ci.yml
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** herald's follow-up pull request (#2458) passed a full `pr-preflight`, then Platform CI's `checks` job went red at its Ruff step on one comment line in `src/platform/tests/test_openfeature_file_flags.py` longer than the platform's 88 columns. `lint-types` runs ruff and ruff format over the ten `pyforge-*` packages, the nine `django-*` portals and `_bmad/scripts`, and says `src/platform` is not in scope (`scripts/lint_types.py`, its module docstring). Every flag story edits `src/platform/config/flags.json` and the platform's flag tests, so this slip is easy to make and nothing local catches it.

**Approach:** the `ruff` and `ruff-format` legs of `scripts/lint_types.py` also run over `src/platform`, from inside `src/platform` so ruff reads its own `pyproject.toml` (`[tool.ruff]`, 88 columns, its rule set and per-file ignores), exactly as Platform CI's `ruff check .` and `ruff format --check .` do. The Guild environment's ruff is the same version as the `platform-ci-test` environment's (0.17.0, measured 2026-11-29). The `mypy` leg does not cover `src/platform`: its stubs live in the platform environments, and Platform CI and its twin keep it. The lint-types workflow's `paths:` gains `src/platform/**`, so CI's lane and the preflight's selection of it fire on a platform diff. The `lint-types`, `ruff` and `ruff-format` descriptions in `pixi.toml`, the module docstring and `AGENTS.md`'s `lint-types` sentence say what the legs cover.

Ledger key: `153-1-lint-types-runs-ruff-and-ruff-format-over-src-platform`. Type / Effort / Deps: fix / S / none.

### Living CAP citations

- `spec-pyforge-steward` STEWRD-CAP-153 (amended 2026-11-29, rendered): the ruff legs also cover `src/platform`, read with its own `[tool.ruff]`; a planted violation in `src/platform` reds both the CI lane and the preflight leg.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none.

## Boundaries & Constraints

**Always:** run ruff over `src/platform` with its own configuration, never the pyforge packages' rules; keep each leg's verdict its exit code; keep the `NOT_YET_CLEAN` list empty.

**Never:** change `.github/workflows/platform-ci.yml` or `src/platform/pyproject.toml`; run mypy over `src/platform` from the Guild environment; import anything from `src/platform`; `pixi add` or `pixi update`.

</intent-contract>

## Acceptance Criteria

- **AC1 — a long line reds the leg.** A test plants a `src/platform`-shaped tree (a `pyproject.toml` with `line-length = 88` and a module with a 107-character comment line) and shows the ruff leg's platform run exits non-zero naming the file; a clean tree exits 0.
- **AC2 — a format slip reds the leg.** The same for a file `ruff format --check` would rewrite.
- **AC3 — the real tree is clean.** `pixi run -e pyforge-guild lint-types` exits 0 on the branch, its output naming a `src/platform` line for ruff and for ruff-format.
- **AC4 — the workflow fires.** `.github/workflows/lint-types.yml`'s `pull_request.paths` include `src/platform/**`, and the preflight's selection picks `lint-types` for a diff that touches only `src/platform/`.
- **AC5 — the suites pass.** Steward's package and live-tree suites pass.

## Verification

**Commands:**
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0, with `src/platform` named in the ruff and ruff-format legs.
- `pixi run -e pyforge-steward pyforge-steward-test` and `pyforge-steward-live-test` -- expected: exit 0.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "a push that touches the platform runs Platform CI's checks first" and the operator's rulings of the same date.
- 2026-11-29: implemented. The ruff legs run Platform CI's own `ruff check .` / `ruff format --check .` inside `src/platform` (`run_platform`); a `src/platform/pyproject.toml` with no `[tool.ruff]` is a could-not-run. The steward environment carries no ruff, so the three tests that run it skip there, naming it, and `steward-share-tree-test` (a lint-types job step and preflight lane, Guild environment, a skip fails) runs them by node id; `oracle-map.md`'s STEWRD-CAP-153 row names the new module.
- 2026-11-29: done. An independent adversarial review read the branch's diff against the Spec (one blocker, four majors, four minors); the fixes landed, a verify pass by the same reviewer confirmed each, and the minors not fixed here are DW-steward-153-2-1 to -3. The full `pr-preflight` runs before the push.

## Criteria from v6 epics.md (Story 153.1)

As an agent pushing a change under `src/platform/`,
I want the lint and format slip Platform CI would catch to red my push in seconds,
So that a green local run never hides a red Platform CI ruff step.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-153 (amended 2026-11-29); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `scripts/lint_types.py`, `.github/workflows/lint-types.yml` (its `paths:` gains `src/platform/**`), `pixi.toml` (the `lint-types`, `ruff` and `ruff-format` descriptions), the steward tests of `lint_types.py`, `AGENTS.md` (the `lint-types` sentence), `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` if it pins the workflow's paths
**Spec:** `planning-artifacts/specs/spec-153-1-lint-types-runs-ruff-and-ruff-format-over-src-platform.md`
**Given** `lint-types` runs ruff and ruff format over the ten `pyforge-*` packages, the nine `django-*` portals and `_bmad/scripts`, and leaves `src/platform` to Platform CI
**When** its ruff and ruff-format legs also run over `src/platform`, read with `src/platform/pyproject.toml`'s own `[tool.ruff]`, and the lint-types workflow fires on `src/platform/**`
**Then** a line in `src/platform/` longer than 88 columns, or a file ruff format would rewrite, makes `pixi run -e pyforge-guild lint-types` exit non-zero, naming the file
**And** `src/platform`'s mypy, system checks and policy suite stay with Platform CI and its twin, and `lint-types` passes on `main`
**Status:** done
