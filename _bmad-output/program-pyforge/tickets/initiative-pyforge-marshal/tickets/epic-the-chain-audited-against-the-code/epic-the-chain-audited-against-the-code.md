---
type: epic
title: "The chain audited against the code (spec-artifact-chain-reconciliation CAP-1..8)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-25, MARSHL-CAP-26, MARSHL-CAP-28, MARSHL-CAP-29, MARSHL-CAP-27, MARSHL-CAP-32, MARSHL-CAP-30, MARSHL-CAP-31]
sources: []
companions: []
after: []
status: done
risk: low
---

# The chain audited against the code (spec-artifact-chain-reconciliation CAP-1..8)

## Description

**Retroactive.** All eight CAPs shipped 2026-08-10 as one serial session, PRs #399–#406,
and every one carries a dated `verified:` line from the 2026-09-11 CAP-effect sweep at
HEAD `fd9eeb53bc` — but no story was ever written, so `chain-completeness`'s
delivered-Spec arm flagged the Spec as undecomposed. This epic documents what already
exists; no new implementation. Stories follow the audit's own Phase 0→4 shape rather
than one-story-per-CAP, because MARSHL-CAP-26/4/5 **co-landed in the Phase-1 PRs and are not
separable commits**. The Spec states the premise this epic exists to honour: *"The ledger
reports intent; only the code reports fact."*

## Outcome

Retroactive.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 37` (ledger key `epic-37`: done).
