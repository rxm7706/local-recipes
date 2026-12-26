---
title: "139.29: marshal gate evaluate --story reads the ticket's plan"
type: chore
ticket: 29
created: '2026-12-17'
status: done
spec: spec-pyforge-marshal
difficulty: 'low'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/gate.py", "src/shared/packages/pyforge-marshal/tests/unit/test_cli.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/tickets.toml
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/gate.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
warnings: []
deferred: []
---

# 139.29: marshal gate evaluate --story reads the ticket's plan

## Intent

On the ticket tree the review weight therefore read `risk: null` (the standard tier whatever the plan said),
`--scope-check` took no declared surface, and the binding check found no `## Verification` commands. A mutant making
"no plan" read `low` survived Story 139.9's review (DW-marshal-139-9-2), and nothing drove the `except RiskParseError`
branch.

## Boundaries & Constraints

- `cli/gate.py` and its tests only; no verb, flag, exit code or `MRS-GATE` code is added; `core/gate.py` and the
  policy's fences are not touched.
- The plan text feeds the review weight and the binding check; the declaring text, from the launch's own
  `cli/dispatch.ticket_declaring_file` (story file first, the plan where the story file declares no surface), feeds
  `--scope-check`.

## Acceptance Criteria

- A ticket with no plan gives `risk: None` and the standard tier on a one-file diff; the planted "no plan reads low"
  mutant is red.
- A plan whose `risk:` holds an indented block gives `checked: false` with a reason starting `malformed risk`.
- A story file declaring `surface` narrows the effective surface under `--scope-check`.
- A plan whose `## Verification` names a command gives `has_binding: true` with it in `declared_commands`.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/unit/test_cli.py src/shared/packages/pyforge-marshal/tests/unit/test_gate.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: no failing id beyond the start's.
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` -- expected: exit 0.
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0.

**Manual checks:**
- none

## Result

Built 2026-12-17 in lane `v7-w3-marshal-a` (commit `1498299a90`), a separate session reviews it.

- Tests (`tests/unit/test_cli.py`, after `test_gate_evaluate_without_story_omits_review_depth`), red first on the
  unchanged gate (logs in the lane's scratch folder, `red-29.log`, `red-29b.log`): the plan's risk
  (`assert None == 'high'`, both forms), the declared surface (`assert None == ['src/steward/gate/**']`), the
  binding (`assert False is True`), the malformed block (`assert True is False`); the no-plan test passes on the
  unchanged gate and is red with the mutant planted at the `risk = ... else None` line (`mutant-29.log`:
  `assert 'low' is None`).
- `test_cli.py` and `test_gate.py`: 246 passed. `mypy -p pyforge.marshal`: no issues. `ruff check` and
  `ruff format --check` clean on both files.

### Reviews and `done`, 2026-12-17 (the lead session)

- Two rounds by one separate session (operator ruling (bx)), with Stories 139.26 and 139.28 of the same lane. As the
  reviewers measured: the plan's `risk:` reaches the payload and the tier; the gate gains no verb, flag, exit code or
  `MRS-GATE` code, and `core/gate.py` is untouched; this Story's module set 246 passed; 14 mutants in round 1, 11
  killed (D6 survived; two equivalent), and each round-2 test kills its mutant.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): D2 and D6 fixed now; E2 pinned with no further review round, the review budget being spent
  (`068c7540b0`).
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `601717840b` (lane commits
  `1498299a90`, `02751af0f2`, `3c4a588549`, `068c7540b0` and `8bbe03312e`, with Stories 139.26's and 139.28's).
  MARSHL-CAP-310's capability-ledger note now says the gate reads the ticket's plan.
- Open: nothing of this Story's. DW-marshal-139-9-2 is resolved in the wave's closeout.

## Spec Change Log

- 2026-12-17, review round 1 (PASS; fixed now by the lead session's decision under ruling (cd)):
  - Red first: `test_gate_evaluate_story_reads_the_plan_for_every_form_the_launch_takes`
    (`w3-marshal-a/red-r1.log`, `assert None == 'high'` for each form).
  - D6: `test_gate_evaluate_scope_check_takes_the_story_file_s_surface_over_the_plan_s` pins that the story file's
    `surface` wins over the plan's; red on the mutant that swaps `ticket_declaring_file`'s arguments, on a scratch
    copy (`red-r1-d6.log`).
- Red on the mutant that hands `ticket_row` `str(story_key)`, on a scratch copy (`w3-marshal-a/red-r2-e2.log`,
  `assert None == 'high'`).
