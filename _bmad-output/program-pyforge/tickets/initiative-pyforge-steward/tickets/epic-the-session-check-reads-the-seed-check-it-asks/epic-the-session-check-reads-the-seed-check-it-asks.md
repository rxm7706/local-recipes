---
type: epic
title: "The session check reads the seed check it asks (spec-pyforge-steward CAP-162)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-162]
sources: []
companions: []
after: []
status: done
risk: low
---

# The session check reads the seed check it asks (spec-pyforge-steward STEWRD-CAP-162)

## Description

Minted 2026-09-28 (later) from the station Dream's entry of the same name: every `marshal factory dispatch` warned
`MRS-DISP-049` because `steward session check` read `marshal seed check --json`'s kit at the top level of the seed check's
`{verb, ok, result|error}` envelope (marshal FR-123) and named the resulting `KeyError` "unparseable output". A new epic
because Epic 63, whose Story 63.4 built the check, is `done`. **HARD boundaries:** steward shells marshal's CLI and never
imports it; the seed check's exit code is data the duty reads, never the verdict; the seed check's own HARD findings
(manifest paths whose slug placeholder is never rendered) are marshal's, minted in parallel on marshal — not steward's
to fix or to report as the kit's.

## Outcome

Minted 2026-09-28 (later) from the station Dream's entry of the same name: every `marshal factory dispatch` warned `MRS-DISP-049` because `steward session check` read `marshal seed check --json`'s kit at the top level of the seed check's `{verb, ok, result|error}` envelope (marshal FR-123) and named the resulting `KeyError` "unparseable output".

## Requirements

- STEWRD-CAP-162: `steward session check` reads `marshal seed check`'s envelope, whatever its exit code

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-162 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 73` (ledger key `epic-73`: done).
