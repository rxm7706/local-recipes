---
title: 'Recall modes join the CLI'
type: feature
ticket: 1
created: '2026-09-13'
status: done
---

<intent-contract>

## Intent

Add `--mode planning|memory|code` as exclusive kind bags. Default
recall stays the SCRIBE-CAP-14 bag. Internal lexical/semantic `mode=` is
unchanged.

## Boundaries & Constraints

**Always:** exclusive with `--kind`; unknown mode exits 2.

**Never:** portal argv change; semantic as default.

</intent-contract>

## Spec Change Log

- **2026-09-13:** minted for Story 16.1 / `spec-scribe-recall-modes` CAP-1.
- **2026-09-13:** implemented — `--mode` bags; exclusive with `--kind`.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `e04babcf33` (2026-09-13, "Merge pull
request #1318 from rxm7706/scribe/16-1-recall-modes"). Ledger row `16-1-recall-modes-join-the-cli: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only —
see the landing commit(s) above. **Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `ready-for-dev` → `done` (ledger row `16-1-recall-modes-join-the-cli: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 16.1)

**Type:** feature • **Effort:** S • **Deps:** S-8.5 • **FR/AD:** `spec-scribe-recall-modes` CAP-1
**Surface:** `src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py`, `cli.py`
**Given** `scribe recall` **When** `--mode planning` **Then** candidates are `doc` and `memlog` only
**And** `--mode memory` is `memory` only; `--mode code` is `code` only
**And** `--mode` with `--kind` exits 2
**And** neither flag keeps the SCRIBE-CAP-14 default bag
**And** portal argv is unchanged

## Covers

The entry covers `SCRIBE-CAP-25`.
