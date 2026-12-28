---
id: 4
type: story
title: "The spawner offers nebi environments behind a switch"
parent: epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps
covers: [GOVANL-CAP-8, GOVANL-REQ-48]
invariants: [INV-1, INV-5, INV-10]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1, '229.2']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The spawner offers nebi environments behind a switch

## Description

With `ENABLE_NEBI_DYNAMIC_ENVS` true the spawner lists the user's team environments from nebi; false, the overlay's static images; nebi down falls back with a notice.

## Requirements

- GOVANL-REQ-48 (FR-146): WHEN ENABLE_NEBI_DYNAMIC_ENVS is ON, the spawner shall list nebi environments; WHEN OFF, the static image list. ← GOVANL-CAP-8

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_233_4 and flag_on"` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_233_4 and flag_off"` each exit 0: NEB-04 (The spawner lists nebi environments when the flag is on); NEB-05 (The spawner lists static images when the flag is off); NEB-06 (The spawner falls back when nebi is down); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_233_4`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### NEB-04 — The spawner lists nebi environments when the flag is on

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/nebi_catalogue.feature` · `@story_233_4 @P1 @e2e @flag_on`

- **Given** ENABLE_NEBI_DYNAMIC_ENVS is true
- **When** ga-ds opens the spawner
- **Then** the environment cards are the team's nebi environments

### NEB-05 — The spawner lists static images when the flag is off

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/nebi_catalogue.feature` · `@story_233_4 @P1 @e2e @flag_off`

- **Given** ENABLE_NEBI_DYNAMIC_ENVS is false
- **When** ga-ds opens the spawner
- **Then** the environment cards are the overlay's static images

### NEB-06 — The spawner falls back when nebi is down

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/nebi_catalogue.feature` · `@story_233_4 @P1 @chaos @flag_on`

- **Given** ENABLE_NEBI_DYNAMIC_ENVS is true
- **And** nebi scaled to zero
- **When** ga-ds opens the spawner
- **Then** the static images are listed
- **And** a notice says environments from nebi are unavailable

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | `ENABLE_NEBI_DYNAMIC_ENVS` |
| Provider | environment variable (JupyterHub) |
| Production default | FALSE |
| Legacy (OFF) path | the static image list from the overlay's profiles |
| Cleanup criteria | remove the static fallback 14 days after Wave 2A GA with no spawn failure in that window |
| pytest, ON | `-m "story_233_4 and flag_on"`: NEB-04, NEB-06 |
| pytest, OFF | `-m "story_233_4 and flag_off"`: NEB-05 |
| Playwright | `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/playwright-specs/nebi_catalogue.spec.md`, run in both states |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | `ENABLE_NEBI_DYNAMIC_ENVS` on: NEB-04, NEB-06 |
| OFF state | `ENABLE_NEBI_DYNAMIC_ENVS` off, legacy path intact: NEB-05 |
| Levels | e2e: NEB-04, NEB-05; chaos: NEB-06 |
| Priorities | P1: 3 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-ds` |
| Features | `nebi_catalogue.feature` |
| Playwright | `nebi_catalogue.spec.md` |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_233_4 and flag_on"
$RUN acceptance -- --target ci -m "story_233_4 and flag_off"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_233_4 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps/epic-pyforge-governed-analytics-give-data-scientists-notebooks-and-published-apps.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-20`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
