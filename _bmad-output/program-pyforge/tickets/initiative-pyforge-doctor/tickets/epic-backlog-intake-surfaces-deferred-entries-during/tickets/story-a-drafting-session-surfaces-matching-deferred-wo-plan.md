---
title: "Story 13.1: A drafting session surfaces matching deferred-work entries for an epic"
type: feature
ticket: 1
created: "2026-08-21"
status: done
recovery_tier: 3
recovery_source: "epics.md"
recovery_date: "2026-09-18"
---

<!-- MINTED 2026-09-18 from epics.md Intent + ACs (Story 13.1). No Tier-3 draft was
     present under planning-artifacts/specs/ as spec-<ledger-key>.md. -->

## Intent

A drafting session surfaces matching deferred-work entries for a named epic or story.
Decomposes `spec-backlog-intake-check` CAP-1. Trigger is a `pyforge.doctor.sources`
detector / `doctor` CLI verb invoked manually by a drafting session — matching every
other Doctor capability's shape, not a hook into `bmad-create-story` (retired in 6.11)
or `bmad-create-epics-and-stories` prompt instructions.

Scan is a parsed id token, never a bare string-contains check (avoids repeating
`DW-CHAIN-COMPLETENESS-1` / Story 12.3). Nothing is auto-written into the story/spec.

**Deps:** —

## Acceptance Criteria

- **Given** an epic or story identifier named at invocation, **When** the new
  detector/verb runs, **Then** it scans tracked `deferred-work-ledger.md` files
  fleet-wide for entries whose `owner:`/prose precisely names that epic or story id —
  a parsed id token, never a bare string-contains check — **And** surfaces each match
  as a candidate acceptance criterion with its source ledger, entry id, and summary,
  for the drafting session to accept, reject, or reword. Nothing is auto-written into
  the story/spec (DOCTOR-CAP-10).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` — expected: pass (station verify
  suite; contract mint, no new per-story claim).

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `13-1-a-drafting-session-surfaces-matching-deferred-work-entries-for-an-epic: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 13.1)

**Given** an epic or story identifier named at invocation **When** the new detector/verb runs
**Then** it scans tracked `deferred-work-ledger.md` files fleet-wide for entries whose
`owner:`/prose precisely names that epic or story id — a parsed id token, never a bare
string-contains check, per the Spec's own constraint (avoids repeating `DW-CHAIN-COMPLETENESS-1`'s
substring-membership bug, Story 12.3's own fix target) — and surfaces each match as a candidate
acceptance criterion with its source ledger, entry id, and summary, for the drafting session to
accept, reject, or reword. Nothing is auto-written into the story/spec (DOCTOR-CAP-10). **Deps:** —

**Epic 13 clears to dispatch** — one story, no dependencies, concrete.

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-CAP-10`. Restored `DOCTOR-CAP-10` on `archive-v6/epics.md` line 1424: Story 13.1's `FR/AD` line names it through `docs/foundry/capability-id-map.yaml` (`cited_as` of `DOCTOR-CAP-10`).
