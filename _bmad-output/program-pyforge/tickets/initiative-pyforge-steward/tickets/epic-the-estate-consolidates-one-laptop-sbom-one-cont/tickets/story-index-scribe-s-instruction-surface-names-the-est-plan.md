---
title: '67.7: Index — scribe''s instruction surface names the estate first (scribe 21.1)'
type: chore
ticket: 7
created: '2026-09-25'
status: done
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-unifying-strategy.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** STEWRD-CAP-15's surface is scribe's instruction surface; steward needs one row showing it.

**Approach:** This row flips `done` when scribe Story 21.1 closes.

## Boundaries & Constraints

**Always:**
- Scribe's artifacts are named, never edited, by steward.

**Never:**
- Do not merge PRs #1563 / #1564 / #1576; port their payload by hand where this story names it.
- Do not flip any Epic 44 `blocked` key or `pyforge.cutover_root`.
- Do not hand-edit `sprint-status-ledger.yaml` or any `SPEC.md`.
- Do not edit `rxm7706/python-foundry`.
- Do not flip this key off `blocked` before scribe 21.1 is `done` (operator confirmation required).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| scribe 21.1 done | scribe ledger | row flips `done` | n/a |

</intent-contract>

## Binding

Parent Spec capability: `spec-python-foundry-cutover fnd:CUTOVR-CAP-15`.
Dream: `docs/dreams/pyforge-unifying-strategy.md` § *Where next* → *Consolidation — 2026-09-25*.
Ledger key: `67-7-index-scribe-s-instruction-surface-names-the-estate-first-scribe-21-1`.
Ledger status at mint: `blocked` — operator confirmation required to flip.
Minted 2026-09-25 from `epics.md` so `marshal factory dispatch` can resolve `spec-67-7-index-scribe-s-instruction-surface-names-the-estate-first-scribe-21-1.md`.

## Epic excerpt

**Type:** index • **Effort:** S • **Deps:** cross-station: scribe Story 21.1 (ledger `blocked` until it closes) • **FR/AD:** fnd:CUTOVR-CAP-15
**Surface:** this file only (the index row). Scribe's artifacts are **named, never edited** by steward.
**Given** scribe owns the instruction surface (`spec-pyforge-scribe:SCRIBE-CAP-27`) and SCRIBE-CAP-15's surface is `AGENTS.md` / `CLAUDE.md`
**When** scribe lands Story 21.1
**Then** this row flips `done`

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (the station's `verify_commands`).

**Manual checks:**
- scribe ledger shows `21-1-agents-md-opens-with-what-this-repository-is: done`.

## Outcome

Flipped `done` 2026-09-26, on operator confirmation. AGENTS.md requires that confirmation before a `blocked` key moves.
- Scribe Story 21.1 landed through PR #1621, merge `b031a4d695` ("Merge pyforge-scribe/21-1 into main").
  - `git merge-base --is-ancestor` confirms its commits are on `main`.
  - Scribe's tracked ledger on `main` reads `21-1-agents-md-opens-with-what-this-repository-is: done` and `epic-21: done`.
- Steward changed only its own index row: this spec, the Story 67.7 status line in `epics.md`, and the ledger row through `sprint-ledger-sync`. No scribe artifact was edited.
- `pixi run --frozen -e pyforge-steward pyforge-steward-test`: 1695 passed, 2 skipped.

## Criteria from v6 epics.md (Story 67.7)

**Type:** index • **Effort:** S • **Deps:** cross-station: scribe Story 21.1 (ledger `blocked` until it closes) • **FR/AD:** fnd:CUTOVR-CAP-15
**Surface:** this file only (the index row). Scribe's artifacts are **named, never edited** by steward.
**Given** scribe owns the instruction surface (`spec-pyforge-scribe:SCRIBE-CAP-27`) and SCRIBE-CAP-15's surface is `AGENTS.md` / `CLAUDE.md`
**When** scribe lands Story 21.1
**Then** this row flips `done`
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CUTOVR-CAP-15`. Restored on the evidence of `archive-v6/epics.md` line 4690, the archived Story 67.7's `**FR/AD:**` field: fnd:CAP-15
