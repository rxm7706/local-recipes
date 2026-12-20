---
title: '162.1: marshal asks tomlkit below 1.0, and the estate resolves tomlkit 0.15.2'
type: chore
ticket: 1
created: '2026-12-04'
status: done
story: 162-1-marshal-asks-tomlkit-below-1-0-and-the-estate-resolves-tomlkit-0-15-2
spec: spec-pyforge-steward
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-marshal/pyproject.toml'
  - 'src/shared/packages/pyforge-marshal/pixi.toml'
  - 'pixi.lock'
  - 'pixi.toml'
  - 'docs/reference/library-llms-full.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/architecture/architecture-pyforge-marshal-2026-07-25/ARCHITECTURE-SPINE.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/prds/prd-pyforge-marshal-2026-07-25/prd.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/retros/retro-pyforge-marshal-2026-12-04.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-162-1-marshal-asks-tomlkit-below-1-0-and-the-estate-resolves-tomlkit-0-15-2.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** every environment in the `estate` solve-group resolved tomlkit 0.13.2, because pyforge-marshal asked
`tomlkit >=0.13,<0.13.3`. That cap was written to match dagster-dg-core's `tomlkit <0.13.3` (1.13.15). dagster-dg-core
1.13.28, the version in the lock, asks `tomlkit <0.16,!=0.13.3`. marshal's cap was therefore the only thing holding
tomlkit back, and with it headroom-ai: 0.45.0 requires `tomlkit >=0.15.2`. So the 2026-12-04 refresh stopped at
headroom-ai 0.42.0, whose MCP server cannot run on the estate's mcp 2.3.0.

**Approach:**
- pyforge-marshal asks `tomlkit >=0.13,!=0.13.3,<1` in its `pyproject.toml` and its package `pixi.toml`. The upper
  bound stays below 1.0, since tomlkit is pre-1.0, and 0.13.3 stays excluded, as dagster-dg-core excludes it.
- `pixi update tomlkit` re-solves the lock, so the estate resolves tomlkit 0.15.2.
- The comments that named the old cap are corrected: the root `pixi.toml`, `docs/reference/library-llms-full.md` and
  marshal's architecture spine Stack row.
- headroom-ai's floor does not move here.

Ledger key: `162-1-marshal-asks-tomlkit-below-1-0-and-the-estate-resolves-tomlkit-0-15-2`.

### Living CAP citations

- STEWRD-CAP-167 (the estate's pins move on one policy-driven, measured, repeatable path). Realized; no text changes.
- spec-pyforge-marshal: no capability text moves. The spine's Stack row and its currency note record the pin.

## Boundaries & Constraints

**Always:**
- Read every tomlkit constraint from the lock before lifting the cap, not from comments.
- Judge marshal on its own suites in `pyforge-marshal` with tomlkit 0.15.2 installed.

**Never:**
- Never move another package's version in the lock, or headroom-ai's floor, in this story.

## Acceptance Criteria

**Given** pyforge-marshal asks `tomlkit >=0.13,<0.13.3` and every `estate` environment resolves tomlkit 0.13.2
**When** marshal asks `tomlkit >=0.13,!=0.13.3,<1` and `pixi update tomlkit` re-solves the lock
**Then** every environment that held tomlkit 0.13.2 resolves 0.15.2, no other package version moves, and
`pixi lock --check` passes
**And** both halves of marshal's suite pass in `pyforge-marshal` on tomlkit 0.15.2

- **AC1: the lock.** Expected: the `pixi.lock` diff changes only tomlkit's package records and the variant hashes of
  the in-repo path packages, and `pixi lock --check` exits 0.
- **AC2: marshal.** Expected: `pyforge-marshal-test` and `pyforge-marshal-live-test` exit 0 in `pyforge-marshal`, with
  `tomlkit-0.15.2` in its `conda-meta`.

</intent-contract>

## Verification

```bash
pixi lock --check
pixi run --frozen -e pyforge-marshal pyforge-marshal-test
pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test
```

## Evidence (2026-12-04)

**The constraints, read from the lock before the change.** Every `tomlkit` requirement with an upper bound:
- pyforge-marshal (path package): `>=0.13,<0.13.3`;
- dagster-dg-core 1.13.28: `<0.16,!=0.13.3`;
- headroom-ai 0.42.0: `>=0.13.0,<1.0`;
- conda-lock 4.0.5: `>=0.11.4,<1.0.0`.

The `local-recipes` environment, which solves apart from the `estate` group, already resolved dagster-dg-core 1.13.28
with tomlkit 0.15.2.

**AC1.** `pixi update tomlkit` moved tomlkit 0.13.2 to 0.15.2 in every environment that held it, in 10.5 s. Apart from
tomlkit's records, the diff changes only the `conda_source` variant hashes of pyforge-marshal, pyforge-core and
pyforge-doctor. `pixi lock --check` exits 0.

**AC2.** See § Result.

## Result

**AC2.** With `tomlkit-0.15.2` in `pyforge-marshal`'s `conda-meta`, and `TMPDIR` on disk:
- `pyforge-marshal-test` exits 0: 14040 passed and 17 skipped, then 27 passed and 4 skipped.
- `pyforge-marshal-live-test` exits 0: 530 passed.

`docs/reference/library-llms-full.md`'s check (`scripts/llms_full_check.py`) reads clean. `environment.yaml`,
regenerated with `pixi project export conda-environment -e build`, is unchanged.

**Retro.** marshal's `pyproject.toml` moved, so marshal's retro `retro-pyforge-marshal-2026-12-04.md` covers its work
since 2026-11-26, this story included. It was written by a separate agent, headless. Its verdict is
`accepted-with-open-items`. Two of its findings on this story were fixed here: `pixi.toml`'s `[feature.guild-tasks]`
header comment dates the old range, and this spec's `surface:` names marshal's PRD and the retro.
`chain_currency_sweep_check.py --project pyforge-marshal` reads `{"findings": [], "errors": []}`.

## Criteria from v6 epics.md (Story 162.1)

As the operator refreshing the estate,
I want no package of ours to cap a library tighter than the code needs,
So that a refresh can move a library such as headroom-ai as far as its upstream allows.

**Type:** chore • **Effort:** S • **Deps:** none • **FR/AD:** spec-pyforge-steward STEWRD-CAP-167 (realized; no text change); no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `src/shared/packages/pyforge-marshal/pyproject.toml`, `src/shared/packages/pyforge-marshal/pixi.toml`, `pixi.lock`, `pixi.toml` (comments), `docs/reference/library-llms-full.md`, marshal's architecture spine Stack table, a marshal retro
**Spec:** `planning-artifacts/specs/spec-162-1-marshal-asks-tomlkit-below-1-0-and-the-estate-resolves-tomlkit-0-15-2.md`
**Given** pyforge-marshal asks `tomlkit >=0.13,<0.13.3` and every `estate` environment resolves tomlkit 0.13.2
**When** marshal asks `tomlkit >=0.13,!=0.13.3,<1` in its `pyproject.toml` and package `pixi.toml`, and `pixi update tomlkit` re-solves the lock
**Then** every environment that held tomlkit 0.13.2 resolves 0.15.2, no other package version moves, and `pixi lock --check` passes
**And** both halves of marshal's suite pass in `pyforge-marshal` on tomlkit 0.15.2
**Status:** done
