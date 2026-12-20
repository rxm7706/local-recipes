---
title: "151.1: nic comes from conda-forge"
type: chore
ticket: 1
created: '2026-11-28'
status: done
difficulty: 'small'
story: 151-1-nic-comes-from-conda-forge
spec: spec-pyforge-steward
surface:
  - pixi.toml
  - pixi.lock
  - environment.yaml
  - docs/governance/pin-policy.yaml
  - docs/reference/library-llms-full.md
  - docs/how-to/host-nebari.md
  - docs/tutorials/onboard-a-machine.md
  - docs/governance/machine-readiness.yaml
  - docs/dreams/pyforge-unifying-strategy.md
  - docs/how-to/bootstrap-a-machine-with-steward.md
  - docs/how-to/ai-engine-operations.md
  - docs/how-to/deploy-the-docs-site-to-github-enterprise-pages.md
  - docs/how-to/refresh-the-estate.md
  - docs/how-to/run-and-read-pr-preflight.md
  - docs/how-to/troubleshooting-recipe-builds.md
  - docs/reference/agent-instruction-notes.md
  - docs/tutorials/getting-started.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/glossary.md
  - recipes/nebari-infrastructure-core/recipe.yaml
  - recipes/nebari-infrastructure-core/conda-forge.yml
  - .claude/skills/conda-forge-expert/**
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-151-1-nic-comes-from-conda-forge.md
review_loop_iteration: 2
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

**Problem:** `nebari-infrastructure-core`, the `nic` CLI that `deploy nic` shells, has its own conda-forge feedstock since 2026-11-25, and conda-forge serves 0.18.0 for linux-64, osx-64 and win-64, and since 2026-11-28 (feedstock PR #1, build 1) for linux-aarch64, osx-arm64 and win-arm64 too. `pixi.toml` still takes it from the SelfExplainML channel at `>=0.14.0`, the lock holds SelfExplainML 0.14.0 in four environments, and `docs/governance/pin-policy.yaml` holds the channel with a row whose review condition (0.17.0 published) has passed.

**Approach:** drop the channel pin, raise the floor to `>=0.18.0` and move the dependency into the `pyforge-steward` feature's own dependencies, so every platform the feature solves carries it; re-lock with the pinned pixi and check that only `nebari-infrastructure-core` moves; retire the pin-policy channel row; regenerate `environment.yaml`; correct the docs that name the channel; re-mirror `recipes/nebari-infrastructure-core` to the feedstock (its recipe, maintainers and `conda-forge.yml`), build it on linux-64, and close with the conda-forge-expert retro.

Ledger key: `151-1-nic-comes-from-conda-forge`. Type / Effort / Deps: chore / S / none.

### Living CAP citations

- `spec-pyforge-steward` STEWRD-CAP-176 (realized; its intent names the SelfExplainML channel, the `>=0.14.0` floor and the pin-policy channel row, so a memlog decision records the new source and the next `bmad-spec` render carries it).

## Boundaries & Constraints

**Always:** lock with the pixi version the workspace pins (`pixi exec --spec pixi=0.85.0 pixi lock`); read the lock diff per environment.

**Never:** `pixi add` or `pixi update`; narrow the dependency back to a per-platform target table while conda-forge publishes `nic` for every platform the feature solves (operator ruling 2026-11-28, "Widen to all platforms"); remove `SelfExplainML` from the workspace channel list while other dependencies take it.

</intent-contract>

## Acceptance Criteria

- **AC1 — nic resolves from conda-forge.** `pixi.toml` declares `nebari-infrastructure-core = ">=0.18.0"` with no channel; `pixi.toml` lists it under `[feature.pyforge-steward.dependencies]`; `pixi.lock` holds `conda-forge/linux-64/nebari-infrastructure-core-0.18.0` in `pyforge-container`, `pyforge-foundry-full`, `pyforge-foundry-full-stack` and `pyforge-steward`, and the osx-arm64 and win-64 builds in each of those environments that solves those platforms, no SelfExplainML record of it, and no other moved record.
- **AC2 — the CLI runs.** `pixi run -e pyforge-steward nic version` prints `Version: 0.18.0`, and `pixi run -e pyforge-steward pyforge steward deploy nic validate --help` exits 0.
- **AC3 — the estate records agree.** `environment.yaml` is regenerated from `pixi.toml`; `pin-policy-check` and `llms-full-check` exit 0 with the channel row gone and the catalog entry at the new floor.
- **AC4 — the suites pass.** `pixi run -e pyforge-guild pyforge-station-tests`, `pixi run -e pyforge-guild lint-types` and `pixi run -e pyforge-guild detectors-ci` exit 0.

## Residual risk

- **No attended `deploy nic up` has run on `nic` 0.18.0.** The attended runs that `docs/how-to/host-nebari.md` records (2026-10-31, rootless Docker on kind) used `nic` 0.14.0; Story 151.1 proves only that 0.18.0 installs, prints its version and passes `deploy nic validate` on the tracked kind config. The next attended `deploy nic up` on kind (or Story 118.3's Hetzner run) is the first proof on 0.18.0, and the operator reads it as such.
- **The nkp readiness profile stays linux-64.** `nic` now installs on osx-arm64 and win-64 too, but the kind bring-up and its inotify check are proven only on Linux, so `steward init --profile nkp` still reports other platforms `unsupported`.
- **linux-64 locks build 0.** conda-forge serves 0.18.0 build 1 on every platform, but `pixi lock` keeps the satisfying linux-64 build 0 record (`hfc2019e_0`), which builds from the same source and differs only in the recipe's script layout. Moving it needs `pixi update`, which is operator-only; the next estate refresh picks up build 1.

## Review findings

- **Round 1 (2026-11-28): sent back.** The story kept `nic` in the feature's linux-64 target table and claimed conda-forge had no osx-arm64 build, which feedstock PR #1 had just made false; the local recipe still trailed the feedstock (0.17.0, one maintainer, the old script shape); the docs and the nkp profile gave `nic` as the reason the profile is linux-64; and no section named the unproven 0.18.0 bring-up. All fixed after the operator's "Widen to all platforms": the dependency moves into the feature, the recipe re-mirrors the feedstock and builds on linux-64 (CFE 8.106.5), the profile reason now names the Linux-only kind proof, and the residual risk is written above.
- **Round 2 (2026-11-28): pass.** Minors fixed: the glossary no longer points at the retired pin-policy row; this spec and the Dream entry say STEWRD-CAP-176's *intent*, not its success, named the channel; `docs/how-to/host-nebari.md` marks its NIC 0.14.0 behaviours as not yet re-checked on 0.18.0; the surface lists the seven re-verified pages and the glossary; the linux-64 build-0 record is named above; operator inbox (13) closes once PR #2454 lands.

## Binding

- Dream: `docs/dreams/pyforge-steward.md`, the 2026-11-28 entry "nic comes from conda-forge".
- Epic: Epic 151. Ledger key `151-1-nic-comes-from-conda-forge`.

## Spec Change Log

- 2026-11-28: minted on the operator's "nic is available on conda-forge now" and "Do this task here".
- 2026-11-28 (review round 1): the operator ruled "Widen to all platforms" once the feedstock's PR #1 published linux-aarch64, osx-arm64 and win-arm64 builds. `nic` moves into the feature's own dependencies; the Never that forbade widening now forbids narrowing back; the local recipe is re-mirrored to the feedstock and built on linux-64 instead of being deferred; the residual-risk section names the unattended 0.18.0 bring-up.

## Criteria from v6 epics.md (Story 151.1)

As the operator of the estate,
I want `nic` to resolve from conda-forge, where its feedstock now publishes it,
So that the estate takes it from the channel every other conda-forge package comes from, at the version that channel serves.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward STEWRD-CAP-176 (realized; its nic-source text moves through a memlog decision); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `pixi.toml`, `pixi.lock`, `environment.yaml` (regenerated), `docs/governance/pin-policy.yaml` (the `nebari-infrastructure-core` channel row retires), `docs/reference/library-llms-full.md`, `docs/how-to/host-nebari.md`, `docs/tutorials/onboard-a-machine.md` and `docs/governance/machine-readiness.yaml` (the nkp profile's stated reason), `docs/dreams/pyforge-unifying-strategy.md` (the measured environment matrix), `recipes/nebari-infrastructure-core/recipe.yaml` and `conda-forge.yml` (re-mirrored to the feedstock), `.claude/skills/conda-forge-expert/**` (the closing retro)
**Spec:** `planning-artifacts/specs/spec-151-1-nic-comes-from-conda-forge.md`
**Given** `pixi.toml` takes `nebari-infrastructure-core` from the SelfExplainML channel at `>=0.14.0`, and the lock holds SelfExplainML 0.14.0 in four environments
**When** the pin drops the channel, raises the floor to `>=0.18.0` and moves into the feature's own dependencies, and the lock is re-solved with the pinned pixi
**Then** the four environments lock conda-forge's 0.18.0 on linux-64, the environments that also solve osx-arm64 and win-64 lock it there, and no other record moves
**And** `pixi run -e pyforge-steward nic version` prints 0.18.0 or later, and `pin-policy-check` stays green with the channel row gone
**Status:** done
