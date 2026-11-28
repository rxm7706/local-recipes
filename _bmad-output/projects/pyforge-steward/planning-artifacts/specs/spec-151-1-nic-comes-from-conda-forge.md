---
title: "151.1: nic comes from conda-forge"
type: 'chore'
created: '2026-11-28'
status: 'in-progress'
difficulty: 'small'
story: 151-1-nic-comes-from-conda-forge
spec: spec-pyforge-steward
surface:
  - pixi.toml
  - pixi.lock
  - environment.yaml
  - docs/governance/pin-policy.yaml
  - docs/reference/library-llms-full.md
  - recipes/nebari-infrastructure-core/recipe.yaml
  - .claude/skills/conda-forge-expert/**
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-151-1-nic-comes-from-conda-forge.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-steward.md
  - docs/how-to/host-nebari.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `nebari-infrastructure-core`, the `nic` CLI that `deploy nic` shells, has its own conda-forge feedstock since 2026-11-25, and conda-forge serves 0.18.0 for linux-64, osx-64 and win-64. `pixi.toml` still takes it from the SelfExplainML channel at `>=0.14.0`, the lock holds SelfExplainML 0.14.0 in four environments, and `docs/governance/pin-policy.yaml` holds the channel with a row whose review condition (0.17.0 published) has passed.

**Approach:** drop the channel pin and raise the floor to `>=0.18.0`; re-lock with the pinned pixi and check that only `nebari-infrastructure-core` moves; retire the pin-policy channel row; regenerate `environment.yaml`; correct the docs that name the channel; mark `recipes/nebari-infrastructure-core` as the feedstock's local mirror and close with the conda-forge-expert retro.

Ledger key: `151-1-nic-comes-from-conda-forge`. Type / Effort / Deps: chore / S / none.

### Living CAP citations

- `spec-pyforge-steward` CAP-176 (realized; its success text names the SelfExplainML channel, the `>=0.14.0` floor and the pin-policy channel row, so a memlog decision records the new source and the next `bmad-spec` render carries it).

## Boundaries & Constraints

**Always:** lock with the pixi version the workspace pins (`pixi exec --spec pixi=0.85.0 pixi lock`); read the lock diff per environment.

**Never:** `pixi add` or `pixi update`; widen the dependency beyond the linux-64 target table (conda-forge has no osx-arm64 build, and `pyforge-foundry-full` solves osx-arm64); remove `SelfExplainML` from the workspace channel list while other dependencies take it.

</intent-contract>

## Acceptance Criteria

- **AC1 — nic resolves from conda-forge.** `pixi.toml` declares `nebari-infrastructure-core = ">=0.18.0"` with no channel; `pixi.lock` holds `conda-forge/linux-64/nebari-infrastructure-core-0.18.0` in `pyforge-container`, `pyforge-foundry-full`, `pyforge-foundry-full-stack` and `pyforge-steward`, no SelfExplainML record of it, and no other moved record.
- **AC2 — the CLI runs.** `pixi run -e pyforge-steward nic version` prints `Version: 0.18.0`, and `pixi run -e pyforge-steward pyforge steward deploy nic validate --help` exits 0.
- **AC3 — the estate records agree.** `environment.yaml` is regenerated from `pixi.toml`; `pin-policy-check` and `llms-full-check` exit 0 with the channel row gone and the catalog entry at the new floor.
- **AC4 — the suites pass.** `pixi run -e pyforge-guild pyforge-station-tests`, `pixi run -e pyforge-guild lint-types` and `pixi run -e pyforge-guild detectors-ci` exit 0.

## Binding

- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-28 entry "nic comes from conda-forge".
- Epic: Epic 151. Ledger key `151-1-nic-comes-from-conda-forge`.

## Spec Change Log

- 2026-11-28: minted on the operator's "nic is available on conda-forge now" and "Do this task here".
