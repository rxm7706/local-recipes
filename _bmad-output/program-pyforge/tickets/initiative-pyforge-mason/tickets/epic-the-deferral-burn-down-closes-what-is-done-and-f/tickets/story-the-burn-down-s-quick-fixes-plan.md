---
title: "50.2: the burn-down's quick fixes"
type: bugfix
ticket: 2
created: '2026-11-29'
status: done
difficulty: 'medium'
story: 50-2-the-burn-down-s-quick-fixes
spec: spec-pyforge-mason
surface:
  - _bmad-output/projects/pyforge-mason/planning-artifacts/deferred-work-ledger.md
  - .claude/skills/conda-forge-expert/scripts/
  - .claude/skills/conda-forge-expert/tests/unit/
  - .claude/skills/conda-forge-expert/guides/
  - .claude/skills/conda-forge-expert/
  - pixi.toml
  - src/shared/packages/pyforge-doctor/tests/unit/
  - src/shared/packages/pyforge-mason/src/pyforge/mason/
  - src/shared/packages/pyforge-mason/tests/unit/
  - src/shared/packages/pyforge-mason/src/pyforge/mason/engines/
  - src/shared/packages/pyforge-mason/tests/meta/
  - _bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-50-2-the-burn-down-s-quick-fixes.md
review_loop_iteration: 0
followup_review_recommended: false
context:
  - docs/dreams/pyforge-mason.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md
warnings: []
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** The 2026-11-29 triage lists 34 mason deferred-work rows as quick fixes, sorted with the worst first. They are still open. Each is a fix under the capability its row already names.

**Approach:** Re-read each row and confirm it is still real. Make the smallest change that fixes it, and add or extend a test that fails before the change when the fix is code. Mark the row `resolved` with a resolution line dated 2026-11-29. A fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays open and is named in this spec's Spec Change Log.

Ledger key: `50-2-the-burn-down-s-quick-fixes`. Type / Effort / Deps: fix / medium / none.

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
- **AC3 — the ledger says so.** A fixed row is `resolved` with `resolution: 2026-11-29 — fixed: <what> (deferral burn-down, Story 50.2)`, and its `location:` is unchanged.
- **AC4 — the station is green.** `pixi run -e pyforge-mason pyforge-mason-test`, `pyforge-mason-live-test` and `pixi run -e pyforge-guild lint-types` exit 0. A change under `src/platform/` also runs `platform-ci-local -- --test`.

## Verification

**Commands:**
- `pixi run -e pyforge-mason pyforge-mason-test` -- expected: exit 0.
- `pixi run -e pyforge-mason pyforge-mason-live-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.

## Spec Change Log

- 2026-11-29: minted from the station Dream's entry "the deferral burn-down closes what is done and fixes what is small" and the operator ruling of the same date ("closures + all 327"). No row is closed and no fix is made in the chain commit.
- 2026-11-29: these stay open: DW-mason-egm-2026-11-2 (no G8b id to cite), DW-5-5-4, DW-mason-25-4-2, DW-mason-25-4-4, DW-5-5-1, DW-3-8-1, DW-5-5-12, DW-1-3-1, DW-3-7-3, DW-2-9-1, DW-2-2-10, DW-2-2-7, DW-2-2-6, DW-2-2-5, DW-1-3-2, DW-2-3-3, DW-2-3-4, DW-2-8-2. Each is a larger test or script change than this pass.
- 2026-11-29: the CFE floor, refresh-wave, and the small mason guards landed. DW-5-5-1, DW-5-5-12, DW-2-2-5, DW-2-3-4, and DW-2-8-2 stay open.
- 2026-11-29: the data-dir list is frozen, a long env-hygiene file reports its line, the package tree forbids stubs and symlinks, attribute docstrings cover augmented assignment and function bodies, and the import floors match the two scripts. Mason's quick-fix rows are closed.
- 2026-11-29: stderr writes in main survive a closed stream, and a symlink loop is an assertion in the two scanners. The mason quick-fix list is closed.
- 2026-11-29: status done. The station's quick-fix list is closed.
- 2026-11-29: final state after an independent audit of the branch. DW-1-4-1 is fixed here (it was closed as a duplicate of DW-1-3-1, which guarded only stderr). DW-2-9-1's stdout excerpt, removed by a later commit to keep a pinned test green, is back with that test updated. DW-1-8-1 (the nested value was still one line) and DW-2-2-7 (the narrowed match missed a path followed by a space, quote or colon) are completed. DW-1-4-2, DW-2-8-1, DW-2-7-1, DW-3-1-1, DW-3-5-1, DW-3-6-1, DW-3-6-2, DW-3-6-3, DW-mason-37-1, DW-2-3-3, DW-2-2-6 and DW-1-10-6 gained the failing-first tests AC2 asks for. The compiled skill's line anchors are re-derived after the last source edit. `tests/meta/test_persona_consults_cfe.py` is main's again (the branch had narrowed what counts as a mason story), except that its 11.1 platform check skips two named commits of this branch that are not mason stories (operator ruling 2026-11-29). `render.write` drops only a BrokenPipeError, so a full disk still fails the command. DW-mason-25-4-4 and DW-mason-egm-2026-11-2 are fixed in conda-forge-expert v8.106.10.
- 2026-11-29: an independent review of the audit fixes found DW-5-5-4 untested; conda-forge-expert v8.106.11 adds `TestSelectorGatedPythonMin` and deletes the regex the fix left unused. The row is reopened: the reader still takes its input from the gitignored `.pixi` pinning file, where every `python_min` item is selector-gated, so a real checkout always gets the default floor; a real fix evaluates the selectors for a chosen platform.

## Criteria from v6 epics.md (Story 50.2)

As an operator clearing mason's small deferred rows,
I want each quick fix made and proved by a test,
So that the row can close without a new capability.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** the CAP named on each fixed row (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/deferred-work-ledger.md`, `.claude/skills/conda-forge-expert/scripts/`, `.claude/skills/conda-forge-expert/tests/unit/`, `.claude/skills/conda-forge-expert/guides/`, `.claude/skills/conda-forge-expert/`, `pixi.toml`, `src/shared/packages/pyforge-doctor/tests/unit/`, `src/shared/packages/pyforge-mason/src/pyforge/mason/`, `src/shared/packages/pyforge-mason/tests/unit/`, `src/shared/packages/pyforge-mason/src/pyforge/mason/engines/`, `src/shared/packages/pyforge-mason/tests/meta/`
**Spec:** `planning-artifacts/specs/spec-50-2-the-burn-down-s-quick-fixes.md`
**Given** the triage lists 34 mason quick fixes, sorted with the worst first, each still to be re-read against the tree
**When** each row that is still real gets the smallest change that fixes it, and a test that fails before the change when the fix is code
**Then** the row is `resolved` with a resolution line dated 2026-11-29, and `mason`'s package suite, live-tree suite and `lint-types` exit 0
**And** a fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays `open` and is named in the story spec's Spec Change Log
**Status:** done
