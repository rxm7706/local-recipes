---
title: '13.7: A landed workspace that holds Tier-3 files deletes, and keeps the files'
type: bugfix
ticket: 7
created: '2026-10-25'
status: done
baseline_revision: 'fd06415e4d1e1e3446ad6463f9e1149630d3311a'
review_loop_iteration: 2
followup_review_recommended: false
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-scratch-worktrees-become-one-command/tickets/story-workspace-clean-delete-removes-a-gone-or-landed-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-scratch-worktrees-become-one-command/tickets/story-a-workspace-started-from-another-branch-is-lande-plan.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py
  - src/shared/packages/pyforge-steward/tests/unit/test_workspace_clean_delete.py
deferred:
  - summary: >-
      clean --delete drops a landed workspace's pre-push skip journal (.steward/preflight-skips.log) with the
      worktree, where the default clean copies its lines into the .landed.txt note; it needs a ruling on where a
      deleted workspace's skip lines belong (main checkout's journal, the clean output, or nowhere once CI ran).
    evidence: |-
      Found at Story 13.7's review round 1 (pre-existing: fd06415e4d does the same; Story 13.5 ruled --delete leaves
      no note). A landed workspace's skipped pushes were arbitrated by CI on its merged PR, so the lines are audit
      history, not open debt; steward preflight verify-deferred reads the journal of the checkout it runs in.
    location: >-
      src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py
    severity: low
declared_low_risk: false
---

<intent-contract>

## Intent

**Problem:** `steward workspace clean <slug> --delete` skips a landed workspace as `not-merged` while `status` reads it
`merged`. Line numbers are at `fd06415e4d`, in `src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py`.

- Observed 2026-10-25 on `chain-steward-retro-fixes` (Stories 71.14 and 99.8, #2318): tip `b89f2bb1e0` merged as
  `fd06415e4d`, tree clean, `status` printed `clean ahead=0 behind=1 merged`, `clean --delete` printed
  `skipped chain-steward-retro-fixes (not-merged)`.
- `status_of` (`:690`) and `_delete_eligibility`'s first landing check (`:1471`) both ask `_branch_landed`, and both
  answer yes. `_delete_eligibility` then asks STEWRD-CAP-157's proof, `_landed_note_body` (`:1473`), and reports every way it
  fails as `not-merged`.
- The proof refuses a real (not symlinked) git-ignored path under `_bmad-output/` (`:1296`-`:1299`). The worktree held
  `_bmad-output/projects/pyforge-steward/implementation-artifacts/runs/<run-id>/journal.jsonl`, which
  `marshal dispatch_land_finalize` wrote after the merge. A steward workspace has no `implementation-artifacts` backlink
  (`start_workspace` runs only `git worktree add`), so the journal made a real directory in the worktree instead of
  going to the main checkout's shared Tier-3 store.
- Not the cause, measured in a scratch repository: the worktree's `.pixi/envs/` (ignored, not under `_bmad-output/`)
  and its `origin/main` ref.

**Approach:**
- Split the proof's checks out of `_landed_note_body` into one helper that returns either why there is no proof or
  what the proof found: HEAD, the landing ref and its sha, the ignored listing, and the Tier-3 paths (real ignored
  entries under `_bmad-output/`). `_landed_note_body` keeps its answer: no note when any Tier-3 path exists.
- `_delete_eligibility` returns that helper's reason, so each refusal names its cause (`dirty`, a submodule, a
  per-worktree ref, an unreadable HEAD, a failed listing; `not-merged` only for a HEAD or branch on no landing ref).
  When the only thing in the way is Tier-3 files, it checks that each file (every non-directory entry under each
  Tier-3 path; an empty directory holds nothing and goes with the worktree) can move to the same relative path in the
  main checkout: the main checkout is the first worktree `git worktree list --porcelain` names, when it is not bare and
  holds `scripts/bmad-loop-worktree` (the file `repo_root()` looks for), and is not the worktree itself; git lists the
  worktree and not as locked (its removal would fail after the move); every directory can be read; no file exists
  there at that path (`lexists`); and the destination does not resolve inside the worktree. Any failure is a skip
  reason naming the file, its non-UTF-8 bytes shown escaped.
- *(Review rounds 1 and 2.)* A git-ignored listing that warns about a path under `_bmad-output/` is no proof, and the
  reason quotes the warning: git leaves a directory it cannot open out of the listing with only a warning and exit 0,
  so Tier-3 work in it would go with the worktree (pre-existing at `fd06415e4d`, for the note and `--delete` alike). A
  warning about any other path changes nothing: that content is ignored and goes with the worktree, as at the
  baseline. Each Tier-3 file's directory must be writable, a FIFO or socket (no data) goes with the worktree, and a
  source that cannot be removed after its copy or link is made has that copy removed, so no file is ever in both
  places.
