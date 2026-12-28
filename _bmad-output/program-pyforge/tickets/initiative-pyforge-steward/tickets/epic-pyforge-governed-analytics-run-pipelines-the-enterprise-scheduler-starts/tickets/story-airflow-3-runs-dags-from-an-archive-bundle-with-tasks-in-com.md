---
id: 1
type: story
title: "Airflow 3 runs DAGs from an archive bundle with tasks in compute"
parent: epic-pyforge-governed-analytics-run-pipelines-the-enterprise-scheduler-starts
covers: [GOVANL-CAP-9, GOVANL-REQ-49, GOVANL-REQ-50, GOVANL-REQ-51, GOVANL-REQ-52]
invariants: [INV-4, INV-5]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md]
after: ['228.1', '229.1', '227.5']
surface: ["src/domains/pyforge-governed-analytics/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # this Story builds a product that stands alone
---

# Airflow 3 runs DAGs from an archive bundle with tasks in compute

## Description

Airflow 3.4.1 with KubernetesExecutor (tasks in platform-compute as workload-runner), `S3ArchiveDagBundle` with credentials in a Connection, FAB OAuth behind oauth2-proxy, and a lint that refuses any DAG schedule.

## Requirements

- GOVANL-REQ-49 (FR-147): The Airflow control plane shall run in platform-core and every task pod in platform-compute as workload-runner. ← GOVANL-CAP-9
- GOVANL-REQ-50 (FR-148): DAGs shall load from S3ArchiveDagBundle with credentials only in a Connection. ← GOVANL-CAP-9
- GOVANL-REQ-51 (FR-149): Every DAG shall declare schedule=None. ← GOVANL-CAP-9
- GOVANL-REQ-52 (FR-150): A DAG that does not declare schedule=None shall fail the bundle lint. ← GOVANL-CAP-9

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml acceptance -- --target ci -m "story_234_1"` exits 0: AFL-01 (Tasks run in compute as workload-runner); AFL-02 (DAGs load from the archive bundle); AFL-03 (A DAG with its own schedule fails the lint); AFL-04 (A data engineer signs in to Airflow through the gateway); AFL-05 (A user without the pipelines group is refused); `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml verify` and `pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml test` exit 0.

## Acceptance criteria

Each criterion is a scenario of the feature file named, tagged `@story_234_1`; its id leads its name in the run report. Story 227.1 scaffolds the files into `src/domains/pyforge-governed-analytics/tests/acceptance/features/`, where an unimplemented step runs red.

### AFL-01 — Tasks run in compute as workload-runner

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/airflow_autosys_trigger.feature` · `@story_234_1 @P0 @integration @estate_only`

- **Given** the Airflow control plane in platform-core
- **When** a DAG run starts
- **Then** each task pod runs in platform-compute as workload-runner

### AFL-02 — DAGs load from the archive bundle

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/airflow_autosys_trigger.feature` · `@story_234_1 @P0 @integration @estate_only`

- **Given** a DAG archive published by CI to the dags prefix
- **When** the dag-processor refreshes the bundle
- **Then** the DAG appears at the archive's version
- **And** the bundle's configuration holds no credential

### AFL-03 — A DAG with its own schedule fails the lint

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/airflow_autosys_trigger.feature` · `@story_234_1 @P0 @contract @negative @ci_only`

- **Given** a DAG that declares a cron schedule
- **When** the bundle lint runs
- **Then** it exits non-zero
- **And** it names the DAG

### AFL-04 — A data engineer signs in to Airflow through the gateway

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/airflow_autosys_trigger.feature` · `@story_234_1 @P0 @e2e @estate_only`

- **Given** user ga-de
- **When** ga-de opens the Airflow route
- **Then** the DAG list is shown

### AFL-05 — A user without the pipelines group is refused

`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/features/airflow_autosys_trigger.feature` · `@story_234_1 @P1 @security @negative`

- **Given** user ga-bi
- **When** ga-bi opens the Airflow route
- **Then** the gateway answers 403

## Feature Flag Pre-Build Gate

Filled before any code of this Story. The estate's flagd tree is out of scope (`flag-exempt: standalone-product`); this gate governs the product's own runtime switches (PRD, Runtime flags; INV-7).

| Field | Value |
| --- | --- |
| Flag key | none |
| Exemption | Infrastructure: OFF is the overlay component not applied; the dual state is `oc kustomize` of the reference overlay with and without it. Topology is never a runtime flag (INV-7). |
| Production default | not applicable |
| Legacy (OFF) path | not applicable |
| Cleanup criteria | not applicable |
| Tests | `-m "story_234_1"`, one state |

## Dual-state TEA spec

| Item | Value |
| --- | --- |
| ON state | the overlay component applied |
| OFF state | the component not applied; `oc kustomize` of the reference overlay renders and admits without it |
| Levels | integration: AFL-01, AFL-02; contract: AFL-03; e2e: AFL-04; security: AFL-05 |
| Priorities | P0: 4; P1: 1 |
| Targets | `ci` in CI; `deployed` after a deploy (G5) |
| Identities | `ga-bi`, `ga-de` |
| Features | `airflow_autosys_trigger.feature` |
| Playwright | `airflow_autosys_trigger.spec.md` |
| Risk | high; see the test design's risk register |

## Verification commands

```bash
RUN="pixi run --frozen --manifest-path src/domains/pyforge-governed-analytics/pixi.toml"
$RUN verify
$RUN test
$RUN acceptance -- --target ci -m "story_234_1"
# after a deploy to the estate (G5)
$RUN acceptance -- --target deployed --base-url https://app.<domain> -m "story_234_1 and not mutating"
```

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-governed-analytics-run-pipelines-the-enterprise-scheduler-starts/epic-pyforge-governed-analytics-run-pipelines-the-enterprise-scheduler-starts.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, section Epic map
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, `pyforge-governed-analytics:AD-3`, `pyforge-governed-analytics:AD-10`, `pyforge-governed-analytics:AD-17`, `pyforge-governed-analytics:AD-18`, `pyforge-governed-analytics:AD-19`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md

## Notes

- Nothing is open. The Story waits for the operator’s approval of its wording and for the Stories named in `after`.
