---
id: 1
type: story
title: "The local channel is published to S3 and solvable"
parent: epic-pyforge-governed-analytics-serve-the-local-channel-and-environment-bundles
covers: [GOVANL-CAP-3, GOVANL-REQ-19, GOVANL-REQ-20]
invariants: [INV-3, INV-4]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['226.5', '227.3']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The local channel is published to S3 and solvable

## Description

CI publishes the local channel with `rattler-index s3`, writing repodata, its zst form and shards; pixi resolves it from the overlay's URL; a failed publish leaves the index as it was.

## Requirements

- GOVANL-REQ-19 (FR-117): WHEN CI publishes, rattler-index s3 shall write repodata, its zst form and sharded index to the channel prefix. ← GOVANL-CAP-3
- GOVANL-REQ-20 (FR-118): pixi shall resolve the local channel from the URL the overlay names. ← GOVANL-CAP-3

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_228_1"` exits 0: CHN-01 (Publishing indexes the channel in S3); CHN-02 (pixi solves from the S3 channel); CHN-03 (A publish without credentials leaves the index unchanged); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_228_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### CHN-01 — Publishing indexes the channel in S3

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/channel_registry.feature` · `@story_228_1 @P0 @integration @estate_only`

- **Given** a local channel with built packages
- **When** CI runs rattler-index s3 against the channel prefix
- **Then** repodata.json, its zst form and the sharded index exist under the prefix

### CHN-02 — pixi solves from the S3 channel

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/channel_registry.feature` · `@story_228_1 @P0 @integration @estate_only`

- **Given** the channel URL from the overlay
- **When** pixi solves an image environment that needs a local package
- **Then** the local package resolves from the S3 channel

### CHN-03 — A publish without credentials leaves the index unchanged

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/channel_registry.feature` · `@story_228_1 @P1 @integration @negative @estate_only`

- **Given** a published channel
- **When** a publish runs with no S3 credentials
- **Then** it exits non-zero
- **And** the previous repodata.json is unchanged

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_228_1"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | integration: CHN-01, CHN-02, CHN-03 |
| Priorities | P0: 2; P1: 1 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | none (no sign-in) |
| Features | `channel_registry.feature` |
| Playwright | none |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_228_1"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_228_1 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-serve-the-local-channel-and-environment-bundles/epic-pyforge-governed-analytics-serve-the-local-channel-and-environment-bundles.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-5`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
