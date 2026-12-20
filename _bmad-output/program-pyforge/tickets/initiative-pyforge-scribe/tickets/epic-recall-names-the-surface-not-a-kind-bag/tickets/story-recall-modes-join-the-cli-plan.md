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

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `e04babcf33` (2026-09-13, "Merge pull request #1318 from rxm7706/scribe/16-1-recall-modes"). Ledger row `16-1-recall-modes-join-the-cli: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `.claude/skills/pyforge-scribe/0.1.0/pyforge-scribe/SKILL.md`, `AGENTS.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/README.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-recall-names-the-surface-not-a-kind-bag/tickets/story-recall-modes-join-the-cli-plan.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-knowledge-layers/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-knowledge-layers/later-caps.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-marshal-fact-visibility/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-portal-recall-defaults/.memlog.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/specs/spec-scribe-recall-modes/.memlog.md` (+12 more)
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `ready-for-dev` → `done` (ledger row `16-1-recall-modes-join-the-cli: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 16.1)

**Type:** feature • **Effort:** S • **Deps:** S-8.5 • **FR/AD:** `spec-scribe-recall-modes` CAP-1
**Surface:** `src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py`, `cli.py`
**Given** `scribe recall` **When** `--mode planning` **Then** candidates are `doc` and `memlog` only
**And** `--mode memory` is `memory` only; `--mode code` is `code` only
**And** `--mode` with `--kind` exits 2
**And** neither flag keeps the SCRIBE-CAP-14 default bag
**And** portal argv is unchanged

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-CAP-25`. Restored on the evidence of `archive-v6/epics.md` line 650, the archived Story's `**FR/AD:**` field: `spec-scribe-recall-modes` CAP-1. `docs/foundry/capability-id-map.yaml` lists that capability under `SCRIBE-CAP-25` (`cited_as`).
