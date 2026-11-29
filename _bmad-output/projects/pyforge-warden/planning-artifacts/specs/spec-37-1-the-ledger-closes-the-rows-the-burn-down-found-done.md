---
title: "37.1: the ledger closes the rows the burn-down found done"
type: 'chore'
created: '2026-11-29'
status: 'done'
difficulty: 'easy'
story: 37-1-the-ledger-closes-the-rows-the-burn-down-found-done
spec: spec-pyforge-warden
surface:
  - _bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-37-1-the-ledger-closes-the-rows-the-burn-down-found-done.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-warden.md
  - _bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/SPEC.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The 2026-11-29 triage's close list for warden is empty. The story records that, and does not close a row the list does not name.

**Approach:** Read the triage close list, confirm it names no warden row, and leave the deferred-work ledger's open rows as they are. A row that later proves it should have been on the list is named in this spec's Spec Change Log.

Ledger key: `37-1-the-ledger-closes-the-rows-the-burn-down-found-done`. Type / Effort / Deps: chore / easy / none.

### Living CAP citations

- Each row's own capability, realized with no text change. This story mints no capability.
- No flag: under `spec-feature-flag-governance` Q1 a `chore` needs none.

## Boundaries & Constraints

**Always:** confirm a closure against the evidence the row names; keep `location:` byte-identical; read a verdict from the command's exit code.

**Never:** hand-edit `SPEC.md` or `sprint-status-ledger.yaml`; close a row the evidence does not support; take on a fix that needs a ruling, a governance file, a Spec text change or an outward act.

</intent-contract>

## Acceptance Criteria

- **AC1 — the close list is empty.** `warden-close.md` names no row, confirmed by reading it.
- **AC2 — the ledger is untouched by this story.** No warden row moves to `resolved` or `closed` under Story 37.1.
- **AC3 — the check is green.** `pixi run -e pyforge-guild deferred-work-check` exits 0.

## Verification

**Commands:**
- `pixi run -e pyforge-guild deferred-work-check` -- expected: exit 0.
- A read of each id on `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/warden-close.md` against the evidence it names.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "the deferral burn-down closes what is done and fixes what is small" and the operator ruling of the same date ("closures + all 327"). No row is closed and no fix is made in the chain commit.
- 2026-11-29: status done. The station's rows on this story are closed.
