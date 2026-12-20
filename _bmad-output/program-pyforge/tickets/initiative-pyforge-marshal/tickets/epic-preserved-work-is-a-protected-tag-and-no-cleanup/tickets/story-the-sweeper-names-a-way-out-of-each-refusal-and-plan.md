---
title: '87.21: The sweeper names a way out of each refusal, and the tag that holds a deleted tip'
type: bugfix
ticket: 21
created: '2026-12-04'
status: done
story: 87-21-the-sweeper-names-a-way-out-of-each-refusal-and-the-tag-that-holds-a-deleted-tip
spec: spec-pyforge-marshal
difficulty: 'easy'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'scripts/worktree_sweep.py'
  - 'tests/scripts/test_worktree_sweep.py'
  - 'docs/how-to/manage-worktrees-with-bmad.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-87-21-the-sweeper-names-a-way-out-of-each-refusal-and-the-tag-that-holds-a-deleted-tip.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-preserved-work-is-a-protected-tag-and-no-cleanup/tickets/story-the-sweeper-keeps-a-branch-whose-archive-twin-is-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - AGENTS.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** The third independent review of PR #2481 (Story 87.20) passed with three nits, and on 2026-12-04 the operator asked for them to be fixed in a follow-up PR ("Yes, fix nits"):

- **R3-N1.** A twin name held by an unrelated commit refuses the branch on every run. That commit can sit locally or on `origin`. No sweep moves a preserve or archive tag, and the ruleset forbids updating `refs/tags/archive/` on `origin`. Yet the finding named only the two commits and gave no way out.
- **R3-N2.** A tip this clone never fetched was reported as "failed to create local archive tag", which does not say what went wrong.
- **R3-N3.** Sometimes a tag that `origin` already served held the deleted tip. That happens with `origin`'s own twin at a descendant, and with the date-free tag that the dated-name hand route writes. In those cases `write_and_push_archive_twin` returned `("", "")`, so the manifest row's `archive_tag` stayed empty and did not name the tag that holds the tip.

**Approach:** Test first, against real git with a bare `origin`. Five new tests were red on the Story 87.20 script (`origin/main` `37a15e7722`).

- The two taken-name findings, local and on `origin`, now end with the hand route. That route is to archive this tip under another date-free `archive/heads/` name, send it to `origin`, then delete the branch.
- `tip_held_on_origin` becomes `origin_holder_of_tip`. It returns `""` for an ancestor of `origin/main`, the refname of the tag that holds the tip, or `None`. The check of `origin`'s own twin at a descendant moves into it from `ensure_local_archive_twin`.
- `write_and_push_archive_twin` returns the holding tag, so the row records it. The twin name is rendered first, and a dated name leaves it `None`, so a tag the operator wrote by hand still counts as a hold.
- Before writing any tag, `write_and_push_archive_twin` refuses a tip this clone lacks, and the finding says to fetch the branch.

What holds a tip on `origin` does not change.

