---
title: '40.4: No document still frames it as a separate thing'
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

**Problem:** As a fleet operator, I want every `Satellite: Genesis Installer` header and separate-thing prose removed from the planning tree, So that the retirement is real in the documents, not only in the numbering.

**Approach:** See Surface / Given-When-Then in epics.md.

Ledger key: `40-4-no-document-still-frames-it-as-a-separate-thing`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: docs / M / S-40.2.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-120` ← `spec-genesis-installer-name-retirement CAP-6`.

## Acceptance Criteria

- Given the 2026-08-02 consolidation left satellite framing in place When this story lands Then `grep -i "genesis.installer"` across `{prds,architecture,specs,briefs}` returns nothing outside `archive/` and memlogs

## Boundaries & Constraints

**Always:** Implement only the Surface named in epics.md. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Do not run `scripts/bmad-switch`; pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| the 2026-08-02 consolidation left satellite framing in place | this story lands | `grep -i "genesis.installer"` across `{prds,architecture,specs,briefs}` returns  | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `epics.md` Story 40.4 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `40-4-no-document-still-frames-it-as-a-separate-thing: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 40.4)

As a fleet operator,
I want every `Satellite: Genesis Installer` header and separate-thing prose removed from
the planning tree,
So that the retirement is real in the documents, not only in the numbering.

**Type:** docs • **Effort:** M • **Deps:** S-40.2 • **FR/AD:** spec-genesis-installer-name-retirement CAP-6
**Given** the 2026-08-02 consolidation left satellite framing in place **When** this story
lands **Then** `grep -i "genesis.installer"` across `{prds,architecture,specs,briefs}`
returns nothing outside `archive/` and memlogs
**Status:** done — but **only at the second attempt, and the Spec says so rather than
hiding it.** The 2026-09-11 sweep recorded `NOT fully passing, not fabricating a clean
result` with a live header surviving at `brief.md:172`; `0ce1db84ce` (2026-09-12) closed it,
fixing that header plus three prose mentions **and six more live headers in
`../../../initiative-pyforge-marshal.md`** — marshal's own kernel Spec, which the prior pass had never
looked at

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-120`. Restored: `MARSHL-CAP-120` from `archive-v6/epics.md` line 5811 (Story 40.4's `**FR/AD:**` line: `spec-genesis-installer-name-retirement CAP-6`).
