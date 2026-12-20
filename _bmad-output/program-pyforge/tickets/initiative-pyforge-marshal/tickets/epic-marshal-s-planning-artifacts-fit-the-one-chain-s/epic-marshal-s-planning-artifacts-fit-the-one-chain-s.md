---
type: epic
title: "Marshal's planning artifacts fit the one-chain shape (spec-one-chain-per-station CAP-11)"
parent: initiative-pyforge-marshal
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# Marshal's planning artifacts fit the one-chain shape (spec-one-chain-per-station CHNSTN-CAP-11)

## Description

Minted 2026-10-26 from the station Dream's Realization log entry of the same date (planning artifacts outside the one-chain
shape), on the 2026-10-26 re-audit of the one-chain rule (main `97c8211773`). Five loose `specs/spec-<slug>.md` files sat
under the station `specs/` directory, neither Spec folders nor `spec-<E>-<S>-<slug>.md` story specs: one legacy Tier-2 Spec
(the 2026-07-26 code audit) and four story specs that pre-date their ledger keys or never had one. CHAIN-STANDARD § 11 puts
everything the fleet retires at `archive/<original path>`.
**HARD boundaries:**
- Every move is a `git mv`; nothing is deleted. The one text change is the audit Spec's frontmatter `status:` (`ready` →
  `archived`, `archived-reason: superseded`); the four story specs are byte-identical.
- No CAP, FR, AD or `SPEC.md` change; no story key is minted after the fact for a fix that landed without one.
- Dated records that name the old paths stay as written; only live pointers follow the move.

## Outcome

Minted 2026-10-26 from the station Dream's Realization log entry of the same date (planning artifacts outside the one-chain shape), on the 2026-10-26 re-audit of the one-chain rule (main `97c8211773`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 109` (ledger key `epic-109`: done).
