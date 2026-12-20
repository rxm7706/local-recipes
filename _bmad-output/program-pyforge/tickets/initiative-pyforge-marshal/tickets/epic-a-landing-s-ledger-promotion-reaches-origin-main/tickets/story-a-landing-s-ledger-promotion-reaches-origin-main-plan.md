---
title: '68.1: A landing''s ledger promotion reaches origin/main, and a failed one is never silent'
type: bugfix
ticket: 1
created: '2026-09-28'
status: done
baseline_revision: '0c8c07e6fc667f8442ab7c142a6a62bde074b228'
review_loop_iteration: 0
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - scripts/pre_push_preflight.sh
warnings: []
deferred:
  - summary: >-
      The landing heal's local-main-advance push runs the full pre-push preflight under the same 120 s git timeout.
    evidence: |-
      Unverified (needs a landing that reaches the local-main-advance fallback). dispatch_land_heal.py pushes the base
      branch with `vcs.push(git_repo_root, base)`, which carries no preflight opt-out; a push killed at 120 s returns
      False and the landing refuses with MRS-DISP-020. Not caused by Story 68.1, and its Never list forbids the opt-out
      for any push but the ledger, intake and blocked-twin publishes.
    location: >-
      src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_heal.py:209
    severity: medium (unverified)
  - summary: >-
      A ledger publish rejected because origin/main moved between its fetch and its push is not retried.
    evidence: |-
      Verified in the code: commit_paths_onto_remote_tip fetches once, commits, pushes once, and raises VcsCommandError
      on a non-fast-forward rejection. Story 68.1 makes that failure loud (MRS-LAND-011, then MRS-DISP-051 and a REFUSED
      landing), so two stations finalizing within seconds of each other can refuse a landing whose only owed step is a
      re-run. The single-shot publish predates this story and the intent names no retry, so a bounded re-fetch and
      rebuild needs an operator decision.
    location: >-
      src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py:1340
    severity: medium
---

<intent-contract>

## Intent

**Problem:** Marshal 64.1 landed on 2026-09-28 (PR #1647, merge `b4d55afeea`), but its tracked ledger still read `64-1 … backlog` on `origin/main`, and every report said `landed`. Four things combined:
- **The push dies.** The promotion publish, `VcsPort.commit_paths_onto_remote_tip`, pushes `<sha>:refs/heads/main` with a 120 s git timeout. That push runs the repository's `pre-push` hook (`scripts/pre_push_preflight.sh`, `spec-pyforge-steward:STEWRD-CAP-154`), which skips only branch deletes, `dispatch/*` refs and the journaled `PYFORGE_PREFLIGHT_SKIP=1` opt-out. For anything else it runs the full `pr-preflight`, in the primary checkout, never on the pushed commit, and git is killed at 120 s. 64.1's finalize ran three times with the same result.
- **The promotion hides it.** `_promote_sprint_ledger` reports a failed publish as `MRS-LAND-011` WARN by design and leaves its INTENT without an OUTCOME.
- **Finalize hides it.** Finalize exits 1 only for an ERROR finding, and its `dispatch-land-finalize-resync` observation carries no findings.
- **`dispatch land` hides it.** It runs finalize with `process.run` and never reads the exit code; `PosixProcess.run` does not raise on a non-zero exit.

Measured over this checkout's journals: since the hook landed on 2026-09-20, 0 of 9 promotion intents reached `origin/main`; before it, 74 of 74 did.

**Approach:**
- **The opt-out, proof-carrying.** `commit_paths_onto_remote_tip` gains a keyword-only `preflight_skip_reason: str | None = None`. When a caller passes one, the adapter checks the commit it built before pushing: `git diff --name-only <tip> <new>` must name no path outside the written set, and every written path must lie under `_bmad-output/projects/<slug>/planning-artifacts/`. Anything else is a `VcsCommandError` before any push. When the check passes, it sets `PYFORGE_PREFLIGHT_SKIP=1` and a `PYFORGE_PREFLIGHT_SKIP_REASON` naming the new sha, the paths and the caller's reason, for that one `git push`, through the POSIX `env` utility, exactly as `GitVcs.push` does for Story 57.1. Where `env` is absent, the push runs the preflight. With no reason, the push is unchanged.
- **Every caller names its story.** `_promote_sprint_ledger` passes the promoted keys, finalize's intake publish passes the story key, and the supervisor's `_promote_blocked_twin` passes its story key.
- **Never silent.**
  - `_promote_sprint_ledger` writes its OUTCOME `ok: false` with the error when the publish fails (AD-6).
  - Finalize carries every finding it collected, all severities, in its resync observation.
  - After the promotion step, finalize reads `origin/main`'s tracked `sprint-status-ledger.yaml` (the ref the promotion writes). When the landed key is absent, reads another status, or cannot be read, it adds `MRS-DISP-051` (ERROR, "the landed story's ledger key does not read done on origin/main"), which makes it exit 1 through its existing rule.
  - `dispatch land` keeps finalize's `ProcessResult`. A non-zero exit becomes `MRS-DISP-020` (ERROR, naming the exit code and finalize's stderr) and `DispatchLandingVerdict.REFUSED` with the PR facts, the branch a finalize launch failure already takes. Story 56.1 already renders that in `marshal status` and in `fleet-picture`'s ATTENTION as "is on main but its ledger key is not done: finish the promote + ledger".
  - A failed blocked-twin publish is journaled by the supervisor as a WARN instead of returned silently.

