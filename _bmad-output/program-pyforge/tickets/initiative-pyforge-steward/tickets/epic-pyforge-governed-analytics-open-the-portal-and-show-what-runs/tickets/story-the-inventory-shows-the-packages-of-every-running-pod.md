---
id: 3
type: story
title: "The inventory shows the packages of every running pod"
parent: epic-pyforge-governed-analytics-open-the-portal-and-show-what-runs
covers: [GOVANL-CAP-6, GOVANL-REQ-34, GOVANL-REQ-35, GOVANL-REQ-36]
invariants: [INV-7, INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [2, '226.3']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The inventory shows the packages of every running pod

## Description

With `enable_nebi_pkg_inventory` on, operators see per pod the packages of its manifest, read through a read-only Role and each image's health port; mismatches come first; a denied read is a notice.

## Requirements

- GOVANL-REQ-34 (FR-132): WHEN enable_nebi_pkg_inventory is ON, the inventory shall list per pod the packages of its manifest, read through a read-only API role. ← GOVANL-CAP-6
- GOVANL-REQ-35 (FR-133): The inventory shall mark a pod whose manifest differs from its lock. ← GOVANL-CAP-6
- GOVANL-REQ-36 (FR-134): IF the API read is denied or times out, THEN the inventory shall say so and return 200, not an error page. ← GOVANL-CAP-6

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_231_3 and flag_on"` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_231_3 and flag_off"` each exit 0: INV-01 (The inventory lists each pod's packages); INV-02 (A pod whose manifest differs from its lock is marked first); INV-03 (A denied API read gives a notice, not an error); INV-04 (The inventory is absent when the switch is off); INV-05 (A non-operator cannot open the inventory); INV-06 (The inventory loads 500 pods in 3 seconds); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_231_3`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### INV-01 — The inventory lists each pod's packages

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/package_inventory.feature` · `@story_231_3 @P0 @e2e @flag_on @estate_only`

- **Given** enable_nebi_pkg_inventory is on
- **When** ga-ops opens the inventory
- **Then** each running pod has a row
- **And** expanding a row lists the packages of its manifest

### INV-02 — A pod whose manifest differs from its lock is marked first

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/package_inventory.feature` · `@story_231_3 @P0 @e2e @flag_on @estate_only`

- **Given** enable_nebi_pkg_inventory is on
- **And** one pod runs an image whose manifest differs from its lock
- **When** ga-ops opens the inventory
- **Then** that pod's row is marked as a mismatch
- **And** it is the first row

### INV-03 — A denied API read gives a notice, not an error

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/package_inventory.feature` · `@story_231_3 @P0 @integration @negative @flag_on @estate_only`

- **Given** enable_nebi_pkg_inventory is on
- **And** the portal's Role cannot list pods
- **When** ga-ops opens the inventory
- **Then** the page returns 200
- **And** it says the inventory is unavailable

### INV-04 — The inventory is absent when the switch is off

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/package_inventory.feature` · `@story_231_3 @P0 @e2e @flag_off`

- **Given** enable_nebi_pkg_inventory is off
- **When** ga-ops opens the inventory URL
- **Then** the response is 404

### INV-05 — A non-operator cannot open the inventory

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/package_inventory.feature` · `@story_231_3 @P1 @security @negative @flag_on`

- **Given** enable_nebi_pkg_inventory is on
- **When** ga-ds opens the inventory
- **Then** the denied page is shown

### INV-06 — The inventory loads 500 pods in 3 seconds

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/package_inventory.feature` · `@story_231_3 @P2 @perf @flag_on @estate_only`

- **Given** enable_nebi_pkg_inventory is on
- **And** 500 pods with manifests
- **When** ga-ops opens the inventory
- **Then** the table is loaded within 3 seconds at P95

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | `enable_nebi_pkg_inventory` |
| Provider | django-waffle |
| Production default | FALSE |
| Legacy (OFF) path | no inventory page; its URL returns 404 |
| Cleanup criteria | retained as an operations switch; reviewed 14 days after GA and recorded as kept |
| pytest, ON | `-m "story_231_3 and flag_on"`: INV-01, INV-02, INV-03, INV-05, INV-06 |
| pytest, OFF | `-m "story_231_3 and flag_off"`: INV-04 |
| Playwright | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/playwright-specs/package_inventory.spec.md`, run in both states |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | `enable_nebi_pkg_inventory` on: INV-01, INV-02, INV-03, INV-05, INV-06 |
| OFF state | `enable_nebi_pkg_inventory` off, legacy path intact: INV-04 |
| Levels | integration: INV-03; e2e: INV-01, INV-02, INV-04; perf: INV-06; security: INV-05 |
| Priorities | P0: 4; P1: 1; P2: 1 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-ds`, `ga-ops` |
| Features | `package_inventory.feature` |
| Playwright | `package_inventory.spec.md` |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_231_3 and flag_on"
$RUN acceptance -- --target ci -m "story_231_3 and flag_off"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_231_3 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-open-the-portal-and-show-what-runs/epic-pyforge-governed-analytics-open-the-portal-and-show-what-runs.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-24`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
