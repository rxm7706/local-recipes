---
id: 6
type: story
title: "The operator rehearses the deployed estate by hand once"
parent: epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest
covers: [GOVANL-CAP-2, GOVANL-REQ-84, GOVANL-REQ-85, GOVANL-REQ-86]
invariants: [INV-1, INV-5, INV-6, INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [5]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: true
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The operator rehearses the deployed estate by hand once

## Description

After Waves 1 and 2 land, the operator runs the acceptance suite against the deployed estate, then walks each journey by hand once. The rehearsal includes the NFR-9 disaster-recovery rehearsal, or a dated record says why it waits.

## Requirements

- GOVANL-REQ-84 (FR-182): WHEN release v1 is gated, the operator shall run the acceptance suite on the deployed estate and walk each journey by hand once. ← GOVANL-CAP-2
- GOVANL-REQ-85 (FR-183): The rehearsal shall include an NFR-9 disaster-recovery rehearsal. ← GOVANL-CAP-2
- GOVANL-REQ-86 (FR-184): WHEN the NFR-9 rehearsal cannot run, the rehearsal record shall say why it waits. ← GOVANL-CAP-2

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target deployed -m "story_227_6"` exits 0: HAR-11 (The suite runs on the deployed estate); HAR-12 (Each journey is walked by hand once); HAR-13 (NFR-9 is rehearsed or the wait is recorded); a signed rehearsal record, committed by the operator, is what the command checks. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_227_6`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### HAR-11 — The suite runs on the deployed estate

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_6 @P0 @integration @deployed_only`

- **Given** release v1 deployed on the estate
- **When** the operator runs the acceptance suite with --target deployed
- **Then** the run exits 0
- **And** the JUnit report names every v1 Story

### HAR-12 — Each journey is walked by hand once

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_6 @P1 @e2e @deployed_only`

- **Given** the deployed suite has passed
- **When** the operator walks each journey UJ-1 to UJ-11 by hand once
- **Then** the signed rehearsal record names each journey and its outcome

### HAR-13 — NFR-9 is rehearsed or the wait is recorded

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_6 @P1 @contract @deployed_only`

- **Given** the hand walk is recorded
- **When** the NFR-9 disaster-recovery rehearsal runs, or cannot run
- **Then** the signed record holds the rehearsal result, or a dated reason why it waits

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Build-time: this Story is a signed rehearsal of the deployed estate; nothing to switch. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_227_6"`, one state; the operator signs the record |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| States | one; the operator's hand rehearsal |
| Levels | integration: HAR-11; e2e: HAR-12; contract: HAR-13 |
| Priorities | P0: 1; P1: 2 |
| Targets | `deployed` after a deploy (G5); `deployed-test` for mutating checks |
| Identities | IAM test users (TB-2) |
| Features | `test_harness.feature` |
| Playwright | none |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_227_6 and not mutating"
# the operator signs the rehearsal record; the gate reads that commit
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- This Story's ticket after is 227.5 so Epic 227 does not wait on later Epic 236. The operator runs it after Waves 1 and 2 (236.1 landed) and 227.5, and after approving its wording. `refined: false` until that approval. The operator provides TB-2 identities for `deployed`. HITL: the operator runs the rehearsal.
