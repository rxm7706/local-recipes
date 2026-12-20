---
title: 'Default recall omits the code surface'
type: feature
ticket: 5
created: '2026-09-13'
status: done
---

<intent-contract>

## Intent

Keep `code:` nodes in the store. Default `answer()` / `scribe recall` exclude them. `--kind` is the opt-in.

## Boundaries & Constraints

**Never:** change Marshal `--scope` semantics. Never make semantic/pgvector the default.

</intent-contract>

## Spec Change Log

- **2026-09-13:** implemented — `answer(..., kinds=)` defaults to all kinds
  except `code`; `scribe recall --kind` is explicit. Marshal `--scope` argv
  unchanged.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `8-5-default-recall-omits-the-code-surface: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `ready-for-dev` → `done` (ledger row `8-5-default-recall-omits-the-code-surface: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 8.5)

**Type:** feature • **Effort:** S • **Deps:** S-2.4 • S-8.4 • **FR/AD:** `spec-scribe-knowledge-layers` CAP-4
**Surface:** `src/shared/packages/pyforge-scribe/src/pyforge/scribe/recall.py`, `src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py`
**Given** an unscoped `scribe recall` **When** the only token overlap is a `kind=code` node **Then** the result is `no grounded answer found`
**And** `scribe recall --kind code` (or `answer(..., kinds={"code"})`) may return that node
**And** Marshal `--scope` behavior is unchanged

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-CAP-14`. Restored on the evidence of `archive-v6/epics.md` line 534, the archived Story's `**FR/AD:**` field: `spec-scribe-knowledge-layers` CAP-4. `docs/foundry/capability-id-map.yaml` lists that capability under `SCRIBE-CAP-14` (`cited_as`).
