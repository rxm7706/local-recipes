---
title: '72.1: The dispatch supervisor reads merge facts from origin/main'
type: bugfix
ticket: 1
created: '2026-09-28'
status: done
baseline_revision: '464a1ad08a4568bfad3c506c270641bcd95b7523'
review_loop_iteration: 1
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-a-landed-dispatch-reads-completed-whatever-state/tickets/story-a-landed-dispatch-reads-completed-when-the-prima-plan.md
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py
warnings:
  - oversized
deferred: []
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `dispatch_supervisor/__main__.py::gather_dispatch_git_facts` reads one fact from two refs. It diffs from `_BASE_REF = ORIGIN_MAIN` (`:94`, `:340`) and reads each candidate spec's status at `origin/main` (`dispatch_core.spec_text_at_ref`, `:386`), but:
- `branch_merged` asks `vcs.is_branch_merged(repo_root, <resolved dispatch branch>, into=_MERGE_INTO)` with `_MERGE_INTO = "main"` (`:95`, `:371`), and `adapters/vcs_git.py::is_branch_merged` builds `refs/heads/{into}` itself (`:386`), so the port cannot be handed a remote-tracking ref;
- `story_merged_on_main` reads its merge subjects from `local_branch_ref(_MERGE_INTO)`, `refs/heads/main` (`:376`).

Local `main` moves only when finalize can fast-forward the primary checkout (Story 51.9), which it skips for a dirty primary or one not at `main`'s tip. With local `main` behind, a story merged by another route reads unmerged, and three decisions go wrong:
- the land trigger — verified, not `story_merged_on_main`, no landing journaled (`:1560-1573` and `:1647-1662`) — fires again;
- the stuck-land retry (`core/dispatch_supervisor_state.should_retry_stuck_land`, fed at `:1574-1579` and `:1657-1662`) counts it stuck;
- the exit decision (`supervisor_should_exit`, fed at `:1862-1866`) sees no merge.

`resolve_terminal_session_verdict` reads the same facts. The supervisor fetches `origin main` at start (`:1422-1425`) and every fifth tick (`_maybe_fetch_origin_main`, `:136-142`), but not between its own land and the re-gather that follows (`:1601-1611`, `:1683-1693`). MARSHL-CAP-276 (Story 67.1) makes the post-land verdict trust the landing it journaled; this story removes the local-`main` read that makes that necessary.

*(Widened 2026-09-28, operator ruling.)* `dispatch land` reads the same fact from local `main`: `dispatch_land.py::execute_dispatch_land` reads `main_subjects = vcs.commit_subjects(git_repo_root, local_branch_ref(_MERGE_BASE))` (`:687`, `_MERGE_BASE = "main"` at `:49`), refuses with `MRS-DISP-016` naming `main` when that read fails (`:688-701`), and answers ALREADY_LANDED when the key is among `promotion.corroborated_merged_story_keys` over those subjects (`:716-727`). The landing itself merges through the forge (`forge.find_open_pr` / `create_pr`, `:778-797`), so a story merged on GitHub reads unlanded until finalize fast-forwards the primary checkout, and `dispatch land` pushes and opens a PR for it again. The module already imports `ORIGIN_MAIN` (`:36`) and fetches `origin main` before its merge-tree preview (`:145`). The operator ruled that every merge fact the dispatch path judges moves to `origin/main` in this one story.

