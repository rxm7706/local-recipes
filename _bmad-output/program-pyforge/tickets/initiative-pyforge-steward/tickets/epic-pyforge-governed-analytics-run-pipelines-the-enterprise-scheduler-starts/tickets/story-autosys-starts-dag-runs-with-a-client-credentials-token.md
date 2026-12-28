---
id: 4
type: story
title: "AutoSys starts DAG runs with a client-credentials token"
parent: epic-pyforge-governed-analytics-run-pipelines-the-enterprise-scheduler-starts
covers: [GOVANL-CAP-9, GOVANL-REQ-55, GOVANL-REQ-56]
invariants: [INV-4, INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: [1]
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: true
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# AutoSys starts DAG runs with a client-credentials token

## Description

An AutoSys HTTP job posts `/api/v2/dags/{id}/dagRuns` through the machine route with a client-credentials JWT; a poll job reads the end state; bad tokens start nothing.

## Requirements

- GOVANL-REQ-55 (FR-153): WHEN an AutoSys HTTP job posts a DAG run with a client-credentials JWT, Airflow shall start one run and return its id. ← GOVANL-CAP-9
- GOVANL-REQ-56 (FR-154): IF the token is missing, expired or lacks the scheduler group, THEN the trigger shall return 401 or 403 and start nothing. ← GOVANL-CAP-9

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_234_4"` exits 0: AFL-06 (An AutoSys HTTP job starts one DAG run); AFL-07 (A bad trigger token starts nothing); AFL-08 (AutoSys reads the end state of a run); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_234_4`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### AFL-06 — An AutoSys HTTP job starts one DAG run

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/airflow_autosys_trigger.feature` · `@story_234_4 @P0 @integration @estate_only`

- **Given** a client-credentials token for ga-scheduler
- **When** the job posts to /api/v2/dags/{id}/dagRuns
- **Then** one run starts
- **And** the response holds its run id

### AFL-07 — A bad trigger token starts nothing

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/airflow_autosys_trigger.feature` · `@story_234_4 @P0 @security @negative @estate_only`

- **Given** a missing, an expired and a wrong-group token
- **When** each posts a DAG run
- **Then** the answers are 401, 401 and 403
- **And** no run starts

### AFL-08 — AutoSys reads the end state of a run

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/airflow_autosys_trigger.feature` · `@story_234_4 @P1 @contract`

- **Given** a finished run
- **When** the poll job gets the run
- **Then** its state field matches the job's success criteria

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_234_4"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | integration: AFL-06; contract: AFL-08; security: AFL-07 |
| Priorities | P0: 2; P1: 1 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-scheduler` |
| Features | `airflow_autosys_trigger.feature` |
| Playwright | `airflow_autosys_trigger.spec.md` |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_234_4"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_234_4 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-run-pipelines-the-enterprise-scheduler-starts/epic-pyforge-governed-analytics-run-pipelines-the-enterprise-scheduler-starts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-10`, `pyforge-governed-analytics:AD-18`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
