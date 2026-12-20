---
title: '165.12: a fresh clone with an empty Tier 3 passes the gates and can dispatch, land and mark a ticket'
type: chore
ticket: 12
created: '2026-12-16'
status: done
story: 165-12-a-fresh-clone-with-an-empty-tier-3-passes-the-gates-and-can-dispatch-land-and-mark-a-ticket
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/fresh_clone_proof.py", "tests/scripts/test_fresh_clone_proof.py", "docs/foundry/tier3-readers.toml", "docs/how-to/work-from-a-fresh-clone.md", "docs/map.yaml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py
  - src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py
warnings: []
deferred:
  - summary: >-
      A drain's --stories still requires a v6 story spec for a ticket of an initiative that holds a breakdown, so
      `marshal factory drain --plan --stories <ref>` refuses a ticket that `factory dispatch` dispatches.
    evidence: |-
      2026-12-16, steward Story 165.12 build: in the fresh-clone proof the kit-built fixture ticket 167.1 of steward's
      initiative (no `v6_key`) passes the ticket-tree backlog check of `--stories`, then
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` refuses it with MRS-DISP-004 ("no
      tracked spec") from `_preflight_explicit_story_specs` (line 4748), while `dispatch_once` dispatches the same
      reference and the landing marks it `done`. Not a Tier-3 finding; a reader of marshal's lane.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:7088
    severity: medium
  - summary: >-
      factory spin refuses a loop home whose Tier-3 backlink is missing (MRS-SPIN-002); dormant while the homes are
      parked, it is the one reader that fails on an absent Tier-3 path.
    evidence: |-
      2026-12-16, steward Story 165.12 build: `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/spin.py`
      reads the home's Tier-3 backlink and returns MRS-SPIN-002 naming the path when it cannot (line 1855; resume
      near line 2585); `core/status.py` parks the homes (marshal Story 139.7), so spin refuses before the read. The
      proof of `factory spin` in one home that ends the park must create or link the backlink; listed as `repaired`
      in `docs/foundry/tier3-readers.toml`.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/spin.py:1855
    severity: low
  - summary: >-
      The proof's readiness test judges its flags with `all`, and a mutant that reads `any` instead is not killed by a test
    evidence: >-
      2026-12-12, the narrow re-review of the fixes of Story 165.12. `readiness_challenge_on` in
      `scripts/fresh_clone_proof.py` returns `all(flag_on(key) for key in keys)` (line 338); the re-review's mutant that
      replaces `all` with `any` survived. The re-review marked it low and for Story 165.9, which runs the proof again where
      the full gates exit 0.
    location: scripts/fresh_clone_proof.py:338
    severity: low
  - summary: >-
      No unit test holds the dispatch phase's call of the readiness test
    evidence: >-
      2026-12-12, the narrow re-review of the fixes of Story 165.12. The call `if readiness_challenge_on(` in the proof's
      dispatch phase (line 417) can be reverted and no test fails, since no unit test drives the dispatch phase. The
      re-review marked it low and for Story 165.9.
    location: scripts/fresh_clone_proof.py:417
    severity: low
  - summary: >-
      No test drives the handler for a check that times out
    evidence: >-
      2026-12-12, the narrow re-review of the fixes of Story 165.12. The `except subprocess.TimeoutExpired` branch of the
      check runner (line 294) records the check as not run, with the text `timed out after <n>s`, and no test reaches it.
      The re-review marked it low and for Story 165.9.
    location: scripts/fresh_clone_proof.py:294
    severity: low
  - summary: >-
      The cutover duty's test fixture does not clear `BMAD_LOOP_HOME_ROOT`
    evidence: >-
      2026-12-12, the separate review of Story 165.12, which marked it pre-existing. The fixture `duty_repo` pins `HOME` and
      clears `PYFORGE_FLAGS_PATH` and `PYFORGE_ENVIRONMENT` (line 404) and does not clear `BMAD_LOOP_HOME_ROOT`, the
      variable the fresh-clone proof empties for its own children. No owner is named.
    location: src/shared/packages/pyforge-steward/tests/unit/test_cutover.py:404
    severity: low
---

# 165.12: a fresh clone with an empty Tier 3 passes the gates and can dispatch, land and mark a ticket

<intent-contract>

## Intent

**Problem:** Tier 3 (each station's gitignored `implementation-artifacts/` folder, which
`pyforge.core.planning_store.execution_dir` names) is local to one machine. A second developer, CI or an agent on a
fresh machine starts every session with it empty, and no Story proves that the gates, a dispatch, a landing and the
mark work there, or says where a run's evidence goes on a machine that is thrown away.

**Approach:** one proof script makes a disposable clone of the branch's head (a local bare repository as its
`origin`, no Tier-3 folder), runs in it each check of a tracked list of what reads or writes Tier 3, and dispatches,
lands and marks one kit-built fixture ticket there; a test plants small repositories and holds the script's verdicts
and the list's completeness; a how-to page says what a fresh machine needs and where evidence goes.

Ledger key: `165-12-a-fresh-clone-with-an-empty-tier-3-passes-the-gates-and-can-dispatch-land-and-mark-a-ticket`.
Type / Effort / Deps: chore / M / S-165.5, S-165.8, marshal:S-139.2, S-139.3, S-139.4, S-139.6, S-139.8, S-139.10
(165.5, 165.8 and 139.8 named landed on the wave by the lead; the rest `done` on the start commit `6a5100fda4`).
Flag: none (`type: chore`).

### Readings this Story makes

1. **The homes.** The script is `scripts/fresh_clone_proof.py` and its test `tests/scripts/test_fresh_clone_proof.py`
   (beside the estate's other repo checks; the test imports only the standard library and `pyforge-core`, so it runs
   in `pyforge-ci`); the tracked list is `docs/foundry/tier3-readers.toml` (the foundry target tree); the page is
   `docs/how-to/work-from-a-fresh-clone.md`.
2. **"Can dispatch" without a real dispatch** (the lead's word for this lane): the dispatch is marshal's own
   `factory dispatch` body (`dispatch_once`), run in-process in the clone with two doubles: a session double that
   writes the plan `built` and commits it in place of the model session, and a process port that runs every child the
   real way except the detached supervisor, which it records and never starts. The landing is a fast-forward push of
   the dispatch branch to the clone's `origin`, which stands in for GitHub merging the pull request; the mark is
   marshal's landing write, `mark_plan_done_on_origin_main` (`tickets.py mark` in a throwaway worktree of
   `origin/main`). The landing's checks (verification, the spec-surface reconcile, the CI wait) are not driven: they
   are the full gates, Story 165.9's.
3. **"The gates"** are, by ruling (p) and the Story's And, the checks the local gates run that read Tier 3, each
   named in the list's `[[check]]` rows and run one by one; a full-scope `pr-preflight` and `detectors-ci` are not
   run here (Story 165.9 runs the proof again where they exit 0).
4. **A finding that names a missing Tier-3 path** is an output line of a check that names a Tier-3 path beside an
   error word (`error`, `fail`, `missing`, `not found`, `no such file`, `does not exist`, a traceback); the planted
   reader of the test proves the exit 1.

</intent-contract>

## Boundaries & Constraints

**Always:**
- Each new test red first (on a planted input or with the rule removed), its log in the lane's scratch folder.
- Reach the store through `pyforge.core.planning_store`; build the fixture ticket with the testing kit.
- The clone lives in the lane's clones folder on disk and is deleted before the hand-back.

**Never:**
- Run `marshal factory spin`, `attach`, `resume`, `dispatch` or `drain` for real, touch a loop home or start a model
  session; change marshal's dispatch, landing or mark (a failure on an empty Tier 3 is listed for marshal's lane).
- Edit `.claude/hooks/pre-shell.py`, `docs/governance/guild-roster.json`, a settings or permission file, a `SPEC.md`,
  a memlog, an archive or a ledger; build Story 165.9's full gates or its way back.

## Acceptance Criteria

The Given / When / Then / And of `### Story 165.12:` in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md`.

## Binding

- Capability: STEWRD-CAP-194 (with STEWRD-CAP-199: the full gates stay Story 165.9's); FR-68.
- Epic: Epic 165, wave 2 of the execution branch; branch `v7-w2-steward-l`, start commit `6a5100fda4`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted-tree rules read it.
- Spec surface, initiative text, the ticket's status and `done`: the lead session's.

## Verification

**Commands (each verdict read from its exit code; logs in the lane's scratch folder):**

- `python scripts/fresh_clone_proof.py --workdir <the lane's clones folder>` (guild env on `PATH`, `UV_OFFLINE=1`)
  -- expected: exit 0; ticket `done`; Tier 3 none before the run; `git status --porcelain` in the clone empty.
- `python scripts/fresh_clone_proof.py --check-list` -- expected: exit 0.
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_fresh_clone_proof.py -q` -- expected: exit 0,
  each test red first with its rule removed.
- Both halves of steward's suite in `pyforge-steward` and the two cross-station ratchets -- expected: no failing id
  that did not fail at `6a5100fda4`.
- `lint-types`, `steward-share-tree-test`, `skill-lock-check`, `test_planning_store_has_one_resolver.py`,
  `ad_citation_check.py`, `v6_planning_path_check.py` -- expected: exit 0.

## Result

Built. The proof's record at `b2d3f138ac` (`proof-final.log`): exit 0; Tier 3 before the run: none; each check's
exit code in the clone, then in the working tree (run at `da850d1c68`, Tier 3 empty there too), none reporting a
line that names a missing Tier-3 path in either: `ad-citation-check` 0 / 0, the doctor source `deferred-work` 2 / 2
(plan-frontmatter deferrals, not Tier 3), the doctor source `bmad-drift` 0 / 0, `baseline-drift-check` 2 / 2 and
`missing-preserve-check` 2 / 2 (could-not-observe: no loop-home run under the proof's empty loop-home root),
`steward session check` 1 / 1 (`token-kit` and `codegraph-index` FAIL, per machine, not Tier 3), `marshal status`
0 / 0, `marshal factory drain --plan` 0 / 4 (the working tree's `origin/main` is GitHub's, the clone's is `HEAD`).
Fixture ticket 167.1 of steward's initiative: dispatched by `dispatch_once` (one launch of the session double, the
supervisor recorded and not started; warnings MRS-DISP-049, MRS-DISP-053, MRS-DISP-010 only), landed by the
fast-forward push, marked by `mark_plan_done_on_origin_main` (no finding), and it reads `done` on the clone's
`main`. Tier 3 after the run: the steward folder, created by the dispatch, holding its run's `journal.jsonl`; other
new paths are ignored ones (`.pixi/` from the `pixi run` the session check makes, `.worktrees/` from the dispatch);
`git status --porcelain` in the clone: empty. The drain plan for 167.1 refused MRS-DISP-004 (a deferral above).

The list names 76 files: 7 `creates`, 21 `degrades`, 2 `repaired` (marshal's `cli/spin.py`, 139.7; the v6
`scripts/promote_sprint_status.py`, 139.6's deferral), 46 `inert`. `steward/session.py` and `workspace.py` fail on
no missing Tier-3 folder, so neither changed.

**Not verified here:** a real model session, a real pull request on GitHub and the landing's own checks (doubled or
left to Story 165.9, as the Intent says); the tools the proof runs keep their shared caches outside its directory
(`~/.cache/uv` for `tickets.py`, pixi's package cache for the environment the session check installs in the clone).

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`a9dbc341c9e0054c3`), and no send-back. The first, on lane `v7-w2-steward-l`
(`6a5100fda4..e16c04ff6e`), passed the Story with seven deferrals (one medium). The fix session (`aad673acf8fdc4aa4`, lane
`v7-w2-fix-c`, steward commits `63a4229037`, `6aff5bb949` and `4238b99101`) cleared deferrals 2 to 7 and the page's wording on
caches, and the narrow re-review passed the fixes with three low deferrals. So `review_loop_iteration` is 2.

Measures, as the reviewer took them. First round: the proof exits 0 with an empty loop-home override; Tier 3 is empty before it;
the checks' exit codes match the working tree's, and no check fails on a missing Tier-3 path; ticket 167.1 is dispatched
(supervisor recorded, not started), landed and `done`, and the clone's `git status --porcelain` is empty. The doubles open no
network and start no harness or supervisor; the real children are `pixi run` of the steward session check (which installs an
environment into the clone, about 120,000 files), `uv` locks in `/tmp` and `codegraph init`. Of the Tier-3 list's rows the review
sampled, all were true but one; the planted readers are named. Of 16 mutants 11 were killed. Suites against the
start: no new failing id. The builder's own record: the unit test 8 passed, steward's package and live halves the same ids as the
start, the ratchets the same, `lint-types` exit 0. Re-review: 17 tests, `--check-list` exits 0, of 17 mutants 14
were killed, and a real proof run exits 0 with no finding and 167.1 `done`.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The dispatch is proved in-process, with no real dispatch: marshal's `dispatch_once` with a session double and a recorded
   supervisor that is never started, and the fresh-clone proof run in a clone on disk (the plan's Readings and the lead session's
   word for this lane).
2. The review's deferrals 2 to 7 were fixed now by the fix session, not entered. The reviewer's correction that the proof's
   children write caches outside its temporary directory was sent to the fix session, which reworded the page.
3. The first deferral, the docs map, is cleared: `docs/MAP.md` lists `how-to/work-from-a-fresh-clone.md` since the wave's
   regeneration `959d52698b`.
4. The re-review's three low deferrals (owner Story 165.9) and the review's pre-existing one are entered above.
5. STEWRD-CAP-194 is built: its carrying Stories 164.3, 164.10, 165.8 and 165.12 are all done, and its ledger note and its
   oracle-map row say so. The full gates at exit 0 stay Story 165.9's (STEWRD-CAP-199). This close moves no capability text.

Landed on the wave's branch by cherry-pick: lane `v7-w2-steward-l`, 6 picks, `09ea71e2c8` (the plan, in progress) to
`c0146bcf1e` (the plan, in review); then lane `v7-w2-fix-c`, 3 picks, `17c43a0d97` to `d01c967c47`.

Stays open: six deferral entries in this plan: marshal's two (`dispatch.py:7088`, medium; `spin.py:1855`, low), the three low
entries for Story 165.9 and the pre-existing fixture. Story 165.9 runs the proof again where a full-scope `pr-preflight` and
`detectors-ci` exit 0 in the clone. No operator-run proof is owed.

## Spec Change Log

- 2026-12-16: written by the build session of lane `steward-l` (draft, ready-for-dev, in-progress).
- 2026-12-16: built by lane `steward-l` and moved to `in-review`.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a pass with seven deferrals, six of them fixed by
  lane `v7-w2-fix-c`, and the narrow re-review of the fixes, which passed with three low deferrals; `review_loop_iteration` is
  2). Four entries are added, and the Result's last part holds the reviews, the lead session's decisions and what stays open.

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-67` (FR-68). Restored on the evidence of `archive-v6/epics.md` line 12146, the archived Story 165.12's `**FR/AD:**` field: spec-pyforge-steward CAP-194 (as amended 2026-12-07 for operator rulings (ae) and (bf) of that day: what another machine needs is tracked);