**Approach:**
- `VcsPort.is_branch_merged` (`ports/vcs.py`) gains a keyword-only full-ref target, for example `into_ref: str | None = None`. When given, `GitVcs.is_branch_merged` uses it verbatim in place of `refs/heads/{into}` for both the ancestry check and the patch-id fallback. The branch-name `into` form is unchanged for `cli/retire.py:362` and `cli/init.py:2438`. Every fake `VcsPort` that implements the method accepts the new keyword.
- `gather_dispatch_git_facts` calls `is_branch_merged(…, into=…, into_ref=ORIGIN_MAIN)` and reads subjects with `vcs.commit_subjects(repo_root, ORIGIN_MAIN)`. `_MERGE_INTO` is removed.
- At both call sites of `_land_or_journal_block`, the supervisor calls `vcs.fetch(repo_root, "origin", "main")` before the re-gather, swallowing `VcsCommandError` as `_maybe_fetch_origin_main` does.
- **`dispatch land` (widened 2026-09-28).** Before the ALREADY_LANDED read, `execute_dispatch_land` calls `vcs.fetch(git_repo_root, "origin", "main")`, swallowing `VcsCommandError` (the read then uses the last-fetched remote-tracking ref, never local `main`; the merge-tree preview's own fetch at `:145` still refuses a landing it cannot preview). It reads the subjects with `vcs.commit_subjects(git_repo_root, ORIGIN_MAIN)`; a failed read stays `MRS-DISP-016`, REFUSED, its message naming `origin/main` (`ORIGIN_MAIN_SHORT`). `_MERGE_BASE` stays the PR base (`ForgeRef(_MERGE_BASE)`), the fetch argument and the heal's `base`.
- Unchanged: MARSHL-CAP-276's journal-first rule (`_landing_succeeded` before `resolve_terminal_session_verdict`), `DispatchGitFacts`'s field names, the `VcsCommandError` handling of a failed gather (the tick continues; an unreadable `origin/main` is never a merged story), the fetch cadence.

Ledger key: `72-1-the-dispatch-supervisor-reads-merge-facts-from-origin-main`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: fix / S / 67.1.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-280 (FR-227; widened 2026-09-28, operator ruling: `dispatch land`'s ALREADY_LANDED read moves too).
- Kinship: `spec-pyforge-marshal` MARSHL-CAP-276 (Story 67.1, the journal-first verdict this story no longer leans on); MARSHL-CAP-270 (Story 60.1, the full-ref reads).

## Acceptance Criteria

- Given a fake `VcsPort` whose `origin/main` subjects carry the story's corroborated merge subject (its spec `done` at `origin/main`) and whose local `main` subjects do not, the session verified and no landing journaled When the supervisor loop ticks Then `gather_dispatch_git_facts` returns `story_merged_on_main=True` and `branch_merged=True`, `_land_or_journal_block` is not called, `stuck_land_ticks` stays 0, and `supervisor_should_exit` is true for the tick's facts
- Given the reverse fixture (local `main` carries the merge, `origin/main` does not) When the gather runs Then both facts read false
- Given a land path through `_land_or_journal_block` When the supervisor re-gathers Then the fake records `fetch("origin", "main")` before the re-gather's `commit_subjects`
- Given a real repository with a bare remote where the dispatch branch is merged into `origin/main` but not into local `main` When `GitVcs.is_branch_merged(repo, branch, into="main", into_ref="refs/remotes/origin/main")` runs Then it returns true, and `is_branch_merged(repo, branch, into="main")` returns false
- Given `commit_subjects` at `ORIGIN_MAIN` raising `VcsCommandError` When the gather runs Then it raises as today and the loop continues without landing or exiting
- Given Story 67.1's fixtures (a land journaled `landed` with local `main` behind) When the suite runs Then they pass unchanged
- Given the gather reverted to local `main` When the lagging fixture runs Then a land is attempted and the test fails (mutation)
- Given a `dispatch land` fixture whose fake `VcsPort` holds the story's corroborated merge subject at `ORIGIN_MAIN` but not at `refs/heads/main` When `execute_dispatch_land` runs Then it returns ALREADY_LANDED with `already_landed: true`, calls neither `push` nor `create_pr`, and the fake records `fetch("origin", "main")` before `commit_subjects(ORIGIN_MAIN)` (widened 2026-09-28)
- Given the reverse `dispatch land` fixture (the merge at `refs/heads/main` only) When it runs Then it does not answer ALREADY_LANDED and proceeds to the push
- Given the fetch raising `VcsCommandError` When `execute_dispatch_land` runs Then it still reads `ORIGIN_MAIN`; given `commit_subjects(ORIGIN_MAIN)` raising `VcsCommandError` Then the result is REFUSED with `MRS-DISP-016` naming `origin/main`
- Given `dispatch land`'s read reverted to `refs/heads/main` When the first `dispatch land` fixture runs Then it pushes and the test fails (mutation)

## Boundaries & Constraints

**Always:** Implement only the Surface named in `epics.md` Story 72.1. Read every merge fact the supervisor and `dispatch land` judge from `core/refs.ORIGIN_MAIN`. Keep MARSHL-CAP-276's journal-first verdict first. Keep the port's branch-name form for its other callers; add the full-ref target as keyword-only.

**Never:**
- Do not read local `main` for any merge fact in the supervisor or in `dispatch land`'s ALREADY_LANDED check, and do not fast-forward or write the primary checkout from either.
- Do not treat an unreadable `origin/main` as merged, or an unmerged one as merged on a guess.
- Do not change `cli/retire.py`, `cli/init.py` or `dispatch_land_finalize`. In `dispatch_land.py` change only the ALREADY_LANDED read (`:687`), its fetch and its `MRS-DISP-016` message; `_MERGE_BASE` stays the PR base, the preview and heal paths are unchanged (widened 2026-09-28; the prior rule left `dispatch_land.py` untouched).
- Do not move the local-`main` reads outside the dispatch path (`cli/status.py`, `cli/deploy.py`, `cli/retire.py`, `supervisor/__main__.py`); they are not this story's (recorded as an open question in the Spec's memlog).
- Do not change the fetch cadence (`_FETCH_EVERY_N_TICKS`) beyond the one post-land fetch.
- Do not hand-edit `sprint-status-ledger.yaml` or `SPEC.md`; do not run `scripts/bmad-switch`.

Co-governing Specs: `spec-pyforge-marshal` (owner of `src/shared/packages/pyforge-marshal/**`) and `spec-pyforge-core` (co-governs every station's `src/`) — reconcile each one the spec-surface detector names.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| merged on `origin/main`, local `main` lags | verified, no landing journaled | merged facts true; no land; exit allowed | none |
| merged locally only | `origin/main` without the merge | merged facts false | none |
| own land just ran | `_land_or_journal_block` returned | fetch `origin main`, then re-gather | a failed fetch is tolerated |
| `origin/main` unreadable | `VcsCommandError` from the gather | tick continues; no land, no exit on that tick | as today |
| landing journaled `landed` | MARSHL-CAP-276 path | COMPLETED from the journal first | unchanged |
| retire / init callers | branch-name `into` | `refs/heads/<into>` as today | unchanged |
| `dispatch land`, merged on `origin/main`, local `main` lags | corroborated subject at `ORIGIN_MAIN` only | ALREADY_LANDED; no push, no PR | none |
| `dispatch land`, merged locally only | subject at `refs/heads/main` only | proceeds to land | as today |
| `dispatch land`, fetch fails | `VcsCommandError` from `fetch` | reads the last-fetched `ORIGIN_MAIN` | tolerated |
| `dispatch land`, `origin/main` unreadable | `VcsCommandError` from `commit_subjects` | REFUSED | `MRS-DISP-016` naming `origin/main` |

</intent-contract>

## Code Map

Package root `src/shared/packages/pyforge-marshal/` (line anchors read at HEAD `464a1ad08a`, after 67.1; the contract's own anchors predate it and have drifted).

- `src/pyforge/marshal/dispatch_supervisor/__main__.py` -- `_BASE_REF` / `_MERGE_INTO` (`:99-100`); `_maybe_fetch_origin_main` (`:141`); `gather_dispatch_git_facts` reads `is_branch_merged(..., into=_MERGE_INTO)` (`:376`) and `commit_subjects(.., local_branch_ref(_MERGE_INTO))` (`:381`); two `_land_or_journal_block(...)` call sites (`:1709`, `:1783`), each followed by a journal re-read and a re-gather. `local_branch_ref` is imported at `:77` and used only at `:381`, so the import leaves with the read.
- `src/pyforge/marshal/ports/vcs.py` -- `VcsPort.is_branch_merged` (`:240`): gains keyword-only `into_ref: str | None = None` and its docstring.
- `src/pyforge/marshal/adapters/vcs_git.py` -- `GitVcs.is_branch_merged` (`:394`): builds `refs/heads/{into}` into a local named `into_ref`, which the new parameter shadows; rename the local `target_ref`.
- `src/pyforge/marshal/dispatch_land.py` -- `_MERGE_BASE` (`:59`, stays the PR base, fetch argument and heal base); `_ORIGIN_MAIN` / `ORIGIN_MAIN_SHORT` already imported; the ALREADY_LANDED read `commit_subjects(.., local_branch_ref(_MERGE_BASE))` and its `MRS-DISP-016` (`:881-887`); the preview's own fetch (`:157`) and the heal's (`:1211`) stay. `local_branch_ref` (`:47`) is used only at `:881`.
- `src/pyforge/marshal/core/refs.py` -- `ORIGIN_MAIN` / `ORIGIN_MAIN_SHORT` (read-only).
- `tests/meta/test_local_branch_refs_are_full_refnames.py` -- classifies every `str` parameter of every `VcsPort` method (`_REVISION_ARGS`, `_NAME_ARGS`, `_NOT_A_REF`); the new `into_ref` goes in `_REVISION_ARGS` (`is_branch_merged`, keyword `into_ref`), else `test_every_str_parameter_of_every_port_method_is_classified` reds.
- Fakes implementing `is_branch_merged(self, repo_root, branch, *, into)` (accept `into_ref`): `tests/meta/test_ad11_write_boundary.py:124`, `tests/unit/test_dispatch_supervisor_main_loop.py:221`, `test_dispatch_stop_retry.py:183`, `test_dispatch_completion.py:426`, `test_dispatch_fleet.py:467`, `test_init.py:181`, `test_retire.py:164`, `test_dispatch_station_guard.py` (six), `test_dispatch.py:1162,1274`.
- `tests/unit/test_dispatch_supervisor_main_loop.py` -- `FakeVcs` (`:148`) ignores `ref` in `commit_subjects`; needs a ref-aware mode and a call log. Reuse `_gather`, `_run`, `_seed_journal`, `_ledger_path`, `_launch_line`; model the exit test on `test_supervisor_exits_completed_once_the_story_is_merged_on_main`. 67.1's fixtures (`test_a_landed_run_reads_completed_when_local_main_lacks_the_merge`, the re-read-fails twin) run unchanged.
- `tests/unit/test_dispatch_landing.py` -- `FakeVcs` (`:96`) answers one subject for any ref; `_HealFetchFailsVcs` (`:1233`) counts fetches (the new fetch before the ALREADY_LANDED read moves its counts by one); `MergeTreePreviewVcs.fetch_calls` (`:1618`); model the new cases on `test_execute_dispatch_land_skips_when_already_on_main` (`:1276`) and `..._pushes_branch_when_verified` (`:1293`).
- `tests/unit/test_vcs_git.py` -- real-repo `is_branch_merged` fixtures (`:441-665`); the bare-remote fixture goes here.
- Read-only, never touched: `cli/retire.py:362`, `cli/init.py:2438`, `dispatch_land_finalize/__main__.py`, `core/dispatch_supervisor_state.py`, `core/dispatch_completion.py`.

## Tasks & Acceptance

**Execution:**
- `src/pyforge/marshal/ports/vcs.py` -- add keyword-only `into_ref: str | None = None` to `is_branch_merged`; document that a given full ref replaces `refs/heads/{into}` -- the port cannot otherwise take a remote-tracking ref
- `src/pyforge/marshal/adapters/vcs_git.py` -- `GitVcs.is_branch_merged` uses `into_ref` verbatim, when given, for the ancestry check, the merge-base and the `git cherry` patch-id fallback; rename the local to `target_ref` -- the branch-name form stays for `retire` and `init`
- `src/pyforge/marshal/dispatch_supervisor/__main__.py` -- gather reads `is_branch_merged(..., into="main", into_ref=ORIGIN_MAIN)` and `commit_subjects(repo_root, ORIGIN_MAIN)`; remove `_MERGE_INTO` and the `local_branch_ref` import; extract the swallowed fetch into one helper that `_maybe_fetch_origin_main` calls on its cadence, and call it right after each `_land_or_journal_block(...)` returns, before the re-gather -- every merge fact reads `origin/main`, freshly fetched after the supervisor's own land
- `src/pyforge/marshal/dispatch_land.py` -- before the ALREADY_LANDED read, `vcs.fetch(git_repo_root, _ORIGIN_REMOTE, _MERGE_BASE)` with `VcsCommandError` swallowed; read `commit_subjects(git_repo_root, _ORIGIN_MAIN)`; the `MRS-DISP-016` message names `ORIGIN_MAIN_SHORT`; drop the `local_branch_ref` import -- a story merged on GitHub must not be pushed and PR'd again
- `tests/meta/test_local_branch_refs_are_full_refnames.py` -- classify `is_branch_merged` `into_ref` in `_REVISION_ARGS` -- the completeness meta-test
- every fake `is_branch_merged` listed in the Code Map -- accept `into_ref=None`
- `tests/unit/test_dispatch_supervisor_main_loop.py` -- ref-aware `FakeVcs` (per-ref subjects, per-ref merged answer, a call log, a per-ref unreadable switch); cases for the I/O matrix rows: lagging local `main`, the reverse, fetch-before-re-gather at both land sites, unreadable `origin/main`, plus both mutations
- `tests/unit/test_vcs_git.py` -- real repository + bare remote: merged into `origin/main` only; `into_ref` reads true and the branch-name form reads false
- `tests/unit/test_dispatch_landing.py` -- ref-aware `FakeVcs` (merged-at refs, call log, fetch/read failure switches); ALREADY_LANDED at `ORIGIN_MAIN` only, the reverse, fetch failure tolerated, unreadable `origin/main` refused naming `origin/main`; fix `_HealFetchFailsVcs` and any other fetch-count assertion the new fetch moves

**Acceptance Criteria:**
- Given the contract's eleven Given/When/Then lines above, when the station suite runs, then each is observed by a named test, and the two mutation lines (the gather and `dispatch land` reverted to local `main`) fail those tests when applied by hand
- Given `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` and `pyforge-deps-test`, when run from the worktree root, then both exit 0

## Spec Change Log

## Review Triage Log

Review 1 (2026-10-01, by hand): the dispatch session (run `pyforge-marshal-20261001T142824750Z-df41fdd4`) reached
`in-review` and was killed by a host reboot at 15:47Z before its own review ran; marshal reads the run
`stopped_externally`, and `dispatch-resume` recovers only a live session. An independent read-only reviewer read the
diff (10 WIP checkpoints) against this spec and MARSHL-CAP-280: all 11 acceptance criteria implemented with named tests, the
boundaries held, no debris, `pyforge-marshal-test` exit 0 (9440 passed, 5 skipped). No high or medium findings.

- `[low]` `[patch]` `dispatch_supervisor/__main__.py`'s MARSHL-CAP-276 comment still said the repository facts read local
  `main`. Fixed: they read `origin/main`, which a failed post-land fetch can leave stale.
- `[low]` `[patch]` `dispatch_land.py` called `_MERGE_BASE` the local landing base used everywhere in the file. Fixed: it
  is now only the PR base, the fetch argument and the heal base.
- `[low]` `[patch]` The "never calls `_land_or_journal_block`" criterion was proven only through `execute_dispatch_land`.
  Fixed: a direct recorder on `_land_or_journal_block`, asserted empty, and non-empty in the reverse fixture.
- `[low]` `[reject]` `execute_dispatch_land` now fetches before the ALREADY_LANDED read and again in the preview: one
  extra fetch per land. The spec requires the first; reusing it would couple the preview to the landing path for one
  cheap network call.

## Source

Contract authored from the operator's 2026-09-28 direction, `docs/dreams/pyforge-marshal.md`'s 2026-09-28 entry (*the dispatch supervisor judges a merge from `origin/main`*) and `spec-pyforge-marshal` MARSHL-CAP-280 with its 2026-09-28 direction entry in the Spec's `.memlog.md` (the file:line evidence), decomposed the same session as Epic 72's mint. Widened the same day from the operator's ruling that `dispatch land`'s ALREADY_LANDED read moves too (the Spec's `.memlog.md` decision entry of 2026-09-28 and MARSHL-CAP-280's widened text).

## Binding

Parent Spec capability: `spec-pyforge-marshal` MARSHL-CAP-280 (FR-227).
Ledger key: `72-1-the-dispatch-supervisor-reads-merge-facts-from-origin-main`.
Ledger status at mint: `backlog`.
Deps: Story 67.1 (`67-1-a-landed-dispatch-reads-completed-when-the-primary-checkout-cannot-be-fast-forwarded`) — the same function region; land it first so its journal-first fixtures pin the verdict this story's re-gather feeds.
Widened 2026-09-28 (operator ruling): `dispatch_land.py`'s ALREADY_LANDED read; key, status and Deps kept.
Policy: no `[epic_surfaces]` entry; the Surface, including `dispatch_land.py`, is inside marshal's default surface.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).

## Criteria from v6 epics.md (Story 72.1)

As the operator whose dispatches land while the primary checkout cannot always be fast-forwarded,
I want the supervisor to judge whether a story merged from `origin/main`, the ref the landing writes,
So that a merged story is never landed twice, never counted stuck, and lets the supervisor exit.

**Type:** fix • **Effort:** S • **Deps:** 67.1 • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-280 (FR-227; widened 2026-09-28); AD-9,
AD-29, AD-33 • MARSHL-CAP-276 (Kinship; Story 67.1), MARSHL-CAP-270 (the full ref)
**Surface:**
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/vcs.py` and `adapters/vcs_git.py`: `is_branch_merged` gains a
  keyword-only full-ref target (for example `into_ref`), used verbatim; the branch-name `into` form is unchanged.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py`: `gather_dispatch_git_facts` asks
  `is_branch_merged` with `into_ref=ORIGIN_MAIN` and reads the merge subjects from `ORIGIN_MAIN`; `_MERGE_INTO` goes; after
  `_land_or_journal_block`, both call sites fetch `origin main` before the re-gather (a failed fetch tolerated as today).
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py` (widened 2026-09-28): `execute_dispatch_land`
  fetches `origin main` (a failed fetch tolerated) and reads the merge subjects its ALREADY_LANDED check corroborates from
  `ORIGIN_MAIN`, not `local_branch_ref(_MERGE_BASE)` (`:687`); a failed read stays `MRS-DISP-016` naming `origin/main`;
  `_MERGE_BASE` stays the PR base.
- Tests: `src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_supervisor_main_loop.py`,
  `tests/unit/test_dispatch_supervisor_state.py`, `tests/unit/test_vcs_git.py`, `tests/unit/test_dispatch_landing.py` (the
  ALREADY_LANDED fixtures and their fake `VcsPort`), and each fake `VcsPort` that implements
  `is_branch_merged` (`test_dispatch.py`, `test_dispatch_completion.py`, `test_dispatch_fleet.py`, `test_dispatch_station_guard.py`,
  `test_dispatch_stop_retry.py`, `test_dispatch_supervisor_main_loop.py`, `test_retire.py`, `test_init.py`,
  `tests/meta/test_ad11_write_boundary.py`).

**Given** a supervisor fixture whose `origin/main` holds the story's corroborated merge while local `main` lags behind it
**When** the supervisor ticks with the session verified and no landing journaled
**Then** `story_merged_on_main` and `branch_merged` read true, no land is attempted, no stuck-land tick is counted, and
`supervisor_should_exit` returns true
**And** the reverse fixture (local `main` carries a merge `origin/main` does not) reads both false; a land path fetches
`origin main` before the re-gather; `is_branch_merged(into_ref="refs/remotes/origin/main")` against a real repository with a
bare remote reads the remote-tracking ref while `into="main"` still reads `refs/heads/main`; a `dispatch land` fixture whose
corroborated merge subject sits at `ORIGIN_MAIN` but not at `refs/heads/main` answers ALREADY_LANDED with no push and no PR,
having fetched `origin main` first, its reverse proceeds to land, and a failed `ORIGIN_MAIN` read is `MRS-DISP-016`; the MARSHL-CAP-276
fixtures pass unchanged; reverting either read to local `main` fails its fixture (mutations); `pixi run --frozen -e
pyforge-marshal pyforge-marshal-test` green
**Widened 2026-09-28 (operator ruling):** `dispatch_land.py`'s ALREADY_LANDED read joins the story (key, status and Deps kept);
the prior text left `dispatch_land.py` untouched.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-227` (FR-227). Restored: `MARSHL-REQ-227` from `archive-v6/epics.md` line 7856 (Story 72.1's `**FR/AD:**` line: `FR-227`).
