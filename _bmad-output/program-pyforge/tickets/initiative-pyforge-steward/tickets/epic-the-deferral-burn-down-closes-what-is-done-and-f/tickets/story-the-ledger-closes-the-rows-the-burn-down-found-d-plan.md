---
title: "154.1: the ledger closes the rows the burn-down found done"
type: chore
ticket: 1
created: '2026-11-29'
status: done
difficulty: 'medium'
story: 154-1-the-ledger-closes-the-rows-the-burn-down-found-done
spec: spec-pyforge-steward
surface:
  - _bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md
  - _bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-154-1-the-ledger-closes-the-rows-the-burn-down-found-done.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The 2026-11-29 triage lists 33 steward deferred-work rows as already fixed, obsolete or duplicate. One of eight closures sampled across the fleet did not hold, so the list is not evidence enough to close a row. The open ledger still carries every one of them.

**Approach:** Open the file, line or commit each row's evidence names and confirm it. In the station's `deferred-work-ledger.md`, change a confirmed row from `status: open` to `status: resolved` (already fixed) or `status: closed` (obsolete or duplicate) and add one resolution line dated 2026-11-29. Never edit `location:`. A claim that does not hold stays open and is named in this spec's Spec Change Log.

Ledger key: `154-1-the-ledger-closes-the-rows-the-burn-down-found-done`. Type / Effort / Deps: chore / medium / none.

### Living CAP citations

- Each row's own capability, realized with no text change. This story mints no capability.
- No flag: under `spec-feature-flag-governance` Q1 a `chore` needs none.

## Boundaries & Constraints

**Always:** confirm a closure against the evidence the row names; keep `location:` byte-identical; read a verdict from the command's exit code.

**Never:** hand-edit `SPEC.md` or `sprint-status-ledger.yaml`; close a row the evidence does not support; take on a fix that needs a ruling, a governance file, a Spec text change or an outward act.

</intent-contract>

## Acceptance Criteria

- **AC1 — each closure is confirmed.** For every id on `steward-close.md`, the story records the file:line or commit that was opened, and a row whose claim does not hold stays `open`.
- **AC2 — the ledger says so.** A confirmed row is `resolved` or `closed` with `resolution: 2026-11-29 — <already fixed | obsolete | duplicate of DW-x>: <evidence> (deferral burn-down, Story 154.1)`, and its `location:` is byte-identical.
- **AC3 — the check is green.** `pixi run -e pyforge-guild deferred-work-check` exits 0.

## Verification

**Commands:**
- `pixi run -e pyforge-guild deferred-work-check` -- expected: exit 0.
- A read of each id on `_bmad-output/projects/pyforge-steward/implementation-artifacts/deferral-triage-2026-11-29/steward-close.md` against the evidence it names.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "the deferral burn-down closes what is done and fixes what is small" and the operator ruling of the same date ("closures + all 327"). No row is closed and no fix is made in the chain commit.
- 2026-11-29: the 33 close-list rows are marked. Already-fixed rows are resolved. Obsolete and duplicate rows are closed.
- 2026-11-29: status done. The station's rows on this story are closed.
- 2026-11-29: the audit found the 33 closure resolution lines carried no evidence; each now names the file:line or commit the triage opened at 29ed526669, and each duplicate names the row it duplicates.

## Criteria from v6 epics.md (Story 154.1)

As an operator reading steward's deferred-work ledger,
I want the rows the burn-down found already fixed, obsolete or duplicate to say so,
So that the open list is only work that is still open.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** the CAP named on each closed row (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-154-1-the-ledger-closes-the-rows-the-burn-down-found-done.md`
**Given** the triage lists 33 steward rows to close, and one of eight closures sampled across the fleet was wrong
**When** each row is confirmed in the file, line or commit its evidence names, and its status becomes `resolved` (already fixed) or `closed` (obsolete or duplicate) with one resolution line dated 2026-11-29
**Then** `deferred-work-check` exits 0, a row's `location:` is unchanged, and any row whose claim does not hold stays `open` and is named in the story spec's Spec Change Log
**Status:** done
