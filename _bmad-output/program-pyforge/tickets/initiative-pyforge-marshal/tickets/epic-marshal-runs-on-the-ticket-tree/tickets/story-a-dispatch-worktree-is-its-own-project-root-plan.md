---
title: '139.10: a dispatch worktree is its own project root'
type: chore
ticket: 10
created: '2026-12-12'
status: done
story: 139-10-a-dispatch-worktree-is-its-own-project-root
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadbuild.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/tests/unit/", "src/shared/packages/pyforge-marshal/tests/integration/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-one-resolver-and-one-reader-for-the-planning-sto.md
  - _bmad/method/scripts/tickets.py
  - _bmad/scripts/config_utils.py
  - .claude/docs/bmad-v7-knowledge-base.md
  - docs/dreams/pyforge-marshal.md
warnings: []
deferred:
  - "Story 139.2: its launch precondition (find in place of a tracked story spec) passes the worktree as the project root it hands pyforge.core.ticket_tree; this Story's dispatch path makes no script call into a worktree."
  - summary: >-
      A dispatching checkout that holds no `_bmad/` at its own root, but whose parent directory or whose
      `bmad.workspace` setting supplies one, is not refused: the refusal is only for a file that the checkout holds and
      the worktree lacks. `MRS-PREFLIGHT-017` warns about the setting.
    evidence: |-
      2026-12-12, the separate review of Story 139.10 and the lead session's decision 3 on it. The narrower form is
      `missing_project_root_files` at line 720 of `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py`. The unconditional form would refuse every
      dispatch test that builds a fixture worktree with no `_bmad/`: 153 of 2,240 dispatch, drain and spin unit tests
      fail under it. No owner Story is named.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py:720
    severity: low
  - summary: >-
      The warning for `core.standalone = false` says that v7 then ignores any outer workspace for the checkout, but v7
      honours only `true`, so the text is wrong for `false`.
    evidence: |-
      2026-12-12, the separate review of Story 139.10. `project_root_setting_findings` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py` takes
      any `core.standalone` key at line 786 and words its message for every value. The review names no owner Story.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py:786
    severity: low
  - summary: >-
      `git_config_value` does not read a setting written on the header line of a section, such as
      `[bmad] workspace = z`.
    evidence: |-
      2026-12-12, the separate review of Story 139.10. The section header is parsed at line 754 of
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py` and the rest of that line is not read as a key. The review names no owner Story.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py:754
    severity: low
---

<intent-contract>

## Intent

**Problem:** v7 finds `_bmad/` by walking up from the working directory, and in a linked worktree that has none it
falls back to the main checkout's (`find_project_root` in `_bmad/method/scripts/tickets.py`, and
`config_utils.find_project_root`). A dispatch worktree is a linked worktree cut from `origin/main` and nested under the
main checkout (`.worktrees/dispatch-<slug>-<key>`), so a worktree that lacks `_bmad/` reads, and its session writes,
the main checkout's ticket tree: the build is then no longer isolated.

**Approach:** the launch checks the worktree for the three files v7 needs to treat it as its own project root and
refuses, with a new registered code, before the run is minted and before any session; the prompt names the worktree's
initiative folder by its physical path; `marshal preflight` reports a checkout whose settings move where `_bmad/`
resolves. Tests first, red.

Ledger key: `139-10-a-dispatch-worktree-is-its-own-project-root`. Type / Effort / Deps: chore / M / S-139.1 (built,
under review, on this lane's provisional base `b04c01cc82`), steward:S-164.2 (done in wave 1: `_bmad/` is tracked,
480 files, `_bmad/render/` ignored). Flag: none (a chore).

### Readings this Story makes

1. **The three files.** `_bmad/config.toml`, `_bmad/scripts/render_skill.py` and the tickets script
   (`pyforge.core.planning_store.tickets_script`, so no copy of its relative path). The launch refuses a worktree
   that lacks one of them the dispatching checkout holds, with `MRS-DISP-069` (ERROR), right after the worktree is
   provisioned or reused and before the worktree is seeded, the run is minted or any session starts. A checkout that
   holds none of them is no v7 checkout and has no `_bmad/` a worktree could fall back to; its dispatch is unchanged
   (the shape of every dispatch test that builds a bare fixture). *For the lead*, below.
