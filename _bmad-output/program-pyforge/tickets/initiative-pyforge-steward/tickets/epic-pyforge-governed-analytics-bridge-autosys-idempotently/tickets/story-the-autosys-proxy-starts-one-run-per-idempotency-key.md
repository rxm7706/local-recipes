---
id: 1
type: story
title: "The AutoSys proxy starts one run per idempotency key"
parent: epic-pyforge-governed-analytics-bridge-autosys-idempotently
covers: [GOVANL-CAP-10, GOVANL-REQ-57, GOVANL-REQ-58, GOVANL-REQ-59, GOVANL-REQ-60]
invariants: [INV-7, INV-11]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['234.4', '231.1']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: medium
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# The AutoSys proxy starts one run per idempotency key

## Description

`packages/platform-autosys-proxy/` takes `POST /api/v1/autosys/dags/<id>/trigger` with an `Idempotency-Key`, forwards once, answers repeats with the same run id, and serves status; off, 404.

## Requirements

- GOVANL-REQ-57 (FR-155): WHEN the AutoSys proxy is ON, a POST with an Idempotency-Key shall start one DAG run and return its id. ← GOVANL-CAP-10
- GOVANL-REQ-58 (FR-156): A repeat with the same key shall return the same run id and start nothing. ← GOVANL-CAP-10
- GOVANL-REQ-59 (FR-157): A status call shall return the run's end state in the form AutoSys's success_criteria_json reads. ← GOVANL-CAP-10
- GOVANL-REQ-60 (FR-158): WHEN the AutoSys proxy is OFF, the proxy routes shall return 404. ← GOVANL-CAP-10

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_235_1 and flag_on"` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_235_1 and flag_off"` each exit 0: ASP-01 (A keyed trigger starts one run); ASP-02 (A retried key starts nothing new); ASP-03 (Status comes back in the form AutoSys reads); ASP-04 (The proxy is absent when the switch is off); ASP-05 (A trigger without a key is refused); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_235_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### ASP-01 — A keyed trigger starts one run

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/autosys_proxy.feature` · `@story_235_1 @P1 @integration @flag_on`

- **Given** enable_autosys_trigger_bridge is on
- **When** AutoSys posts a trigger with Idempotency-Key JOB.1
- **Then** one run starts
- **And** the response holds its run id

### ASP-02 — A retried key starts nothing new

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/autosys_proxy.feature` · `@story_235_1 @P1 @integration @flag_on`

- **Given** a run started with Idempotency-Key JOB.1
- **When** AutoSys posts again with JOB.1
- **Then** the response holds the same run id
- **And** no second run starts

### ASP-03 — Status comes back in the form AutoSys reads

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/autosys_proxy.feature` · `@story_235_1 @P1 @contract @flag_on`

- **Given** a finished run started through the proxy
- **When** AutoSys calls the status route
- **Then** the body has the state field its success criteria read

### ASP-04 — The proxy is absent when the switch is off

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/autosys_proxy.feature` · `@story_235_1 @P1 @integration @flag_off`

- **Given** enable_autosys_trigger_bridge is off
- **When** AutoSys posts a trigger
- **Then** the response is 404

### ASP-05 — A trigger without a key is refused

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/autosys_proxy.feature` · `@story_235_1 @P2 @contract @negative @flag_on`

- **Given** enable_autosys_trigger_bridge is on
- **When** AutoSys posts without an Idempotency-Key
- **Then** the response is 400

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | `enable_autosys_trigger_bridge` |
| Provider | django-waffle |
| Production default | FALSE |
| Legacy (OFF) path | AutoSys calls Airflow's API directly (Story 234.4) |
| Cleanup criteria | remove 14 days after Wave 2B GA if the operator keeps the native HTTP job |
| pytest, ON | `-m "story_235_1 and flag_on"`: ASP-01, ASP-02, ASP-03, ASP-05 |
| pytest, OFF | `-m "story_235_1 and flag_off"`: ASP-04 |
| Playwright | no browser surface, run in both states |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | `enable_autosys_trigger_bridge` on: ASP-01, ASP-02, ASP-03, ASP-05 |
| OFF state | `enable_autosys_trigger_bridge` off, legacy path intact: ASP-04 |
| Levels | integration: ASP-01, ASP-02, ASP-04; contract: ASP-03, ASP-05 |
| Priorities | P1: 4; P2: 1 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | none (no sign-in) |
| Features | `autosys_proxy.feature` |
| Playwright | none |
| Risk | medium; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_235_1 and flag_on"
$RUN acceptance -- --target ci -m "story_235_1 and flag_off"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_235_1 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-bridge-autosys-idempotently/epic-pyforge-governed-analytics-bridge-autosys-idempotently.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-10`, `pyforge-governed-analytics:AD-18`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
