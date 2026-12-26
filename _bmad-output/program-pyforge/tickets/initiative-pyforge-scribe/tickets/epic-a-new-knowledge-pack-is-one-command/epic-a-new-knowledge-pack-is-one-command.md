---
type: epic
title: "A new knowledge pack is one command (SCRIBE-CAP-49)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-49, SCRIBE-REQ-35, SCRIBE-REQ-38]
sources: [docs/dreams/pyforge-scribe.md]
companions: []
after: []
risk: medium
refined: true
---

# A new knowledge pack is one command (SCRIBE-CAP-49)

## Description

Minted 2026-12-25 from the station Dream's entry of that date, "A new knowledge pack is one command, and the catalog says what has none". Making a pack would be a runbook followed by hand, so each new pack would take the shape its writer gives it. This epic adds one command that lays a pack as the standard has it, as a draft the checks name until it is filled.

## Outcome

A person who wants knowledge of a new tool in the estate starts from one command and fills in what the checks then ask for.

## Requirements

- SCRIBE-CAP-49: WHEN a person names a new pack, Scribe shall lay it from one command: card, snapshot record, questions file and registry row.
- SCRIBE-REQ-35 (FR-68): WHEN a person names a new pack, Scribe shall lay it from one command: card, snapshot record, questions file and registry row ← SCRIBE-CAP-49
- SCRIBE-REQ-38 (FR-71): The pack standard shall cap the skill names knowledge takes and say when a tool joins a family pack ← SCRIBE-CAP-46

## Done when

- Stories 54.1 and 54.2 are done, and SCRIBE-CAP-49 and SCRIBE-REQ-38 hold.

## Boundaries

- Non-goal: writing a pack's content. The command lays the shape.
- Touch point: `marshal seed` names the product and its first command, and lays no pack file (marshal Story 143.1).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-CAP-49
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