Ledger key: `68-1-a-landing-s-ledger-promotion-reaches-origin-main-and-a-failed-one-is-never-silent`.
Ledger status (do not edit the ledger): `backlog`.
Type / Effort / Deps: fix / M / —.

### Living CAP citations

- `spec-pyforge-marshal` MARSHL-CAP-277 (FR-223).
- Kinship: `spec-pyforge-marshal` MARSHL-CAP-267 (Story 57.1, the opt-out precedent); `spec-pyforge-steward:STEWRD-CAP-154` / `spec-pyforge-steward:STEWRD-CAP-156` (the hook and its skip journal, unchanged); `spec-pyforge-steward:STEWRD-CAP-159` (a faster preflight, which would still judge the primary checkout, not the pushed commit).

## Acceptance Criteria

- Given a real repository with a bare remote and a `pre-push` hook that sleeps past the push timeout unless `PYFORGE_PREFLIGHT_SKIP=1` (and then appends `PYFORGE_PREFLIGHT_SKIP_REASON` to a log) When `GitVcs.commit_paths_onto_remote_tip` publishes a ledger-only write with `preflight_skip_reason` set Then the push completes, the remote's `main` holds the commit, and the logged reason names the new sha, the ledger path and the caller's story
- Given the same fixture When the built commit also names a path outside the written set, or a written path outside `_bmad-output/projects/<slug>/planning-artifacts/` Then `VcsCommandError` is raised and the remote's `main` is unchanged (no push attempted)
- Given a publish with no `preflight_skip_reason` When it pushes Then the hook runs as today (no opt-out variables reach it)
- Given `commit_paths_onto_remote_tip` raising `VcsCommandError("git command timed out after 120.0s: …")` When `_promote_sprint_ledger` runs Then it journals the INTENT and an OUTCOME `ok: false` naming the error, appends `MRS-LAND-011`, and returns `()`
- Given that failure inside finalize for story 64.1, with `origin/main`'s ledger reading `64-1 … backlog` When `finalize_dispatch_land` runs Then its resync observation carries `MRS-LAND-011` and `MRS-DISP-051`, and it returns 1
- Given `origin/main`'s ledger unreadable after the promotion When finalize runs Then `MRS-DISP-051` names the read failure and finalize returns 1
- Given finalize exiting 1 When `execute_dispatch_land` runs Then it returns `DispatchLandingVerdict.REFUSED` with `pr_number` and `marshal_native`, and the envelope carries `MRS-DISP-020` naming the exit code and finalize's stderr
- Given that refused landing journaled for a story on `main` whose tracked ledger reads `backlog` When `fleet-picture` renders the row Then ATTENTION names the story's owed promote + ledger
- Given a promotion that reaches `origin/main` When finalize and `dispatch land` run Then finalize returns 0 and the landing is `landed` and clean, as before
- Given the exit-code read removed from `execute_dispatch_land` When the 64.1 replay runs Then it lands `landed` and the test fails (mutation)
- Given a blocked-twin publish that raises `VcsCommandError` When the supervisor promotes the twin Then a WARN naming the story and the error is journaled
- Given `MRS-DISP-051` When `test_findings.py` runs Then it is registered at the ERROR tier

## Boundaries & Constraints

**Always:** Implement only the Surface named in `epics.md` Story 68.1. Check the built commit's paths in the adapter before setting the opt-out, every time. Name the story in every reason. Read "reached `done`" from `origin/main`'s ledger, never from `_promote_sprint_ledger`'s return value alone.

