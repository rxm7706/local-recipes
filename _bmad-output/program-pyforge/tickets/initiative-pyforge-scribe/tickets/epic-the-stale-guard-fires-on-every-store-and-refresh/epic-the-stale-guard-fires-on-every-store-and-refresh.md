---
type: epic
title: "The stale guard fires on every store, and refresh, the DSN and the CLI's errors follow the contract (spec-pyforge-scribe CAP-26, CAP-33, CAP-9, CAP-3, CAP-4)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-3, SCRIBE-CAP-4, SCRIBE-CAP-9, SCRIBE-CAP-26, SCRIBE-CAP-33]
sources: []
companions: []
after: []
status: done
risk: low
---

# The stale guard fires on every store, and refresh, the DSN and the CLI's errors follow the contract (spec-pyforge-scribe SCRIBE-CAP-26, SCRIBE-CAP-33, SCRIBE-CAP-9, SCRIBE-CAP-3, SCRIBE-CAP-4)

## Description

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route. * The lower-severity code defects from the review, as open deferred-work rows on eight stations' ledgers." The review of 2026-11-24 left one open row on scribe's ledger, DW-scribe-review-2026-11-24-1, with four reviewer-reported defects: the stale guard never fires on the PostgreSQL and plane stores, `index refresh` fingerprints fewer targets than the ingest walks, the DSN loses its query string, and a lock or plugin error leaves the CLI as a traceback. All four are reproduced and fixed. The first was reproduced and left open on the story's first pass, because SCRIBE-CAP-26 listed "PostgreSQL / plane `compiled_at` columns" as a non-goal; the operator ruled the same day, in session, "amend the scribe Spec too and restore that fix", so SCRIBE-CAP-26 is amended 2026-11-25 (a memlog correction and a re-derive) and the fix is restored in the form the fourth boundary below names.
**HARD boundaries:**
- Every defect is reproduced by a failing test before it is fixed; one the tree does not show is closed as not a defect and no code moves for it.
- The PostgreSQL store stays DML-only: no relation or column is created at runtime.
- No GraphStore Protocol method is added, and no exit code outside `contract.md` is minted.
- The compile time rides the schema each store already has: the flat file's `compiled_at` key, and one reserved row of the node relation on the PostgreSQL and the plane store. No relation, column or changeset is added for it, the row is never a graph node, and SCRIBE-CAP-26's text moves only through a memlog correction and a re-derive of `spec-pyforge-scribe` (operator ruling 2026-11-25), never a hand edit of `SPEC.md`.

## Outcome

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route.

## Requirements

- SCRIBE-CAP-3: A developer or agent can run `scribe recall`
- SCRIBE-CAP-4: Scribe ships as an installable package whose public contract is written down
- SCRIBE-CAP-9: When `ingest_repo()` is called with no `target`, it walks the named target list
- SCRIBE-CAP-26: The compiled store remembers when it was built
- SCRIBE-CAP-33: `scribe index refresh` recomputes a derived artifact only when its sources changed

## Done when

- Every story of this epic is done and requirements SCRIBE-CAP-3, SCRIBE-CAP-4, SCRIBE-CAP-9, SCRIBE-CAP-26, SCRIBE-CAP-33 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, section Requirements

## Notes

- Converted from v6 `## Epic 35` (ledger key `epic-35`: done).
