---
id: 7
type: story
title: "The acceptance suites run against a local target"
parent: epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer
covers: [GOVANL-CAP-14, GOVANL-REQ-77, GOVANL-REQ-78]
invariants: [INV-6, INV-11, INV-13]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [2, '227.2']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The acceptance suites run against a local target

## Description

`--target local` runs the same features on localhost, deselecting estate_only, admission, chaos, deployed_only and ci_only scenarios and listing them; on local the identity helpers use the portal's provider with the seeded identities; a footprint probe sums process memory.

## Requirements

- GOVANL-REQ-77 (FR-175): The acceptance suites shall run against a local target that deselects every estate_only scenario and lists what it deselected. ← GOVANL-CAP-14
- GOVANL-REQ-78 (FR-176): The desktop profile shall hold NFR-13. ← GOVANL-CAP-14

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target local -m "story_239_7"` exits 0: DSK-23 (The local target deselects every estate-only scenario and lists it); DSK-24 (The desktop stays inside 8 GB with every service and one notebook); DSK-25 (The local suite finishes inside the inner-loop budget); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_239_7"` exits 0 for the selection check.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_239_7`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### DSK-23 — The local target deselects every estate-only scenario and lists it

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_7 @P0 @unit @ci_only`

- **Given** the acceptance suite
- **When** it is collected with `--target local`
- **Then** no scenario tagged estate_only, admission, chaos, deployed_only or ci_only is selected
- **And** the report lists each deselected id with its reason

### DSK-24 — The desktop stays inside 8 GB with every service and one notebook

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_7 @P1 @perf @local_only`

- **Given** every desktop service is up and ga-ds runs one notebook server
- **When** the resident memory of process-compose's processes is summed
- **Then** it is at most 8 GB
- **And** with only the portal and the hub up it is at most 4 GB

### DSK-25 — The local suite finishes inside the inner-loop budget

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/desktop_profile.feature` · `@story_239_7 @P1 @integration @local_only`

- **Given** every desktop service is up
- **When** the developer runs `pixi run dev-test`
- **Then** it ends within 10 minutes
- **And** it writes a JUnit report

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Profile: the desktop is a configuration profile chosen by GA_PROFILE when a service starts, never a runtime flag (INV-7, INV-13, pyforge-governed-analytics:AD-25); its OFF is the base or estate profile, whose scenarios run unchanged. Its checks run on the `local` target, and in CI where a scenario is tagged `@ci_only`. |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_239_7"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the desktop profile (`GA_PROFILE=desktop`) |
| OFF state | the base or estate profile; its scenarios run unchanged, and a desktop-only setting there stops the service |
| Levels | unit: DSK-23; integration: DSK-25; perf: DSK-24 |
| Priorities | P0: 1; P1: 2 |
| Targets | `local` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-ds` |
| Features | `desktop_profile.feature` |
| Playwright | `desktop_profile.spec.md` |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target local -m "story_239_7"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_239_7 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer/epic-pyforge-governed-analytics-run-the-product-on-a-developers-computer.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-14`, `pyforge-governed-analytics:AD-25`, `pyforge-governed-analytics:AD-15`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