**Never:**
- Do not change `scripts/pre_push_preflight.sh`, `.pre-commit-config.yaml` or `pr-preflight`; the hook is steward's.
- Do not set the opt-out for any push but these publishes, and never process-wide (no `os.environ` write).
- Do not raise the push timeout to outlast the preflight.
- Do not rewrite, revert or re-merge a landed PR because its bookkeeping failed.
- Do not change `pyforge-core`'s process primitive here. A git process killed on timeout leaving its hook's children running is `DW-marshal-git-timeout-orphans-hook-children-2026-09-28` (spec-pyforge-core).
- Do not hand-edit `sprint-status-ledger.yaml` or `SPEC.md`; do not run `scripts/bmad-switch`.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| ledger promotion, hook present | reason set; ledger-only commit | push completes; hook logs the reason | none |
| extra path in the commit | diff names a path not written | refused before push | `VcsCommandError` → `MRS-LAND-011` |
| path outside planning-artifacts | a write to `src/…` with a reason | refused before push | `VcsCommandError` |
| no reason | any caller that passes none | pushes as today, preflight runs | as today |
| no `env` utility | reason set, `env` absent | pushes through the preflight | as today |
| push times out | 64.1's shape | OUTCOME `ok: false`; `MRS-LAND-011` + `MRS-DISP-051`; finalize 1; land REFUSED `MRS-DISP-020` | ATTENTION: finish the promote + ledger |
| key already done on `origin/main` | converged ledger | no promotion; finalize 0 | none |
| `origin/main` unreadable | fetch or read fails | `MRS-DISP-051` naming the failure; finalize 1 | never a clean `landed` |
| blocked-twin publish fails | `VcsCommandError` | WARN journaled | never silent |

</intent-contract>

## Code Map

All paths under `src/shared/packages/pyforge-marshal/` (`src/pyforge/marshal/` for code, `tests/` for tests).

- `src/pyforge/marshal/ports/vcs.py` (`commit_paths_onto_remote_tip`, ~L526) -- port signature and docstring gain keyword-only `preflight_skip_reason`.
- `src/pyforge/marshal/adapters/vcs_git.py` (`GitVcs.commit_paths_onto_remote_tip`, ~L1309; precedent `GitVcs.push` ~L625-647, Story 57.1) -- the check-then-`env` opt-out. Reuse `shutil.which("env")`, `_GIT_FETCH_TIMEOUT_S` (unchanged), `VcsCommandError`. `commit_paths` (~L804) commits only the named paths.
- `src/pyforge/marshal/cli/land.py` (`_promote_sprint_ledger`, ~L1320-1539) -- INTENT at ~L1485, publish at ~L1497, `except VcsCommandError` at ~L1504 returns `()` with no OUTCOME today. `_parse_sprint_ledger_statuses` (~L1247) and `_LEDGER_DONE_STATUS` are reused by finalize. Two more callers (`run_land`, ~L613 and ~L1025) inherit the fix.
- `src/pyforge/marshal/dispatch_land_finalize/__main__.py` (`_run_deferred_work_intake` ~L50-150, `finalize_dispatch_land` ~L155-266) -- intake publish names the story; new ledger read after `_promote_sprint_ledger`; the observation payload (~L251) carries every finding; exit rule (~L261) is ERROR-only and stays.
- `src/pyforge/marshal/dispatch_land.py` (`execute_dispatch_land`, finalize `process.run` ~L1045-1079) -- keep the `ProcessResult`; non-zero -> `MRS-DISP-020` + REFUSED, the same return shape the `ProcessError` branch already has.
- `src/pyforge/marshal/dispatch_supervisor/__main__.py` (`_promote_blocked_twin` ~L742-795, one call site ~L1747; journal idiom `_journal_dispatch_blocked` ~L575 and `_append_entry`) -- name the story; journal a WARN OBSERVATION on `VcsCommandError` and return the advanced counter.
- `src/pyforge/marshal/core/findings.py` (MRS-DISP registry ~L1802-1811) and `core/verdict.py` (~L1170-1177) -- register `MRS-DISP-051` ERROR.
- `scripts/pre_push_preflight.sh` -- READ ONLY. Its `journal_skip` writes `$PYFORGE_PREFLIGHT_SKIP_REASON` as the last tab-separated field, so a reason carries no tab or newline.
- Tests: `tests/unit/test_vcs_git.py` (real git; `vcs`, `repo`, `remote` fixtures, ~L1931), `tests/unit/test_land.py` (fake at ~L148), `tests/unit/test_dispatch_land_finalize.py` (`_StubVcs` ~L21, `_FakeIntakeVcs` ~L338), `tests/unit/test_dispatch_landing.py` (`FakeProcess` ~L173, `BrokenProcess`), `tests/unit/test_dispatch_supervisor_blocked_halt.py` (`FakeVcs` ~L74, `_promote_blocked_twin` tests ~L443-600), `tests/unit/test_dispatch_supervisor_main_loop.py` (fake ~L257), `tests/unit/test_findings.py` (~L351), `tests/meta/test_fleet_picture_landing_findings.py`, `tests/meta/test_local_branch_refs_are_full_refnames.py` (`_NOT_A_REF` must classify the new `str` parameter).

