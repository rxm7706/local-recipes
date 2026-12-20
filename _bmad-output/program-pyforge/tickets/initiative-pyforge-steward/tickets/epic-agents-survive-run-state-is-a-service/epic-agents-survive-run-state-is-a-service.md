---
type: epic
title: "Agents survive; run state is a service"
parent: initiative-pyforge-steward
covers: [STEWRD-REQ-11, STEWRD-REQ-12, STEWRD-REQ-40, STEWRD-REQ-41, STEWRD-REQ-42, UNIFY-CAP-10, UNIFY-CAP-17, UNIFY-CAP-4]
sources: []
companions: []
after: []
status: done
risk: low
---

# Agents survive; run state is a service

## Description

`start_*` is a supervisor publish (canopy:AD-12). Handles live in `public.mcp_handles`; runs in `public.run_state`.

## Outcome

`start_*` is a supervisor publish (canopy:AD-12).

## Requirements

- STEWRD-REQ-11 (FR-11): Deploy status ← STEWRD-CAP-2, STEWRD-CAP-168
- STEWRD-REQ-12 (FR-12): Environment materialization ← STEWRD-CAP-3
- STEWRD-REQ-40 (FR-40): The estate's library and BMAD pins move on one policy-driven, measured, repeatable path ← STEWRD-CAP-167
- STEWRD-REQ-41 (FR-41): The Pages deploy workflow is steward's duct ← STEWRD-CAP-168
- STEWRD-REQ-42 (FR-42): (← STEWRD-CAP-169)
- UNIFY-CAP-10: The platform shall contain failure: failing dependencies degrade callers, concurrent writers cannot corrupt shared state, validation errors reach users inline, restarts reconcile without duplicating.
- UNIFY-CAP-17: A supervisor the front door can query shall publish in-flight run state and timing history, not a scrape of an operator's local disk.
- UNIFY-CAP-4: Each station shall expose its capabilities to programmatic and agent callers over a current-specification MCP endpoint on the host ASGI, `POST /stations/<name>/mcp`.

## Done when

- Every story of this epic is done and requirements STEWRD-REQ-11, STEWRD-REQ-12, STEWRD-REQ-40, STEWRD-REQ-41, STEWRD-REQ-42 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 21` (ledger key `epic-21`: done).
