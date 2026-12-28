---
id: 2
type: story
title: "Data scientists publish apps to their group under the theme"
parent: epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps
covers: [GOVANL-CAP-8, GOVANL-REQ-44, GOVANL-REQ-45]
invariants: [INV-1, INV-5, INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Data scientists publish apps to their group under the theme

## Description

jhub-apps 2026.11.1 with jupyterlab-jhub-apps and nebari-jupyterhub-theme; the estate overlay disables public sharing; themed pages meet WCAG 2.2 AA.

## Requirements

- GOVANL-REQ-44 (FR-142): jhub-apps shall publish an app shared by group, with the public toggle disabled by the estate overlay. ← GOVANL-CAP-8
- GOVANL-REQ-45 (FR-143): The hub pages shall carry the theme and meet WCAG 2.2 AA. ← GOVANL-CAP-8

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_233_2"` exits 0: APP-01 (A published app is opened by a colleague in the group); APP-02 (Public sharing is absent in the estate); APP-03 (A user outside the group cannot open the app); APP-04 (The themed hub pages meet WCAG 2.2 AA); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_233_2`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### APP-01 — A published app is opened by a colleague in the group

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/jhub_apps_launch.feature` · `@story_233_2 @P0 @e2e`

- **Given** ga-ds's running server
- **When** ga-ds publishes a Panel app shared with group ds
- **And** ga-ds2 opens it
- **Then** the app loads for ga-ds2

### APP-02 — Public sharing is absent in the estate

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/jhub_apps_launch.feature` · `@story_233_2 @P0 @security @estate_only`

- **Given** the estate overlay
- **When** ga-ds opens the share panel of an app
- **Then** only groups can be chosen
- **And** no public option is shown

### APP-03 — A user outside the group cannot open the app

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/jhub_apps_launch.feature` · `@story_233_2 @P1 @security @negative`

- **Given** an app shared with group ds
- **When** ga-bi opens its URL
- **Then** access is refused

### APP-04 — The themed hub pages meet WCAG 2.2 AA

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/jhub_apps_launch.feature` · `@story_233_2 @P2 @a11y`

- **Given** the theme installed
- **When** axe scans the home, spawner and apps pages
- **Then** there is no serious or critical violation

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_233_2"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | e2e: APP-01; security: APP-02, APP-03; a11y: APP-04 |
| Priorities | P0: 2; P1: 1; P2: 1 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-bi`, `ga-ds`, `ga-ds2` |
| Features | `jhub_apps_launch.feature` |
| Playwright | `jhub_apps_launch.spec.md` |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_233_2"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_233_2 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps/epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-21`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
