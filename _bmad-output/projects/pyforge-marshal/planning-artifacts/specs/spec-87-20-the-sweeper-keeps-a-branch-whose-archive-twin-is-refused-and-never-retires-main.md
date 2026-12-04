---
title: '87.20: The sweeper keeps a branch whose archive twin is refused, and never retires main'
type: 'fix'
created: '2026-12-04'
status: 'done'
story: 87-20-the-sweeper-keeps-a-branch-whose-archive-twin-is-refused-and-never-retires-main
spec: spec-pyforge-marshal
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'scripts/worktree_sweep.py'
  - 'tests/scripts/test_worktree_sweep.py'
  - 'docs/how-to/manage-worktrees-with-bmad.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-87-20-the-sweeper-keeps-a-branch-whose-archive-twin-is-refused-and-never-retires-main.md'
context:
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/SPEC.md
  - _bmad-output/projects/pyforge-marshal/planning-artifacts/epics.md
  - docs/dreams/pyforge-marshal.md
  - src/shared/packages/pyforge-core/src/pyforge/core/preserve_refs.py
  - .claude/memory/feedback/delete-an-unmerged-branch-only-after-an-archive-tag-holds-it.md
  - AGENTS.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** `scripts/worktree_sweep.py` writes an annotated `refs/tags/archive/heads/<branch>` twin before it deletes a branch whose tip would orphan commits. `ensure_local_archive_twin` renders that name with `preserve_refs.render_archive_heads_ref(branch)` outside any `try`. The grammar refuses a refname that holds a `YYYY-MM-DD` date with `PreserveRefNameError` (`_reject_date_in_name`), which subclasses `PreserveRefError`, not `PreserveGitError`; `write_and_push_archive_twin` caught only `PreserveGitError`. So for a dated branch whose tip is not on `origin/main` the error escaped `main()` from three paths: `--remote --execute` (a `DELETE` row for a merged PR, or a closed PR whose story is ledger-`done`), `--retire`, and, with `pyforge.marshal.preserve_refs` on, `--delete-merged-local-branches` (a branch merged into an unpushed local `main`). It escaped after the manifest was written and after earlier rows were deleted, and the manifest was never rewritten. Found on 2026-12-03, when archiving a dated tip by hand during the operator's branch cleanup; the two independent reviews of the team-memory PR #2480 confirmed the paths and found the second defect: `--retire main` passed both checks (no roster `protected_refs` entry covers `refs/heads/main`, so `ruleset_deletion_refusal` returns nothing, and the code floor makes `is_protected_branch_name` true), so `--execute` ran `git push origin :refs/heads/main`, stopped only by GitHub's default-branch refusal. Writing the tests found a third, in the same function: when `refs/tags/archive/heads/<branch>` already holds an earlier, unrelated tip (a reused branch name), the sweeper took the existing tag as the twin and deleted the branch, whose tip no tag held.

**Approach:** Test first, against real git with a bare `origin`. Six cases were red on the unfixed script: three `PreserveRefNameError` escapes, the reused twin name deleting `reused-name` from `origin`, and `--retire` calling the delete for `main` (the spy saw `['main']`; a bare `origin` then refused it, as GitHub would) and reading `refs/heads/main` as a missing branch. The fix (the Spec's choice, recorded in the station Dream's 2026-12-04 entry): a twin the grammar refuses is a finding, not a new name. `ensure_local_archive_twin` returns `(None, reason)` for a `PreserveRefError` from the renderer, naming the hand route the team rule of PR #2480 gives, and for an existing twin that holds another commit; `write_and_push_archive_twin` catches `PreserveRefError` around the push; every caller already keeps the branch on `(None, reason)`. `run_retire_branches` refuses `main`, bare or as `refs/heads/main`, with a `main-refused` finding before any other check. Rejected: deriving a date-free name in the sweeper (CAP-287, FR-234's amendment and AD-47 name the twin `refs/tags/archive/heads/<branch>`; AD-81 keeps every name in one grammar module; two dated branches of one stem would collide), and the `preserve/unbound/hand-*` fallback of the legacy promoter (a deleted branch's tip is an archive, not open work; a preserve tag lists as `open` in `list_preserves`).

