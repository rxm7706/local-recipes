---
title: '39.2: A genuinely unrecoverable run still degrades honestly'
type: bugfix
ticket: 2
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

**Problem:** As a fleet operator, I want `MRS-STATUS-002` to keep firing when no run dir is discoverable or readable, So that the fix narrows the failure mode rather than removing honest degradation.

**Approach:** See Surface / Given-When-Then in epics.md.

Ledger key: `39-2-a-genuinely-unrecoverable-run-still-degrades-honestly`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: bugfix / S / S-39.1.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-172` ← `spec-marshal-status-harness-run-id-poisoning CAP-2`.

## Acceptance Criteria

- Given recovery must not become a false green When this story lands Then a run with no discoverable dir — and one with only stale siblings — still reports `unknown` with the finding intact

## Boundaries & Constraints

**Always:** Implement only the Surface named in epics.md. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Do not run `scripts/bmad-switch`; pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| recovery must not become a false green | this story lands | a run with no discoverable dir — and one with only stale siblings — still report | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `epics.md` Story 39.2 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `39-2-a-genuinely-unrecoverable-run-still-degrades-honestly: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 39.2)

As a fleet operator,
I want `MRS-STATUS-002` to keep firing when no run dir is discoverable or readable,
So that the fix narrows the failure mode rather than removing honest degradation.

**Type:** bugfix • **Effort:** S • **Deps:** S-39.1 • **FR/AD:** spec-marshal-status-harness-run-id-poisoning CAP-2
**Given** recovery must not become a false green **When** this story lands **Then** a run
with no discoverable dir — and one with only stale siblings — still reports `unknown` with
the finding intact
**Status:** done — shipped `e7039b9ee6`;
`test_poisoned_harness_run_id_with_no_run_dir_still_reports_unknown` and
`test_poisoned_harness_run_id_only_stale_siblings_still_reports_unknown` both pass.
**Not to be confused with** the surviving `pyforge-steward` UNKNOWN — `DW-STATUS-2026-09-08-1`
traced that to a different cause (a harness-native run marshal never launched), owned by
Story 5.11

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-172`. Restored: `MARSHL-CAP-172` from `archive-v6/epics.md` line 5727 (Story 39.2's `**FR/AD:**` line: `spec-marshal-status-harness-run-id-poisoning CAP-2`).
