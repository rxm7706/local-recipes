---
id: 1
type: story
title: "Every service reads its backing services from settings"
parent: epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer
covers: [GOVANL-CAP-14, GOVANL-REQ-67, GOVANL-REQ-68, GOVANL-REQ-69]
invariants: [INV-6, INV-11, INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['227.1']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Every service reads its backing services from settings

## Description

`packages/platform-settings/` reads GA_PROFILE, DATABASE_URL, CACHE_URL, STORAGE_URL, LINEAGE_TRANSPORT and AUTH_MODE with django-environ; the portal settings, `jupyterhub_config.py`, Airflow's environment and `superset_config.py` read only these keys for their backing services, and any desktop-only value outside the desktop profile stops the process.

## Requirements

- GOVANL-REQ-67 (FR-165): Every service shall read its database, cache, storage, lineage transport and sign-in mode from settings. ← GOVANL-CAP-14
- GOVANL-REQ-68 (FR-166): The core shall hold no profile-specific branch outside its settings modules. ← GOVANL-CAP-14
- GOVANL-REQ-69 (FR-167): IF a non-desktop profile selects dummy sign-in, SQLite, local cache or a file store, THEN the service shall refuse to start and name it. ← GOVANL-CAP-14

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_239_1"` exits 0: DSK-01 (Every service reads its backing services from settings); DSK-02 (A desktop-only setting outside the desktop profile stops the service); DSK-03 (An overlay that carries a desktop key is refused); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_239_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### DSK-01 — Every service reads its backing services from settings

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_1 @P0 @contract`

- **Given** the desktop settings and the reference estate settings
- **When** each service's configuration is loaded with each
- **Then** its database, cache, storage, lineage transport and sign-in come from the settings keys
- **And** no module outside the settings package branches on the profile

### DSK-02 — A desktop-only setting outside the desktop profile stops the service

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_1 @P0 @contract @negative`

- **Given** GA_PROFILE is estate and DATABASE_URL names a SQLite file
- **When** the portal starts
- **Then** it exits non-zero
- **And** the message names DATABASE_URL

### DSK-03 — An overlay that carries a desktop key is refused

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_1 @P1 @contract @negative @ci_only`

- **Given** the reference overlay with AUTH_MODE set to dummy
- **When** `make verify` runs
- **Then** it exits non-zero
- **And** it names AUTH_MODE and the overlay file

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Profile: the desktop is a configuration profile chosen by GA_PROFILE when a service starts, never a runtime flag (INV-7, INV-13, pyforge-governed-analytics:AD-25); its OFF is the base or estate profile, whose scenarios run unchanged. Its checks run on the `local` target, and in CI where a scenario is tagged `@ci_only`. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_239_1"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the desktop profile (`GA_PROFILE=desktop`) |
| OFF state | the base or estate profile; its scenarios run unchanged, and a desktop-only setting there stops the service |
| Levels | contract: DSK-01, DSK-02, DSK-03 |
| Priorities | P0: 2; P1: 1 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | none (no sign-in) |
| Features | `desktop_profile.feature` |
| Playwright | `desktop_profile.spec.md` |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_239_1"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_239_1 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-26`, `pyforge-governed-analytics:AD-25`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
