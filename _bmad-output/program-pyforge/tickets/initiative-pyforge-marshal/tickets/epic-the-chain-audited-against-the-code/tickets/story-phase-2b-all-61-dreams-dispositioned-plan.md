---
title: '37.4: Phase 2b — all 61 Dreams dispositioned'
type: chore
ticket: 4
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** As a fleet operator, I want every Dream in `docs/dreams/` given a verdict row covering status truth, chain completeness, satellite-consolidation correctness and stranded artifacts, So that the non-station estate is audited too, not just the stations.

**Approach:** companion `dream-inventory-2026-08-10.md` — the gate report itself

Ledger key: `37-4-phase-2b-all-61-dreams-dispositioned`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: docs / M / S-37.2.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-32` ← `spec-artifact-chain-reconciliation CAP-8`.

## Acceptance Criteria

- Given 61 live Dreams When this story lands Then 61/61 are dispositioned in an inventory gate report with a status distribution (33 archived / 19 realized / 5 specified / 2 dreamt / 2 pitched)

## Boundaries & Constraints

**Always:** Implement only the Surface named in epics.md. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Do not run `scripts/bmad-switch`; pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| 61 live Dreams | this story lands | 61/61 are dispositioned in an inventory gate report with a status distribution ( | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `epics.md` Story 37.4 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `37-4-phase-2b-all-61-dreams-dispositioned: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 37.4)

As a fleet operator,
I want every Dream in `docs/dreams/` given a verdict row covering status truth, chain
completeness, satellite-consolidation correctness and stranded artifacts,
So that the non-station estate is audited too, not just the stations.

**Type:** docs • **Effort:** M • **Deps:** S-37.2 • **FR/AD:** spec-artifact-chain-reconciliation CAP-8
**Surface:** companion `dream-inventory-2026-08-10.md` — the gate report itself
**Given** 61 live Dreams **When** this story lands **Then** 61/61 are dispositioned in an
inventory gate report with a status distribution (33 archived / 19 realized / 5 specified /
2 dreamt / 2 pitched)
**Status:** done — shipped `6a4c702474`, PR #405 `7bcffbcccd` (2026-08-10); two truth-ups
recorded, estate verified. *(Note for future readers: that 2-Dream `pitched` count is the
last known live use of the value; none remains today.)*

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-32`. Restored: `MARSHL-CAP-32` from `archive-v6/epics.md` line 5566 (Story 37.4's `**FR/AD:**` line: `spec-artifact-chain-reconciliation CAP-8`).
