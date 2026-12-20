---
title: '87.20: The sweeper keeps a branch whose archive twin is refused, and never retires main'
type: bugfix
ticket: 20
created: '2026-12-04'
status: done
story: 87-20-the-sweeper-keeps-a-branch-whose-archive-twin-is-refused-and-never-retires-main
spec: spec-pyforge-marshal
difficulty: 'easy'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'scripts/worktree_sweep.py'
  - 'tests/scripts/test_worktree_sweep.py'
  - 'docs/how-to/manage-worktrees-with-bmad.md'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-87-20-the-sweeper-keeps-a-branch-whose-archive-twin-is-refused-and-never-retires-main.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-marshal.md
  - src/shared/packages/pyforge-core/src/pyforge/core/preserve_refs.py
  - .claude/memory/feedback/delete-an-unmerged-branch-only-after-an-archive-tag-holds-it.md
  - AGENTS.md
warnings: []
---

<intent-contract>

## Intent

**Problem:** `scripts/worktree_sweep.py` writes an annotated `refs/tags/archive/heads/<branch>` twin before it deletes a branch whose tip would orphan commits. Five defects were found.

1. **A dated name crashed the run.** `ensure_local_archive_twin` rendered the twin name with `preserve_refs.render_archive_heads_ref(branch)` outside any `try`. The grammar refuses a refname that holds a `YYYY-MM-DD` digit run (`_reject_date_in_name`) and raises `PreserveRefNameError`. That class subclasses `PreserveRefError`, not `PreserveGitError`, and `write_and_push_archive_twin` caught only `PreserveGitError`. For a dated branch whose tip is not on `origin/main`, the error escaped `main()` from three paths:
   - `--remote --execute`;
   - `--retire`;
   - `--delete-merged-local-branches`, with `pyforge.marshal.preserve_refs` on.

   It escaped after earlier rows were deleted, and the manifest was never rewritten. Found on 2026-12-03, while archiving a dated tip by hand during the operator's branch cleanup.
2. **`--retire main` was not refused.** The two independent reviews of the team-memory PR #2480 confirmed the paths above and found this second defect. `main` passed both checks: no roster `protected_refs` entry covers `refs/heads/main`, and the code floor marks it protected. So `--execute` asked origin to delete `main`, and only GitHub's default-branch refusal stopped it.
3. **A reused twin name deleted an unheld branch.** Writing the tests found a third defect. When `refs/tags/archive/heads/<branch>` already held an earlier, unrelated tip, the sweeper took that tag as the twin and deleted the branch, though no tag held its tip.
4. **An origin delete trusted a local tag.** The independent review of this story's PR (#2481, review B1) found a fourth defect, also present on `origin/main`. Before an origin delete, the sweeper read any local `preserve/` or `archive/` tag that contains the tip as a hold. So a twin the content gate had kept local let the next `--remote --execute` or `--retire` delete the branch. So did a twin whose push origin rejected because origin serves the name for another commit. In both cases the content was on no remote.
5. **Smaller gaps, also from that review:**
   - a kept remote row still read `DELETE` (N1);
   - a raise mid-loop skipped the manifest rewrite (N2);
   - an unreadable preserve tag (no trailers) raised out of engine-scratch classification (N3). The round-2 review found that the first fix for 4 reused a local twin that merely contains the tip, so a twin at a never-pushed descendant published its commits to `origin` (R2-B1); and that `origin`'s own twin at a descendant was not read as a hold (R2-N1).

**Approach:** Test first, against real git with a bare `origin`. All 16 new cases were red on the `origin/main` script. The seven added after the first review were also red on the first PR head, `b86231e2f7`, and the three added after the second were red on `2d756d4bcf`.

The Spec's choice, recorded in the station Dream's 2026-12-04 entry: a twin that cannot reach origin is a finding, not a new name.