## Tasks & Acceptance

**Execution:**
- `src/pyforge/marshal/ports/vcs.py` -- add keyword-only `preflight_skip_reason: str | None = None`; document the proof and the no-`env` fallback -- the port is the contract.
- `src/pyforge/marshal/adapters/vcs_git.py` -- with a reason set: refuse before any write or fetch when a written path is not `_bmad-output/projects/<slug>/planning-artifacts/...` in normalized form; after the commit, refuse when `git diff --name-only -z <tip> <new>` names a path outside the written set; then push through `env PYFORGE_PREFLIGHT_SKIP=1 PYFORGE_PREFLIGHT_SKIP_REASON=<new sha, paths, reason>` when `env` exists. No reason: byte-identical push -- the opt-out is proof-carrying, never blanket.
- `src/pyforge/marshal/cli/land.py` -- pass the promoted keys (wave keys on a feed-only sync) as the reason; on `VcsCommandError` write OUTCOME `ok: false` + `error` before the `MRS-LAND-011` WARN and `return ()` -- AD-6, no INTENT without an OUTCOME.
- `src/pyforge/marshal/dispatch_land_finalize/__main__.py` -- intake publish passes the story; after the promotion, fetch and read `origin/main`'s ledger and add `MRS-DISP-051` (ERROR) when the key is absent, not `done`, or unreadable; the observation carries every finding.
- `src/pyforge/marshal/dispatch_land.py` -- read the finalize exit code; non-zero -> `MRS-DISP-020` (exit code + stderr) and REFUSED with the PR facts.
- `src/pyforge/marshal/dispatch_supervisor/__main__.py` -- `_promote_blocked_twin` passes the story and journals a WARN naming story and error on a failed publish.
- `src/pyforge/marshal/core/findings.py`, `core/verdict.py` -- register `MRS-DISP-051` at ERROR.
- Tests (files under Code Map) -- one test per I/O-matrix row and per Acceptance Criterion above; update each fake `VcsPort` and `_StubVcs` for the new keyword and the two reads finalize now makes.

**Acceptance Criteria:**
- Given the Acceptance Criteria in the intent contract, when `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` runs, then every one has a passing test and the suite is green.

## Spec Change Log

## Review Triage Log

