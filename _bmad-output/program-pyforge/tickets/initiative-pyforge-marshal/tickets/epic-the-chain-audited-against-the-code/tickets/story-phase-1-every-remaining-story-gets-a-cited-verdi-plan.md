---
title: '37.2: Phase 1 — every remaining story gets a cited verdict'
type: chore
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

**Problem:** As a fleet operator, I want all 68 remaining stories given one of five verdicts with `file:line` or command-output evidence, plus a coverage map and both-directions repair, So that the backlog is measured against code rather than against its own self-assessment.

**Approach:** companion `audit-method.md` (verdict enum, traceability-matrix row shape, coverage-debt row shape, done-claim sampling protocol, two-sided repair rule)

Ledger key: `37-2-phase-1-every-remaining-story-gets-a-cited-verdict`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: docs / L / S-37.1.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-26` ← `spec-artifact-chain-reconciliation CAP-2`.

## Acceptance Criteria

- Given the ledger reported intent and nothing had checked it against fact When this story lands Then 68/68 verdict rows exist (STILL-VALID / ALREADY-DONE / CONTRADICTED / NEEDS-RESPEC / DROP), each cited And each gate report carries a TEA/coverage-debt table, with an uncovered AC recorded as a visible non-gating row And stale artifacts are rebuilt through their owning skills and diverged code is corrected with tests, each traceable to its verdict row

## Boundaries & Constraints

**Always:** Implement only the Surface named in epics.md. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Do not run `scripts/bmad-switch`; pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| the ledger reported intent and nothing had checked it against fact | this story lands | 68/68 verdict rows exist (STILL-VALID / ALREADY-DONE / CONTRADICTED / NEEDS-RESP | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `epics.md` Story 37.2 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `37-2-phase-1-every-remaining-story-gets-a-cited-verdict: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 37.2)

As a fleet operator,
I want all 68 remaining stories given one of five verdicts with `file:line` or
command-output evidence, plus a coverage map and both-directions repair,
So that the backlog is measured against code rather than against its own self-assessment.

**Type:** docs • **Effort:** L • **Deps:** S-37.1 • **FR/AD:** spec-artifact-chain-reconciliation CAP-2, CAP-4, CAP-5
**Surface:** companion `audit-method.md` (verdict enum, traceability-matrix row shape,
coverage-debt row shape, done-claim sampling protocol, two-sided repair rule)
**Given** the ledger reported intent and nothing had checked it against fact **When** this
story lands **Then** 68/68 verdict rows exist (STILL-VALID / ALREADY-DONE / CONTRADICTED /
NEEDS-RESPEC / DROP), each cited
**And** each gate report carries a TEA/coverage-debt table, with an uncovered AC recorded
as a visible **non-gating** row
**And** stale artifacts are rebuilt through their owning skills and diverged code is
corrected with tests, each traceable to its verdict row
**Status:** done — shipped `6fce755995`/`56f3e1eebc`/`1344bd009b`, PRs #401 `1f1af7b36c`
(steward, 4 verdicts) / #402 `bc7c7e78e7` (mason, 28) / #403 `ca516848f8` (marshal, 35+1).
**Carried, not resolved:** 6 of mason's verdicts were *unfalsifiable* at audit time pending
OQ-A1 ("corrected to 24 valid (6 unfalsifiable)"), so 68/68 includes six rows whose premise
could not be settled

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-26`, `MARSHL-CAP-28` and `MARSHL-CAP-29`. Restored: `MARSHL-CAP-26` from `archive-v6/epics.md` line 5530 (Story 37.2's `**FR/AD:**` line: `spec-artifact-chain-reconciliation CAP-2`); `MARSHL-CAP-28` from `archive-v6/epics.md` line 5530 (Story 37.2's `**FR/AD:**` line: `CAP-4`); `MARSHL-CAP-29` from `archive-v6/epics.md` line 5530 (Story 37.2's `**FR/AD:**` line: `CAP-5`).