Ledger key: `87-20-the-sweeper-keeps-a-branch-whose-archive-twin-is-refused-and-never-retires-main`. Type / Effort / Deps: fix / S / —. Flag: none (`type: fix`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-marshal CAP-287 (no marshal command removes a working copy whose unique content no preserve or archive tag holds; the protected list is steward's roster unioned with marshal's code floor, `refs/heads/main` among it), realized with no text change; AD-81 and AD-47 unchanged.

## Boundaries & Constraints

**Always:**
- Show each new test red on the unfixed script, and read every verdict from its exit code.
- Keep a branch whenever its twin is refused, for whatever reason, and report it: a finding on the remote and retire paths, the `kept` list on the local path.
- Run the `tests/scripts` suite and `lint-types` before each commit; before a push, `TMPDIR=$HOME/.cache/pyforge-preflight-tmp`, one full preflight with no other running, never `PYFORGE_PREFLIGHT_SKIP=1`.

**Never:**
- Never change `pyforge.core.preserve_refs` or its date rule.
- Never derive a second archive name in the sweeper.
- Never touch the text of CAP-287 in `SPEC.md`, and never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** a bare `origin` holding a merged branch, a dated unmerged branch whose PR merged and another merged branch after it
**When** `execute_remote_deletes` runs with `apply=True`
**Then** both merged branches leave `origin`, the dated branch stays, its one finding is `archive-twin-refused` and names the date, no `archive/` tag exists, and the manifest row reads `archive twin refused` with an empty `archive_tag` (`test_remote_execute_keeps_a_dated_branch_whose_twin_name_the_grammar_refuses`)
**And** `--retire recover/probe-2026-11-27` with `apply=True` is `REFUSE` with `archive-twin-refused` and the branch stays (`test_retire_keeps_a_dated_branch_whose_twin_name_the_grammar_refuses`); with the flag on, a dated branch merged into an unpushed local `main` is kept, listed in `kept` and gets no tag (`test_local_branch_delete_keeps_a_dated_branch_whose_twin_name_the_grammar_refuses`); a branch whose `archive/heads/<name>` already holds an older, unrelated commit stays on `origin` with a finding naming that commit, and the old tag neither moves nor reaches `origin` (`test_an_archive_twin_name_another_commit_holds_keeps_the_branch`); `--retire main` and `--retire refs/heads/main` are `REFUSE` with `main-refused`, the delete is never called and `main` stays on `origin` (`test_retire_refuses_main`)
**And** the whole `tests/scripts/test_worktree_sweep.py` file (64 passed, 2 skipped) and `lint-types` exit 0; the how-to's `--retire` example names `recover/name`, its local-twin sentence says the flag gates it, its ruleset list names `gitops/**`, and it says that a refused twin keeps the branch and that `--retire` refuses `main`
</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal CAP-287 (realized, no text change); AD-81 and AD-47 unchanged.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-12-04 entry "a refused archive twin keeps its branch, and `--retire` never takes `main`".
- Instruction: the follow-up the reviews of PR #2480 named, which kept the code fix out of that PR for the sweep's own chain.
- Epic: Epic 87 (done), joined as a fix-forward story.
- Ledger key: `87-20-the-sweeper-keeps-a-branch-whose-archive-twin-is-refused-and-never-retires-main`.
- Landing: its own branch off `origin/main` and its own PR with the `maintenance` label; an independent review in another session before merge.
- Spec surface: every Spec that `spec-surface` names for a path this story moves gets its memlog line (AGENTS.md pre-PR checklist item 5); `scripts/worktree_sweep.py` is allowlisted in `scripts/spec_surface_allowlist.txt`, and `docs/how-to/manage-worktrees-with-bmad.md` is in `spec-pyforge-doctor`'s surface.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_worktree_sweep.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.
- `pixi run -e pyforge-guild detectors-ci` -- expected: exit 0 (`docs-currency` re-verifies the how-to page that lists `scripts/worktree_sweep.py` among its sources).

## Spec Change Log

- 2026-12-04: minted from the station Dream's entry of the same date, on the follow-up the two independent reviews of PR #2480 named.
- 2026-12-04: status done. Six cases red on the unfixed script and green after; the sweep test file passes whole (64 passed, 2 skipped).
- 2026-12-04: left as it was, and named: `main()` discards the local path's `kept` list, so a local branch kept because its twin was refused is not printed; the branch is kept, never deleted.
