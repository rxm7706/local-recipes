---
title: 'The compile keeps knowledge layers honest'
type: feature
ticket: 4
created: '2026-09-13'
status: done
---

<intent-contract>

## Intent

Fix compile-time stale false positives (mtime vs git), bound retro/memlog/changelog walks, and add named contract surfaces (active Dreams, ready SPECs, fact ledgers).

## Boundaries & Constraints

**Always:** stale iff latest source commit author date > this compile's `compiled_at`. Retros only under `planning-artifacts/retros/`.

**Never:** `*retro*` filename glob; `archive/`; `implementation-artifacts/`; `tests/`; wholesale `docs/`.

</intent-contract>

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** landed on `main` as `6be39246da` (2026-08-15, "doctor: land Story 8.4 -- sprint ledger, dashboard, epics outcome, spec promotion, Epic 8 done"); also `b70a02bae1` (2026-08-15, "doctor: Story 8.4 -- the baseline re-stamps so a second --fix run is a no-op"); also `35d1b71215` (2026-08-08, "herald: Story 8.4 — Progress web tab (static progress.json snapshot)"). Ledger row `8-4-the-compile-keeps-knowledge-layers-honest: done`.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-legacy-deferred-work-backlog-comes-home/tickets/story-the-baseline-re-stamps-so-a-second-run-is-a-no-o-plan.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/sprint-status-ledger.yaml`, `docs/dashboard/data.js`
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- frontmatter `status` `ready-for-dev` → `done` (ledger row `8-4-the-compile-keeps-knowledge-layers-honest: done`).
- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 8.4)

**Type:** feature • **Effort:** M • **Deps:** S-6.3 • S-8.3 • **FR/AD:** `spec-scribe-knowledge-layers` CAP-1 • SCRIBE-CAP-12 • SCRIBE-CAP-13
**Surface:** `src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py`
**Given** a full rebuild **When** a source file's working-tree mtime is older than its latest git commit **Then** that node is not flagged stale; stale requires the commit author date after this compile's `compiled_at`
**And** memlog/changelog/retro walks skip `archive/`, `implementation-artifacts/`, and any `tests/` path segment
**And** retros are only `_bmad-output/projects/*/planning-artifacts/retros/*.md`
**And** `docs/dreams/*.md` with status `dreamt`|`pitched`|`specified`, folder `SPEC.md` with status `ready`|`in-progress`, and `presentations/*/facts.yaml` each become one `kind=doc` node

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-CAP-11`. Restored on the evidence of `archive-v6/epics.md` line 526, the archived Story's `**FR/AD:**` field: `spec-scribe-knowledge-layers` CAP-1 • CAP-2 • CAP-3. `docs/foundry/capability-id-map.yaml` lists that capability under `SCRIBE-CAP-11` (`cited_as`).