### 2026-09-28 — Review pass
- verdicts: 30 findings — high 0, medium 2, low 21, false 6, maybe-false 1
- findings (Blind Hunter, 13):
  - `[low]` `[patch]` `--no-renames` in `_paths_changed_between` is untested — deleting the flag left every test green, and rename detection would hide a deleted unwritten file behind a written path — fixed: `test_a_rename_pairing_cannot_hide_a_deleted_unwritten_file_behind_a_written_path`, which fails with the flag removed.
  - `[false]` `[reject]` the stray-path proof checks a tree diff, not the pushed range's shape, and `diff.ignoreSubmodules` could hide a gitlink — `commit_paths` runs one `git commit` in a fresh worktree of `old_sha` staging only the named paths, `--is-ancestor` runs before the proof, and no named path can change a gitlink, so neither outcome can occur.
  - `[low]` `[reject]` the opt-out is wider than the callers need (any `planning-artifacts/` file) and "names its story" is only a non-empty check — the intent contract itself fixes the scope as every written path under `_bmad-output/projects/<slug>/planning-artifacts/`, and naming the story is each caller's duty, pinned by the three caller tests.
  - `[low]` `[reject]` a missing `env` silently drops the opt-out — the intent says exactly this ("Where `env` is absent, the push runs the preflight"), the Story 57.1 precedent; a timeout hint would add a branch for no reachable defect.
  - `[low]` `[patch]` `MRS-LAND-011` is reused for the blocked-twin publish while its registry comments name `_promote_sprint_ledger` alone — fixed: the comments in `core/findings.py` and `core/verdict.py` name the second triggering shape (AD-31); no new code is minted, as the intent asks for a WARN and no more.
  - `[low]` `[reject]` "never silent" reaches only the journal, the new kind is a module-local string, the finding is carried twice, and `error` is uncapped — the intent names the supervisor's journal as the surface; the rest is cosmetic with no named harm.
  - `[low]` `[patch]` AD-6 is closed only for `VcsCommandError` — an `OSError` from `mkdtemp` or `write_text` escaped, left the INTENT unpaired and crashed — fixed in the adapter: both steps raise `VcsCommandError ... from exc`, with `test_an_oserror_building_the_publish_worktree_is_a_vcs_command_error`. Grouped with the two Edge Case Hunter rows below.
  - `[false]` `[reject]` a REFUSED-after-merge landing disables the fleet's mid-flight guard — `is_finalize_pending` defines the ~45 s window while finalize runs and is self-limiting by its own docstring; after a failed finalize the durable owed state is what Story 56.1's ATTENTION reads, and the same REFUSED branch has existed for a finalize `ProcessError` since Story 51.2.
  - `[false]` `[reject]` `MRS-DISP-051` has no recovery path — an absent row or ledger says so in its own message, a not-done row is the only one that says "still owed", and re-running finalize retries the publish for that case.
  - `[low]` `[reject]` the reason names raw ledger keys when promoted and the dotted key on a feed-only sync — both forms identify the story the landing carries, and the intent says to pass the promoted keys.
  - `[low]` `[reject]` the fleet-picture test asserts a hand-written finding, not the real chain — the renderer keys on the code, the superseded flag and the ledger status, the same shape as the existing 46.6 tests, and the journaled refusal is an existing branch; a full round trip is a new test fixture, not a correction.
  - `[low]` `[patch]` the real-git tests never clear the operator's `PYFORGE_PREFLIGHT_SKIP` / `PYFORGE_PREFLIGHT_SKIP_REASON` — fixed: a module-wide autouse fixture deletes both (six tests fail without it when both are exported). The 2.5 s margin (a local push is ~50 ms) and the orphaned `sleep 8` are harmless and left.
  - `[maybe-false]` `[defer]` a sibling push, `dispatch_land_heal.py`'s `vcs.push(git_repo_root, base)`, runs the same full preflight under the same 120 s timeout — pre-existing, and the intent forbids the opt-out for any push but these publishes; whether a real heal push times out is unverified (it needs a landing that reaches the local-main-advance fallback). Deferred below. (`marshal land` exiting 0 on a failed ledger publish is the WARN-by-design the intent names, not a finding.)
- findings (Edge Case Hunter, 9):
  - `[medium]` `[defer]` one fetch → commit → push, no retry: a push rejected because `origin/main` moved in between is one WARN, then `MRS-DISP-051` REFUSED for a story that landed — verified in the code; single-shot publish is pre-existing and a retry policy is not in the intent, so it needs an operator decision. Deferred below.
  - `[low]` `[patch]` INTENT left unpaired on `OSError` — fixed with the row above.
  - `[low]` `[reject]` the promotion's local-ledger early return skips publishing when the primary's ledger reads `done` while `origin/main`'s does not — needs a primary ahead of `origin/main`, which `_resync_home_branch` and "never commit on the shared checkout" prevent; the new readback makes that state loud, which is its job.
  - `[low]` `[reject]` a tracked symlink under `planning-artifacts/` would redirect the write — the written paths are fixed ledger and spec paths, not caller-controlled, and the fix is a new guard for a state nothing shows reachable.
  - `[low]` `[reject]` a reason of control characters passes the non-empty check — the reason text always carries the sha and the paths, and every caller builds its reason with a story.
  - `[low]` `[reject]` the twin WARN observation has no reader — same root as the journal-only row above.
  - `[low]` `[reject]` any finalize ERROR now refuses an already-merged PR — the intent says a non-zero finalize exit becomes `MRS-DISP-020` and REFUSED; scan ERRORs already gated finalize's exit and nothing read it.
  - `[low]` `[patch]` claim: the AD-6 comment overclaims for `OSError` — fixed with the AD-6 row above.
  - `[low]` `[reject]` claim: `marshal status` alone does not carry the "promote + ledger owed" hint — the fix is to edit this spec's sentence, which the review may not do; recorded under residual risks.
- findings (Verification Gap, 3):
  - `[medium]` `[patch]` the supervisor loop test never checks journal id uniqueness, so dropping `counter =` at the `_promote_blocked_twin` call site left every test green with a duplicate `(writer_id, counter)` id (verified by mutation) — fixed: the test parses the journal and asserts unique ids and the completion INTENT after the twin observation; dropping the assignment now fails it.
  - `[low]` `[patch]` no test checks the story key finalize hands the intake step — passing `project_slug` kept every test green (verified by mutation) — fixed: a finalize-level fake records `story_key` and the test asserts `"42.5"`.
  - `[low]` `[reject]` the adapter's synthetic hook and the real `scripts/pre_push_preflight.sh` share variable names only by convention — the layer reported no defect, and the intent-alignment layer ran the real script with the same `env` form and saw it journal the reason and pass the push.
