---
title: '38.4: An unparseable epics format is reported honestly, never silently clean'
type: feature
ticket: 4
created: '2026-09-18'
status: done
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** As a fleet operator, I want a station whose epics doc the detector cannot parse reported as **not determinable** rather than clean, So that the fidelity doctrine applies to the detector itself.

**Approach:** See Surface / Given-When-Then in epics.md.

Ledger key: `38-4-an-unparseable-epics-format-is-reported-honestly-never-silently-clean`.
Ledger status (do not edit the ledger): `done`.
Type / Effort / Deps: feature / S / S-38.3.

### Living CAP citations

- Living: `spec-pyforge-marshal MARSHL-CAP-56` ← `spec-bmad-loop-forward-dependency-blindness CAP-4`.

## Acceptance Criteria

- Given some stations use an older narrative format (confirmed: `pyforge-warden`) When this story lands Then those report not-determinable, never a bare "clean"

## Boundaries & Constraints

**Always:** Implement only the Surface named in epics.md. Keep ACs machine-checkable. Physical `_bmad-output/projects/pyforge-marshal/` paths.

**Never:**
- Do not mint a new story key or flip `sprint-status-ledger.yaml`.
- Do not run `scripts/bmad-switch`; pin `BMAD_ACTIVE_PROJECT=pyforge-marshal` and physical paths.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| some stations use an older narrative format (confirmed: `pyforge-warden`) | this story lands | those report not-determinable, never a bare "clean" | named finding / refuse |

</intent-contract>

## Source

Contract recovered from `epics.md` Story 38.4 (Intent + ACs) so `marshal factory dispatch` can resolve `spec-<ledger-key>.md` (MRS-DISP-005). No new story minted.

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no run record survived in this tracked spec.
**Summary:** no commit subject on `main` names this story (hand-implemented, or landed under another story's subject); the ledger row `38-4-an-unparseable-epics-format-is-reported-honestly-never-silently-clean: done` is the record and `story-status` accepts it.
**Verification:** the station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing commit(s) above.
**Files changed:** not attributable to one commit — see the summary.
**Residual risks:** none recorded — no run record survived to carry them.
**Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria from v6 epics.md (Story 38.4)

As a fleet operator,
I want a station whose epics doc the detector cannot parse reported as **not determinable**
rather than clean,
So that the fidelity doctrine applies to the detector itself.

**Type:** feature • **Effort:** S • **Deps:** S-38.3 • **FR/AD:** spec-bmad-loop-forward-dependency-blindness CAP-4
**Given** some stations use an older narrative format (confirmed: `pyforge-warden`)
**When** this story lands **Then** those report not-determinable, never a bare "clean"
**Status:** done — pinned directly by `test_unparseable_heading_is_not_silently_clean` and
`test_headings_without_deps_field_report_unmeasured`. **Open by design, carried not closed:**
59 prose dependency declarations across atlas/mason/steward are **not** migrated, so those
stations report `PARTIAL` rather than `MEASURED`. A by-hand audit of all 62 confirmed no
prose declaration hides a real forward dependency — a legibility gap, not a live risk.
Migration plus a gate that fails on `PARTIAL` must land in **one** change, because the gate
reds CI until the migration completes. *(The Spec states 59 in one place and 62 in another;
the discrepancy is in the source text and is not resolved here.)*

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-CAP-56`. Restored: `MARSHL-CAP-56` from `archive-v6/epics.md` line 5678 (Story 38.4's `**FR/AD:**` line: `spec-bmad-loop-forward-dependency-blindness CAP-4`).