Ledger key: `87-21-the-sweeper-names-a-way-out-of-each-refusal-and-the-tag-that-holds-a-deleted-tip`. Type / Effort / Deps: fix / XS / S-87.20. Flag: none (`type: fix`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-287 (deleting a ref on `origin` needs the content on `origin`, confirmed by `git ls-remote`), realized with no text change; AD-81 and AD-47 unchanged.

## Boundaries & Constraints

**Always:**
- Show each new test red on the Story 87.20 script, and read every verdict from its exit code.
- Keep every hold rule of Story 87.20 as it is. This story changes what a finding says and what a row records, never whether a branch is deleted.

**Never:**
- Never move or delete a preserve or archive tag, locally or on `origin`.
- Never change `pyforge.core.preserve_refs`, the text of MARSHL-CAP-287, `SPEC.md` or `sprint-status-ledger.yaml` by hand.

## Acceptance Criteria

**Given** a bare `origin`
**When** `execute_remote_deletes` runs with `apply=True`
**Then** each refusal and each delete behaves as follows:
- **Older tip on `origin`.** The branch has moved past an older tip that `origin`'s `archive/heads/<branch>` holds. The branch is kept, and the finding names that commit and says to send the hand-made tag to `origin` (`test_a_twin_name_origin_holds_for_an_older_tip_names_the_hand_route`).
- **Unrelated local tag.** A local twin name held by an unrelated commit gives the same route (`test_a_local_twin_name_held_by_another_commit_names_the_hand_route`).
- **Tip never fetched.** A tip only another clone pushed keeps its branch. The finding names the tip, says this clone does not have it, and says to fetch (`test_a_tip_this_clone_never_fetched_says_to_fetch_the_branch`).
- **`origin`'s twin at a descendant.** `origin`'s own twin at a descendant this clone holds lets the delete go, and the manifest row's `archive_tag` names it (`test_the_manifest_names_origins_own_twin_that_holds_the_tip`).
- **Dated branch, hand route.** A dated branch is refused on run 1. After the operator's date-free tag at the tip is sent to `origin`, run 2 deletes the branch, and the row names that tag (`test_the_hand_route_for_a_dated_branch_lets_the_next_sweep_delete_it`).

**And** the whole `tests/scripts/test_worktree_sweep.py` file passes (79 passed, 2 skipped). `lint-types` exits 0. The how-to names each way out and says the manifest names the holding tag.
</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal MARSHL-CAP-287 (realized, no text change); AD-81 and AD-47 unchanged.
- Dream: `docs/dreams/pyforge-marshal.md`, the entry "2026-12-04, later (the sweeper names a way out of each refusal, and the tag that holds a deleted tip)".
- Instruction: the operator's "Yes, fix nits" of 2026-12-04, on the round-3 review of PR #2481.
- Epic: Epic 87 (done), joined as a fix-forward story after Story 87.20.
- Ledger key: `87-21-the-sweeper-names-a-way-out-of-each-refusal-and-the-tag-that-holds-a-deleted-tip`.
- Landing: its own branch off `origin/main` and its own PR with the `maintenance` label. An independent review in another session must pass before merge.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_worktree_sweep.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.
- `pixi run -e pyforge-guild detectors-ci` -- expected: exit 0.

## Spec Change Log

- 2026-12-04: minted from the station Dream's entry "2026-12-04, later", on the operator's "Yes, fix nits".
- 2026-12-04: status done. Five tests were red on the Story 87.20 script and are green after the change; the file passes whole (79 passed, 2 skipped).

## Criteria from v6 epics.md (Story 87.21)

As the operator who reads a sweep's findings and manifest to decide what to do next,
I want each refusal to name the step that clears it, and each deleted branch's row to name the tag that holds its tip,
So that a branch the sweep keeps is not kept forever by accident, and a deleted tip can always be found by name.

**Type:** fix • **Effort:** XS • **Deps:** S-87.20 • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-287 (FR-234; realized, no text change); AD-81 and AD-47 unchanged • Dream 2026-12-04, later (the sweeper names a way out of each refusal, and the tag that holds a deleted tip) • the operator's "Yes, fix nits" of 2026-12-04 • **Flag:** none (a fix) • **Operator-gated:** none (tests run against a bare `origin`; no real ref moves)
**Surface:** `scripts/worktree_sweep.py` (`ensure_local_archive_twin`, `origin_holder_of_tip`, `write_and_push_archive_twin`), `tests/scripts/test_worktree_sweep.py`, `docs/how-to/manage-worktrees-with-bmad.md`
**Spec:** `planning-artifacts/specs/spec-87-21-the-sweeper-names-a-way-out-of-each-refusal-and-the-tag-that-holds-a-deleted-tip.md`
**Given** the third independent review of PR #2481 found three nits:
- R3-N1: a twin name held by an unrelated commit, locally or on `origin`, refuses the branch on every run (no sweep moves a preserve or archive tag), but the finding gave no way out.
- R3-N2: a tip this clone never fetched read as "failed to create local archive tag".
- R3-N3: when a tag `origin` already served held the deleted tip (`origin`'s own twin at a descendant, or the date-free tag the dated-name hand route writes), the manifest's `archive_tag` stayed empty.

**When** these changes land:
- The taken-name findings name the hand route: archive the tip under another date-free `archive/heads/` name and send it to `origin`.
- `write_and_push_archive_twin` refuses a tip this clone lacks with a finding that says to fetch the branch.
- `origin_holder_of_tip` (renamed from `tip_held_on_origin`) returns the tag that holds the tip on `origin`, and that tag lands in the row's `archive_tag`.

**Then** every refusal's finding says how to clear it, and every deleted row names its holding tag. A dated branch archived by hand under a date-free name and sent to `origin` is deleted by the next `--remote --execute`, with that tag in its row.
**And** five new tests in `tests/scripts/test_worktree_sweep.py` fail on the Story 87.20 script and pass on the new one; the file passes whole (79 passed, 2 skipped); the how-to names each way out and the manifest's holding tag.
**Amended 2026-12-04 (Story 87.22, the review of PR #2482, N1):** the Then held for the refusals this story touched, not for every refusal; a content-gate refusal, an unreadable `origin`, a failed `git tag`, a push error and `github-delete-refused` gain their next step in Story 87.22, and "every deleted row names its holding tag" means every row a tag holds: a tip already on `origin/main` needs no tag and leaves `archive_tag` empty.
**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-234` (FR-234). Restored: `MARSHL-REQ-234` from `archive-v6/epics.md` line 9733 (Story 87.21's `**FR/AD:**` line: `FR-234`).