- **`ensure_local_archive_twin`** returns `(None, reason)` in these cases, and every caller keeps the branch:
  - a `PreserveRefError` from the renderer (the reason names the manual route of the team rule PR #2480 captured, including sending the tag to origin);
  - a local twin name that holds a commit not containing the tip;
  - a local twin at any commit but the tip, a descendant included (its extra commits are never published for the operator);
  - for an origin delete, a twin name origin serves for a commit that does not contain the tip, with a fetch hint when this clone lacks that commit.
- **Origin deletes need an origin hold.** `write_and_push_archive_twin`, the one twin path for origin deletes, first reads origin's `preserve/` and `archive/` tags with one `git ls-remote`. It skips the twin only when one of these holds on origin itself:
  - the tip is an ancestor of `origin/main`;
  - origin serves a tag at the tip;
  - a local tag that contains the tip is the same object origin serves;
  - origin's own `archive/heads/<branch>` holds a commit that contains the tip.

  Otherwise it writes the twin at the tip, or reuses a local twin at exactly the tip, and pushes it through the gate. Origin's tags are read with `ls-remote --tags`, so origin lists its tags and not every pull ref (R2-N2). It catches `PreserveRefError` around the push, the purge-list read included.
- **`main` is refused.** `run_retire_branches` refuses `main`, bare or as `refs/heads/main`, with `main-refused` before any other check.
- **Reporting.** A kept remote row reads `REFUSE`. Both origin paths rewrite the manifest in a `finally`. `main()` reports the local path's kept branches.
- **Engine scratch.** `verdict_for_engine_scratch` keeps the scratch when the preserve tags cannot be read.

Rejected alternatives:

- Deriving a date-free name in the sweeper. MARSHL-CAP-287, FR-234's amendment and AD-47 name the twin `refs/tags/archive/heads/<branch>`, and AD-81 keeps every name in one grammar module. Two dated branches of one stem would also collide.
- The `preserve/unbound/hand-*` fallback of the legacy promoter. A deleted branch's tip is an archive, not open work, and a preserve tag lists as `open` in `list_preserves`.

Ledger key: `87-20-the-sweeper-keeps-a-branch-whose-archive-twin-is-refused-and-never-retires-main`. Type / Effort / Deps: fix / S / —. Flag: none (`type: fix`, `spec-feature-flag-governance` Q1).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-287, realized with no text change. It requires that no marshal command removes a working copy whose unique content no preserve or archive tag holds, and that deleting a ref on `origin` needs the content on `origin`, confirmed by `git ls-remote`. Its protected list is steward's roster unioned with marshal's code floor, which includes `refs/heads/main`. AD-81 and AD-47 are unchanged.

## Boundaries & Constraints

**Always:**
- Show each new test red on the unfixed script, and read every verdict from its exit code.
- Keep a branch whenever its twin is refused or cannot reach origin, for whatever reason, and report it: a `REFUSE` row and a finding on the remote and retire paths, the `kept` list on the local path.
- Judge an origin delete by what `git ls-remote origin` lists, never by a local tag alone. A local tag suffices only for a local delete (MARSHL-CAP-287).
- Run the `tests/scripts` suite and `lint-types` before each commit. Before a push, set `TMPDIR=$HOME/.cache/pyforge-preflight-tmp` and run one full preflight with no other running; never set `PYFORGE_PREFLIGHT_SKIP=1`.

**Never:**
- Never change `pyforge.core.preserve_refs` or its date rule.
- Never derive a second archive name in the sweeper.
- Never touch the text of MARSHL-CAP-287 in `SPEC.md`, and never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** a bare `origin` holding a merged branch, a dated unmerged branch whose PR merged, and another merged branch after it
**When** `execute_remote_deletes` runs with `apply=True`
**Then** both merged branches leave `origin` and the dated branch stays. Its one finding is `archive-twin-refused`, naming the date and the step that sends the tag to `origin`. No `archive/` tag exists. The manifest row reads `archive twin refused`, with an empty `archive_tag` (`test_remote_execute_keeps_a_dated_branch_whose_twin_name_the_grammar_refuses`).
**And** on the other paths:
- `--retire recover/probe-2026-11-27` keeps its branch (`test_retire_keeps_a_dated_branch_whose_twin_name_the_grammar_refuses`).
- A dated local branch merged into an unpushed `main` is kept, listed in `kept`, and reported by `main()` (`test_local_branch_delete_keeps_a_dated_branch_whose_twin_name_the_grammar_refuses`, `test_execute_reports_a_local_branch_its_refused_twin_kept`).
- A reused local twin name keeps its branch (`test_an_archive_twin_name_another_commit_holds_keeps_the_branch`).
- `--retire main` and `--retire refs/heads/main` are `REFUSE` with `main-refused`, and the delete is never called (`test_retire_refuses_main`).

**And** an origin delete needs an origin hold:
- A twin the content gate kept local keeps its branch on run 1 and on run 2, on the remote path and on the retire path, and its row reads `REFUSE` (`test_a_twin_the_gate_kept_local_still_keeps_its_branch_on_the_next_run`, `test_a_retire_whose_twin_the_gate_kept_local_keeps_its_branch_on_the_next_run`).
- A twin name origin serves for an older commit this clone never fetched keeps the branch on every run, with a finding naming that commit and no local tag left behind (`test_a_twin_name_origin_holds_for_another_commit_keeps_the_branch_on_every_run`).
- A twin origin already serves at the tip lets the delete go with no push (`test_a_twin_origin_already_serves_at_the_tip_lets_the_delete_go_without_a_push`).
- A local twin at a never-pushed descendant keeps the branch: origin serves no tag and its object store lacks the descendant (`test_a_local_twin_at_a_never_pushed_descendant_keeps_the_branch_and_publishes_nothing`).
- Origin's own twin at a descendant this clone holds lets the delete go with no push; at a commit this clone lacks, the finding says to fetch that tag (`test_origins_own_twin_at_a_descendant_this_clone_holds_lets_the_delete_go`, `test_origins_own_twin_at_a_commit_this_clone_lacks_says_to_fetch_it`).
- A row that raises still leaves the earlier rows' outcomes in the manifest (`test_the_manifest_keeps_each_rows_outcome_when_a_later_row_raises`).
- A preserve tag with no trailers keeps engine scratch instead of raising (`test_an_unreadable_preserve_tag_keeps_engine_scratch_instead_of_raising`).

**And** the whole `tests/scripts/test_worktree_sweep.py` file passes (74 passed, 2 skipped), `lint-types` exits 0, and the how-to says each of these things true of the code:
- the `--retire` example names `recover/name`;
- the local-twin sentence says the flag gates it;
- the ruleset list names `gitops/**`;
- an origin delete needs an origin hold read by `ls-remote`, and a local twin is pushed only at exactly the tip;
- a refused twin keeps the branch, its row reads `REFUSE`, and the manual route sends the tag to `origin`;
- a dry run does not preview a refusal;
- `--retire` refuses `main`.
</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal MARSHL-CAP-287 (realized, no text change). AD-81 and AD-47 are unchanged.
- Dream: `docs/dreams/pyforge-marshal.md`, the 2026-12-04 entry "a refused archive twin keeps its branch, and `--retire` never takes `main`".
- Instruction: the follow-up that the reviews of PR #2480 named, which kept the code fix out of that PR for the sweep's own chain.
- Epic: Epic 87 (done), joined as a fix-forward story.
- Ledger key: `87-20-the-sweeper-keeps-a-branch-whose-archive-twin-is-refused-and-never-retires-main`.
- Landing: PR #2481 with the `maintenance` label. An independent review in another session must pass before merge.
- Spec surface: every Spec that `spec-surface` names for a path this story moves gets its memlog line (AGENTS.md pre-PR checklist item 5). `scripts/worktree_sweep.py` is allowlisted in `scripts/spec_surface_allowlist.txt`, and `docs/how-to/manage-worktrees-with-bmad.md` is in `spec-pyforge-doctor`'s surface.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_worktree_sweep.py -q` -- expected: exit 0.
- `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test` -- expected: exit 0.
- `pixi run -e pyforge-guild lint-types` -- expected: exit 0.
- `pixi run -e pyforge-guild detectors-ci` -- expected: exit 0 (`docs-currency` re-verifies the how-to page that lists `scripts/worktree_sweep.py` among its sources).

## Spec Change Log

- 2026-12-04: minted from the station Dream's entry of the same date, on the follow-up the two independent reviews of PR #2480 named.
- 2026-12-04: status done. Seven cases were red on the unfixed script and green after; `main()` reports the local path's kept branches.
- 2026-12-04: the independent review of PR #2481 (verdict FAIL: B1, S1, S2, N1 to N5) was taken in full.
  - B1: an origin delete now needs an origin hold read by `ls-remote`.
  - S1: this spec's and the Story's counts, Change Log and Surface are corrected.
  - S2: the manual route sends the tag to origin.
  - N1: a kept remote row reads `REFUSE`.
  - N2: the manifest is rewritten in a `finally`, the purge-list read moved inside the push's `try`, and the unreachable branch removed.
  - N3: unreadable preserve tags keep engine scratch.
  - N4 and N5: the how-to says a dry run does not preview a refusal, and lists the refusal reasons, the digit-run rule included.

  Six new tests were red on `b86231e2f7`, and the dated-name test gained an assertion that was also red there. All 13 new cases were red on the `origin/main` script.
- 2026-12-04: the round-2 review at `2d756d4bcf` (verdict FAIL: R2-B1, R2-N1, R2-N2; every round-1 finding resolved or accepted) was taken in full. R2-B1: a local twin is reused for an origin delete only at exactly the tip; one past it is refused with its extra commits counted. R2-N1: origin's own twin at a descendant counts as a hold, and the finding says to fetch that tag when this clone lacks the commit. R2-N2: `ls-remote --tags`. Three new tests, each red on `2d756d4bcf`.
- 2026-12-04: left as it was, and named: a dry run still lists a row that `--execute` would refuse as `DELETE` (review N4), since previewing would need the content gate's full read on every dry run. The how-to says so.

## Criteria from v6 epics.md (Story 87.20)

As the operator whose 2026-12-03 cleanup showed the sweeper crashing on a dated branch name after it had already deleted earlier rows,
I want a twin that cannot reach origin to keep its branch with a finding, run after run, and `--retire main` to be refused,
So that no sweep deletes a branch whose tip origin does not hold, and no sweep ever asks origin to delete `main`.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-287 (FR-234; realized, no text change); AD-81 and AD-47 unchanged • Dream 2026-12-04 (a refused archive twin keeps its branch, and `--retire` never takes `main`) • **Flag:** none (a fix; `pyforge.marshal.preserve_refs` gates only the local-branch path it already gated) • **Operator-gated:** none (tests run against a bare `origin`; no real ref moves)
**Surface:** `scripts/worktree_sweep.py` (`ensure_local_archive_twin`, `origin_preserve_and_archive_tags`, `tip_held_on_origin`, `write_and_push_archive_twin`, `execute_remote_deletes`, `run_retire_branches`, `verdict_for_engine_scratch`, `main`), `tests/scripts/test_worktree_sweep.py`, `docs/how-to/manage-worktrees-with-bmad.md`
**Spec:** `planning-artifacts/specs/spec-87-20-the-sweeper-keeps-a-branch-whose-archive-twin-is-refused-and-never-retires-main.md`
**Given** these defects in `scripts/worktree_sweep.py`:
- `ensure_local_archive_twin` calls `preserve_refs.render_archive_heads_ref(branch)` outside any `try`. The grammar raises `PreserveRefNameError` for a name holding a `YYYY-MM-DD` digit run, and `write_and_push_archive_twin` catches only `PreserveGitError`. A dated branch whose tip is not on `origin/main` therefore crashes `--remote --execute`, `--retire` and (flag on) `--delete-merged-local-branches` after earlier rows are deleted and before the manifest is rewritten.
- An existing `archive/heads/<branch>` tag that holds another commit is taken as the twin.
- `--retire main` passes the ruleset and protected-name checks.
- Before an origin delete, a local tag that contains the tip counts as a hold. A twin the content gate kept local, or one origin rejected because origin serves the name for another commit, therefore lets the next run delete the branch with the content on no remote (independent review of PR #2481, B1).

**When** the twin paths are reworked:
- A name the grammar refuses, a local twin name that holds a commit not containing the tip, and a twin name origin serves for another commit each return `(None, reason)`.
- `write_and_push_archive_twin` skips the twin only when `git ls-remote --tags origin` shows the tip held on `origin` (origin's own twin at a descendant included). Otherwise it writes the twin at the tip, or reuses a local twin at exactly the tip, and pushes it through the gate, catching `PreserveRefError`. A local twin past the tip is refused, never pushed, since it would publish commits that never left the machine (round-2 review, R2-B1).
- `run_retire_branches` refuses `main` (bare or `refs/heads/main`) with `main-refused` before any other check.
- A kept remote row reads `REFUSE`, both origin paths rewrite the manifest in a `finally`, and `main()` reports the local path's kept branches.

**Then** each such row is skipped with an `archive-twin-refused` finding. The dated-name message names the manual route of the team rule PR #2480 captured, including sending the tag to `origin`. The branch stays on `origin` or locally on this run and every later one, the rows after it still run, and the manifest records the refusal. `--retire main` never calls the delete.
**And:**
- 16 new test cases in `tests/scripts/test_worktree_sweep.py`, in 15 test functions, fail on the `origin/main` script and pass on the new one. The file passes whole (74 passed, 2 skipped).
- An unreadable preserve tag keeps engine scratch instead of raising.
- The how-to's `--retire` example names `recover/`. Its local-twin sentence names the flag, its ruleset list names `gitops/`, and it states the origin-hold rule, the refusal reasons and that a dry run does not preview a refusal.

**Status:** done

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-234` (FR-234). Restored: `MARSHL-REQ-234` from `archive-v6/epics.md` line 9704 (Story 87.20's `**FR/AD:**` line: `FR-234`).
