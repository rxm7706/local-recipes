---
title: '32.3: Dated planning artifacts are machine-classifiable'
type: chore
ticket: 3
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** Dated planning artifacts are machine-classifiable (contract recovered from tickets.toml Intent + ACs).

Ledger key: `32-3-dated-planning-artifacts-are-machine-classifiable`.
Ledger status (do not edit the ledger): `done`. Type / Effort / Deps:
chore / S / —.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-110` ← `spec-fleet-consistency-standard CAP-4`.

## Acceptance Criteria


## Boundaries & Constraints

**Always:** Implement only the Surface named in tickets.toml. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|

</intent-contract>

## Source

Contract recovered from `tickets.toml` Story 32.3 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Verification:** the station's `verify_commands` ran in the landing
session; the durable record here is git only — see the landing commit(s) above. **Files changed:** not attributable to
one commit — see the summary. **Residual risks:** none recorded — no run record survived to carry them. **Follow-up
review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 32.3)


## Covers

The entry covers `MARSHL-CAP-110`.
