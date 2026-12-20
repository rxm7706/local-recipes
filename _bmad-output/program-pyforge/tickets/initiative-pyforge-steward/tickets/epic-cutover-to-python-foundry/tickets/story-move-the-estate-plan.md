---
title: 'Move the estate'
type: feature
ticket: 5
created: '2026-09-13'
status: blocked
flag:
  key: pyforge.steward.cutover_move_estate
  provider: openfeature-file
  default: {production: off, staging: off, dev: off}
  scope: global
  fallback: "A stays the root of record; the estate does not move"
  cleanup: 90 days after ON in every environment (Q4)   # retrofit block (spec-feature-flag-governance CAP-7, operator ruling R6 of 2026-10-26): the key joins the tree when this story builds
difficulty: heavy
story: 44.5
spec: python-foundry-cutover
surface: [".claude/skills/**", "_bmad/**", "_bmad-output/projects/**", "docs/dreams/**", "presentations/**"]
context: []
warnings: []
deferred: []
declared_low_risk: false
---

> **Retired 2026-11-10 — never dispatch.** Operator ruling 2 of 2026-11-10
> (`docs/dreams/pyforge-unifying-strategy.md` § Realization log): the file-move path retires with
> `steward cutover apply`; skills and the BMAD chain are re-provisioned on foundry, never copied.
> The ledger key is `blocked`; an operator flip does not revive it. Text kept as history.

<intent-contract>

## Intent

**Problem:** Skills, BMAD, decks and Dreams still resolve only from
`local-recipes`. Agents and loops need the lasting root.

**Approach:** `steward cutover apply --phase 1b` moves those trees into
foundry under `skills/{stations,personas,domain}/`. Leave the CFE cell in
place for 44.6. No tracked adapters. `planning-history-scope` is already
answered (`fnd:AD-20`: Dreams + memlogs + capability ledger). Refuse to
run unless `cutover-readiness.md` P11 and P12 are green. **Do not flip
`pyforge.cutover_root`** — that remains an attended operator act after
this Story lands, with no loop running.

## Boundaries & Constraints

**Always:**
- D3: no Deps on 44.11 (win-64 / junction adapters are later).
- Installer-written `bmad-*` / `skf-*` dirs are untouched.
- CFE cell stays for 44.6.

**Never:**
- Never flip `pyforge.cutover_root` in this Story.
- Never track symlink adapters.
- Never move the CFE cell (44.6).

</intent-contract>

## Acceptance Criteria

1. Estate-authored skills live under `skills/{stations,personas,domain}/` in foundry; SKF export writes there.
2. BMAD marker and planning links are generated, never copied.
3. P11/P12 green or the Story refuses.
4. `pyforge.cutover_root` remains `local-recipes`.
5. Ledger key `44-5-move-the-estate` is the only 44.x key this Story may mark `done`.

## Criteria from v6 epics.md (Story 44.5)

> **Retired 2026-11-10 — never dispatch.** Operator ruling 2 of 2026-11-10
> (`docs/dreams/pyforge-unifying-strategy.md` § Realization log): the file-move path retires with
> `steward cutover apply`; skills and the BMAD chain are re-provisioned on foundry, never copied.
> The ledger key moves from `backlog` to `blocked`; an operator flip does not revive it. The text
> below is kept as history.

As a platform operator,
I want the skills tree, the BMAD chain, the decks and the Dreams in foundry with IDE directories as symlink adapters,
So that agents and loops resolve everything from the lasting root.

**Type:** feature • **Effort:** L • **Deps:** S-44.4, S-14.9 • **FR/AD:** fnd:CUTOVR-CAP-2 • fnd:AD-2, fnd:AD-5, fnd:AD-12, fnd:AD-13 (cell stays for 44.6), fnd:AD-15, fnd:AD-18, fnd:AD-19
**Given** the manifest rows for `.claude/skills/**`, `_bmad/**`, `_bmad-output/projects/**`, `docs/dreams/**`, `presentations/**` **When** the move lands **Then** estate-authored skills — the eight station personas included — live under `skills/{stations,personas,domain}/` with SKF export writing there, no adapter is tracked (the 44.11 link step generates `.claude/skills/<x>` on every machine and `.cursor/skills/<x>` where Cursor is detected), installer-written `bmad-*` / `skf-*` dirs are untouched, the CFE cell is left in place for 44.6 (`fnd:AD-13`), and the BMAD chain resolves in foundry with the marker and planning links generated, never copied; the move is `steward cutover apply --phase 1b`, replayable until the flip
**And** the flag flip that follows this story is an attended operator act with no loop running: `pyforge.cutover_root` → `foundry`, the eight loop homes re-provisioned against the foundry remote, the Realization log stamped (`fnd:AD-17`)
**And** the open question `planning-history-scope` is answered before dispatch
**And** this story refuses to run while `cutover-readiness.md` P11 or P12 reads anything but green (fnd:AD-10's own worked example) — after marshal 30.5 and 30.2 and steward 14.9, all confirmed `done` as of 2026-09-07; the check itself, not this prose, is what 44.5 runs against P11/P12's live state at execution time
**Parked 2026-09-13 (regenerate-not-fold):** do **not** dispatch as a tree copy. Suite/skills appear by re-provision from the register (Epic 54 + later). Ledger stays `backlog`. Flag flip remains attended and after the kernel is verified, not after this file-move.
**Status:** blocked (retired 2026-11-10, never dispatched)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `CUTOVR-CAP-2`. Restored on the evidence of `archive-v6/epics.md` line 2821, the archived Story 44.5's `**FR/AD:**` field: fnd:CAP-2 • fnd:AD-2, fnd:AD-5, fnd:AD-12, fnd:AD-13 (cell stays for 44.6), fnd:AD-15, fnd:AD-18, fnd:AD-19