2. **Marshal's own calls.** Every call marshal makes to the tree's script goes through `pyforge.core.ticket_tree`,
   which passes `--project-root` on each call (Story 139.1); the dispatch path makes no such call into a worktree
   today (Story 139.2 adds `find` as the launch precondition, with the worktree as the root it passes). No code
   change here beyond the test that pins it.
3. **The prompt.** `bmad-build-auto`'s prompt gains the line `Initiative (physical path): <worktree>/...` from
   `planning_store.initiative_dir(worktree, slug)`; every absolute path the prompt names is inside the worktree. The
   worktree is nested under the main checkout's folder, so "no path under the main checkout" reads as: no path into
   the main checkout outside the worktree.
4. **Personal files.** Marshal copies no gitignored personal file into a dispatch worktree (`_bmad/custom/*.user.toml`,
   `config.user.toml`); the integration test pins it with such a file in the main checkout.
5. **Preflight.** `marshal preflight` reports, with `MRS-PREFLIGHT-017` (WARN), each of `core.standalone` set in one
   of the checkout's three config layers (`_bmad/config.toml`, `_bmad/custom/config.toml`,
   `_bmad/custom/config.user.toml`) and `bmad.workspace` set in the common git config, naming the file and the value.
   The reader is `core/dispatch.py`'s, through `FsPort`; `cli/init.py` gains one import and one call.
6. **The run folder.** It is already `execution_dir(<dispatching checkout>, slug)/dispatch-runs/<run>`
   (`core/dispatch.py::dispatch_runs_dir` builds the same path); no write target moves, so AD-11 does not move. The
   fresh-clone case pins it.
7. **`contract.md` and `verdict.py`.** A registered code needs its lattice member in `core/verdict.py`
   (`classify` raises for a registered code without one), a file the Surface does not name; it gains two lines.
   `contract.md` lies under `_bmad-output/`, which this lane may not commit; its two rows are in *Result*.

### Living CAP citations

- spec-pyforge-marshal:MARSHL-CAP-311 (minted 2026-12-06): the dispatch worktree is its own project root.
- spec-pyforge-marshal:MARSHL-CAP-159 and MARSHL-CAP-273 (realized): the station suite and the worktree's own scope; no AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red; read every verdict from its exit code.
- Reach the store only through `pyforge.core.planning_store`.

**Never:**
- Never commit under `_bmad-output/` except this plan; never edit a `tickets.toml`, `SPEC.md`, memlog, ledger or Dream.
- Never run `marshal factory spin`, `dispatch`, `drain`, `attach` or `resume` for real; never start a session.
- In `cli/init.py`, change only `run_preflight`'s hunk; touch none of the other marshal lane's files.

## Acceptance Criteria

