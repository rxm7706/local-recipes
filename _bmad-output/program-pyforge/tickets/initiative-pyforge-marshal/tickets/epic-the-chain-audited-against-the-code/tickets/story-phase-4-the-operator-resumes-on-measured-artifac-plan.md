---
title: '37.6: Phase 4 — the operator resumes on measured artifacts'
type: chore
ticket: 6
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

**Problem:** As a fleet operator, I want a final baseline re-stamp, a regenerated board and a per-station go/no-go sheet, So that the resume decision reads measurements rather than presumption.

**Approach:** companion `resume-package-2026-08-10.md` — the decision sheet itself

Ledger key: `37-6-phase-4-the-operator-resumes-on-measured-artifacts`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: docs / M / S-37.5.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-31` ← `spec-artifact-chain-reconciliation CAP-7`.

## Acceptance Criteria

- Given the audit is complete When this story lands Then the baseline is stamped, the board matches the ledger, and the story projection is backed by verdict rows And the per-station sheet names specific unmet gates rather than rubber-stamping

## Boundaries & Constraints

**Always:** Implement only the Surface named in epics.md. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Do not run `scripts/bmad-switch`; pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| the audit is complete | this story lands | the baseline is stamped, the board matches the ledger, and the story projection  | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `epics.md` Story 37.6 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `37-6-phase-4-the-operator-resumes-on-measured-artifacts: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 37.6)

As a fleet operator,
I want a final baseline re-stamp, a regenerated board and a per-station go/no-go sheet,
So that the resume decision reads measurements rather than presumption.

**Type:** docs • **Effort:** M • **Deps:** S-37.5 • **FR/AD:** spec-artifact-chain-reconciliation CAP-7
**Surface:** companion `resume-package-2026-08-10.md` — the decision sheet itself
**Given** the audit is complete **When** this story lands **Then** the baseline is stamped,
the board matches the ledger, and the story projection is backed by verdict rows
**And** the per-station sheet names specific unmet gates rather than rubber-stamping
**Status:** done — shipped `9717b8a555` (2026-08-10), closing at 267/339 stories, 53/65
epics. **Shipped NO-GO for two stations** — mason and marshal both read "NO-GO until one
correct-course session"; both were lifted the same day by `8549892cce` / `f0f631ed17`,
**outside** this Spec's eight PRs. Standing hazards were carried forward explicitly rather
than closed (Tier-3 stale records at preflight; kedro-viz export ordering churn;
`test-architecture.md` wholesale-stale at 5 of 8 stations)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-31`. Restored: `MARSHL-CAP-31` from `archive-v6/epics.md` line 5598 (Story 37.6's `**FR/AD:**` line: `spec-artifact-chain-reconciliation CAP-7`).
