---
title: '87.23: The sweep''s delete is tested against a real origin'
type: bugfix
ticket: 23
created: '2026-12-04'
status: done
story: 87-23-the-sweep-s-delete-is-tested-against-a-real-origin
spec: spec-pyforge-marshal
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'tests/scripts/test_worktree_sweep.py'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-87-23-the-sweep-s-delete-is-tested-against-a-real-origin.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-preserved-work-is-a-protected-tag-and-no-cleanup/tickets/story-every-sweep-refusal-names-its-next-step-and-the-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** The round-2 independent review of PR #2483 (Story 87.22) passed it with nit R2-N1. Every test that reaches `github-delete-refused` replaced `delete_remote_branch` with a stand-in. So nothing in the suite ran its real split between two outcomes:

- `DELETE_REFUSED`: the push failed and `origin` still lists the branch. Only this outcome is blamed on a ruleset, branch protection or a permission.
- `DELETE_FAILED`: the push failed and the sweep could not confirm the branch's state.

Swapping the two outcomes inside `delete_remote_branch` still passed all 87 tests. On 2026-12-04 the operator asked for the tests ("Yes, add them").

**Approach:** Tests only, against real git with a bare `origin`. `scripts/worktree_sweep.py` does not change.

- A pre-receive hook on the bare `origin` refuses every branch delete, as a ruleset would. `delete_remote_branch` returns `DELETE_REFUSED`, and `origin` keeps listing the branch.
- The clone's `origin` URL points at a path with no repository. `delete_remote_branch` returns `DELETE_FAILED`, and the bare `origin` still holds the branch.
- With the refusing hook and no stand-in, `execute_remote_deletes` and `run_retire_branches` each keep the branch with a `REFUSE` row. Each gives a `github-delete-refused` finding that says `origin` still lists the branch and names that path's next step.

These tests pin behaviour that already ships, so "red first" means red on a mutant. Each new test fails on at least one of three mutants of `delete_remote_branch`, and the 87 earlier tests pass every mutant:

- the two outcomes swapped;
- `DELETE_FAILED` always (the `ls-remote` check dropped);
- `DELETE_REFUSED` always.

R2-N2 stays as the review recommended. A delete that failed although `origin` no longer lists the branch still reads "could not confirm". It is hard to reach, and a re-run is harmless.

