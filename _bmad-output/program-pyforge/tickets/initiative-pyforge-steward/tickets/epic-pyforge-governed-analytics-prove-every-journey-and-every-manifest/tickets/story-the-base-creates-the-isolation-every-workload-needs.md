---
id: 5
type: story
title: "The base creates the isolation every workload needs"
parent: epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest
covers: [GOVANL-CAP-2, GOVANL-REQ-18]
invariants: [INV-1, INV-5, INV-6, INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [4]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The base creates the isolation every workload needs

## Description

`deploy/base` creates `workload-runner` without a token mount, default-deny NetworkPolicies in both namespaces with the compute allow-list, and the enterprise CA bundle.

## Requirements

- GOVANL-REQ-18 (FR-116): The base shall create workload-runner without a token mount, default-deny NetworkPolicies and the CA bundle. ← GOVANL-CAP-2

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target microshift -m "story_227_5"` exits 0: ADM-05 (workload-runner pods hold no API token); ADM-06 (Default deny blocks unlisted egress from compute); ADM-07 (Services verify TLS to managed services with the CA bundle); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_227_5`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### ADM-05 — workload-runner pods hold no API token

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/platform_admission.feature` · `@story_227_5 @P0 @security @estate_only`

- **Given** a pod in platform-compute running as workload-runner
- **When** it looks for a service account token and calls the Kubernetes API
- **Then** no token is mounted
- **And** the API call is refused

### ADM-06 — Default deny blocks unlisted egress from compute

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/platform_admission.feature` · `@story_227_5 @P0 @security @negative @estate_only`

- **Given** a pod in platform-compute
- **When** it connects to the platform PostgreSQL host and to an unlisted address
- **Then** both connections fail
- **And** a connection to the S3 endpoint succeeds

### ADM-07 — Services verify TLS to managed services with the CA bundle

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/platform_admission.feature` · `@story_227_5 @P1 @integration @estate_only`

- **Given** the enterprise CA bundle mounted in platform-core
- **When** a service connects to PostgreSQL with sslmode verify-full
- **Then** the connection succeeds
- **And** without the bundle it fails on certificate verification

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_227_5"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | integration: ADM-07; security: ADM-05, ADM-06 |
| Priorities | P0: 2; P1: 1 |
| Targets | `microshift` in CI; `deployed` after a deploy (G5) |
| Identities | none (no sign-in) |
| Features | `platform_admission.feature` |
| Playwright | none |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target microshift -m "story_227_5"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_227_5 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-4`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
