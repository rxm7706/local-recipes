---
id: 3
type: story
title: "The admission tier proves every manifest under restricted-v2"
parent: epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest
covers: [GOVANL-CAP-2, GOVANL-REQ-12, GOVANL-REQ-13]
invariants: [INV-1, INV-5, INV-6, INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1, '226.3']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: true
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The admission tier proves every manifest under restricted-v2

## Description

Every render of the base and each overlay is applied in a client test namespace on a real cluster under restricted-v2; a fixed UID, privilege, a capability or a cluster-scoped kind is refused by name; CI starts no privileged container.

## Requirements

- GOVANL-REQ-12 (FR-110): Every rendered manifest of the base and each overlay shall be admitted under restricted-v2 in a client test namespace on a real cluster. ← GOVANL-CAP-2
- GOVANL-REQ-13 (FR-111): IF a manifest sets a fixed UID, privilege, a capability or a cluster-scoped kind, THEN the admission tier shall fail and name it. ← GOVANL-CAP-2

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_227_3"` exits 0: ADM-01 (Every rendered manifest is admitted under restricted-v2); ADM-02 (A fixed UID is refused by name); ADM-03 (A cluster-scoped object is refused by name); ADM-04 (The admission tier runs in a client test namespace and CI starts no privileged container); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_227_3`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### ADM-01 — Every rendered manifest is admitted under restricted-v2

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/platform_admission.feature` · `@story_227_3 @P0 @admission`

- **Given** the base, the reference overlay and the estate overlay rendered with oc kustomize
- **When** each is applied in the client test namespace with the restricted-v2 SCC
- **Then** every object is admitted
- **And** every pod reaches Ready

### ADM-02 — A fixed UID is refused by name

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/platform_admission.feature` · `@story_227_3 @P0 @admission @negative`

- **Given** a Deployment that sets runAsUser 1000
- **When** the admission tier applies it
- **Then** it is refused
- **And** the report names the Deployment and the field

### ADM-03 — A cluster-scoped object is refused by name

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/platform_admission.feature` · `@story_227_3 @P0 @admission @negative`

- **Given** a rendered ClusterRole in any overlay
- **When** the admission tier scans the render
- **Then** the tier fails
- **And** the report names the ClusterRole

### ADM-04 — The admission tier runs in a client test namespace and CI starts no privileged container

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/platform_admission.feature` · `@story_227_3 @P2 @admission`

- **Given** a client test namespace on a real cluster
- **When** the admission tier starts with --target microshift
- **Then** it applies the render to the named test namespace
- **And** the runner starts no privileged container

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_227_3"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | admission: ADM-01, ADM-02, ADM-03, ADM-04 |
| Priorities | P0: 3; P2: 1 |
| Targets | `microshift` (client test namespace) in CI; `deployed` after a deploy (G5) |
| Identities | none (no sign-in) |
| Features | `platform_admission.feature` |
| Playwright | none |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_227_3"
$RUN admission -- --target microshift
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_227_3 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-1`, `pyforge-governed-analytics:AD-4`, `pyforge-governed-analytics:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the Stories named in `after`. `--target microshift` talks to a client test namespace on a real cluster. CI starts no privileged container and does not start MicroShift.