- findings (Intent Alignment, 5):
  - `[low]` `[reject]` each link is tested with fakes at the next seam, and no test composes two — the ACs are worded per link; the 64.1 replay runs the real `_promote_sprint_ledger` inside finalize, and `PosixProcess`'s non-raise on a non-zero exit is pinned by pyforge-core's `test_run_reports_a_nonzero_exit_without_raising`.
  - `[false]` `[reject]` the path-shape check runs before any fetch or write, earlier than "before any push" — the intent's "every written path must lie under `planning-artifacts/`" holds earlier still; it is not a divergence.
  - `[false]` `[reject]` `MRS-DISP-051` requires every ledger row normalizing to the key to be `done` — the intent says the landed key reads `done`; a duplicate row that does not is the same failure.
  - `[low]` `[reject]` the supervisor and `cli/dispatch.py` consumers of a merged-but-REFUSED landing are not exercised — the REFUSED-after-merge result already existed for a finalize `ProcessError`.
  - `[false]` `[reject]` `tests/meta/test_local_branch_refs_are_full_refnames.py` is edited outside the epic's Surface list — the meta test requires every `VcsPort` `str` parameter be classified, so the new parameter must be.

## Design Notes

- The reason is a plain string with the full new sha, the sorted written paths and the caller's reason, with no tab or newline (the hook's log is tab-separated).
- The written-path check runs before any file is written: a `../` path would otherwise be written outside the throwaway worktree before the check saw it.
- `MRS-DISP-051` reads `origin/main` with a fresh `vcs.fetch` and the full refname (`ORIGIN_MAIN`), never the short name (Stories 57.1 / 60.1).
- The supervisor's twin WARN reuses `MRS-LAND-011` (a promotion publish that could not land); no code beyond `MRS-DISP-051` is minted.

## Source

Contract authored from the operator's 2026-09-28 direction after marshal 64.1 landed with its ledger unpromoted, and `spec-pyforge-marshal` MARSHL-CAP-277 with its 2026-09-28 (later) direction entry in the Spec's `.memlog.md` (the journals, the file:line evidence and the measured loss), decomposed the same session as Epic 68's mint.

## Binding

