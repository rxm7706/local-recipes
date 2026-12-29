---
type: epic
title: "Report provenance inside the namespace (follow-on) (pyforge-governed-analytics E13; GOVANL-CAP-13)"
parent: initiative-pyforge-steward
covers: [GOVANL-CAP-13, GOVANL-REQ-65, GOVANL-REQ-66]
invariants: [INV-1]
sources: [docs/dreams/pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md]
after: []
refined: true
risk: low
---

# Report provenance inside the namespace (follow-on) (pyforge-governed-analytics E13; GOVANL-CAP-13)

## Description

Wave 3B, `E13` of the PRD.

## Outcome

Each workload's image digest, manifest and lineage pointer is reported from the namespace alone.

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-1 — Zero privilege: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copy of the parent's line, binds the epic to what the PRD states there; those words govern. A Story that covers a line owes all of what governs it, whether or not its checks name each condition. Where several Stories cover one line, they owe it together.

- GOVANL-CAP-13: The product shall report provenance per workload using only namespace permissions. (E13)
- GOVANL-REQ-65 (FR-163): The collector shall report image digest, package manifest and lineage pointer per workload using a namespaced Role only. ← GOVANL-CAP-13
- GOVANL-REQ-66 (FR-164): IF the collector is given a cluster-scoped permission, THEN the admission tier shall fail. ← GOVANL-CAP-13

## Story Coverage Matrix

| Story | Slice | Covers |
| --- | --- | --- |
| 238.1 | The provenance collector reports from the namespace alone | GOVANL-CAP-13, GOVANL-REQ-65, GOVANL-REQ-66 |

## Done when

- Each workload's image digest, manifest and lineage pointer is reported from the namespace alone.

## Boundaries

- Follow-on: planned, not committed for v1.
- The release is locked when the operator approves its Stories; something new goes to a later release.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, GOVANL-CAP-13
- dream — docs/dreams/pyforge-governed-analytics.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/prd-pyforge-governed-analytics-2026-12-28/prd-pyforge-governed-analytics-2026-12-28.md
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/arch-spine-pyforge-governed-analytics-2026-12-28/arch-spine-pyforge-governed-analytics-2026-12-28.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/ux-system-pyforge-governed-analytics-2026-12-28/ux-system-pyforge-governed-analytics.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/test-design-pyforge-governed-analytics-2026-12-28/test-design-pyforge-governed-analytics.md
