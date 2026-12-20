---
type: epic
title: "Warden's public contract is one companion, held by a test (spec-pyforge-warden CAP-28; decision D1)"
parent: initiative-pyforge-warden
covers: [WARDEN-CAP-28, WARDEN-REQ-45]
sources: []
companions: []
after: []
status: done
risk: low
---

# Warden's public contract is one companion, held by a test (spec-pyforge-warden WARDEN-CAP-28; decision D1)

## Description

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit). Decision D1 of the
2026-11-10 cutover readiness plan: a second root rebuilds what a caller of warden can reach from the Spec folder
alone, so every CLI flag, config key, exit code, status rung, error kind, feature-flag key, environment variable, MCP
tool, management command, hook spec, plugin entry point, open report slot, engine range, imported symbol and the home
of each capability is written in one companion, `contract.md`, beside `SPEC.md`, and `proof-map.md` names the tests
that prove each capability. `spec-pyforge-warden` WARDEN-CAP-28 was minted `ready` at the mint; Story 25.2 moves it to
shipped when 26.1, 26.2 and 26.3 are done. The where-each-capability-lives table is the answer to the audit's question
whether `spec-pyforge-warden` co-governs `django-warden`: it does not (operator ruling 2026-11-10).
**HARD boundaries:**
- No product code, CLI verb or generator changes; each test derives its inventory from the code and compares it both
  ways with the companion.
- Each new test module reads the planning tree and carries the `live_tree` marker; negative tests use synthetic
  inventories and source text, never a mutated tracked file.
- A clause no test proves becomes a deferred-work row, never a `SPEC.md` re-word.

## Outcome

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit).

## Requirements

- WARDEN-CAP-28: the public contract is one companion, and a test holds the code to it
- WARDEN-REQ-45 (FR-45): Warden shall keep its public contract in one companion, `contract.md` ← WARDEN-CAP-28

## Done when

- Every story of this epic is done and requirements WARDEN-CAP-28 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-warden/initiative-pyforge-warden.md, section Requirements

## Notes

- Converted from v6 `## Epic 26` (ledger key `epic-26`: done).