**Given** v7 finds `_bmad/` by walking up and a linked worktree with none falls back to the main checkout's; `_bmad/`
is tracked; a dispatch worktree is a linked worktree cut from `origin/main`
**When** the launch refuses a worktree that lacks one of the three files; marshal's own calls pass `--project-root`;
the prompt names the worktree's initiative folder by physical path; no gitignored personal file is copied; `marshal
preflight` reports `core.standalone` and `bmad.workspace`
**Then** an integration test on a fixture repository with a linked worktree: with the three files present dispatch
proceeds to its launch; with `_bmad/` removed from the worktree the launch refuses with `MRS-DISP-069` before any
session starts; after a fixture run that ends `built`, `git status --porcelain` in the main checkout is empty
**And** a unit test holds that the prompt names no path under the main checkout; the fresh-clone case proceeds to its
launch with its run folder under `execution_dir` of the dispatching checkout; `contract.md`'s rows (handed back);
both marshal suites hold no failing id the start lacked, and `lint-types` exits 0

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-311; FR-261; MARSHL-CAP-159 and MARSHL-CAP-273 realized.
- Dream: `docs/dreams/pyforge-marshal.md`, "Marshal runs on the ticket tree" (2026-12-06); operator ruling
  2026-12-07 (ae), 'Stays, add fresh-machine Story (Recommended)'.
- Epic: Epic 139, wave 2; lane `v7-w2-marshal-b`, after Story 139.4.

## Verification

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-marshal pytest src/shared/packages/pyforge-marshal/tests/integration/test_dispatch_worktree_project_root.py src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_project_root.py -q`
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` and `pyforge-marshal-live-test`: no failing id the start commit lacked.
- `pixi run --frozen -e pyforge-guild lint-types`

</intent-contract>

## Result

**Built** (commits `4d46bb581f`, `740429a1f6`, `5acfa9f0f3`; the plan `a43bbeb23e`):

- `core/dispatch.py`: `project_root_files`, `missing_project_root_files`, `project_root_refusal` (`MRS-DISP-069`),
  `git_config_value` and `project_root_setting_findings` (`MRS-PREFLIGHT-017`).
- `cli/dispatch.py`: `dispatch_once` refuses, right after the worktree is provisioned or reused and before it is
  seeded, the run is minted or any session starts, a worktree that lacks a file of `_bmad/` the dispatching checkout
  holds.
- `adapters/harness_bmadbuild.py`: the prompt's `Initiative (physical path): <worktree>/_bmad-output/...` line
  (`planning_store.initiative_dir` of the worktree; none for a slug that names no station).
- `cli/init.py` (`run_preflight` only: one import, three lines): the checkout's settings are reported.
- `core/findings.py` registers `MRS-DISP-069` and `MRS-PREFLIGHT-017`; `core/verdict.py` classifies them ERROR and
  WARN (outside the Surface: `classify` raises for a registered code without a member); `tests/unit/test_findings.py`
  lists them.
- Tests: `tests/unit/test_dispatch_project_root.py` (12) and `tests/integration/test_dispatch_worktree_project_root.py`
  (5: a bare origin, a main checkout and the linked worktree marshal cuts from `origin/main`, real git, a fake session
  harness): the three files tracked, the launch proceeds and no personal file reaches the worktree; `_bmad/` absent
  from `origin/main`, refused with `MRS-DISP-069` and no run folder minted; `_bmad/` removed from an existing
  worktree, its next launch refused; a run that ends `built` leaves the main checkout's `git status --porcelain`
  empty; a fresh clone with no Tier-3 folder and no personal file launches and mints its run folder under its own
  `execution_dir`. `tests/integration/README.md` names the file.
- Outside the Surface: `740429a1f6` moves 62 line anchors of the pyforge-marshal skill, as `c9a27d7015` did for
  Story 139.4.

**Red first** (logs in the lane's scratch, `logs/`): `red-139-10-unit.log`, 8 failed (the codes, the four
`missing_project_root_files` cases, the prompt's initiative line, the two preflight reports) and 4 passed, which pin
what already holds (no absolute path outside the worktree in the prompt, no initiative line for a slug that is no
station, the script's `--project-root`, a silent preflight); `red-139-10-integration-2.log`, the integration file on
the plan commit's source: the two refusal cases fail (the old code launches), the three launch cases pass (they pin
behaviour the Story keeps).

**Bar:** start: the run on `c9a27d7015` (`352cff2852` and `a43bbeb23e` after it change only plan files): package
half 12 failing ids, live half 117. Final `5acfa9f0f3`: package 12, live 117; new none, repaired none. 12 package ids
(`test_dispatch_project_root`) and 5 package ids (`test_dispatch_worktree_project_root`) added, all passing; none
removed. The store guard exit 0; `lint-types` exit 0;
`lint-imports` on the package: 5 contracts kept, 0 broken (the three `test_lint_imports_*` ids fail in both runs only
because this lane runs pytest without the env's `bin/` on `PATH`).

**For the lead:**

1. Reading 1 narrows the Story's text: the launch refuses a worktree that lacks one of the three files *the
   dispatching checkout holds*. Should it refuse unconditionally? Recommendation: no; a checkout with no `_bmad/` has
   nothing to fall back to, and the unconditional form refuses every dispatch test that builds a bare fixture
   worktree without adding isolation. If accepted, MARSHL-CAP-311's intent sentence (below) moves with it.
2. `core/verdict.py` gains two lines outside the Surface (a registered code needs its lattice member). Accept?
   Recommendation: yes.
3. `contract.md` (`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md`,
   `### MRS-* finding codes` table): after the row of `MRS-DISP-068` (line 393) add the row code `MRS-DISP-069`,
   verdict `error`; after the row of `MRS-PREFLIGHT-016` (line 502) add the row code `MRS-PREFLIGHT-017`, verdict
   `warn`, each in the table's form.
