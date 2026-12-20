---
title: "139.21: marshal's skill projection takes .agents/skills as the real tree"
type: chore
ticket: 21
created: '2026-12-16'
status: done
story: 139-21-marshal-s-skill-projection-takes-agents-skills-as-the-real-tree
spec: spec-pyforge-marshal
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/skill_projection.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/conformance.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/model/kit.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/kit.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/gate.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_cfe_commit.py", "src/shared/packages/pyforge-marshal/tests/unit/", "src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py", "src/shared/packages/pyforge-marshal/tests/meta/", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/watch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/ports/harness.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/kit.py", ".gitignore", "scripts/v6_planning_path_baseline.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/ARCHITECTURE-SPINE.md
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/cfe_surface.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/branch_diff_guard.py
  - scripts/skill_tree_move.py
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred:
  - summary: >-
      A loop home seeded before the move holds the caveman skill as a real folder in the harness folder; the next
      `seed kit --apply` cannot lay the link over it and reports the item failed.
    evidence: |-
      2026-12-16, read on `v7-w2-marshal-q`: `lay_caveman_skill_link` in
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/kit.py` repoints a link; over a real folder
      `LocalFs.repoint_symlink_atomic` raises `FsError`, which `run_kit` reports as `FAILED` (named, never raised).
      The new ignore line in `.gitignore` keeps such a folder ignored, so the home stays clean. The fix is an
      operator's removal of the old folder in each parked home, or a migration step; no loop home runs while they are
      parked (Story 139.7).
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/kit.py:301
    severity: low
  - summary: >-
      The slow integration test of `marshal preflight` fails on the parked finding `MRS-SPIN-019`, which Story 139.7
      added; it is outside both suites (marked slow).
    evidence: |-
      2026-12-16: `test_preflight_end_to_end_converges_seeds_and_acknowledges` in
      `src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py` asserts `findings:` is absent from
      preflight's text; the only finding is `MRS-SPIN-019 [warn] the loop homes are parked`. This Story changed only
      its canonical-tree line (`.agents/skills`). Closes when the test expects the parked finding while
      `LOOP_HOMES_PARKED` holds, or when the homes un-park.
    location: src/shared/packages/pyforge-marshal/tests/integration/test_init_worktree.py:253
    severity: low
  - summary: >-
      The literal meta-test reads a token or a line for the harness folder's spelling, so a prefix built from segments
      that never holds the whole spelling passes it
    evidence: >-
      2026-12-12, the separate review of Story 139.21. `tests/meta/test_no_module_keys_on_the_harness_skill_folder.py`
      tests `LITERAL in token.string` (line 35) and `line.find(LITERAL)` (line 44); the review's decision (2) found the
      three names the Story builds from segments exact leaf link names, and named this blind spot. No owner is named.
    location: src/shared/packages/pyforge-marshal/tests/meta/test_no_module_keys_on_the_harness_skill_folder.py:35
    severity: low
---

<intent-contract>

## Intent

**Problem:** since steward Story 164.9 every skill is a real folder under `.agents/skills/`, and `.claude/skills/` and
`.devin/skills/` hold one tracked link for each skill. Marshal still declares `.claude/skills` canonical
(`core/skill_projection.py:70`), so `marshal adapters sync` would treat the real tree as a tree to project into and the
harness folder of links as the source; the seed kit writes the caveman skill as a real folder into the harness folder
(`seed/model/kit.py:101`); the gate matches a skill by `.claude/skills/` (`core/gate.py:688`), and the CFE commit rule's
four paths name the old folder (`core/dispatch_cfe_commit.py:31-61`), while the kit's `cfe_surface` already names the
real tree (steward Story 164.11); git matches no path below a link, so the old prefixes match nothing a commit names.

**Approach:** the canonical constant is `.agents/skills`. `plan_projection` takes the trees git tracks and plans no
write for them: a tree the repository tracks whole, the canonical tree or a tree of tracked links, is reported
`tracked` by `adapters sync` and `adapters conform`, gets no link added or removed, and its manifest record is dropped.
A tree no adapter declares any more loses only the links its record lists, and never a tracked one. The seed kit writes
the caveman skill into `.agents/skills/caveman/` and lays its link in the harness folder. The gate's prefix, the commit
rule's mirror and the manifest's skill-tree line name the real tree. No module of the package holds the literal
`.claude/skills` outside a dated comment, and a meta-test names each match.

Ledger key: `139-21-marshal-s-skill-projection-takes-agents-skills-as-the-real-tree`. Type / Effort / Deps: chore / L /
steward:S-164.9 (done), steward:S-164.11 (named landed by the lead's launch message), S-139.7 (done).
Flag: none (a chore).

### Readings this Story makes

1. **"A tree the repository tracks whole".** Read through `VcsPort.tracked_paths_matching` (`git ls-files -- <tree>`):
   a tree is tracked when git tracks the tree's own path (a tracked link), or when git tracks an entry in it for every
   skill git tracks in the canonical tree, at least one. The canonical tree always counts. An untracked, ignored extra
   (the caveman link) does not change the answer. A home outside git tracks nothing and keeps the projection as
   before. This plan's reading, not a ruling.
2. **"Writes nothing".** No entry of any skill tree is added, changed or removed, and git sees no change. The ignored
   manifest `.bmad-loop/skill-projection.json` drops the record of a tree that is now tracked; that is one write on
   the first sync after the move and none after.
3. **"A loop home is given no skill folder of its own".** Sync creates no folder and no link in a tracked tree, and
   never one for the canonical tree; a home gets its skills from its checkout.
4. **The harness link of the caveman skill.** Its path names the link itself, never a path below it, so it is one
   constant in `seed/model/kit.py` built from its segments beside a dated comment. Its ignore line goes into
   `.gitignore` (outside the Surface; the Story's own meta-test of the kit's artifacts needs it).
5. **Text under `_bmad-output/`.** AD-12's and AD-36's text and the MARSHL-CAP-6 `surface:` lines are not committed here (the
   lane commits no file under `_bmad-output/` but its plan); the exact texts go to the lead.

### Living CAP citations

- MARSHL-CAP-6 (amended 2026-12-07 under operator ruling (bd): 'One real tree for everything').

## Boundaries & Constraints

**Always:**
- Write each test first and show it red; read every verdict from its exit code.
- Prove the projection on fixture trees and scratch git repositories only.

**Never:**
- Never run `marshal adapters sync` or `conform` on a real loop home.
- Never edit `pyforge.testing_kit.cfe_surface` (steward's), a `SPEC.md`, a memlog or a ledger.

## Acceptance Criteria

**Given** marshal declares `.claude/skills` canonical and projects it into `.agents/skills`; the seed kit writes the
caveman skill into `.claude/skills/caveman/`; the gate and the commit rule key on `.claude/skills/`; and after steward
Story 164.9 every skill is a real folder under `.agents/skills/` with one tracked link per skill in each harness folder
**When** the canonical constant is `.agents/skills`; `adapters sync` and `adapters conform` report a tree the
repository tracks whole as tracked and add no link there and remove none; a loop home is given no skill folder of its
own; the seed kit writes a skill it provisions into `.agents/skills/`; the gate's prefix and the commit rule's paths
name `.agents/skills/`; and the manifest's skill-tree line names the real tree
**Then** unit tests on fixture trees: a tree of tracked links plans no write and yields no `MRS-ADP-007` and no
`MRS-CONFORM-001`; a tree no adapter declares any more is still removed only by the links its record lists; the
canonical constant is asserted in one place and no other module of the package holds the literal `.claude/skills`
outside a dated comment (a meta-test names each match); the gate matches a changed file under `.agents/skills/` and the
commit rule fires on a change under `.agents/skills/conda-forge-expert/`, each with a case that fails on the old prefix;
`tests/integration/test_init_worktree.py` holds that a fixture home parked before the move, with its derived link and
its record of projected links, fast-forwards past the move's commit, holds an empty `git status --porcelain`, and that
the next `adapters sync` writes nothing and removes no tracked link; a seeded fixture repository holds the caveman
skill under `.agents/skills/` and its link in the harness folder
**And** `test_marshal_mirrors_the_kits_cfe_surface` and `test_marshal_branch_check_agrees_with_branch_diff_guard`
pass; AD-12's and AD-36's text and the MARSHL-CAP-6 clause are handed to the lead; both suites and `lint-types` exit 0
on the bar

**Commands (each verdict read from its exit code):** `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` (its two
pytest calls run apart), `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`,
`pixi run --frozen -e pyforge-guild lint-types`, and the slow integration module
`tests/integration/test_init_worktree.py -m slow`.

</intent-contract>

## Binding

- Capability: MARSHL-CAP-6 (amended 2026-12-07); AD-12 and AD-36 amended by this Story's own change (texts to the lead).
- Dream: `docs/dreams/pyforge-marshal.md`, "Marshal runs on the ticket tree" (2026-12-06); `docs/dreams/pyforge-steward.md`,
  rulings (x), (aa), (bd), and for the build (cb), (ce).
- Epic: Epic 139, wave 2; lane branch `v7-w2-marshal-q`, cut from `64dc6fbb28`.
- Bar: operator ruling 2026-12-06 (p).

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on `v7-w2-marshal-q` from `64dc6fbb28`. Commits: `f74efa1f8c` (the projection: constant, planner, sync,
conform), `718ed66d1c` (the gate), `bc61220548` (the CFE mirror), `251d235884` (the seed kit), `bc388df11a`
(`.gitignore`), `0c7c65df6c` (the literal sweep and its meta-test), `b61bd06cd7` (one caveman write helper; keeps
`cli/dispatch.py` line-neutral so the compiled skill's anchors hold), `0705ef069f` (test fixtures that name the CFE
surface or read tracked trees), `2c51c92068` (the meta-test holds no spelling of the harness folder),
`e64792ae44` (v6-path guard: four marshal entries pruned), `824f58a0bf` (fold repair output).

**Each Then, its test, red first** (log `/home/rxm7706/.cache/pyforge-wave2-work/lane-marshal-q/red-139-21.log`:
64 failed, 3 errors on the untouched source; green `green2-139-21.log`):
- A tree of tracked links plans no write, no `MRS-ADP-007`, no `MRS-CONFORM-001`:
  `test_skill_projection.py::test_a_tree_of_tracked_links_plans_no_write`,
  `test_adapters_cli.py::test_sync_plans_no_write_in_a_tree_of_tracked_links`,
  `::test_conform_reports_a_tree_of_tracked_links_as_tracked_never_drift`; the reading of "whole" fails without it:
  `::test_a_tree_missing_one_tracked_link_is_completed_not_reported_tracked`.
- A tree no adapter declares any more loses only the links its record lists:
  `test_adapters_cli.py::test_sync_removes_only_the_links_its_record_lists_from_a_tree_no_adapter_declares`,
  `::test_a_parked_record_of_the_canonical_tree_removes_nothing_and_is_dropped`,
  `test_skill_projection.py::test_a_recorded_tree_git_now_tracks_is_never_removed`.
- The constant asserted once (`test_skill_projection.py::test_canonical_constant_is_declared`); no module holds the
  literal outside a dated comment, each match named:
  `tests/meta/test_no_module_keys_on_the_harness_skill_folder.py` (3 tests; red on the untouched source, naming 20
  matches; a planted file shows it names a value, a docstring and an undated comment and keeps a dated one).
- The gate matches under `.agents/skills/` (`test_gate.py::test_cross_surface_rules_for_changed_files_skill_only`, red
  on the old prefix); the commit rule fires under `.agents/skills/conda-forge-expert/` (`test_dispatch_cfe_commit.py`,
  the 9+1 scenarios against the kit's guard, red on the old mirror; new case `retro-with-the-pre-move-changelog`).
- `test_init_worktree.py::test_a_home_parked_before_the_move_fast_forwards_and_sync_writes_nothing` (slow, real git):
  the parked home fast-forwards, `git status --porcelain` is empty, sync reports both trees `tracked`, no entry of
  either tree changes, `git ls-files` of both is unchanged, conform finds no drift, a second sync writes not even the
  manifest. Red on the old source with `MRS-ADP-007`.
- A seeded fixture holds the skill under `.agents/skills/` and its link in the harness folder:
  `test_seed_kit.py::test_apply_provisions_every_declared_item`; the check reads it missing without the link:
  `::test_a_deployed_skill_without_its_harness_link_is_missing`; dispatch's output layer lays it too
  (`test_dispatch_output_layer.py::test_available_instrument_deploys_the_rendered_skill`).
- The And: `test_marshal_mirrors_the_kits_cfe_surface` and the branch-check agreement pass.

**The bar** (on `0705ef069f`, the last code commit before the meta-test's spelling change; the package half re-run
on the final commit is in the hand-back): unit and meta half 4 failing ids at the start, 0 now (exit 0), all four
the named reds of this Story; second half 0 and 0; live half 55 failing or erroring ids at the start, 49 now, no new
id; 6 repaired (`test_kit_artifacts_ignored_not_the_tracked_skills` 4 and
`test_skill_projection_manifest_untracked` 2, restated: their ids changed with the restatement, and the restated
tests fail on a planted `.gitignore`, log `planted-ignore.log`). Core's exclusion ratchet: exit 0 at start and end.
Steward's trigger map: the same 7 failing ids at start and end, and no line names a file of this Story.
`lint-types`: exit 0. Store guard: 15 passed. `ad_citation_check.py`: exit 0. `v6_planning_path_check.py`: exit 0
after `--prune`. `skill-lock-check`: exit 0. `git status --porcelain`: empty.

**Restated tests** (each states the real tree; each is red on the old source): `test_adapters_cli.py`'s sync and
conform cases (the two trees swap roles: canonical `.agents/skills`, projected `.claude/skills`; the first-sync case
now also sees the canonical tree reported `tracked`), `test_skill_projection.py`'s planner cases, the CFE fixtures of
`test_dispatch_cfe_commit.py`, `test_dispatch_supervisor_main_loop.py` and `test_dispatch_supervisor_blocked_halt.py`,
the skill case of `test_dispatch_verification_live_tree.py`, and the two ignore meta-tests. The slow test of Story
136.4 (a pre-move fast-forward to scribe Story 43.3's partly tracked tree) is replaced by the parked-home test: its
scenario no longer exists after the move.

**Outside the minted Surface** (each the Then's meta-test, or a caller of a changed signature): `cli/init.py`
(preflight passes its `vcs` to conform; a docstring), `cli/dispatch.py` (the caveman write helper), `cli/watch.py`,
`core/verdict.py`, `core/findings.py`, `ports/harness.py`, `seed/verbs/kit.py` (literal sweep; the link helper),
`.gitignore` (the link's ignore line), `scripts/v6_planning_path_baseline.toml` (pruned through the guard's own
`--prune`).

### Fix-now after landing, 2026-12-16

Three of the review's deferrals closed on `v7-w2-marshal-r`, cut from the wave tip `bb687ef1e2`, each test first (logs
in `/home/rxm7706/.cache/pyforge-wave2-work/lane-marshal-r/`). All three are in
`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py` and `tests/unit/test_adapters_cli.py`.
- **A recorded link name that is a path** (the review's fourth deferral, `_remove_recorded_links`), commit
  `c720f94352`. A record naming `../../outside-link`, an absolute path or `sub/x` removed a symlink outside the tree.
  The removal now lists the tree, acts only on a bare name that is an entry of it, and names each refused name in an
  `MRS-ADP-007` warning; a tree that cannot be listed removes nothing, is named in `MRS-ADP-006` and keeps its bare
  names. Tests: `test_a_recorded_link_name_that_escapes_the_tree_removes_nothing_outside_it` (a real tree under
  `tmp_path`; red on the old source, `red-defer4-all.log`) and
  `test_an_unreadable_tree_no_adapter_declares_keeps_its_bare_recorded_names` (red likewise). Mutants red: the refusal
  removed, the path test removed, the `..` test removed, the listing never read. One survives as equivalent: dropping
  `if name not in present: continue`, since a bare name absent from the tree reads as no link.
- **The drift line names only a drifting tree** (the first deferral, `gather_conformance_findings`), commit
  `6b1ebc2003`. `test_conform_names_only_the_drifting_tree_beside_a_tracked_one`: `.claude/skills` and the canonical tree
  tracked whole, `.gemini/skills` recorded and gone; the finding reads `projection drift detected for 1 tree(s):
  .gemini/skills (removed: ...`. A home of tracked trees only returns before the drift line, so only this mix reaches
  it. Mutant `check.status != "link-target-confirmed"` red (`mutant-M9.log`: it names 3 trees).
- **Conform run first on a record naming a tracked tree** (the second deferral, `previously_projected` minus the tracked
  trees), same commit. `test_conform_run_first_does_not_read_a_recorded_tree_the_repository_tracks_whole`, for
  `.claude/skills` and for the canonical tree: both report `tracked`, no finding, nothing written. Mutant with the
  subtraction removed red in both cases (`mutant-M17.log`: three per-skill rows appear, and the canonical tree reads
  `modified`).

The plan's `deferred:` lists only the review's fifth and sixth deferrals, which stay; the first, second and fourth were
never entered there, so none is removed. The compiled skill cites no line of `cli/adapters.py` (its provenance map
names `challenge`, `check`, `context`, `dispatch`, `errors`, `init`, `main`, `seed`, `server`, `spin`, `status`,
`tools` and `verdict`), so no anchor moved. The bar against the wave tip, id for id: unit and meta half 0 failing ids
at start and end (14140 passed, then 14145: the five new tests); second half 0 and 0; live half the same 48 ids at
start and end, no new id, and `test_skf_domain_skill.py` holds only `test_does_not_add_loop_supervisor_ingest`; core's
exclusion ratchet exit 0 and 0; steward's trigger map the same 7 ids, none naming a file of this fix; `lint-types`
exit 0.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`a8c841c40ec5b58bd`), and no send-back. The first, on lane `v7-w2-marshal-q`
(`64dc6fbb28..0376459bad`), passed the Story with six deferrals; the lead session landed it and had the review's DEFERs 1, 2 and 4
fixed at once, test first, on a small lane cut from the wave tip (`v7-w2-marshal-r`, fix session `a2fc979fc57c511ee`,
`bb687ef1e2..04824f92c6`). The narrow re-review of that fix passed it with one new low deferral (DEFER A, below), which the lead
session fixed in a commit of its own on the wave. So `review_loop_iteration` is 2.

Measures, as the reviewer took them. First round: decision (2), that the harness-link names are built from path segments, is
honest (the three built names are exact leaf link names that mirror the kit's `cfe_surface`, and the literal meta-test catches
every written form, with one blind spot: a form built from segments passes); decision (4), that the parked-home test replaces
Story 136.4's, is right (five mutants red); the tracked-link plants are right; the gate and the commit rule agree with the kit; of
31 mutants 2 survived (DEFERs 1 and 2). Under `-e pyforge-marshal`: unit and meta half 4 failing ids at the start and 0 at the
end; live half 55 and 49, none new; `tests/scripts` 3 and 3; the ratchets the same; `lint-types` 0. Re-review: the escape
probes pass (a recorded `../` name, a symlinked tree directory, sibling bare names, a mixed record: 7 non-bare names refused);
the M9 and M17 mutants and five more are red; the one survivor is equivalent; an unreadable tree keeps the record, with its bare
names only. DEFER A (low): `_rel_path` at `adapters.py:604`, reached from the removal at line 1182, joins a recorded manifest
key to the home unbounded, so a record `{"../p6-outside-tree": {"layout": "per-skill", "links": ["x"]}}` removed a symlink `x`
outside the home. The fix session's own bar against the wave tip: unit and meta half 0 and 0 (14140, then 14145 passed), live half
the same 48 ids at both ends, no new id.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The build's decisions (1), (3) and (5) are accepted: a tree is 'tracked whole' when git tracks the tree's own path or an entry
   for every skill git tracks in the canonical tree; Story 139.20 stays in progress and is rebuilt later; the
   `.gitignore` line for the caveman skill's link stands. The review judged (2) and (4) and found both right.
2. The Story landed on the review's pass, before the fix-now; Story 139.20's partial commits stay on the lane and are not landed,
   and Story 139.20 is not closed here.
3. DEFERs 1, 2 and 4 were fixed now, test first (the drift line names only a drifting tree; conform run first reads no tree the
   repository tracks whole; the removal acts only on a bare name that is an entry of the tree). DEFER 3 is the entry added above;
   DEFERs 5 and 6 were already entries.
4. DEFER A is fixed by the lead session's commit `f19a8fb109`: a tree key that is absolute or has a `..` segment is refused
   (`MRS-ADP-007`) before `_rel_path` joins it; red first and two mutants red; the adapters tests 101 passed, and the one
   pre-existing red is the loop-supervisor test of the skf skill.
5. No capability text is rendered. The tag of MARSHL-CAP-6, `(unbuilt; Story 139.21, blocked)`, stays: it names only this Story,
   but its clause says that every matcher in marshal's code and policy names `.agents/skills/`, and marshal's own policy file and
   the ticket's surface line still hold `.claude/skills/` paths (the two entries of `test_skill_path_filters.py`'s `WAITING` list
   that name this Story). The builder's wording for the clause, for AD-12 and for AD-36 is in a hand-back message that is not
   kept, and the review asks that the clause say a tree tracked whole gets no link added while a tree missing a tracked link is
   still completed. All of it is left for the lead session.

Landed on the wave's branch by cherry-pick: lane `v7-w2-marshal-q`, 14 picks, `39a5c77cd1` (the plan, ready for dev) to
`bb687ef1e2` (the plan in review, with its Result); lane `v7-w2-marshal-r`, 3 picks, `387c7e70c0` (the drift line and the conform-first
tests) to `0337d57989` (the plan's record of the fix); then the lead session's commit `f19a8fb109`. At landing the lead session read
the Story's test files at 559 passed and 2 failed, both pre-existing (the skf skill's loop-supervisor test, and
`test_dispatch_verification_live_tree`, which finds no tracked story specs and was in the lane's start ids); the citation
check, the v6 guard and the fold script's repair were clean.

Stays open: three deferral entries (all low); marshal's policy file and the ticket's surface line, which still name
`.claude/skills/` (the lead session's, with the capability texts of decision 5). No operator-run proof is owed.

## Spec Change Log

- 2026-12-16: minted on branch `v7-w2-marshal-q` from the Story's text in the archived `epics.md`; `ready-for-dev`.
- 2026-12-16: `in-progress` as the tests are written red.
- 2026-12-16: built; Result filled in; `in-review`.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a pass and the narrow re-review of the fix-now, passed
  by the second; `review_loop_iteration` is 2). One entry is added; the Result's last part holds the reviews, the lead
  session's decisions and what stays open.

## Criteria from v6 epics.md (Story 139.21)

The full text is under `### Story 139.21:` in
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md` (line 13105).

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-70` (FR-41) and `MARSHL-REQ-71` (FR-42). Restored: `MARSHL-REQ-70` from `archive-v6/epics.md` line 13111 (Story 139.21's `**FR/AD:**` line: `FR-41`); `MARSHL-REQ-71` from `archive-v6/epics.md` line 13111 (Story 139.21's `**FR/AD:**` line: `FR-42`).
