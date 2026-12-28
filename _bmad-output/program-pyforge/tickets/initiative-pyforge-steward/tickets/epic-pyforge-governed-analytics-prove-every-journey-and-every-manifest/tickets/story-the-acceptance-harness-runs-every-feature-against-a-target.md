---
id: 1
type: story
title: "The acceptance harness runs every feature against a target"
parent: epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest
covers: [GOVANL-CAP-2, GOVANL-REQ-9, GOVANL-REQ-10]
invariants: [INV-1, INV-5, INV-6, INV-12]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['226.1']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The acceptance harness runs every feature against a target

## Description

The Wave 0 test-harness Story: pytest, pytest-bdd and pytest-playwright with page objects from the UX selector contract, fixtures, the tag check, JUnit and HTML reports with traces, retries with a flake report, and `--target ci|microshift|deployed`.

## Requirements

- GOVANL-REQ-9 (FR-107): The harness shall run every .feature file against a --target of ci, microshift or deployed. ← GOVANL-CAP-2
- GOVANL-REQ-10 (FR-108): The harness shall report every scenario that lacks a Story, level, priority or flag-state tag, and fail the run. ← GOVANL-CAP-2

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_227_1"` exits 0: HAR-01 (An unimplemented scenario runs red); HAR-02 (A scenario without its tags fails the run); HAR-03 (Each run writes a report readers can trace); HAR-04 (A retried pass is reported as a flake); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_227_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### HAR-01 — An unimplemented scenario runs red

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_1 @P0 @unit @ci_only`

- **Given** a feature file whose steps have no implementation
- **When** the acceptance suite runs with --target ci
- **Then** the scenario fails as not implemented
- **And** the run exits non-zero

### HAR-02 — A scenario without its tags fails the run

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_1 @P0 @unit @negative @ci_only`

- **Given** a scenario with no story, priority or level tag
- **When** the suite collects scenarios
- **Then** collection fails
- **And** the report names the scenario and each missing tag

### HAR-03 — Each run writes a report readers can trace

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_1 @P1 @unit @ci_only`

- **Given** a run of three scenarios
- **When** the run ends
- **Then** a JUnit file and an HTML report exist
- **And** each result carries its story, priority, level and flag tags
- **And** each failure keeps a Playwright trace

### HAR-04 — A retried pass is reported as a flake

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/test_harness.feature` · `@story_227_1 @P2 @unit @ci_only`

- **Given** a scenario that fails once and then passes
- **When** the run ends with retries on
- **Then** the flake report lists the scenario
- **And** the flake rate is printed

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Build-time: this Story adds no runtime code path; nothing to switch. Its checks run in CI on every PR. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_227_1"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| States | one; build-time, no runtime path to switch |
| Levels | unit: HAR-01, HAR-02, HAR-03, HAR-04 |
| Priorities | P0: 2; P1: 1; P2: 1 |
| Targets | `ci` in CI |
| Identities | none (no sign-in) |
| Features | `test_harness.feature` |
| Playwright | none |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_227_1"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest/epic-pyforge-governed-analytics-prove-every-journey-and-every-manifest.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-13`, `pyforge-governed-analytics:AD-14`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
