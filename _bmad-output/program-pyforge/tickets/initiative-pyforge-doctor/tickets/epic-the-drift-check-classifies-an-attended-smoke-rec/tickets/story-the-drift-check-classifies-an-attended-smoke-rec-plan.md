---
title: "82.1: the drift check classifies an attended-smoke record"
type: bugfix
ticket: 1
created: '2026-12-03'
status: done
difficulty: 'easy'
story: 82-1-the-drift-check-classifies-an-attended-smoke-record
spec: spec-pyforge-doctor
surface:
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py
  - src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py
  - src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py
  - scripts/bmad_drift_check.py
  - _bmad-output/projects/pyforge-doctor/planning-artifacts/specs/spec-82-1-the-drift-check-classifies-an-attended-smoke-record.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** On 2026-12-02 the operator ran `agy` by hand ahead of marshal Story 136.2, saved the observation at `pyforge-marshal/implementation-artifacts/agy-smoke-136-2-2026-12-02.md` and copied it into that story's spec. No classification rule names the shape, so `check_coverage` reports the file as `uncovered` (HARD) and `test_bmad_artifacts_integrity` goes red on any machine that holds it. CI's fresh clone holds no Tier-3 files, so it stays green.

**Approach:** Add one row to `TIER3_RUN_ARTIFACTS` in the file's dated-comment convention, for `implementation-artifacts/agy-smoke-<story>-<date>.md`, class `local:smoke-record`, citing as its writer the story spec that names the shape. Add the row's sample to the Tier-3 shape meta-test and its writer token, and the same row to the hand-synced reference copy in `scripts/bmad_drift_check.py` (`tests/scripts/test_bmad_drift_check_tier3_classify.py` holds the two lists equal). The date is part of the pattern, so a look-alike without one still fails as `uncovered`.

Ledger key: `82-1-the-drift-check-classifies-an-attended-smoke-record`. Type / Effort / Deps: fix / easy / none.

### Living CAP citations

- DOCTOR-CAP-11 (a new shape is classified rather than falling through to `UNKNOWN`) and DOCTOR-CAP-12 (one classification rule in the dated-comment convention, the fail-closed default for a file no rule matches unchanged), realized with no text change. This story mints no capability.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none.

## Boundaries & Constraints

**Always:** show the new unit test red before the row exists; classify the operator's file, never delete it; read a verdict from the command's exit code.

**Never:** hand-edit `SPEC.md` or `sprint-status-ledger.yaml`; change `check_coverage`; add a catch-all that lets an unnamed Tier-3 shape pass.

</intent-contract>

## Acceptance Criteria

- **AC1 — red first.** Before the row exists, a project whose Tier-3 root holds `agy-smoke-136-2-2026-12-02.md` reports one `uncovered` finding.
- **AC2 — the shape is covered.** After the row, the same project reports none, and the live `pyforge-marshal` tree of a checkout that holds the file reports no `FAIL` finding.
- **AC3 — the default still holds.** `agy-smoke-136-2-notes.md` (no date) still reports `uncovered`.
- **AC4 — the row names a real writer, and the two lists agree.** The meta-test's row, its writer token and the story spec it cites agree, and the reference copy in `scripts/bmad_drift_check.py` equals the factory's rows.
- **AC5 — the station is green.** `pixi run -e pyforge-doctor pyforge-doctor-test`, `pyforge-doctor-live-test` and `pixi run -e pyforge-guild lint-types` exit 0.

## Verification

**Commands:**
- `pixi run -e pyforge-doctor python -m pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py` -- expected: exit 0.
- `pixi run -e pyforge-guild python -m pytest tests/scripts/test_bmad_drift_check_tier3_classify.py` -- expected: exit 0 (the `scripts-lib-test` lane runs it).
- `pixi run -e pyforge-doctor pyforge-doctor-test` -- expected: exit 0.
- `pixi run -e pyforge-doctor pyforge-doctor-live-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.

## Spec Change Log

- 2026-12-03: minted from the station Dream's entry "the drift check classifies an attended-smoke record" and the operator ruling of the same date ("Yes, fix both"). Found by the steward effort of that date (the `local-recipes` decoupling plan, PR #2472), which named it as a failure on a checkout that holds the file only.
- 2026-12-03: status done. AC1 was shown red before the row existed (`test_agy_smoke_record_is_classified_and_not_flagged_uncovered`: `uncovered` against `bmad-drift`); after the row, the unit and meta tests pass (113 in the two files after the review's extra look-alikes), and `gather` on the primary checkout, which holds the file, reports no `FAIL` finding and classifies it `local:smoke-record`. The file was left in place.
- 2026-12-03: the full preflight's `scripts-lib-test` lane found a second copy the first pass missed: `scripts/bmad_drift_check.py` keeps a hand-synced list of the same rows, and `tests/scripts/test_bmad_drift_check_tier3_classify.py` holds it equal to the factory's. The row was added there (53 tests pass), and the Surface, the Epic and the Dream entry now name that file.
- 2026-12-03: independent review in two fresh sessions (code and tests; chain artifacts and claims) before merge. No blocker. Fixed: the guard test now covers five look-alikes (a suffix after the date, another case, another harness, `.md.query-ran`, no date), the row's comment says the shape is agy-only on purpose, the writer wording says "skill file, or story spec", Epic 82's boundaries and this spec's Verification name `scripts/bmad_drift_check.py` and its test. The PRD and spine restamps first made for the chain-currency edge were reverted: the Spec's memlog line is a bookkeeping event, so only the Epic mint needs the epics stamp.

## Criteria from v6 epics.md (Story 82.1)

As an operator whose checkout holds a hand-saved smoke record under a project's Tier-3 directory,
I want the drift check to know that shape,
So that a gitignored note cannot turn the integrity test red on my machine while CI stays green.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** DOCTOR-CAP-11 and DOCTOR-CAP-12 (realized with no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py`, `src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py`, `src/shared/packages/pyforge-doctor/tests/meta/test_bmad_drift_tier3_marshal_shapes.py`, `scripts/bmad_drift_check.py`
**Spec:** `planning-artifacts/specs/spec-82-1-the-drift-check-classifies-an-attended-smoke-record.md`
**Given** `implementation-artifacts/agy-smoke-136-2-2026-12-02.md` under `pyforge-marshal`, which no classification rule names
**When** one row for the shape `agy-smoke-<story>-<date>.md` joins `TIER3_RUN_ARTIFACTS`, citing the story spec that names it as its writer, with its meta-test row and writer token and the same row in the hand-synced reference copy in `scripts/bmad_drift_check.py`
**Then** `check_coverage` reports no `uncovered` finding for the file, `test_bmad_artifacts_integrity` exits 0 on a checkout that holds it, and a look-alike without a date still reports `uncovered`
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-CAP-11` and `DOCTOR-CAP-12`. Restored `DOCTOR-CAP-11` on `archive-v6/epics.md` line 4830: Story 82.1's `FR/AD` line names `CAP-11`; `DOCTOR-CAP-12` on `archive-v6/epics.md` line 4830: Story 82.1's `FR/AD` line names `CAP-12`.
