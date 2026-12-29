---
type: epic
title: "Run pipelines the enterprise scheduler starts (pyforge-governed-analytics E09; GOVANL-CAP-9)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-9, GOVANL-REQ-49, GOVANL-REQ-50, GOVANL-REQ-51, GOVANL-REQ-52, GOVANL-REQ-53, GOVANL-REQ-54, GOVANL-REQ-55, GOVANL-REQ-56]
invariants: [INV-4, INV-5]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: high
---

# Run pipelines the enterprise scheduler starts (pyforge-governed-analytics E09; GOVANL-CAP-9)

## Description

Wave 2B, `E09` of the PRD.

## Outcome

UJ-4 passes without the optional proxy.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-4 — Externalized state: This epic shall keep the rule as the PRD states it.
- INV-5 — User code isolated: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-9: The product shall run Airflow DAGs that the enterprise scheduler starts, with lineage written to S3. (E09)
- GOVANL-REQ-49 (FR-147): The Airflow control plane shall run in platform-core and every task pod in platform-compute as workload-runner. ← GOVANL-CAP-9
- GOVANL-REQ-50 (FR-148): DAGs shall load from S3ArchiveDagBundle with credentials only in a Connection. ← GOVANL-CAP-9
- GOVANL-REQ-51 (FR-149): Every DAG shall declare schedule=None. ← GOVANL-CAP-9
- GOVANL-REQ-52 (FR-150): A DAG that does not declare schedule=None shall fail the bundle lint. ← GOVANL-CAP-9
- GOVANL-REQ-53 (FR-151): Each task run shall write one OpenLineage event object to the openlineage/ prefix. ← GOVANL-CAP-9
- GOVANL-REQ-54 (FR-152): WHEN enable_openlineage_receiver is ON, events shall also land in a partitioned JSONB table whose partitions older than 90 days drop. ← GOVANL-CAP-9
- GOVANL-REQ-55 (FR-153): WHEN an AutoSys HTTP job posts a DAG run with a client-credentials JWT, Airflow shall start one run and return its id. ← GOVANL-CAP-9
- GOVANL-REQ-56 (FR-154): IF the token is missing, expired or lacks the scheduler group, THEN the trigger shall return 401 or 403 and start nothing. ← GOVANL-CAP-9

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 234.1 | Airflow 3 runs DAGs from an archive bundle with tasks in compute | GOVANL-CAP-9, GOVANL-REQ-49, GOVANL-REQ-50, GOVANL-REQ-51, GOVANL-REQ-52 |
| 234.2 | Each task run leaves one lineage object in S3 | GOVANL-CAP-9, GOVANL-REQ-53 |
| 234.3 | A bounded lineage table behind a switch | GOVANL-CAP-9, GOVANL-REQ-54 |
| 234.4 | AutoSys starts DAG runs with a client-credentials token | GOVANL-CAP-9, GOVANL-REQ-55, GOVANL-REQ-56 |

## Done when

- UJ-4 passes without the optional proxy.

## Boundaries

- No lineage graph UI in Django; no Marquez in Wave 2 (pyforge-governed-analytics:AD-6).
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-9
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
