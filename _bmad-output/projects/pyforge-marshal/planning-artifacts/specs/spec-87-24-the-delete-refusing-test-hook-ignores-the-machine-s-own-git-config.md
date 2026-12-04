---
title: '87.24: The delete-refusing test hook ignores the machine''s own git config'
type: 'fix'
created: '2026-12-04'
status: 'done'
story: 87-24-the-delete-refusing-test-hook-ignores-the-machine-s-own-git-config
spec: spec-pyforge-marshal
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'tests/scripts/test_worktree_sweep.py'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-87-24-the-delete-refusing-test-hook-ignores-the-machine-s-own-git-config.md'
context:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-87-23-the-sweep-s-delete-is-tested-against-a-real-origin.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/SPEC.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** The independent review of PR #2484 (Story 87.23) passed it with nit N1. `_refuse_deletes_on` writes `hooks/pre-receive` into the bare `origin` and trusts git to run it from there. Two global git settings break that:

- **A global `core.hooksPath`.** It sends `receive-pack` to another directory, so the hook never runs and the delete goes through.
- **An `init.templateDir` with no `hooks/`.** `git init --bare` then makes no hooks directory, and writing the hook raises `FileNotFoundError`.

Either one turned two of Story 87.23's tests red on a healthy script. Neither could turn them green on a broken one. On 2026-12-04 the operator asked for the fix ("Yes, fix it").

**Approach:** Tests only. `scripts/worktree_sweep.py` does not change.

- `_refuse_deletes_on` makes the hooks directory and sets a repo-local `core.hooksPath` on the bare `origin`. The repo-local setting outranks a global one.
- Its docstring now says the hook refuses every ref delete, branch or tag. The review's observation was that it is not limited to branches.
- A new test is parametrized over the two hostile global configs, set through `GIT_CONFIG_GLOBAL`. It installs the hook on a bare `origin` created under that config and expects `DELETE_REFUSED`. It fails on the Story 87.23 helper.

Ledger key: `87-24-the-delete-refusing-test-hook-ignores-the-machine-s-own-git-config`. Type / Effort / Deps: fix / XS / S-87.23. Flag: none (tests; `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-marshal CAP-287, realized with no text change; AD-81 and AD-47 unchanged.

## Boundaries & Constraints

**Always:**
- Show the new test red on the Story 87.23 helper, and read every verdict from its exit code.
- Keep every ref and every config file the tests touch under `tmp_path`.

**Never:**
- Never change `scripts/worktree_sweep.py`, `pyforge.core.preserve_refs`, the text of CAP-287, `SPEC.md` or `sprint-status-ledger.yaml` by hand.

## Acceptance Criteria

**Given** a global git config, set through `GIT_CONFIG_GLOBAL`, that names a `core.hooksPath` elsewhere, or an `init.templateDir` with no `hooks/`
**When** `_refuse_deletes_on` installs the hook on a bare `origin` created under that config, and `delete_remote_branch` deletes a merged branch there
**Then** the delete is refused (`DELETE_REFUSED`), and `origin` keeps the branch:

| Hostile config | Story 87.23 helper | New helper |
|---|---|---|
| global `core.hooksPath` | the delete goes through: `(True, '')` | `DELETE_REFUSED` |
| `init.templateDir` with no `hooks/` | `FileNotFoundError` on the hook write | `DELETE_REFUSED` |

The test is `test_the_refusing_hook_holds_under_a_hostile_global_git_config`, with one case per row.

**And** the whole `tests/scripts/test_worktree_sweep.py` file passes under each hostile config and under none (92 passed, 2 skipped).
</intent-contract>

## Binding

- **Capabilities:** spec-pyforge-marshal CAP-287 (realized, no text change); AD-81 and AD-47 unchanged.
- **Dream:** `docs/dreams/pyforge-marshal.md`, the entry "2026-12-04, after closing (the delete-refusing test hook ignores the machine's own git config)".
- **Instruction:** the operator's "Yes, fix it" of 2026-12-04, on nit N1 of the review of PR #2484.
- **Epic:** Epic 87 (done), joined as a fix-forward story after Story 87.23.
- **Ledger key:** `87-24-the-delete-refusing-test-hook-ignores-the-machine-s-own-git-config`.
- **Landing:** its own branch off `origin/main` and its own PR with the `maintenance` label. An independent review in another session must pass before merge.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_worktree_sweep.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.
- `pixi run -e pyforge-guild detectors-ci` -- expected: exit 0.

## Spec Change Log

- 2026-12-04: minted from the station Dream's entry "2026-12-04, after closing", on the operator's "Yes, fix it".
- 2026-12-04: status done. Both cases of the new test were red on the Story 87.23 helper (`origin/main` `ec9c45b4d9`) and pass on the new one. The whole file passes under each hostile config and under none (92 passed, 2 skipped).
