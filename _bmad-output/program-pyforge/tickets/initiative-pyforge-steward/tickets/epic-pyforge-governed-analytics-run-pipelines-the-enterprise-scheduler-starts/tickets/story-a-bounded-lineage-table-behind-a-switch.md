---
id: 3
type: story
title: "A bounded lineage table behind a switch"
parent: epic-pyforge-governed-analytics-run-pipelines-the-enterprise-scheduler-starts
covers: [GOVANL-CAP-9, GOVANL-REQ-54]
invariants: [INV-4, INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [2, '231.1']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: low
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# A bounded lineage table behind a switch

## Description

`packages/platform-lineage-receiver/` stores events in a partitioned JSONB table when `enable_openlineage_receiver` is on and drops partitions older than 90 days; no graph UI.

## Requirements

- GOVANL-REQ-54 (FR-152): WHEN enable_openlineage_receiver is ON, events shall also land in a partitioned JSONB table whose partitions older than 90 days drop. ← GOVANL-CAP-9

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_234_3 and flag_on"` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_234_3 and flag_off"` each exit 0: LIN-04 (The receiver stores events when the switch is on); LIN-05 (Partitions older than 90 days are dropped); LIN-06 (Only S3 is written when the switch is off); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_234_3`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### LIN-04 — The receiver stores events when the switch is on

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/lineage.feature` · `@story_234_3 @P2 @integration @flag_on @estate_only`

- **Given** enable_openlineage_receiver is on
- **When** a DAG runs
- **Then** its events are rows in the lineage table
- **And** the S3 objects are still written

### LIN-05 — Partitions older than 90 days are dropped

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/lineage.feature` · `@story_234_3 @P2 @integration @flag_on @estate_only`

- **Given** enable_openlineage_receiver is on
- **And** a partition 91 days old
- **When** the retention job runs
- **Then** that partition is gone

### LIN-06 — Only S3 is written when the switch is off

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/lineage.feature` · `@story_234_3 @P2 @integration @flag_off @estate_only`

- **Given** enable_openlineage_receiver is off
- **When** a DAG runs
- **Then** no lineage row is written
- **And** the S3 objects are written

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | `enable_openlineage_receiver` |
| Provider | django-waffle |
| Production default | FALSE |
| Legacy (OFF) path | OpenLineage to S3 only; no table is written |
| Cleanup criteria | kept as a toggle; reviewed 14 days after GA and recorded |
| pytest, ON | `-m "story_234_3 and flag_on"`: LIN-04, LIN-05 |
| pytest, OFF | `-m "story_234_3 and flag_off"`: LIN-06 |
| Playwright | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/playwright-specs/lineage.spec.md`, run in both states |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | `enable_openlineage_receiver` on: LIN-04, LIN-05 |
| OFF state | `enable_openlineage_receiver` off, legacy path intact: LIN-06 |
| Levels | integration: LIN-04, LIN-05, LIN-06 |
| Priorities | P2: 3 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | none (no sign-in) |
| Features | `lineage.feature` |
| Playwright | `lineage.spec.md` |
| Risk | low; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_234_3 and flag_on"
$RUN acceptance -- --target ci -m "story_234_3 and flag_off"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_234_3 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-run-pipelines-the-enterprise-scheduler-starts/epic-pyforge-governed-analytics-run-pipelines-the-enterprise-scheduler-starts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-6`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
