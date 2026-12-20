---
type: epic
title: "The map of what no agent can verify without a live proof (spec-pyforge-doctor CAP-77)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-77]
sources: []
companions: []
after: []
status: done
risk: low
---

# The map of what no agent can verify without a live proof (spec-pyforge-doctor DOCTOR-CAP-77)

## Description

Minted 2026-09-18 from `spec-pyforge-doctor` DOCTOR-CAP-77, seeded the same day in `docs/dreams/pyforge-doctor.md`'s
Realization log (Dream-append-first; no new Dream file, doctor's canonical chain). Motivating incident:
herald's mcp SDK transport broke across two silent 2.x renames (`streamablehttp_client` →
`streamable_http_client` with a different call signature; `CallToolResult.isError` → `.is_error`), caught
by neither review nor the test suite nor a dev pass's own self-report — only a real live
push-then-read-back against Claude Design surfaced it. `live-proof-surfaces.md` (the DOCTOR-CAP-77 companion,
already landed) catalogs six known surfaces fleet-wide; this epic wires that catalog into a real,
advisory Doctor Finding.

## Outcome

Minted 2026-09-18 from `spec-pyforge-doctor` DOCTOR-CAP-77, seeded the same day in `docs/dreams/pyforge-doctor.md`'s Realization log (Dream-append-first; no new Dream file, doctor's canonical chain).

## Requirements

- DOCTOR-CAP-77: the map of what no agent can verify without a live proof

## Done when

- Every story of this epic is done and requirements DOCTOR-CAP-77 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 26` (ledger key `epic-26`: done).
