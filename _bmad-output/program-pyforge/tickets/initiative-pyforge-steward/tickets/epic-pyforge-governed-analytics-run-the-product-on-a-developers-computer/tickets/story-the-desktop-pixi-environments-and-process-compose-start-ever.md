---
id: 2
type: story
title: "The desktop pixi environments and process-compose start every service"
parent: epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer
covers: [GOVANL-CAP-14, GOVANL-REQ-70]
invariants: [INV-6, INV-11, INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1, '226.2']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The desktop pixi environments and process-compose start every service

## Description

The product's `pixi.toml` gains one desktop environment per service and the tasks dev-init, dev-up, dev-test and dev-reset; `deploy/desktop/process-compose.yaml` orders migrations before servers and gates each on readiness; an optional Caddy front door serves localhost:8000; every process binds 127.0.0.1.

## Requirements

- GOVANL-REQ-70 (FR-168): WHEN a developer with only pixi runs dev-init and dev-up, every desktop service shall start on localhost within OKR-8. ← GOVANL-CAP-14

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target local -m "story_239_2"` exits 0: DSK-04 (dev-init and dev-up bring every service up from a fresh clone); DSK-05 (A port already in use stops dev-up and names the port); DSK-06 (The front door routes each service and shows the desktop banner); DSK-07 (dev-reset returns the computer to a fresh clone); DSK-08 (No desktop service listens beyond localhost); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_239_2`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### DSK-04 — dev-init and dev-up bring every service up from a fresh clone

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_2 @P0 @integration @local_only`

- **Given** a fresh clone on a computer whose only added program is pixi
- **When** the developer runs `pixi run dev-init` and then `pixi run dev-up`
- **Then** the portal, the hub, Airflow, Superset and nebi each pass their readiness probe on localhost
- **And** the time from clone to ready is at most 30 minutes

### DSK-05 — A port already in use stops dev-up and names the port

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_2 @P1 @integration @negative @local_only`

- **Given** another program listens on the hub's port
- **When** the developer runs `pixi run dev-up`
- **Then** dev-up exits non-zero
- **And** the message names the port and the service that needs it

### DSK-06 — The front door routes each service and shows the desktop banner

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_2 @P1 @e2e @local_only`

- **Given** every desktop service is up
- **When** the developer opens http://localhost:8000/
- **Then** the portal home shows the banner "Desktop profile: not the estate"
- **And** /hub/, /airflow/ and /superset/ each answer

### DSK-07 — dev-reset returns the computer to a fresh clone

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_2 @P2 @integration @local_only`

- **Given** the desktop profile has run
- **When** the developer runs `pixi run dev-reset --yes`
- **Then** the .ga-dev folder is gone and no desktop process is left
- **And** `pixi run dev-init` succeeds again

### DSK-08 — No desktop service listens beyond localhost

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_2 @P1 @security @local_only`

- **Given** every desktop service is up
- **When** the listening sockets of the profile's processes are read
- **Then** each is bound to 127.0.0.1

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Profile: the desktop is a configuration profile chosen by GA_PROFILE when a service starts, never a runtime flag (INV-7, INV-13, pyforge-governed-analytics:AD-25); its OFF is the base or estate profile, whose scenarios run unchanged. Its checks run on the `local` target, and in CI where a scenario is tagged `@ci_only`. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_239_2"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the desktop profile (`GA_PROFILE=desktop`) |
| OFF state | the base or estate profile; its scenarios run unchanged, and a desktop-only setting there stops the service |
| Levels | integration: DSK-04, DSK-05, DSK-07; e2e: DSK-06; security: DSK-08 |
| Priorities | P0: 1; P1: 3; P2: 1 |
| Targets | `local` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-dev` |
| Features | `desktop_profile.feature` |
| Playwright | `desktop_profile.spec.md` |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target local -m "story_239_2"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_239_2 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-27`, `pyforge-governed-analytics:AD-25`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
