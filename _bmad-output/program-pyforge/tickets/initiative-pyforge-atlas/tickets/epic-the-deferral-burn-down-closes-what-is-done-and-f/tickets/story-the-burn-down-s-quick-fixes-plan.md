---
title: "56.2: the burn-down's quick fixes"
type: bugfix
ticket: 2
created: '2026-11-29'
status: done
difficulty: 'medium'
story: 56-2-the-burn-down-s-quick-fixes
spec: spec-pyforge-atlas
surface:
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/deferred-work-ledger.md
  - src/shared/packages/pyforge-steward/tests/meta/
  - .github/workflows/
  - pixi.toml
  - docs/how-to/
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/
  - src/shared/packages/pyforge-atlas/tests/unit/
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/
  - src/shared/packages/pyforge-atlas/tests/unit/datasets/
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vulnerability/
  - src/shared/packages/pyforge-atlas/tests/unit/mcp/
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/trending_candidates/
  - src/shared/packages/pyforge-atlas/tests/unit/trending_candidates/
  - src/shared/packages/pyforge-atlas/tests/unit/observability/
  - src/shared/packages/pyforge-atlas/tests/unit/query_plane/
  - src/shared/packages/pyforge-atlas/tools/
  - src/shared/packages/pyforge-atlas/tests/
  - src/shared/packages/pyforge-atlas/wasm/
  - src/shared/packages/pyforge-atlas/tests/integration/wasm/
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-56-2-the-burn-down-s-quick-fixes.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-atlas.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The 2026-11-29 triage lists 25 atlas deferred-work rows as quick fixes, sorted with the worst first. They are still open. Each is a fix under the capability its row already names.

**Approach:** Re-read each row and confirm it is still real. Make the smallest change that fixes it, and add or extend a test that fails before the change when the fix is code. Mark the row `resolved` with a resolution line dated 2026-11-29. A fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays open and is named in this spec's Spec Change Log.

Ledger key: `56-2-the-burn-down-s-quick-fixes`. Type / Effort / Deps: fix / medium / none.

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
- **AC3 — the ledger says so.** A fixed row is `resolved` with `resolution: 2026-11-29 — fixed: <what> (deferral burn-down, Story 56.2)`, and its `location:` is unchanged.
- **AC4 — the station is green.** `pixi run -e pyforge-atlas pyforge-atlas-test`, `pyforge-atlas-live-test` and `pixi run -e pyforge-guild lint-types` exit 0. A change under `src/platform/` also runs `platform-ci-local -- --test`.

## Verification

**Commands:**
- `pixi run -e pyforge-atlas pyforge-atlas-test` -- expected: exit 0.
- `pixi run -e pyforge-atlas pyforge-atlas-live-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "the deferral burn-down closes what is done and fixes what is small" and the operator ruling of the same date ("closures + all 327"). No row is closed and no fix is made in the chain commit.
- 2026-11-29: these stay open: DW-atlas-34-6-1, DW-atlas-egm-2026-11-1, DW-atlas-25-1-3, DW-atlas-25-1-5, DW-13-1-3, DW-13-1-4, DW-13-1-7, DW-13-1-9, DW-10-5-3, DW-10-5-6, DW-10-4-1, DW-10-6-1, DW-atlas-35-1-2, DW-12-2-5, DW-12-2-6, DW-10-4-3.
- 2026-11-29: the open atlas rows are fixed except DW-10-6-1, which still needs the deepcopy attribute pin.
- 2026-11-29: deepcopy of the three hook classes keeps the same attribute names. Atlas's quick-fix rows are closed.
- 2026-11-29: status done. The station's quick-fix list is closed.
- 2026-11-29: an independent audit of the branch found fixes reverted, wrong or untested. Now: DW-13-5-1 is reopened (`trending_candidates/__main__.py` keeps the closed-pipe exit 1 that `contract.md` states; moving it needs a ruling and a contract change); DW-12-2-5 and DW-12-2-6 are reopened (the boundary lookahead in `tools/normalize_viz_build.py` leaked a home path; the file is main's again); DW-10-4-3 is fixed in `wasm/index.html` itself; DW-atlas-egm-2026-11-1 stays open (treating one empty subdir as a failed fetch fails a fresh-root run whose other subdirs are empty, `tests/integration/test_plain_run_fresh_root.py`, so the rule needs its own Story); DW-13-1-8, DW-13-1-4, DW-10-4-1, DW-atlas-25-1-3 and DW-atlas-25-1-5 had incomplete fixes, now completed; and DW-10-5-3, DW-10-5-4, DW-10-5-6, DW-10-5-8, DW-13-1-3 and DW-13-1-6 gained the failing-first tests AC2 asks for. Each row's resolution line names its test. The WASM smoke passes on the rebuilt artifact.

## Criteria from v6 epics.md (Story 56.2)

As an operator clearing atlas's small deferred rows,
I want each quick fix made and proved by a test,
So that the row can close without a new capability.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** the CAP named on each fixed row (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md`, `src/shared/packages/pyforge-steward/tests/meta/`, `.github/workflows/`, `pixi.toml`, `docs/how-to/`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/`, `src/shared/packages/pyforge-atlas/tests/unit/`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/`, `src/shared/packages/pyforge-atlas/tests/unit/datasets/`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/vulnerability/`, `src/shared/packages/pyforge-atlas/tests/unit/mcp/`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/trending_candidates/`, `src/shared/packages/pyforge-atlas/tests/unit/trending_candidates/`, `src/shared/packages/pyforge-atlas/tests/unit/observability/`, `src/shared/packages/pyforge-atlas/tests/unit/query_plane/`, `src/shared/packages/pyforge-atlas/tools/`, `src/shared/packages/pyforge-atlas/tests/`, `src/shared/packages/pyforge-atlas/wasm/`, `src/shared/packages/pyforge-atlas/tests/integration/wasm/`
**Spec:** `planning-artifacts/specs/spec-56-2-the-burn-down-s-quick-fixes.md`
**Given** the triage lists 25 atlas quick fixes, sorted with the worst first, each still to be re-read against the tree
**When** each row that is still real gets the smallest change that fixes it, and a test that fails before the change when the fix is code
**Then** the row is `resolved` with a resolution line dated 2026-11-29, and `atlas`'s package suite, live-tree suite and `lint-types` exit 0
**And** a fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays `open` and is named in the story spec's Spec Change Log
**Status:** done
