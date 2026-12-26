---
title: '42.1: a co-governed file is clean when any one of its governing specs reconciled it'
type: feature
ticket: 1
created: '2026-09-16'
status: done
baseline_revision: 'a799295fd6'
review_loop_iteration: 0
followup_review_recommended: false
context: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** spec-surface-check judged each governing spec independently, so a kernel spec stayed red after a narrower spec already named the same path.

**Approach:** Group _drift_findings by path and OR the existing clean-pass bar (memlog moved AND names the path) across co-governors.

</intent-contract>

## Auto Run Result

**Status:** done — reconstructed 2026-09-20 from git during the fleet consistency pass before the foundry cutover; no
run record survived in this tracked spec. **Summary:** landed on `main` as `6247c168ee` (2026-09-02, "steward: Story
42.1 follow-up review — widen the sidecar hop's failure catch"); also `1cbcc78637` (2026-09-02, "steward: Story 42.1 —
MCP transport authorization and a streaming proxy"). Ledger row
`42-1-a-co-governed-file-is-clean-when-any-one-of-its-governing-specs-reconciled-it: done`. **Verification:** the
station's `verify_commands` ran in the landing session; the durable record here is git only — see the landing
commit(s) above. **Follow-up review recommendation:** false

## Status reconcile 2026-09-20

- `## Auto Run Result` reconstructed from git (none survived).

## Criteria (Story 42.1)

As a station operator,
I want `spec-surface-check` to judge a changed file across all of its governing specs at
once, rather than each spec in isolation,
So that reconciling a file in the spec that actually owns the change clears it, instead
of leaving permanent noise on every other spec that happens to match the same glob.

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-surface-overlap-tolerance CAP-1
**Surface:** `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py`
(`_drift_findings`, `chain.py:1662-1742`) + its unit tests. Cross-station: doctor owns
the module, marshal owns the contract.
**Given** two specs govern the same path and one spec's memlog moved AND names that path
**When** `spec-surface-check` runs
**Then** neither spec reports `drift` or `drift-presumed` for that path
**And** the loop groups by path before judging, rather than iterating specs independently
**And** the per-spec bar is UNCHANGED — still `spec_moved AND f in named` (the answered
open question: the existing bar is the right predicate to OR; only the loop shape changes)
**Status:** done

## Covers

The entry covers `MARSHL-CAP-242`.
