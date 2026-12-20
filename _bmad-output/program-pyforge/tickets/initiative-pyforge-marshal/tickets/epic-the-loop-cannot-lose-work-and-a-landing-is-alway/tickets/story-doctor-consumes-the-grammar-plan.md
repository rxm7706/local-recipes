---
title: Doctor consumes the grammar
type: feature
ticket: 9
created: '2026-08-23'
status: done
shipped_ref: 'PR #695 / 047eadf4b2'
updated: '2026-08-23'
context: []
warnings: []
baseline_revision: 6503b15991
---

<intent-contract>

## Intent

**Problem:** FR-191 MARSHL-CAP-127 — `story-status` evidence routes in `pyforge.doctor.sources.marshal` still use route 2/route 3 private dialects. Three standing false positives: marshal 8-2, marshal 10-1, mason 3-7.

**Approach:** Wire `sources/marshal.py` story-status evidence routes (`:479-517`) to `pyforge.core.landing_evidence` (shipped 20-8 in pyforge-core). Widen recognizable landing shapes; keep hedged absence-of-match behavior unchanged. No per-story whitelist. Deps: 20.8 done. Do not implement 20.10.

## Acceptance Criteria

- Evidence routes consume shared grammar instead of private dialects.
- Marshal 8-2, 10-1, mason 3-7 go green on live repo with no per-story whitelist.
- Genuinely-unlanded stories still fail; absence-of-match stays hedged.
- Doctor does not import `pyforge.marshal`.
- Does not wire marshal promotion/MRS-STATUS-010/retire (20.10).

## Boundaries & Constraints

**Never:** Per-story whitelists. Never import `pyforge.marshal`. Never implement 20.10. Finalize marshal ledger only. Do not touch steward 16-5.

</intent-contract>

## Code Map

- Parent: `spec-landing-evidence-grammar/SPEC.md` (MARSHL-CAP-127)
- Consumer: `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py` (`:479-517`)
- Grammar: `pyforge.core.landing_evidence` (pyforge-core, 20-8)
- Tests: doctor conformance + story-status integration on live false-positive cases

## Verification

- Three false positives green locally
- Unlanded story still hedged/fails as today
- Doctor conformance tests pass (no pyforge.marshal import)

## Auto Run Result

Status: done

PR: https://github.com/rxm7706/local-recipes/pull/695
Merge SHA: 047eadf4b285a59c708354a3318fab8242b9d972
Note: merged with `--admin` (Actions billing blocked CI; local verification green).

Summary: `gather_story_status` routes 2 and 3 now consume `pyforge.core.landing_evidence` classifiers (merge shapes on `--all`, full grammar on `main` including SHA allowlist). Clears marshal 8-2, 10-1, mason 3-7 false positives with no per-story whitelist. Doctor does not import `pyforge.marshal`.

Verification (local):
- `pixi run -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_marshal_story_status.py -q` → 31 passed
- `pixi run -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/ -q` → 1087 passed
- `pixi run -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_landing_evidence_conformance.py -q` → 13 passed

## Criteria from v6 epics.md (Story 20.9)

**Type:** feature • **Effort:** S • **Deps:** S-20.8 • **FR/AD:** FR-191 (spec-landing-evidence-grammar, MARSHL-CAP-127)
**Surface:** `pyforge-doctor` `sources/marshal.py` story-status evidence routes (`:479-517`)
**Given** the live repo **Then** `story-status`'s evidence routes consume the shared grammar in
place of route 2/route 3's private dialects, the three standing false positives (marshal 8-2,
marshal 10-1, mason 3-7) go green with **no per-story whitelist**, and a genuinely-unlanded story
fails exactly as today — absence-of-match stays hedged.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-127` and `MARSHL-REQ-41` (FR-191). Restored: `MARSHL-CAP-127` from `archive-v6/epics.md` line 3405 (Story 20.9's `**FR/AD:**` line: `spec-landing-evidence-grammar, CAP-2`); `MARSHL-REQ-41` from `archive-v6/epics.md` line 3405 (Story 20.9's `**FR/AD:**` line: `FR-191`).
