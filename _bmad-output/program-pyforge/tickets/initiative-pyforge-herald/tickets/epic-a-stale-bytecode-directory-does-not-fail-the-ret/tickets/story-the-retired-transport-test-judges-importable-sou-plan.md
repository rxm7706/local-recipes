---
title: "71.1: the retired-transport test judges importable source, not leftover bytecode"
type: bugfix
ticket: 1
created: '2026-12-03'
status: done
difficulty: 'easy'
story: 71-1-the-retired-transport-test-judges-importable-source-not-leftover-bytecode
spec: spec-pyforge-herald
surface:
  - src/shared/packages/pyforge-herald/tests/unit/test_cli_deck_qa.py
  - _bmad-output/projects/pyforge-herald/planning-artifacts/specs/spec-71-1-the-retired-transport-test-judges-importable-source-not-leftover-bytecode.md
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

**Problem:** `test_herald_has_no_design_transport_left_to_construct` asks `importlib.util.find_spec("pyforge.herald.transport")` for `None`. After git removes a tracked `transport/` directory, an untracked `__pycache__` can keep the directory alive on a long-lived checkout, and `find_spec` then returns a namespace-package spec for a directory that ships no module. The test is red there and green in a clean checkout, so CI never sees it.

**Approach:** Ask the question the test means: is there importable source named `transport` in the package? A helper finds the name with `PathFinder` and returns the importable files under it (`.py`, `.pyc`, `.so`, `.pyd`, never inside `__pycache__`) or the module's own file. The test asserts the list is empty. Two new tests pin the helper: a bytecode-only directory yields nothing, and a real module and a real package are found.

Ledger key: `71-1-the-retired-transport-test-judges-importable-source-not-leftover-bytecode`. Type / Effort / Deps: fix / easy / none.

### Living CAP citations

- HERALD-CAP-4 and HERALD-CAP-25, both retired 2026-11-28 ("`transport/` leaves the tree"), realized with no text change. This story mints no capability.
- No flag: under `spec-feature-flag-governance` Q1 a `fix` needs none.

## Boundaries & Constraints

**Always:** show the original test red with a bytecode-only `transport/` directory present before the change; keep the check on importable source; read a verdict from the command's exit code.

**Never:** hand-edit `SPEC.md` or `sprint-status-ledger.yaml`; change production code; make the test pass by deleting a directory from a checkout.

</intent-contract>

## Acceptance Criteria

- **AC1 — red first.** With `pyforge/herald/transport/__pycache__/` present, the original test fails on a namespace-package spec.
- **AC2 — the real test passes there and in a clean tree.** `test_herald_has_no_design_transport_left_to_construct` exits 0 with and without the directory.
- **AC3 — the check still bites.** A `transport/__init__.py` package, a `transport.py` module and a sourceless `transport/__init__.pyc` package are each found, so a transport that ships again fails the test.
- **AC4 — the station is green.** `pixi run -e pyforge-herald pyforge-herald-test`, `pyforge-herald-live-test` and `pixi run -e pyforge-guild lint-types` exit 0.

## Verification

**Commands:**
- `pixi run -e pyforge-herald python -m pytest src/shared/packages/pyforge-herald/tests/unit/test_cli_deck_qa.py` -- expected: exit 0, with and without `pyforge/herald/transport/__pycache__/` present.
- `pixi run -e pyforge-herald pyforge-herald-test` -- expected: exit 0.
- `pixi run -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.

## Spec Change Log

- 2026-12-03: minted from the station Dream's entry "a stale bytecode directory does not fail the retired-transport test" and the operator ruling of the same date ("Yes, fix both"). Found by the steward effort of that date (the `local-recipes` decoupling plan, PR #2472), which named it as a failure on a long-lived checkout only.
- 2026-12-03: status done. AC1 was shown red before the change, with a bytecode-only `transport/` directory in the worktree's package tree; the same run passes after the change, with the directory present and absent. The directory was removed from the worktree afterwards.
- 2026-12-03: independent review in two fresh sessions (code and tests; chain artifacts and claims) before merge. No blocker. Fixed: the helper also finds a sourceless package or an extension module (`.pyc`, `.so`, `.pyd` outside `__pycache__`), with a test; the story, its Epic and the memlog stand as written. The PRD and spine restamps first made for the chain-currency edge were reverted: the Spec's memlog line is a bookkeeping event, so only the Epic mint needs the epics stamp.

## Criteria from v6 epics.md (Story 71.1)

As an operator running herald's suite on a long-lived checkout,
I want the test that proves herald ships no Claude Design transport to ignore a stale `__pycache__` directory,
So that a leftover directory cannot turn a retired capability's proof red.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** HERALD-CAP-4 and HERALD-CAP-25 (retired 2026-11-28, realized with no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-herald/tests/unit/test_cli_deck_qa.py`
**Spec:** `planning-artifacts/specs/spec-71-1-the-retired-transport-test-judges-importable-source-not-leftover-bytecode.md`
**Given** a checkout holding an untracked `pyforge/herald/transport/` that contains only `__pycache__`, where `importlib.util.find_spec("pyforge.herald.transport")` returns a namespace spec
**When** `test_herald_has_no_design_transport_left_to_construct` asks for the importable source under that name instead of for a spec
**Then** the test passes there and in a clean checkout, and fails when a `transport` module or package with source is present
**And** two new tests, one with a bytecode-only directory and one with a real module and a real package, pin both directions
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-CAP-4` and `HERALD-CAP-25`. Restored on the evidence of `archive-v6/epics.md` line 3615, the archived Story's `**FR/AD:**` field, which reads: CAP-4 and CAP-25 (retired 2026-11-28, realized with no text change); no AD moves
