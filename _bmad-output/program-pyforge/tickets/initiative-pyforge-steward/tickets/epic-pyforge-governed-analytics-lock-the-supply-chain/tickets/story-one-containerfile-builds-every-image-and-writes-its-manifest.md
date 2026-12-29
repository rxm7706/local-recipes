---
id: 3
type: story
title: "One Containerfile builds every image and writes its manifest"
parent: epic-pyforge-governed-analytics-lock-the-supply-chain
covers: [GOVANL-CAP-1, GOVANL-REQ-4, GOVANL-REQ-5]
invariants: [INV-3, INV-8, INV-9]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1, 2, 6]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# One Containerfile builds every image and writes its manifest

## Description

`Containerfile.pixi-ubi9` installs a lock in a builder stage, writes `/etc/pkg-manifest.json`, and ships a UBI9-minimal runtime that runs as any UID in group 0.

## Requirements

- GOVANL-REQ-4 (FR-102): Every image shall build from Containerfile.pixi-ubi9 and a pixi.lock, and write the package-manifest JSON. ← GOVANL-CAP-1
- GOVANL-REQ-5 (FR-103): Every image shall run as an arbitrary UID in group 0 with writable paths group-owned by 0. ← GOVANL-CAP-1

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_226_3"` exits 0: SUP-06 (Every image writes its package manifest); SUP-07 (Every image runs as an arbitrary UID in group 0); SUP-08 (The manifest matches the lock it was built from); SUP-15 (An image that writes a root-owned path fails the arbitrary-UID check); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_226_3`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### SUP-06 — Every image writes its package manifest

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_3 @P0 @contract @ci_only`

- **Given** an image built from Containerfile.pixi-ubi9 and a lock
- **When** the image's `/etc/pkg-manifest.json` is read
- **Then** it has schema 1, the image name and the lock's sha256
- **And** it lists every package of the lock with name, version, build and channel

### SUP-07 — Every image runs as an arbitrary UID in group 0

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_3 @P0 @admission @ci_only`

- **Given** an image built from Containerfile.pixi-ubi9
- **When** it is started with a random UID above 1000000 and group 0
- **Then** its entrypoint starts
- **And** it can write to every path its service writes

### SUP-08 — The manifest matches the lock it was built from

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_3 @P1 @contract @ci_only`

- **Given** an image and the lock it was built from
- **When** the manifest's lock hash is compared with the lock file
- **Then** they are equal

### SUP-15 — An image that writes a root-owned path fails the arbitrary-UID check

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/supply_chain.feature` · `@story_226_3 @P0 @admission @negative @ci_only`

- **Given** an image whose entrypoint writes to a path owned by root:root
- **When** the container test starts it as an arbitrary UID in group 0
- **Then** the container test fails
- **And** the message names the path

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Build-time: this Story adds no runtime code path; nothing to switch. Its checks run in CI on every PR. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_226_3"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| States | one; build-time, no runtime path to switch |
| Levels | contract: SUP-06, SUP-08; admission: SUP-07, SUP-15 |
| Priorities | P0: 3; P1: 1 |
| Targets | `ci` in CI |
| Identities | none (no sign-in) |
| Features | `supply_chain.feature` |
| Playwright | none |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_226_3"
$RUN admission -- --target microshift
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-lock-the-supply-chain/epic-pyforge-governed-analytics-lock-the-supply-chain.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-7`, `pyforge-governed-analytics:AD-24`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- This Story waits on 226.1, 226.2 and 226.6. The scans of 226.6 land before the first image. Admission runs `--target microshift` against a client test namespace on a real cluster; CI starts no privileged container.
