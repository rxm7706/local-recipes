---
type: epic
title: "Bridge AutoSys idempotently (optional) (pyforge-governed-analytics E10; GOVANL-CAP-10)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-10, GOVANL-REQ-57, GOVANL-REQ-58, GOVANL-REQ-59, GOVANL-REQ-60]
invariants: [INV-7, INV-11]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: medium
---

# Bridge AutoSys idempotently (optional) (pyforge-governed-analytics E10; GOVANL-CAP-10)

## Description

Wave 2C, `E10` of the PRD.

## Outcome

A retried AutoSys call starts one run.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Flags are runtime only: This epic shall keep the rule as the PRD states it.
- INV-11 — No secret in the tree: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-10: The product shall, when switched on, bridge AutoSys to Airflow so that a retried call starts one run. (E10)
- GOVANL-REQ-57 (FR-155): WHEN the AutoSys proxy is ON, a POST with an Idempotency-Key shall start one DAG run and return its id. ← GOVANL-CAP-10
- GOVANL-REQ-58 (FR-156): A repeat with the same key shall return the same run id and start nothing. ← GOVANL-CAP-10
- GOVANL-REQ-59 (FR-157): A status call shall return the run's end state in the form AutoSys's success_criteria_json reads. ← GOVANL-CAP-10
- GOVANL-REQ-60 (FR-158): WHEN the AutoSys proxy is OFF, the proxy routes shall return 404. ← GOVANL-CAP-10

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 235.1 | The AutoSys proxy starts one run per idempotency key | GOVANL-CAP-10, GOVANL-REQ-57, GOVANL-REQ-58, GOVANL-REQ-59, GOVANL-REQ-60 |

## Done when

- A retried AutoSys call starts one run.

## Boundaries

- The core trigger (234.4) works without this proxy.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-10
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
