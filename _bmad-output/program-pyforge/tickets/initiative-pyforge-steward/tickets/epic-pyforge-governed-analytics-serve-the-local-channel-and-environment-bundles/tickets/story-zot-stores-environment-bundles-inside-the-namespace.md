---
id: 2
type: story
title: "zot stores environment bundles inside the namespace"
parent: epic-pyforge-governed-analytics-serve-the-local-channel-and-environment-bundles
covers: [GOVANL-CAP-3, GOVANL-REQ-21, GOVANL-REQ-22]
invariants: [INV-3, INV-4]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1, '227.5']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# zot stores environment bundles inside the namespace

## Description

zot 2.1.24 runs as a ClusterIP service backed by the zot-oci prefix, accepts pushes from nebi's account, and refuses clients outside platform-core.

## Requirements

- GOVANL-REQ-21 (FR-119): zot shall accept OCI pushes from nebi's account, backed by S3. ← GOVANL-CAP-3
- GOVANL-REQ-22 (FR-120): IF a client outside platform-core connects to zot, THEN NetworkPolicy shall refuse it. ← GOVANL-CAP-3

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target microshift -m "story_228_2"` exits 0: CHN-04 (nebi pushes a bundle to zot); CHN-05 (zot refuses clients outside platform-core); CHN-06 (zot keeps bundles across a restart); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_228_2`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### CHN-04 — nebi pushes a bundle to zot

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/channel_registry.feature` · `@story_228_2 @P0 @integration @estate_only`

- **Given** zot backed by the zot-oci prefix
- **When** nebi's service account pushes a workspace bundle
- **Then** the bundle can be pulled by digest

### CHN-05 — zot refuses clients outside platform-core

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/channel_registry.feature` · `@story_228_2 @P0 @security @negative @estate_only`

- **Given** a pod in platform-compute
- **When** it connects to the zot service
- **Then** the connection is refused

### CHN-06 — zot keeps bundles across a restart

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/channel_registry.feature` · `@story_228_2 @P2 @chaos`

- **Given** a pushed bundle
- **When** the zot pod is deleted and comes back
- **Then** the bundle can still be pulled

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_228_2"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | integration: CHN-04; security: CHN-05; chaos: CHN-06 |
| Priorities | P0: 2; P2: 1 |
| Targets | `microshift` in CI; `deployed` after a deploy (G5) |
| Identities | none (no sign-in) |
| Features | `channel_registry.feature` |
| Playwright | none |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target microshift -m "story_228_2"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_228_2 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-serve-the-local-channel-and-environment-bundles/epic-pyforge-governed-analytics-serve-the-local-channel-and-environment-bundles.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-5`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
