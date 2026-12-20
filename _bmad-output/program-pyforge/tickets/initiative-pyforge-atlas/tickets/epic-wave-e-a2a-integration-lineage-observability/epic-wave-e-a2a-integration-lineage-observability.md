---
type: epic
title: "Wave E — A2A Integration, Lineage & Observability"
parent: initiative-pyforge-atlas
covers: [ATLAS-REQ-8, ATLAS-REQ-12, ATLAS-CAP-10, ATLAS-CAP-12]
sources: []
companions: []
after: []
status: done
risk: low
---

# Wave E — A2A Integration, Lineage & Observability

## Description

Wave E adds no new verify gate (§ 2.5 assigns it none); its stories verify
against the existing gates plus their own fixture assets.

## Outcome

Wave E adds no new verify gate (§ 2.5 assigns it none); its stories verify against the existing gates plus their own fixture assets.

## Requirements

- ATLAS-REQ-8 (FR-11): A2A interface for inter-agent collaboration ← ATLAS-CAP-10
- ATLAS-REQ-12 (FR-12): Lineage + observability via OpenLineage + OpenTelemetry ← ATLAS-CAP-12
- ATLAS-CAP-10: Atlas shall move insights, contract violations and policy breaches between the analytical agent and the recipe-authoring agent as structured payloads, never prose
- ATLAS-CAP-12: Atlas shall record lineage and traces so that an operator diagnoses a failure or a slow run without reading source

## Done when

- Every story of this epic is done and requirements ATLAS-REQ-8, ATLAS-REQ-12 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md, section Requirements

## Notes

- Converted from v6 `## Epic 6` (ledger key `epic-6`: done).
