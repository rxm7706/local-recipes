---
id: 4
type: story
title: "The overlay contract refuses a broken overlay"
parent: epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest
covers: [GOVANL-CAP-2, GOVANL-REQ-14, GOVANL-REQ-15, GOVANL-REQ-16, GOVANL-REQ-17]
invariants: [INV-1, INV-5, INV-6, INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The overlay contract refuses a broken overlay

## Description

`overlay.schema.json` lists every overlay key; the pre-apply check validates; the boundary check refuses estate values outside `deploy/overlays/estate/`; `deploy/overlays/reference` and the single-namespace component render in CI.

## Requirements

- GOVANL-REQ-14 (FR-112): A schema shall list every overlay key. ← GOVANL-CAP-2
- GOVANL-REQ-15 (FR-113): The pre-apply check shall refuse a missing or malformed overlay key by name. ← GOVANL-CAP-2
- GOVANL-REQ-16 (FR-114): IF an estate-specific value appears outside deploy/overlays/estate/, THEN the boundary check shall fail with file and line. ← GOVANL-CAP-2
- GOVANL-REQ-17 (FR-115): The single-namespace overlay shall render the same workload-runner account and NetworkPolicies as the two-namespace base. ← GOVANL-CAP-2

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_227_4"` exits 0: OVL-01 (The reference overlay validates and renders); OVL-02 (A missing overlay key is refused by name); OVL-03 (An estate value outside the overlay fails with file and line); OVL-04 (The single-namespace overlay keeps the same isolation); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_227_4`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### OVL-01 — The reference overlay validates and renders

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/overlay_contract.feature` · `@story_227_4 @P0 @contract @ci_only`

- **Given** deploy/overlays/reference
- **When** the pre-apply check validates it against overlay.schema.json and renders it
- **Then** validation passes
- **And** the render contains no estate value

### OVL-02 — A missing overlay key is refused by name

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/overlay_contract.feature` · `@story_227_4 @P0 @contract @negative @ci_only`

- **Given** an overlay without the key oidc.groups_claim
- **When** the pre-apply check runs
- **Then** it exits non-zero
- **And** it names oidc.groups_claim

### OVL-03 — An estate value outside the overlay fails with file and line

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/overlay_contract.feature` · `@story_227_4 @P0 @contract @negative @ci_only`

- **Given** an estate host name written in deploy/base
- **When** the boundary check runs
- **Then** it exits non-zero
- **And** it prints the file and line

### OVL-04 — The single-namespace overlay keeps the same isolation

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/overlay_contract.feature` · `@story_227_4 @P1 @contract @ci_only`

- **Given** the reference overlay with the single-namespace component
- **When** it is rendered
- **Then** it has the workload-runner account with no token mount
- **And** it has the same NetworkPolicies selected by pod label

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_227_4"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | contract: OVL-01, OVL-02, OVL-03, OVL-04 |
| Priorities | P0: 3; P1: 1 |
| Targets | `ci` in CI |
| Identities | none (no sign-in) |
| Features | `overlay_contract.feature` |
| Playwright | none |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_227_4"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-16`, `pyforge-governed-analytics:AD-4`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
