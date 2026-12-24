---
title: "each upstream to-do says who has to fix it"
type: chore
ticket: 18
created: '2026-12-21'
status: in-review
story: 164-18-each-upstream-to-do-says-who-has-to-fix-it
spec: spec-pyforge-steward
difficulty: 'low'
review_loop_iteration: 0
followup_review_recommended: true
declared_low_risk: false
surface: ["docs/foundry/upstream-todos.yaml", "scripts/upstream_todos_check.py", "tests/scripts/test_upstream_todos_check.py", "docs/how-to/track-upstream-todos.md", "docs/dreams/pyforge-steward.md"]
context:
  - docs/dreams/pyforge-steward.md
  - docs/how-to/track-upstream-todos.md
  - scripts/upstream_todos_check.py
warnings: []
---

<intent-contract>

## Intent

**Problem:** An item of the upstream to-do registry names a target repository and its evidence, but not who has to act. The operator, reading the list of what holds nodejs 26 and Python 3.14.11, asked whether each blocker is "a source upgrade or a feedstock upgrade" (2026-12-21).

**Approach:** Each item carries `fix_kind`: `source`, `feedstock` or `ours`. The registry's check requires the field and refuses any other value.

## Boundaries & Constraints

- Only the operator files, tracks, resolves or retires an item (Story 67.4); this Story changes no `state`.
- No link to a conda-forge feedstock or staged-recipes (operator ruling of 2026-12-21).
- The check stays offline.

## Acceptance Criteria

1. IF an item has no `fix_kind`, THEN the registry check shall report the item by id and exit 1.
2. IF an item's `fix_kind` is not `source`, `feedstock` or `ours`, THEN the registry check shall report the item and its value.
3. The stub the check prints for an uncovered SBOM row shall include `fix_kind`.
4. Every item of the live registry shall carry a `fix_kind`.

</intent-contract>

## Verification

- `tests/scripts/test_upstream_todos_check.py`, with the new cases and `scripts/upstream_todos_check.py` unchanged: 6 failed, 26 passed (2026-12-21). With the change and the values: 32 passed.
- `upstream-todos-check` on the live registry with the change and before the values: 15 findings, one for each item. With the values: exit 0.

## Result

Built with the estate refresh of 2026-12-21. The operator put the review off until after the merge; it was made on 2026-12-24.

Review, 2026-12-24, by a session that had not built the Story, read-only, on the tree at `dab3ff93`: PASS, with three minor findings. All four acceptance criteria are met; the test file's 33 tests pass, and each of the Story's tests fails with its behaviour removed on a scratch copy; the check accepts all 16 items of the registry. The findings: the how-to's rule for `fix_kind` (`docs/how-to/track-upstream-todos.md:26`) says nothing for an item that either a source fix or a feedstock fix would clear, and two items read `source` where a feedstock fix alone would do (`docs/foundry/upstream-todos.yaml:261`, `:336`); a list where `state`, `decided_by` or `target.kind` should be a word makes the check raise `TypeError` and exit 1, where a finding exits 2 (`scripts/upstream_todos_check.py:144`, `:149`, `:185`); and three of the check's findings (`items` that is no list, an item that is no mapping, an item with no id; `:111`, `:123`, `:128`) can be removed with every test still passing. The last two were so before this Story. None is fixed here. The status stays `in-review` until the operator says to mark it.

Three older items are `source`, although their target is a feedstock: conda-recipe-manager's click cap is in the project's own `pyproject.toml`, conda-smithy's conda and py-rattler ranges are in the project's own `environment.yml`, and langflow's pandas and mcp caps are in lfx's own release.

## Covers (v7 ids)

The entry covers `STEWRD-CAP-167` (the pins move on one policy-driven path), and the plan names it here so the ticket trace finds it.
