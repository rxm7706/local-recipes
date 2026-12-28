---
id: 4
type: story
title: "Each service migrates and runs on SQLite"
parent: epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer
covers: [GOVANL-CAP-14, GOVANL-REQ-73, GOVANL-REQ-74]
invariants: [INV-6, INV-11, INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [2, '233.1', '234.1', '236.1']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Each service migrates and runs on SQLite

## Description

dev-init migrates one SQLite file per service in WAL mode (Django, JupyterHub, Airflow 3, Superset), a smoke journey proves each, and the developer guide records each project's SQLite limit from research Q9.

## Requirements

- GOVANL-REQ-73 (FR-171): Django, JupyterHub, Airflow 3 and Superset shall each migrate an empty SQLite file and pass a smoke scenario. ← GOVANL-CAP-14
- GOVANL-REQ-74 (FR-172): The developer guide shall state each SQLite limit that research Q9 records. ← GOVANL-CAP-14

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target local -m "story_239_4"` exits 0: DSK-12 (Each service migrates an empty SQLite file); DSK-13 (Each service passes its smoke check on SQLite); DSK-14 (The developer guide states each SQLite limit); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_239_4"` exits 0 for the docs check.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_239_4`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### DSK-12 — Each service migrates an empty SQLite file

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_4 @P0 @integration @local_only`

- **Given** an empty .ga-dev/data folder
- **When** `pixi run dev-init` runs
- **Then** Django, JupyterHub, Airflow and Superset each report their schema at head
- **And** each SQLite file is in WAL mode

### DSK-13 — Each service passes its smoke check on SQLite

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_4 @P0 @e2e @local_only`

- **Given** every desktop service is up
- **When** the smoke journey opens the portal, starts a server, triggers the example DAG and opens a dashboard
- **Then** each step succeeds

### DSK-14 — The developer guide states each SQLite limit

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_4 @P1 @contract @ci_only`

- **Given** the limits that research Q9 records
- **When** the docs check reads the developer guide
- **Then** it finds one line per service naming its limit and the estate-only scenario that covers it

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Profile: the desktop is a configuration profile chosen by GA_PROFILE when a service starts, never a runtime flag (INV-7, INV-13, pyforge-governed-analytics:AD-25); its OFF is the base or estate profile, whose scenarios run unchanged. Its checks run on the `local` target, and in CI where a scenario is tagged `@ci_only`. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_239_4"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the desktop profile (`GA_PROFILE=desktop`) |
| OFF state | the base or estate profile; its scenarios run unchanged, and a desktop-only setting there stops the service |
| Levels | integration: DSK-12; contract: DSK-14; e2e: DSK-13 |
| Priorities | P0: 2; P1: 1 |
| Targets | `local` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-dev` |
| Features | `desktop_profile.feature` |
| Playwright | `desktop_profile.spec.md` |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target local -m "story_239_4"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_239_4 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-27`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
