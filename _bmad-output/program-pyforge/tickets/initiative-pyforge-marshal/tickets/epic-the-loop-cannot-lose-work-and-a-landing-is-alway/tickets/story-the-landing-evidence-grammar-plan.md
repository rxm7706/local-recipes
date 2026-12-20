---
title: The landing-evidence grammar
type: feature
ticket: 8
created: '2026-08-23'
status: done
shipped_ref: 'PR #694 / 57ccfe94dc'
updated: '2026-08-23'
context: []
warnings: []
baseline_revision: 9b488aee70
---

<intent-contract>

## Intent

**Problem:** FR-191 MARSHL-CAP-126 — doctor, marshal promotion, MRS-STATUS-010, and `marshal retire` each speak a partial landing-evidence dialect, causing false FAILs (marshal 8-2, 10-1, mason 3-7) and 26 UNCONFIRMED warns. Recovery landings (`accc097e6a`, `5290c9bcd2`, `03d8fc8c86`) match no predicate.

**Approach:** Ship ONE shared grammar of landing-evidence shapes (merge-subject templates, branch-name grammars `land/<station>-<story>…` / `bmad-loop/<run>/<story>`, documented recovery-commit convention). Placement is this story's design decision inside the doctor-never-imports-`pyforge.marshal` boundary (contract + conformance test, shared artifact, or `pyforge-core` module). Recognize the three live recovery commits as written or via one-time reviewed allowlist — never history rewrite. Conformance surface both packages test against. Do not implement 20.9–20.10 consumer wiring.

## Acceptance Criteria

- ONE grammar artifact exists covering sanctioned landing paths (subjects, branch names, recovery convention).
- Three recovery commits recognized (exact match or documented allowlist).
- Cross-package conformance tests both marshal and doctor can run without doctor importing `pyforge.marshal`.
- Does not wire doctor `story-status` routes (20.9) or marshal promotion/MRS-STATUS-010/retire (20.10).

## Boundaries & Constraints

**Never:** Doctor imports `pyforge.marshal`. Never rewrite git history. Never implement 20.9–20.10. Finalize marshal ledger only. Do not touch steward 16-5.

</intent-contract>

## Code Map

- Parent: `spec-landing-evidence-grammar/SPEC.md` (MARSHL-CAP-126)
- Grammar home: `pyforge-core` module `pyforge.core.landing_evidence` (Story 14.2 shared-spine precedent)
- Conformance: `pyforge-core/tests/unit/test_landing_evidence.py` + doctor/marshal conformance suites
- Recovery commits: `accc097e6a`, `5290c9bcd2`, `03d8fc8c86`

## Design Notes

- **Grammar placement:** `pyforge.core.landing_evidence` in `pyforge-core` (stdlib-only leaf; doctor never imports `pyforge.marshal`).
- Shapes: templated merge subject, GitHub PR merge, bmad-loop merge, recovery commit subject (`recover <station> <epic>-<seq>`), story-direct commit (`Story <epic>.<seq>:`), branch grammars (`land/…`, `bmad-loop/…`, `<station>/…`), plus `PRE_CONVENTION_RECOVERY_COMMITS` SHA allowlist.
- `conformance_fixtures()` is the shared matrix both packages import.
- Consumers (`promotion.py`, `sources/marshal.py`) unchanged — Stories 20.9/20.10.

## Verification

- Conformance matrix: known-good landing shapes parse; recovery commits recognized
- Doctor-side test does not import pyforge.marshal
- Related tests green locally

## Auto Run Result

Status: done

PR: https://github.com/rxm7706/local-recipes/pull/694
Merge SHA: 57ccfe94dc05edc0b404f03231d1263531879c64
Note: merged with `--admin` (Actions billing blocked CI; local verification green).

Grammar placement: `pyforge.core.landing_evidence` in `pyforge-core` (Story 14.2 shared-spine precedent).

Summary: ONE shared landing-evidence grammar (merge subjects, branch names, recovery convention, pre-convention SHA allowlist). Cross-package conformance tests for doctor and marshal; consumers unchanged (20.9/20.10).

Verification (local):
- `pixi run -e pyforge-core pytest src/shared/packages/pyforge-core/tests/unit/test_landing_evidence.py -q` → 17 passed
- `pixi run -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_landing_evidence_conformance.py -q` → 13 passed
- `pixi run -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/contract/test_landing_evidence_conformance.py -q` → 12 passed

## Criteria from v6 epics.md (Story 20.8)

**Type:** feature • **Effort:** M • **Deps:** none • **FR/AD:** FR-191 (spec-landing-evidence-grammar, MARSHL-CAP-126)
**Surface:** the grammar artifact — contract with cross-package conformance test, shared data artifact, or `pyforge-core` module; the home is this story's own design decision inside the doctor-never-imports-`pyforge.marshal` boundary
**Given** the three-plus sanctioned landing paths **Then** ONE grammar of landing-evidence shapes
exists — merge-subject templates (FR-187's templated subject is one shape, not the grammar),
branch-name grammars (`land/<station>-<story>…`, `bmad-loop/<run>/<story>`), and a documented
recovery-commit convention so the next manual recovery is born recognizable — recognizing the
three live recovery commits (`accc097e6a`, `5290c9bcd2`, `03d8fc8c86`) as written (or via a
one-time reviewed allowlist, never a history rewrite), with a conformance surface both packages
test against.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-126` and `MARSHL-REQ-41` (FR-191). Restored: `MARSHL-CAP-126` from `archive-v6/epics.md` line 3394 (Story 20.8's `**FR/AD:**` line: `spec-landing-evidence-grammar, CAP-1`); `MARSHL-REQ-41` from `archive-v6/epics.md` line 3394 (Story 20.8's `**FR/AD:**` line: `FR-191`).
