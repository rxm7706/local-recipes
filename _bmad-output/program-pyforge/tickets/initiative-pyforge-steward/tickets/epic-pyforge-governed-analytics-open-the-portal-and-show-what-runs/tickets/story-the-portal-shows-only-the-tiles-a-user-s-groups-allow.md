---
id: 2
type: story
title: "The portal shows only the tiles a user's groups allow"
parent: epic-pyforge-governed-analytics-open-the-portal-and-show-what-runs
covers: [GOVANL-CAP-6, GOVANL-REQ-33]
invariants: [INV-7, INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The portal shows only the tiles a user's groups allow

## Description

With `enable_nebari_portal_nav` on, the portal home shows service tiles filtered by group with their health state; off, the existing navigation.

## Requirements

- GOVANL-REQ-33 (FR-131): WHEN enable_nebari_portal_nav is ON, the portal shall show only tiles the user's groups allow; WHEN OFF, the existing navigation. ← GOVANL-CAP-6

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_231_2 and flag_on"` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_231_2 and flag_off"` each exit 0: PRT-05 (Tiles show only what the user's groups allow); PRT-06 (The existing navigation stays when the switch is off); PRT-07 (A down service shows its state on its tile); PRT-08 (The portal home meets WCAG 2.2 AA); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_231_2`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### PRT-05 — Tiles show only what the user's groups allow

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_2 @P0 @e2e @flag_on`

- **Given** enable_nebari_portal_nav is on
- **When** ga-bi opens the portal home
- **Then** the Superset tile is shown
- **And** the JupyterHub and Airflow tiles are absent

### PRT-06 — The existing navigation stays when the switch is off

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_2 @P0 @e2e @flag_off`

- **Given** enable_nebari_portal_nav is off
- **When** ga-bi opens the portal home
- **Then** the existing navigation is shown
- **And** no service tile is present

### PRT-07 — A down service shows its state on its tile

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_2 @P1 @e2e @flag_on`

- **Given** enable_nebari_portal_nav is on
- **And** Superset's health endpoint fails
- **When** ga-bi opens the portal home
- **Then** the Superset tile shows Down with an icon and the word

### PRT-08 — The portal home meets WCAG 2.2 AA

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/portal_oidc_login.feature` · `@story_231_2 @P1 @a11y @flag_on`

- **Given** enable_nebari_portal_nav is on
- **When** axe scans the portal home
- **Then** there is no serious or critical violation

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | `enable_nebari_portal_nav` |
| Provider | django-waffle |
| Production default | FALSE |
| Legacy (OFF) path | the existing Django navigation, unchanged |
| Cleanup criteria | remove the switch 14 days after Wave 2B GA with no rollback in that window |
| pytest, ON | `-m "story_231_2 and flag_on"`: PRT-05, PRT-07, PRT-08 |
| pytest, OFF | `-m "story_231_2 and flag_off"`: PRT-06 |
| Playwright | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/playwright-specs/portal_oidc_login.spec.md`, run in both states |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | `enable_nebari_portal_nav` on: PRT-05, PRT-07, PRT-08 |
| OFF state | `enable_nebari_portal_nav` off, legacy path intact: PRT-06 |
| Levels | e2e: PRT-05, PRT-06, PRT-07; a11y: PRT-08 |
| Priorities | P0: 2; P1: 2 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-bi` |
| Features | `portal_oidc_login.feature` |
| Playwright | `portal_oidc_login.spec.md` |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_231_2 and flag_on"
$RUN acceptance -- --target ci -m "story_231_2 and flag_off"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_231_2 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-open-the-portal-and-show-what-runs/epic-pyforge-governed-analytics-open-the-portal-and-show-what-runs.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-2`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