Parent Spec capability: `spec-pyforge-marshal` MARSHL-CAP-277 (FR-223).
Ledger key: `68-1-a-landing-s-ledger-promotion-reaches-origin-main-and-a-failed-one-is-never-silent`.
Ledger status at mint: `backlog`.
Deferred-work row filed with this story, closed elsewhere: `DW-marshal-git-timeout-orphans-hook-children-2026-09-28` (spec-pyforge-core).

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).
- `pixi run --frozen -e pyforge-ci pyforge-deps-test` — expected: pass (the station's `verify_commands`; MRS-GATE-010 binding).

**Local run form (this dispatch worktree has no `.pixi/envs`; never delete `.pixi/`, its `config.toml` is tracked):** from the worktree root, run the primary checkout's marshal env against the worktree's sources:
`PYTHONPATH="$PWD/src/shared/packages/pyforge-marshal/src:$PWD/src/shared/packages/pyforge-core/src" /home/rxm7706/UserLocal/Projects/Github/rxm7706/local-recipes/.pixi/envs/pyforge-marshal/bin/python -m pytest src/shared/packages/pyforge-marshal/tests -q -m "not slow" -p no:cacheprovider` -- expected: pass. Read the verdict from the exit code, never through a pipe. Do not `git commit` or push; the run commits.

**Manual checks:**
- After the first landing through this story's code, `origin/main`'s `sprint-status-ledger.yaml` reads that story `done` in a `marshal: promote sprint-status ledger` commit, and `.steward/preflight-skips.log` names that commit's sha and the story.

## Auto Run Result

Status: done
baseline_revision: 0c8c07e6fc667f8442ab7c142a6a62bde074b228

**Summary.** A landing's ledger publish now reaches `origin/main` under the pre-push hook's journaled opt-out, and a failed one is reported at every layer instead of hidden.

- `GitVcs.commit_paths_onto_remote_tip` takes a keyword-only `preflight_skip_reason`. With one, it refuses before any fetch or write unless every written path is a normalized `_bmad-output/projects/<slug>/planning-artifacts/...` path. After building the commit it refuses, before any push, if `git diff --name-only --no-renames -z <tip> <new>` names a path outside the written set. Only then does it push with `PYFORGE_PREFLIGHT_SKIP=1` and a one-line `PYFORGE_PREFLIGHT_SKIP_REASON` (new sha, sorted paths, caller's reason) through `env`, for that one push. Without `env`, or without a reason, the push is unchanged. An OSError building the scratch worktree is a `VcsCommandError`.
- All three callers name their story: `_promote_sprint_ledger` (the promoted keys, or the wave keys on a feed-only sync), finalize's intake publish, and the supervisor's `_promote_blocked_twin`.
- `_promote_sprint_ledger` writes its OUTCOME `ok: false` with the error on a failed publish (and `ok: true` on success).
- Finalize reads `origin/main`'s ledger after the promotion and adds `MRS-DISP-051` (ERROR) when the landed key is absent, not `done`, or unreadable; its resync observation carries every finding of every severity.
- `dispatch land` reads finalize's exit code; a non-zero exit is `MRS-DISP-020` (exit code plus the tail of stderr) and REFUSED with the PR facts.
- The supervisor journals a failed blocked-twin publish as a `MRS-LAND-011` WARN observation (`dispatch-blocked-twin-publish`) and threads the advanced journal counter back.

**Files changed** (all under `src/shared/packages/pyforge-marshal/`):
- `src/pyforge/marshal/ports/vcs.py` -- port signature and contract for `preflight_skip_reason`.
- `src/pyforge/marshal/adapters/vcs_git.py` -- path proofs, the checked opt-out, OSError conversion.
- `src/pyforge/marshal/cli/land.py` -- reason from the promoted keys; OUTCOME `ok: false`.
- `src/pyforge/marshal/dispatch_land_finalize/__main__.py` -- intake reason, `origin/main` readback, findings in the observation.
- `src/pyforge/marshal/dispatch_land.py` -- finalize exit-code read.
- `src/pyforge/marshal/dispatch_supervisor/__main__.py` -- twin reason and WARN journal entry.
- `src/pyforge/marshal/core/findings.py`, `core/verdict.py` -- `MRS-DISP-051` at ERROR; `MRS-LAND-011` comments name the twin shape.
- Tests: `tests/unit/test_vcs_git.py`, `test_land.py`, `test_dispatch_land_finalize.py`, `test_dispatch_landing.py`, `test_dispatch_supervisor_blocked_halt.py`, `test_dispatch_supervisor_main_loop.py`, `test_findings.py`, `tests/meta/test_fleet_picture_landing_findings.py`, `tests/meta/test_local_branch_refs_are_full_refnames.py`.
- Surface reconcile: named on `../../../.memlog.md` and `../../../.memlog.md` (the co-governor) on 2026-09-28; no baseline stamp.

**Review findings.** 30 findings from four layers: 6 patched (verdicts: 1 medium, 5 low), 2 deferred (see frontmatter `deferred`), 22 rejected — each with its recorded reason in the Review Triage Log above.
- Patched: the untested `--no-renames`; the `MRS-LAND-011` registry comments; the OSError-unpaired-INTENT gap (three rows, one fix); the operator's exported opt-out variables leaking into the real-git tests; the journal-id-uniqueness gap at the twin call site (medium); the intake story key at the finalize call site.
- Deferred: the heal push's preflight timeout (medium, unverified); no retry when `origin/main` moves between the publish's fetch and push (medium).

**Follow-up review recommendation:** `false`. This pass patched no high and one medium entry.

**Verification performed** (from the worktree root, against the worktree sources; exit codes read directly):
- `pytest src/shared/packages/pyforge-marshal/tests -m "not slow"` -- 8905 passed, 1 skipped, 12 deselected, exit 0 (the same suite the station's `pyforge-marshal-test` task runs).
- `pytest tests/packaging` in the `pyforge-ci` env (`pyforge-deps-test`) -- 131 passed, 2 skipped, exit 0.
- `ruff check`, `ruff format --check` (395 files) and `mypy -p pyforge.marshal` -- clean.
- `python scripts/spec_surface_reconcile.py` -- exit 0, no drift; `pyforge.doctor.sources spec-surface` reports zero gating and zero drift-presumed findings.
- Mutation: disabling the exit-code read in `dispatch_land.py` fails 4 tests; restored (hash-checked). The implementer's 12 further mutations and this pass's five each failed the tests they should.
- Matrix audit: every I/O row has a covering test that ran and passed -- hook present, extra path, path outside `planning-artifacts/`, no reason, no `env`, push timeout (64.1 replay), key already done, `origin/main` unreadable, blocked-twin publish failure.

**Residual risks.**
- The Manual check is not run: after the first landing through this code, `origin/main`'s ledger must read that story `done` in a `marshal: promote sprint-status ledger` commit, and `.steward/preflight-skips.log` must name that sha and the story. It can only happen on a real landing.
- Finalize now REFUSES a merged landing whenever it cannot prove the key `done` on `origin/main` (a fetch failure, a contended ledger lock, a lost push race, a hand-run land for a key not in the ledger). That is the intent; the two deferred rows record the parts that need an operator decision.
- The spec's sentence that Story 56.1 renders the owed promote + ledger "in `marshal status` and in `fleet-picture`'s ATTENTION" is only true of `fleet-picture`: `marshal status` carries the refusal and the superseded flag but does not read the ledger (AD-5). A review may not edit the spec, so it is recorded here.
- The real `scripts/pre_push_preflight.sh` is exercised only by a scratch-repo check in review, not by a test in this diff; the adapter tests use a synthetic hook with the same variable names.

## Criteria from v6 epics.md (Story 68.1)

As a fleet operator whose stories land while the pre-push gate guards every push to `main`,
I want the landing's ledger promotion to reach `origin/main`, and a promotion that does not to say so where I look,
So that a landed story never reads `backlog` on `main` and respawns on the next drain while every report says `landed`.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-277 (FR-223); AD-5, AD-6, AD-15, AD-29, AD-33 • Story 57.1
(spec-pyforge-marshal MARSHL-CAP-267, the opt-out precedent), Story 56.1 (the ATTENTION rendering), `spec-pyforge-steward:STEWRD-CAP-154` (the hook)
**Surface:**
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/vcs.py`: `commit_paths_onto_remote_tip` gains a keyword-only
  `preflight_skip_reason`.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/vcs_git.py`: before the push, check that the built commit
  names no path outside the written set, all under `_bmad-output/projects/<slug>/planning-artifacts/`; then set
  `PYFORGE_PREFLIGHT_SKIP=1` / `PYFORGE_PREFLIGHT_SKIP_REASON` for that one push through `env`, as `GitVcs.push` does for Story
  57.1.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/land.py`: `_promote_sprint_ledger` passes the promoted keys as the
  reason and writes its OUTCOME `ok: false` with the error on a failed publish.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_finalize/__main__.py`: the intake publish passes the
  story; after the promotion, read `origin/main`'s ledger and add `MRS-DISP-051` when the landed key is not `done`; the resync
  observation carries every finding.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py`: read finalize's exit code; non-zero becomes
  `MRS-DISP-020`, REFUSED with the PR facts.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_supervisor/__main__.py`: `_promote_blocked_twin` passes the
  story and a failed publish is journaled as a WARN.
- `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py` and `core/verdict.py`: `MRS-DISP-051`.
- Tests: `src/shared/packages/pyforge-marshal/tests/unit/test_vcs_git.py`, `tests/unit/test_land.py`,
  `tests/unit/test_dispatch_land_finalize.py`, `tests/unit/test_dispatch_landing.py`,
  `tests/unit/test_dispatch_supervisor_blocked_halt.py`, `tests/unit/test_findings.py`,
  `tests/meta/test_fleet_picture_landing_findings.py`, and each fake `VcsPort` that implements `commit_paths_onto_remote_tip`
  (`test_dispatch_supervisor_main_loop.py`, `test_dispatch_supervisor_blocked_halt.py`, `test_dispatch_land_finalize.py`,
  `test_land.py`).

**Given** marshal 64.1's landing: the promotion publish raises `git command timed out after 120.0s: git -C <root> push origin
<sha>:refs/heads/main`, and `origin/main`'s ledger reads `64-1 … backlog`
**When** finalize and `dispatch land` run
**Then** the promotion journals INTENT then OUTCOME `ok: false`, finalize's resync observation carries `MRS-LAND-011` and
`MRS-DISP-051`, and finalize exits non-zero. `dispatch land` returns REFUSED with `MRS-DISP-020` and the PR number, and
`fleet-picture` puts the story's owed promote + ledger in ATTENTION.
**And** with a real bare remote whose `pre-push` hook sleeps past the timeout unless `PYFORGE_PREFLIGHT_SKIP=1`:
- a promotion publish completes, and the hook records a reason naming the sha, the ledger path and the story;
- a commit naming a path outside the written set, or outside `planning-artifacts/`, is refused before any push;
- a publish with no reason pushes exactly as today.

A promotion that reaches `origin/main` leaves finalize at exit 0 and `dispatch land` `landed` and clean. Removing the exit-code
read makes the replay land `landed` (mutation). `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` green.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-223` (FR-223). Restored: `MARSHL-REQ-223` from `archive-v6/epics.md` line 7651 (Story 68.1's `**FR/AD:**` line: `FR-223`).
