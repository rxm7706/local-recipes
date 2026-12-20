---
title: "70.2: the burn-down's quick fixes"
type: bugfix
ticket: 2
created: '2026-11-29'
status: done
difficulty: 'easy'
story: 70-2-the-burn-down-s-quick-fixes
spec: spec-pyforge-herald
surface:
  - _bmad-output/projects/pyforge-herald/planning-artifacts/deferred-work-ledger.md
  - docs/how-to/
  - scripts/
  - src/shared/packages/pyforge-herald/tests/unit/
  - src/platform/tests/
  - src/shared/packages/django-herald/src/django_herald_portal/
  - src/shared/packages/pyforge-herald/src/pyforge/herald/
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-70-2-the-burn-down-s-quick-fixes.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The 2026-11-29 triage lists 14 herald deferred-work rows as quick fixes, sorted with the worst first. They are still open. Each is a fix under the capability its row already names.

**Approach:** Re-read each row and confirm it is still real. Make the smallest change that fixes it, and add or extend a test that fails before the change when the fix is code. Mark the row `resolved` with a resolution line dated 2026-11-29. A fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays open and is named in this spec's Spec Change Log.

Ledger key: `70-2-the-burn-down-s-quick-fixes`. Type / Effort / Deps: fix / easy / none.

### Living CAP citations

- Each row's own capability, realized with no text change. This story mints no capability.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none.

## Boundaries & Constraints

**Always:** confirm a closure against the evidence the row names; keep `location:` byte-identical; read a verdict from the command's exit code.

**Never:** hand-edit `SPEC.md` or `sprint-status-ledger.yaml`; close a row the evidence does not support; take on a fix that needs a ruling, a governance file, a Spec text change or an outward act.

</intent-contract>

## Acceptance Criteria

- **AC1 — each fix is still real, or it stays open.** A row the tree no longer shows is named in the Spec Change Log and is not rewritten to look fixed.
- **AC2 — a code fix has a test that failed first.** The test covers the row's evidence and passes after the change.
- **AC3 — the ledger says so.** A fixed row is `resolved` with `resolution: 2026-11-29 — fixed: <what> (deferral burn-down, Story 70.2)`, and its `location:` is unchanged.
- **AC4 — the station is green.** `pixi run -e pyforge-herald pyforge-herald-test`, `pyforge-herald-live-test` and `pixi run -e pyforge-guild lint-types` exit 0. A change under `src/platform/` also runs `platform-ci-local -- --test`.

## Verification

**Commands:**
- `pixi run -e pyforge-herald pyforge-herald-test` -- expected: exit 0.
- `pixi run -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "the deferral burn-down closes what is done and fixes what is small" and the operator ruling of the same date ("closures + all 327"). No row is closed and no fix is made in the chain commit.
- 2026-11-29: DW-herald-67-4-1 and DW-herald-67-5-2 stay open. The currency stamp's required-input set and the dry-run facts check each need a new seam on the facts refresher, larger than this pass.
- 2026-11-29: a pptx or html stamp without the font manifest is an input-hash finding, and a facts-only dry run reports would-sync (facts).
- 2026-11-29: status done. The station's quick-fix list is closed.
- 2026-11-29: final state after an independent audit of the branch. DW-herald-67-4-1 and DW-herald-67-5-2 are both fixed (the earlier line saying they stay open is superseded). DW-herald-67-5-2's first fix only worked against a test fake; `PixiFactsRefresher.facts_would_move` and the `FactsRefresher` Protocol now carry it, it reads `deck-facts --check`'s summary line (that check exits 0 whatever it finds), and the compiled skill and `--dry-run` help name `would-sync (facts)`. DW-herald-67-4-1 gained the stamp tests AC2 asks for. The skill's line anchors into `sync_all.py` were moved.

## Criteria from v6 epics.md (Story 70.2)

As an operator clearing herald's small deferred rows,
I want each quick fix made and proved by a test,
So that the row can close without a new capability.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** the CAP named on each fixed row (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md`, `docs/how-to/`, `scripts/`, `src/shared/packages/pyforge-herald/tests/unit/`, `src/platform/tests/`, `src/shared/packages/django-herald/src/django_herald_portal/`, `src/shared/packages/pyforge-herald/src/pyforge/herald/`
**Spec:** `planning-artifacts/specs/spec-70-2-the-burn-down-s-quick-fixes.md`
**Given** the triage lists 14 herald quick fixes, sorted with the worst first, each still to be re-read against the tree
**When** each row that is still real gets the smallest change that fixes it, and a test that fails before the change when the fix is code
**Then** the row is `resolved` with a resolution line dated 2026-11-29, and `herald`'s package suite, live-tree suite and `lint-types` exit 0
**And** a fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays `open` and is named in the story spec's Spec Change Log
**Status:** done