- `_execute_delete` re-reads the Tier-3 files, re-checks the same conditions, moves each file (its directories created
  as needed) by a call that itself fails on an existing path: a hard link, a new symlink, or, where no hard link can
  be made, a copy into an exclusively created file (a special file is never copied); then it removes the worktree and
  the branch as before. A move that fails part-way leaves the moved files in the main checkout and the rest in the
  worktree, which is kept; a second run finishes the move. The deleted row gains `tier3_moved_to` (the main
  checkout) and the count of files moved; `format_clean` prints them.
- A fix under STEWRD-CAP-107 and STEWRD-CAP-157: no CAP, no amendment, no flag. STEWRD-CAP-157's proof for the `.landed.txt` note, the default
  `clean`, `--merged-only`, `status`, `ls`, `start_workspace` and marshal's landing step do not change.

Ledger key: `13-7-a-landed-workspace-that-holds-tier-3-files-deletes-and-keeps-the-files`. Type / Effort / Deps:
fix / S / S-13.6.

## Acceptance Criteria

- **AC1 — The landed workspace deletes, and the file is kept.** A scratch repository with a bare origin, a workspace
  off `origin/main` with one commit merged into `main` and pushed, and an ignored
  `_bmad-output/projects/demo/implementation-artifacts/runs/r1/journal.jsonl` in its worktree: `status` reads it
  merged; `clean <slug> --delete` reports it deleted with `tier3_moved_to` the main checkout and one file moved; the
  journal is at the same path in the main checkout with the same bytes; the worktree, the branch and the record are
  gone; no tarball, note or tag is written. The test fails at `fd06415e4d`.
- **AC2 — Nothing is overwritten.** The same workspace when the main checkout already has a file at that path: the
  workspace is skipped with a reason naming the path, the main checkout's file is unchanged, and the worktree, its
  file, the branch and the record stay.
- **AC3 — No main checkout, no move.** When the main checkout cannot be found (a bare repository, or a
  `--separate-git-dir` one), or the worktree is locked, the workspace is skipped with a reason naming the Tier-3 path,
  and nothing moves.
- **AC4 — Each refusal says why.** A landed workspace with a per-worktree ref is skipped with a reason that names
  per-worktree refs, not `not-merged`; the 13.5 cases keep their reasons (`not-merged` for a commit not on its source,
  `dirty`, `branch <b> not on <source>`).
- **AC5 — Nothing else moves.** The `.landed.txt` note is still refused for a worktree with Tier-3 files (the default
  `clean` archives it as before); the 13.1-13.6, 68.1, 69.1, 70.1 and 85.5 workspace tests pass;
  `pixi run --frozen -e pyforge-steward pyforge-steward-test` passes.

## Boundaries & Constraints

**Never:** overwrite or merge into a file that exists in the main checkout; delete a Tier-3 file; move anything for the
default `clean` or `--merged-only`; change `start_workspace`, marshal's landing step or STEWRD-CAP-157's note proof (except
the listing-warning rule above, which only refuses); add a flag.

</intent-contract>

## Binding

- Parent capabilities: `spec-pyforge-steward` STEWRD-CAP-107 and STEWRD-CAP-157. No CAP is minted or amended.
- Dream: `docs/dreams/pyforge-steward.md` § *Realization log*, 2026-10-25 (a landed workspace that holds a run journal
  never deletes).
- Epic 13 (done; reopened by this story under doctor Story 41.5's rule). Ledger key above. Deps: S-13.6.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` — expected: pass (the station's `verify_commands`).
- `pixi run --frozen -e pyforge-steward pytest src/shared/packages/pyforge-steward/tests/unit/test_workspace_delete_tier3.py`
  — expected: pass; at `fd06415e4d`'s `workspace.py`, AC1 and AC4 fail.
