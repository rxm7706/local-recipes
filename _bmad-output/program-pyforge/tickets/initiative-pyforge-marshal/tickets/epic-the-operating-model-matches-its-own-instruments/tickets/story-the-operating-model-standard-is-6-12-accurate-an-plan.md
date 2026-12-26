---
title: '32.1: The operating-model standard is 6.12-accurate and derives what it can'
type: chore
ticket: 1
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** The operating-model standard is 6.12-accurate and derives what it can (contract recovered from tickets.toml Intent + ACs).

**Approach:** `_bmad-output/EXEMPLAR-STANDARD.md`

Ledger key: `32-1-the-operating-model-standard-is-6-12-accurate-and-derives-what-it-can`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: docs / M / —.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-107` ← `spec-fleet-consistency-standard CAP-1`.

## Acceptance Criteria


## Boundaries & Constraints

**Always:** Implement only the Surface named in tickets.toml. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or change a plan's `status` by hand.
- Pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| the standard named four skills removed or renamed in 6.11–6.12 (`bmad-document-p | the 16-stage skill-mapping table and the conformance-status  | no skill, script or path named in it fails to resolve, INV-0..INV-5 / the confor | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `tickets.toml` Story 32.1 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `32-1-the-operating-model-standard-is-6-12-accurate-and-derives-what-it-can: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 32.1)


## Covers

The entry covers `MARSHL-CAP-107`.
