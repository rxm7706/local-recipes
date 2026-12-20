---
title: 'Marshal codegraph owns symbol navigation'
type: chore
ticket: 1
created: '2026-09-13'
status: done
---

<intent-contract>

## Intent

One navigation owner: Marshal `codegraph.db` for symbols. Graphify
`code:` stays an AST/report extra, not the nav API.

## Boundaries & Constraints

**Always:** write session sentences outside the `bmad:context` block;
unit test fails if they leave `AGENTS.md`; Cursor rule stays consistent
(force-add).

**Never:** delete graphify; default-recall `code:`; `codegraph install
--target claude`; nightly-graphify `recipes/` or repo root; flip Epic 44.

</intent-contract>

## Spec Change Log

- **2026-09-13:** minted and implemented for Story 17.1 /
  `spec-scribe-code-navigation-owner` CAP-1.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `17-1-marshal-codegraph-owns-symbol-navigation: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 17.1)

**Type:** docs • **Effort:** S • **Deps:** S-8.6 • S-16.1 • **FR/AD:** `spec-scribe-code-navigation-owner` CAP-1
**Surface:** `AGENTS.md` (outside `bmad:context`), `src/shared/packages/pyforge-scribe/src/pyforge/scribe/extras/graphify.py`, `src/shared/packages/pyforge-scribe/tests/unit/test_navigation_owner.py`, `.cursor/rules/scribe-recall.mdc`
**Given** graphify `code:` and Marshal `codegraph.db` both answer “where is this symbol?”
**When** this story lands
**Then** `AGENTS.md` outside `bmad:context` names Marshal `codegraph.db` as symbol nav owner and forbids `scribe recall --mode code` for symbols
**And** the graphify extra module docstring says it is not the nav API
**And** a unit test fails if those AGENTS sentences are removed
**And** `.cursor/rules/scribe-recall.mdc` stays consistent (force-add if `.cursor/` is gitignored)
**And** default recall still omits `code:`; graphify is not deleted; `codegraph install --target claude` is not run; recipes/ and repo root are not nightly-graphified
**Status:** done

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-CAP-5`. Restored on the evidence of `archive-v6/epics.md` line 665, the archived Story's `**FR/AD:**` field: `spec-scribe-code-navigation-owner` CAP-1. `docs/foundry/capability-id-map.yaml` lists that capability under `SCRIBE-CAP-5` (`cited_as`).
