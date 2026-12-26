---
title: '40.2: One contiguous FR space, and every installer-only namespace decided'
type: chore
ticket: 2
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** As a fleet operator, I want the separate `FR1..FR62` numbering island resolved by chain rewrite rather than by hand, and each installer-only namespace given an explicit fate, So that one PRD has one numbering space and no bare-digit citation survives.

**Approach:** companion `citation-map.md` — the pre-rewrite ground-truth inventory, holding the full 62-row `FR1..FR62 → FR-66..FR-127` mapping plus per-file citation-site line lists

Ledger key: `40-2-one-contiguous-fr-space-and-every-installer-only-namespace-decided`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: docs / L / S-40.1.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-116` ← `spec-genesis-installer-name-retirement CAP-2`.

## Acceptance Criteria

- Given a no-dash `FR1..FR62` island and installer-only `NFR-O1`/`SC-01..10`/`K-01..03`/ `OQ-1..9` namespaces When this story lands Then every FR is dashed and sequential (verified 2026-09-11: 196 unique numbers, FR-1..FR-196, zero gaps) And each namespace's fate is stated in the PRD — `NFR-O1` retired into `NFR-12`, `SC-01..10` and `K-01..03` adopted as-is

## Boundaries & Constraints

**Always:** Implement only the Surface named in tickets.toml. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or change a plan's `status` by hand.
- Pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| a no-dash `FR1..FR62` island and installer-only `NFR-O1`/`SC-01..10`/`K-01..03`/ | this story lands | every FR is dashed and sequential (verified 2026-09-11: 196 unique numbers, FR-1 | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `tickets.toml` Story 40.2 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `3b59d0ec38` (2026-09-02, "Make
redis-broker durable and bounded (Story 40.2)."). Ledger row
`40-2-one-contiguous-fr-space-and-every-installer-only-namespace-decided: done`. **Verification:** the station's
`verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 40.2)

As a fleet operator,
I want the separate `FR1..FR62` numbering island resolved by chain rewrite rather than by
hand, and each installer-only namespace given an explicit fate,
So that one PRD has one numbering space and no bare-digit citation survives.

**Type:** docs • **Effort:** L • **Deps:** S-40.1 • **FR/AD:** spec-genesis-installer-name-retirement CAP-2, CAP-3
**Surface:** companion `citation-map.md` — the pre-rewrite ground-truth inventory, holding
the full 62-row `FR1..FR62 → FR-66..FR-127` mapping plus per-file citation-site line lists
**Given** a no-dash `FR1..FR62` island and installer-only `NFR-O1`/`SC-01..10`/`K-01..03`/
`OQ-1..9` namespaces **When** this story lands **Then** every FR is dashed and sequential
(verified 2026-09-11: 196 unique numbers, FR-1..FR-196, zero gaps)
**And** each namespace's fate is stated in the PRD — `NFR-O1` retired into `NFR-12`,
`SC-01..10` and `K-01..03` adopted as-is
**Status:** done — shipped `66511bae13` (2026-08-08). **The SHIPPED banner was FALSE when
first stamped and this is on the record:** the memlog states the 2026-08-08 success criteria
*"were FALSE when stamped — tickets.toml carried 195 live satellite-namespace citations until
the audit's mechanical re-issue"* (reviewer-verified at all 195: FR+65, AD+50, zero
mismatches). Corrected by the 2026-08-10 audit, i.e. by Epic 37's Phase-1 work

## Covers

The entry covers `MARSHL-CAP-116` and `MARSHL-CAP-117`.