- `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight` — expected: exit 0, read from a file (with
  `TMPDIR` on the repository's filesystem).

## Spec Change Log

- 2026-10-25: drafted from the Dream entry of 2026-10-25, found while cleaning up #2318's landing workspace.
- 2026-10-25: review round 1 (an independent reviewer over `126b922582` against this spec; PASS, no must-fix). The
  note text was byte-identical to `fd06415e4d` over 16 worktree states and the 13.5 reasons unchanged. Fixed: the
  no-overwrite rule held only on the hard-link path (a symlink and a cross-filesystem copy now fail on an existing
  path); a locked or unlisted worktree moved its files and then failed to be removed (refused before any move);
  the main checkout was guessed from the common directory's name (now the first listed worktree, not bare, holding
  `scripts/bmad-loop-worktree`); a non-UTF-8 name in a reason crashed the text report (shown escaped); an unreadable
  Tier-3 directory was an error row (a refusal), and, found while fixing it, git's ignored listing omits a directory it
  cannot open with exit 0, so a listing with a warning is now no proof (pre-existing). Accepted: a part-way move leaves
  the workspace kept and a rerun finishes it; an empty Tier-3 directory goes with the worktree. Deferred: the dropped
  skip journal (frontmatter `deferred:`, pre-existing). Tests: `test_workspace_delete_tier3.py` (14), each fix pinned
  and caught by a mutation.
- 2026-10-25: review round 2 (an independent verifier over `5fe1938dd6`; PASS, no must-fix; 20 of 21 probes of the
  round-1 fixes held, the note text byte-identical over 16 ordinary states). Fixed: a Tier-3 directory that cannot
  be written left a hard-linked file in both places and every rerun refused (the directory must be writable, and a
  source that cannot be removed has its copy removed); the listing-warning rule refused a warning outside
  `_bmad-output/`, such as an unreadable `.pixi/envs` entry, where the baseline deleted (now only a warning naming
  `_bmad-output/` refuses, quoted in the reason); the `_landed_note_text` docstring names the warning rule; a FIFO or
  socket is not moved. Tests: `test_workspace_delete_tier3.py` (18); each round-2 fix caught by a mutation.
- 2026-10-25: promoted to `done` in the landing PR after its review round 2 fixes, with its ledger key (a worktree-local
  feed and `sprint-ledger-sync`), so the merged story never sits at `backlog` on `main`.

## Criteria from v6 epics.md (Story 13.7)

As the operator cleaning up a workspace after its PR merged and `dispatch_land_finalize` ran,
I want `steward workspace clean --delete` to drop a workspace `status` reads as merged when only Tier-3 files stand in the way, keeping those files in the main checkout's shared store, and to name the real reason whenever it refuses,
So that a landed workspace is removed by the tool, never by hand, and a refusal never says `not-merged` about a merged branch.

**Type:** fix • **Effort:** S • **Deps:** S-13.6 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-107, STEWRD-CAP-157 (no CAP, no amendment); spec-pyforge-steward STEWRD-CAP-106, STEWRD-CAP-108, STEWRD-CAP-155 and STEWRD-CAP-158 unchanged • reopens Epic 13 (doctor Story 41.5) • Dream 2026-10-25 (a landed workspace that holds a run journal never deletes)
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/workspace.py` (`_landed_note_body` `:1257`-`:1325`, `_delete_eligibility` `:1446`-`:1475`, `_execute_delete` `:1478`-`:1496`, the deleted row in `clean_workspaces` and `format_clean`), `src/shared/packages/pyforge-steward/tests/unit/test_workspace_delete_tier3.py` (new)
**Spec:** `planning-artifacts/specs/spec-13-7-a-landed-workspace-that-holds-tier-3-files-deletes-and-keeps-the-files.md`
**Given** `fd06415e4d`, where `_delete_eligibility` reports every failure of STEWRD-CAP-157's proof as `not-merged`, and the proof refuses a worktree holding a real git-ignored path under `_bmad-output/`, such as the run journal `dispatch_land_finalize` writes into a steward workspace (no `implementation-artifacts` backlink)
**When** `steward workspace clean <slug> --delete` runs over a clean, landed workspace whose worktree holds `_bmad-output/projects/<p>/implementation-artifacts/runs/<id>/journal.jsonl`
**Then** the file is moved to the same path in the main checkout (the first worktree `git worktree list` names, when it is a checkout), unchanged, and the worktree, branch and record are deleted with no tarball, note or tag; the deleted row names the main checkout the files went to; when any such file already exists in the main checkout, there is no main checkout, or the worktree is locked, nothing moves, the workspace is skipped with a reason that names the file, and its worktree, branch and record stay
**And** a submodule, a per-worktree ref, an unreadable HEAD or a failed ignored listing is skipped with its own reason, and `not-merged` stays for a HEAD or branch on no landing ref; the `.landed.txt` proof, the default `clean`, `--merged-only`, `status` and `ls` are unchanged; the new tests fail on `fd06415e4d`; the 13.1-13.6, 68.1, 69.1, 70.1 and 85.5 workspace tests pass; `pixi run --frozen -e pyforge-steward pyforge-steward-test` green
**Status:** done