Ledger key: `87-23-the-sweep-s-delete-is-tested-against-a-real-origin`. Type / Effort / Deps: fix / XS / S-87.22. Flag: none (tests; `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-287, realized with no text change; AD-81 and AD-47 unchanged.

## Boundaries & Constraints

**Always:**
- Run each new test against real git, with a bare `origin` under `tmp_path`.
- Show each new test red on a mutant that the earlier tests pass, and read every verdict from its exit code.

**Never:**
- Never change `scripts/worktree_sweep.py`, `pyforge.core.preserve_refs`, the text of MARSHL-CAP-287, `SPEC.md` or `sprint-status-ledger.yaml` by hand.
- Never move or delete a real ref; every ref these tests touch lives under `tmp_path`.

## Acceptance Criteria

**Given** a bare `origin` and a merged branch on it
**When** `delete_remote_branch`, `execute_remote_deletes` or `run_retire_branches` deletes the branch
**Then** each case gives the result below:

| Case | Result | Test |
|---|---|---|
| `origin`'s pre-receive hook refuses deletes | `(False, DELETE_REFUSED)`; `origin` still lists the branch | `test_delete_remote_branch_reports_a_refusal_when_origin_keeps_the_branch` |
| The clone cannot reach `origin` | `(False, DELETE_FAILED)`; the bare `origin` still holds the branch | `test_delete_remote_branch_reports_a_failure_when_origin_cannot_be_reached` |
| The refusing hook, `--remote` and `--retire`, no stand-in | A `REFUSE` row and a `github-delete-refused` finding on each path. Each finding says `origin` still lists the branch. `--remote` says to hand the operator the branch; `--retire` says to re-run `--retire` | `test_a_real_refused_delete_reaches_both_paths_as_a_confirmed_refusal` |

**And** each mutant fails at least one new test, and the 87 earlier tests pass every mutant:

| Mutant of `delete_remote_branch` | New tests that fail |
|---|---|
| The two outcomes swapped | all three |
| `DELETE_FAILED` always | the refusal test and the both-paths test |
| `DELETE_REFUSED` always | the failure test |

**And** the whole `tests/scripts/test_worktree_sweep.py` file passes (90 passed, 2 skipped), and `lint-types` exits 0.
</intent-contract>

## Binding

- **Capabilities:** spec-pyforge-marshal MARSHL-CAP-287 (realized, no text change); AD-81 and AD-47 unchanged.
- **Dream:** `docs/dreams/pyforge-marshal.md`, the entry "2026-12-04, closing (the sweep's delete is tested against a real `origin`)".
- **Instruction:** the operator's "Yes, add them" of 2026-12-04, on nit R2-N1 of the round-2 review of PR #2483.
- **Epic:** Epic 87 (done), joined as a fix-forward story after Story 87.22.
- **Ledger key:** `87-23-the-sweep-s-delete-is-tested-against-a-real-origin`.
- **Landing:** its own branch off `origin/main` and its own PR with the `maintenance` label. An independent review in another session must pass before merge.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_worktree_sweep.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.
- `pixi run -e pyforge-guild detectors-ci` -- expected: exit 0.

## Spec Change Log

- 2026-12-04: minted from the station Dream's entry "2026-12-04, closing", on the operator's "Yes, add them".
- 2026-12-04: status done. All three new tests pass on `origin/main` `be76ea9419`. Each fails on at least one of the three mutants, and the 87 earlier tests pass all three. The file passes whole (90 passed, 2 skipped).

## Criteria from v6 epics.md (Story 87.23)

As the operator who trusts `github-delete-refused` to blame a rule only when `origin` really refused,
I want `delete_remote_branch` tested against a real `origin` that refuses a delete and one the clone cannot reach,
So that the split between a refused delete and a failed one cannot be swapped without a test going red.

**Type:** fix • **Effort:** XS • **Deps:** S-87.22 • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-287 (FR-234; realized, no text change); AD-81 and AD-47 unchanged • Dream 2026-12-04, closing (the sweep's delete is tested against a real `origin`) • the operator's "Yes, add them" of 2026-12-04 • **Flag:** none (tests) • **Operator-gated:** none (tests run against a bare `origin`; no real ref moves)
**Surface:** `tests/scripts/test_worktree_sweep.py`
**Spec:** `planning-artifacts/specs/spec-87-23-the-sweep-s-delete-is-tested-against-a-real-origin.md`
**Given** the round-2 review of PR #2483 (R2-N1): every test that reaches `github-delete-refused` replaced `delete_remote_branch`, so swapping `DELETE_REFUSED` and `DELETE_FAILED` inside it still passed all 87 tests
**When** `delete_remote_branch` runs against a bare `origin` whose pre-receive hook refuses deletes, and against an `origin` the clone cannot reach, and `execute_remote_deletes` and `run_retire_branches` run against the refusing `origin` with no stand-in
**Then** the refusing `origin` yields `DELETE_REFUSED` and keeps listing the branch, and the unreachable one yields `DELETE_FAILED`; against the refusing `origin`, `--remote` and `--retire` each keep the branch with a `REFUSE` row and a `github-delete-refused` finding that says `origin` still lists it and names that path's next step
**And** three new tests in `tests/scripts/test_worktree_sweep.py` each fail on at least one of three mutants of `delete_remote_branch` (the two outcomes swapped, `DELETE_FAILED` always, `DELETE_REFUSED` always), which the 87 earlier tests all pass; `scripts/worktree_sweep.py` does not change; the file passes whole (90 passed, 2 skipped)
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-234` (FR-234). Restored: `MARSHL-REQ-234` from `archive-v6/epics.md` line 9776 (Story 87.23's `**FR/AD:**` line: `FR-234`).