4. The skill-anchor commit `740429a1f6` moves anchors in `cli/init.py` too, a file the other marshal lane changes;
   the anchors need one more move after the two lanes merge.


### Reviews and `done`, 2026-12-12 (the lead session)

**One review round.** The separate review of the lane `v7-w2-marshal-b` (head `9adcd130a1`) passed Stories 139.4 and
139.10 with no send-back.

**What the review measured (the reviewer's figures).** Package suite A: exit 1, 14143 tests, 7 failed, all
`test_dispatch_cfe_commit` and all in the base's list. Package suite B: exit 0, 32 passed, 4 skipped. The live tree:
exit 1 with 117 ids (86 failed and 31 errors), the same set as the base, no new id. `ruff`, `ruff format` and `mypy` on
pyforge-marshal: exit 0. The store guard: exit 0. Mutations of Story 139.10: 20 of 20 killed.

**The lead session's decisions on this Story**, made under the operator's standing word of 2026-12-11, 'Pre-approve,
keep final gate (Recommended)' (they are not the operator's words):
- The refusal stands in the narrower form of reading 1: for a file the dispatching checkout holds and the worktree
  lacks. In the unconditional form 153 of 2,240 dispatch, drain and spin unit tests fail, since their fixture
  worktrees have no `_bmad/`. The gap that follows is the first deferral added to this plan. MARSHL-CAP-311 gains the
  builder's sentence.
- The two lines of `core/verdict.py` are required, since `classify` raises for a registered code with no table member.
- The commits that move the pyforge-marshal skill's line anchors are accepted (171 anchors resolve); the anchors need
  one rebuild after both marshal lanes have landed.
- The lead session applies the contract rows `MRS-DISP-069` (`error`, after the row of `MRS-DISP-068`) and
  `MRS-PREFLIGHT-017` (`warn`, after the row of `MRS-PREFLIGHT-016`); the bookkeeping that closed this Story made them,
  each after the line it quotes.

**Commits on the wave's branch.** First `f80acbc699` (the plan), then `1b73290086` (the refusal and its tests),
`efaa455874` (the skill's line anchors) and `9f87a72737` (the removed-`_bmad/` test); last `bbbbd369ed` (the plan in
review).

**What stays open.** Four deferrals in the front matter: the plan's own, Story 139.2's, and three added by the
review, all low (the gap of a checkout with no `_bmad/` of its own, the warning text for `core.standalone = false`, and
`git_config_value` not reading a header-line setting). There is no operator-run proof.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-b` from the Story's text in the archived `epics.md`, released by
  ruling (cb), built after Story 139.4 in one session under ruling (ce). `draft`, then `ready-for-dev`, then
  `in-progress` as the tests were written red.
- 2026-12-12: built (`4d46bb581f`, `740429a1f6`, `5acfa9f0f3`); `in-review` for the separate review.
- 2026-12-12: the separate review passed (one review round, no send-back); three deferrals added from the review and the lead session's decision 3; closed `done` by the lead session's bookkeeping.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-261` (FR-261). Restored: `MARSHL-REQ-261` from `archive-v6/epics.md` line 12946 (Story 139.10's `**FR/AD:**` line: `FR-261`).
