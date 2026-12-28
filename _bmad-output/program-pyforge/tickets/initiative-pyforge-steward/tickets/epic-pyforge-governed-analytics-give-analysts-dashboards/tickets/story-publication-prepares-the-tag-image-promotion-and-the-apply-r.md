---
id: 2
type: story
title: "Publication prepares the tag, image promotion and the apply runbook"
parent: epic-pyforge-governed-analytics-give-analysts-dashboards
covers: [GOVANL-CAP-2, GOVANL-REQ-87]
invariants: [INV-10, INV-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['227.6', 1]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Publication prepares the tag, image promotion and the apply runbook

## Description

The publication Story prepares tag `pyforge-governed-analytics-2026.12.28`, image promotion and the `oc apply -k` runbook. Publishing itself stays the operator's act.

## Requirements

- GOVANL-REQ-87 (FR-185): The publication Story shall prepare tag pyforge-governed-analytics-2026.12.28, image promotion and the oc apply -k runbook. ← GOVANL-CAP-2

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_236_2"` exits 0: SST-06 (The publication runbook names the tag, the images and oc apply -k); SST-07 (Image promotion is listed without being applied); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_236_2`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### SST-06 — The publication runbook names the tag, the images and oc apply -k

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/superset_dashboard.feature` · `@story_236_2 @P0 @contract @ci_only`

- **Given** Wave 2 complete and the rehearsal signed
- **When** the publication runbook is read
- **Then** it names tag pyforge-governed-analytics-2026.12.28
- **And** it names each image digest and `oc apply -k deploy/overlays/estate`

### SST-07 — Image promotion is listed without being applied

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/superset_dashboard.feature` · `@story_236_2 @P1 @contract @ci_only`

- **Given** the Wave 2 images
- **When** the promotion list is written
- **Then** each image is named with its digest
- **And** no tag is pushed and no overlay is applied by this Story

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Build-time: this Story prepares a runbook and a promotion list; nothing to switch. Publishing stays the operator's act. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_236_2"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| States | one; build-time, no runtime path to switch |
| Levels | contract: SST-06, SST-07 |
| Priorities | P0: 1; P1: 1 |
| Targets | `ci` in CI |
| Identities | none (no sign-in) |
| Features | `superset_dashboard.feature` |
| Playwright | none |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_236_2"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-give-analysts-dashboards/epic-pyforge-governed-analytics-give-analysts-dashboards.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- This Story waits on 227.6 and 236.1, and on the operator's approval of its wording. `refined: false` until that approval. The operator publishes; this Story only prepares the tag, the promotion list and the runbook.
