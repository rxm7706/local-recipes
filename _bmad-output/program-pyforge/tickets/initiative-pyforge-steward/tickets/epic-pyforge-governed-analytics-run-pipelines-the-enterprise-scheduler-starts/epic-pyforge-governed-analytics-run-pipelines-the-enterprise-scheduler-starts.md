---
type: epic
title: "Run pipelines the enterprise scheduler starts (pyforge-governed-analytics E09; GOVANL-CAP-9)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-9]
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
- E09-L01 (PRD `E09` line 1): This epic shall meet line 1 of `E09` as the PRD states it. ← GOVANL-CAP-9
- E09-L02 (PRD `E09` line 2): This epic shall meet line 2 of `E09` as the PRD states it. ← GOVANL-CAP-9
- E09-L03 (PRD `E09` line 3): This epic shall meet line 3 of `E09` as the PRD states it. ← GOVANL-CAP-9
- E09-L04 (PRD `E09` line 4): This epic shall meet line 4 of `E09` as the PRD states it. ← GOVANL-CAP-9
- E09-L05 (PRD `E09` line 5): This epic shall meet line 5 of `E09` as the PRD states it. ← GOVANL-CAP-9
- E09-L06 (PRD `E09` line 6): This epic shall meet line 6 of `E09` as the PRD states it. ← GOVANL-CAP-9
- E09-L07 (PRD `E09` line 7): This epic shall meet line 7 of `E09` as the PRD states it. ← GOVANL-CAP-9

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 234.1 | Airflow 3 runs DAGs from an archive bundle with tasks in compute | GOVANL-CAP-9, E09-L01, E09-L02, E09-L03 |
| 234.2 | Each task run leaves one lineage object in S3 | GOVANL-CAP-9, E09-L04 |
| 234.3 | A bounded lineage table behind a switch | GOVANL-CAP-9, E09-L05 |
| 234.4 | AutoSys starts DAG runs with a client-credentials token | GOVANL-CAP-9, E09-L06, E09-L07 |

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
