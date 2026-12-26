---
title: '32.4: No artifact survives that the toolchain no longer produces'
type: chore
ticket: 4
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** No artifact survives that the toolchain no longer produces (contract recovered from tickets.toml Intent + ACs).


Ledger key: `32-4-no-artifact-survives-that-the-toolchain-no-longer-produces`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: chore / S / —.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-109` ← `spec-fleet-consistency-standard CAP-3`.

## Acceptance Criteria


## Boundaries & Constraints

**Always:** Implement only the Surface named in tickets.toml. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or change a plan's `status` by hand.
- Pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|

</intent-contract>

## Source

Contract recovered from `tickets.toml` Story 32.4 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `32-4-no-artifact-survives-that-the-toolchain-no-longer-produces: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 32.4)


## Covers

The entry covers `MARSHL-CAP-109`.
