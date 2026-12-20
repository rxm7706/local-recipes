---
title: '3.10: Unpushed work is measured by tip, never by name'
type: chore
ticket: 10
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

**Problem:** As the operator, I want `unpushed-work-check` to compare tips rather than branch names, So that a branch whose remote copy is stale stops reporting as safe.

**Approach:** See Surface / Given-When-Then in epics.md.

Ledger key: `3-10-unpushed-work-is-measured-by-tip-never-by-name`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: change / S / —.

### Living CAP citations

- Cited from epics.md: FR-171

## Acceptance Criteria

- Given a local branch whose name exists on origin but whose remote tip is behind When `unpushed-work-check` runs Then it is reported as unpushed work, with the count of commits the remote lacks And station branches (`loop/*`) are in scope — they are exactly the long-lived branches whose name always exists remotely and whose tip silently falls behind between runs And a branch whose remote tip matches, or which is an ancestor of the remote, is still silent — the fix must not turn every branch into a finding And a regression test replays the live case: `loop/pyforge-doctor` on origin at `3f43f486c9` with the local branch 8 commits ahead reported clean under the name check, and reports under the tip check

## Boundaries & Constraints

**Always:** Implement only the Surface named in epics.md. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Do not run `scripts/bmad-switch`; pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| a local branch whose name exists on origin but whose remote tip is behind | `unpushed-work-check` runs | it is reported as unpushed work, with the count of commits the remote lacks | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `epics.md` Story 3.10 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `3-10-unpushed-work-is-measured-by-tip-never-by-name: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 3.10)

As the operator,
I want `unpushed-work-check` to compare tips rather than branch names,
So that a branch whose remote copy is stale stops reporting as safe.

**Type:** change • **Effort:** S • **Deps:** — • **FR/AD:** FR-171

**Added 2026-08-09.** `find_unpushed`'s `if br in remote: continue` asks *"does a remote copy
exist?"* while the detector presents itself as answering *"is the work safe?"*

**Acceptance Criteria:**

**Given** a local branch whose name exists on origin but whose remote tip is behind
**When** `unpushed-work-check` runs
**Then** it is reported as unpushed work, with the count of commits the remote lacks
**And** station branches (`loop/*`) are in scope — they are exactly the long-lived branches
whose name always exists remotely and whose tip silently falls behind between runs
**And** a branch whose remote tip matches, or which is an ancestor of the remote, is still
silent — the fix must not turn every branch into a finding
**And** a regression test replays the live case: `loop/pyforge-doctor` on origin at
`3f43f486c9` with the local branch 8 commits ahead reported clean under the name check, and
reports under the tip check

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-21` (FR-171). Restored: `MARSHL-REQ-21` from `archive-v6/epics.md` line 890 (Story 3.10's `**FR/AD:**` line: `FR-171`).

Also added 2026-12-19 by marshal Story 140.2: the entry covers `MARSHL-CAP-89`. Restored: `MARSHL-CAP-89` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-REQ-21`, which Story 3.10 covers.
