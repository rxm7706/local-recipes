---
title: '165.9: the cutover has an order, and the way back is run before the merge'
type: chore
ticket: 9
created: '2026-12-18'
status: done
story: 165-9-the-cutover-has-an-order-and-the-way-back-is-run-before-the-merge
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["docs/map.yaml", "docs/MAP.md", "docs/how-to/upgrade-bmad-core.md", "docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md", "scripts/bmad_v7_cutover.py", "tests/scripts/test_bmad_v7_cutover.py", "tests/scripts/test_bmad_v7_cutover_runbook.py", "AGENTS.md", "tests/scripts/test_agents_md_holds_no_planning_freeze_line.py", "docs/reference/agents-md-on-trigger.md", "docs/reference/agent-instruction-notes.md", "docs/governance/guild-roster.json", "docs/governance/rulesets/protected-refs.json", "scripts/_protected_refs_ruleset_lib.py", "tests/scripts/test_pre_shell_hook.py", "tests/scripts/test_protected_refs_ruleset_check.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-what-moves-bmad-and-what-reads-the-store-read-v7/tickets/story-a-guard-names-every-reference-to-a-v6-planning-p-plan.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - scripts/canonical_names_check.py
  - scripts/planning_freeze_check.py
  - .claude/docs/bmad-v7-knowledge-base.md
warnings:
  - >-
    The dated freeze line of ruling (r) sits inside AGENTS.md's bmad:context block (lines 14 to 56), which only
    bmad-project-context's attended refresh edits ("refresh it with the skill, never by hand"; the brief repeats it).
    Lane A did not edit the block: the line stays, and test_no_instruction_file_states_the_planning_freeze is red on
    AGENTS.md:38 until it goes. The one-line removal is written out for the lead; with it applied the freeze test,
    scribe's instruction-surface tests (205) and governance-currency all pass (logs in lane A's scratch folder).
    Resolved 2026-12-18: the operator approved the one-line removal in session (ruling (cy)), and the lead applied it
    in 1d1f440c6b; the freeze test passes.
deferred:
  - summary: >-
      The planning-freeze check, its test, its pixi task and its page section outlive the freeze the move's merge ends
    evidence: >-
      2026-12-18, lane A of steward Story 165.9. `scripts/planning_freeze_check.py` judges what `main` brings under the
      freeze that starts at `FREEZE_START`; the freeze line leaves AGENTS.md in this Story, and no ticket or row names
      the check's retirement after the merge.
    location: scripts/planning_freeze_check.py:112
    severity: low
  - summary: >-
      The pre-push hook's execution-branch case has no owner for its removal after the move merges
    evidence: >-
      2026-12-18, lane A of steward Story 165.9. `scripts/pre_push_preflight.sh` names
      `refs/heads/bmad-v7-execution-2026-12-11` (line 153) and its comment says the block goes once the v7 move merges;
      steward Story 71.15's And clause says the same, and no Story or row carries it.
    location: scripts/pre_push_preflight.sh:153
    severity: low
  - summary: >-
      A push of the `pre-bmad-v7` tag runs the full pr-preflight, since the hook's tag-only skip covers only `preserve/`
      and `archive/` tags
    evidence: >-
      2026-12-18, lane A of steward Story 165.9. `scripts/pre_push_preflight.sh:85` matches only
      `refs/tags/preserve/.+|refs/tags/archive/.+`; the runbook names the journaled opt-out as the operator's choice.
    location: scripts/pre_push_preflight.sh:85
    severity: low
  - summary: >-
      The fr-arrow lens in `_bmad/custom/bmad-agent-dev.toml` still words its arrows in the 6.x grammar (`← CAP-m`,
      `← spec-<x> CAP-m`), which doctor judges unprefixed; v7 PRDs write `← <PREFIX>-CAP-n`
    evidence: >-
      2026-12-18, lane S and the separate review of steward Story 165.9. The lens's paths and definition-line shape now
      agree with doctor (`store.prd_files`, `one_chain.py`), but its `when` (line 27) and question 1 keep the old arrows;
      doctor's `fr-cap-unresolved` still catches the arrow later, so the lens is only more lenient.
    location: _bmad/custom/bmad-agent-dev.toml:27
    severity: low
  - summary: >-
      The `[tea]` keys of the eight `_bmad-output/projects/pyforge-*/.bmad-config.toml` files have no reader in the
      repository
    evidence: >-
      2026-12-18, lane S of steward Story 165.9: lane S re-pointed `test_architecture_path` in each; nothing reads the
      `[tea]` table. Marshal's one-resolver work is the natural place to drop it.
    location: _bmad-output/projects/pyforge-atlas/.bmad-config.toml:8
    severity: low
  - summary: >-
      `dispatch_land._carry_followup_review_on_branch_before_push` reads only `story_spec_rel_path`, which is `None` on the
      ticket tree, so the pre-push carry does nothing there
    evidence: >-
      2026-12-18, lane M of steward Story 165.9; the review lowered it to low because
      `dispatch_land_finalize/__main__.py` lines 449-463 carry the follow-up review on the tree after the push.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land.py:1419
    severity: low
  - summary: >-
      `test_challenge_harness.py`'s deny-glob table lost its case that an initiative ticket is readable when lane M re-pointed it
    evidence: >-
      2026-12-18, the separate review of steward Story 165.9: the "not forbidden" the initiative ticket case became an initiative
      ticket path (line 155), while the commit said no assertion changed.
    location: src/shared/packages/pyforge-marshal/tests/unit/test_challenge_harness.py:155
    severity: low
  - summary: >-
      The guard's docstring says a short-ended spelling is not read, but in a file that is already a candidate it is
      reported (an over-report, harmless)
    evidence: >-
      2026-12-18, the separate review of steward Story 165.9: a planted `"epic" + "s.m" + "d"` in a candidate file is named.
    location: scripts/canonical_names_check.py:24
    severity: low
  - summary: >-
      The team-memory record that states the planning freeze as live outlives the freeze line, and no Story retires it
    evidence: >-
      2026-12-18, the separate review of steward Story 165.9: the record's baseline reason says it retires with the
      freeze line; scribe retires it after the merge.
    location: .claude/memory/project/while-planning-for-the-eight-stations-is-frozen-on-main-for.md:8
    severity: low
  - summary: >-
      The trigger-map test's floor for the reads that cross a tracked link is 50, against 90 measured on the real tree
    evidence: >-
      2026-12-18, the re-review of steward Story 165.9: `test_station_tests_trigger_map.py` asserts `len(linked) > 50`,
      and the reviewer measured 90 on the Story's head.
    location: src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:2933
    severity: low
  - summary: "`is_tracked_story_spec_path` matches only `_bmad-output/projects/<project>/…/specs/spec-…`, so the frontmatter repair that runs before verify (`MRS-GATE-022`, Story 96.1) never runs on a plan of the ticket tree."
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_spec_frontmatter.py` lines 20 and 21 hold the prefix and the suffix, and lines 48 to 53 test them; a plan is `_bmad-output/program-pyforge/tickets/…/story-<slug>-plan.md` and matches neither, so a repeated top-level key in a plan reaches verify unrepaired. Found by the separate review of steward Story 165.9 and raised to medium there. Fix: ask `planning_store` whether the path is a plan or a story file."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_spec_frontmatter.py:48"
    severity: medium
  - summary: "Two of marshal's test doubles, `ledger_ticket_feed` and `ticket_feed_from`, build a ticket feed by hand where the testing kit can build a store."
    evidence: "`src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py` lines 578 and 629. A feed a double builds can hold a shape no store gives, so the drain's tests can pass on one. The parsers that fed them are gone. Fix: move their callers onto `pyforge.testing_kit.ticket_store` and drop the two."
    location: "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch_fleet.py:578"
    severity: low
---

# 165.9: the cutover has an order, and the way back is run before the merge

<intent-contract>

## Intent

**Problem:** the move to BMAD v7 reaches `main` as one merge of the execution pull request. Upstream documents no way
back beyond a backup; a clone and a revert carry none of the gitignored Tier-3 folders; a revert restores only what
git tracks, while setup's personal answers file, `_bmad/render/`, what the move leaves in the three skill folders, the
Skills CLI's state outside the repository, the eight loop homes and B's pin lie outside it. Planning on `main` is
frozen by a dated `AGENTS.md` line that the merge must remove.

The way back is run once before the merge on a scratch branch (the lead's trial), and its record fills the page.

Ledger key: `165-9-the-cutover-has-an-order-and-the-way-back-is-run-before-the-merge`. Type / Effort: chore / M. Flag:
none (`type: chore`).

### Readings this Story makes

1. **Lead decision L1 (2026-12-18):** marshal Story 139.24 is gated on an outside bmad-loop release with ticket mode
   (marshal's un-park condition (1)), so it is not done at the merge and runs after it as its own Story, as herald's
   Story 74.6 does (ruling (av)). The runbook's first step checks every Story the Deps name reads `done` except 139.24,
   and names both 139.24 and 74.6 (which is no Dep) with their gates. Grounds: the operator's direction of 2026-12-17,
   "i want to complete everything not blocked and merge it in", and ruling (cu).
2. **Lead decision L2:** the tag, the Tier-3 copy, the merge, the ruleset change on GitHub and every step in the primary
   checkout are the operator's. No lane creates a tag, pushes, or touches `~/.bmad-loops` or B.
3. **The Deps check is a verb of the copy script.** `deps` reads Story 165.9's own entry (its `after` list and its
   `needs: <station>:<ref>` notes, `.*` for a whole Epic) through `pyforge.core.ticket_tree.read_statuses`, so the
   check derives the list from the ticket rather than declaring it.
4. **The script lives in `scripts/`**, not a station package: it is a one-shot cutover tool that reads the primary
   checkout from the execution branch's head and, on the way back, from the merge commit; it has no lasting station
   verb, and it loads `pyforge-core` from its own tree, as `scripts/canonical_names_check.py` does. No pixi task is
   added: the runbook runs it as `pixi run -e pyforge-guild python scripts/bmad_v7_cutover.py`, which leaves
   `pixi.toml`, `pixi.lock` and the pages that cite them unmoved.
5. **The tag is one exact ref.** `refs/tags/pre-bmad-v7` (kind `cutover-tag`, deletion, update, non-fast-forward). The
   ruleset library rendered every entry as a namespace (`<ref>/**`), which would have left the tag unprotected on
   GitHub; an entry with no trailing `/` now renders as itself.
6. **The freeze line's long form** on the on-trigger page moves, as it stood, to the notes page's § *Moved from
   AGENTS.md* under a dated, fenced section.

## Boundaries & Constraints

**Always:** tests first, red on unchanged code or a planted input, logs in the lane's scratch folder; the store through
`pyforge.core.planning_store`; the copy writes outside every checkout.

**Never:** a tag, a push, a write in the primary checkout, a loop home or B; a hand edit of the `bmad:context` block,
a the initiative ticket, a memlog, a Dream, a deferred-work ledger, a `tickets.toml`, a generated page or `.claude/hooks/pre-shell.py`.

## Acceptance Criteria

**Given / When / Then / And:** as Story 165.9's entry in `tickets.toml` states them. Each Then and And clause, its proof
and its owner:

| Clause | Proof | Owner |
|---|---|---|
| `AGENTS.md` on the head holds no dated freeze line of ruling (r) | the line removed from the `bmad:context` block; `tests/scripts/test_agents_md_holds_no_planning_freeze_line.py::test_no_instruction_file_states_the_planning_freeze` | the lead, by the attended refresh or the operator's word (warning above); the test is lane A's |
| a test fails on a planted freeze line | `test_a_planted_freeze_line_fails` (the rule's words, a paraphrase, a word order, a dated form) | lane A |
| the copy script verifies by file count and digest, exits 1 on a planted difference, writes nothing inside the repository | `tests/scripts/test_bmad_v7_cutover.py` (planted changed, extra, missing and relinked files; a source changed while copied; a destination inside either checkout exits 2; a snapshot of both checkouts before and after) | lane A |
| on a scratch branch, a trial merge of the execution branch then its revert leaves `git diff --stat` against the tagged commit empty | the trial record on the runbook page | the lead's trial |
| each procedure for what a revert does not restore is run once; the record names the tag, both commits and each result | the page's § *The trial record* (marked `trial-record:begin` / `end`) | the lead's trial |
| full-scope `pr-preflight` and `detectors-ci` exit 0 on the head; `ticket-trace` and `spec-lint` advisory, counted | the lead's runs, recorded in the Result | the lead's gates |
| both exit 0 again in the fresh clone of Story 165.12 run on the head; the lock check of 164.1 and layout check of 164.9 exit 0 there | `scripts/fresh_clone_proof.py --keep`, then the gates and `skill-lock-check` in the clone | the lead's gates |
| herald's Story 74.6 does not ride the branch | the runbook's § 7 and the `deps` verb name it after the merge | lane A |
| the tag, the copy, the merge and every primary-checkout step are the operator's, and the runbook says so on each | `test_every_operator_step_is_marked_the_operator_s`, the part "every operator act named the operator's" | lane A |
| the tag `pre-bmad-v7` joins `protected_refs`; creating it and the ruleset change stay the operator's | `tests/scripts/test_pre_shell_hook.py` (the roster's seventh entry; `git tag -d`, the empty refspec and the API delete refused; a sibling tag not protected); `tests/scripts/test_protected_refs_ruleset_check.py` (the exact ref in `protected-refs-tags`) | lane A; applying the ruleset on GitHub is the operator's |
| the runbook's first step checks each Dep reads `done` | `bmad_v7_cutover.py deps`; `test_deps_reads_every_story_the_entry_names`, `test_deps_reads_the_real_entry` | lane A |
| the loop homes' step is `marshal refresh` (Story 139.7), named | the runbook part "each worktree and each parked loop home next" | lane A |
| B's re-pin is the operator's, after the merge; nothing is written to B | the runbook's §§ 7 and *B's re-pin* | lane A |
| the rewrite of converted history is not part of the cutover; no step before the merge waits on it | the runbook's § 7 | lane A |

</intent-contract>

## Binding

- Capabilities: STEWRD-CAP-199 (with STEWRD-CAP-159, STEWRD-CAP-165, STEWRD-CAP-196); FR-73.
- Story branch `bmad-v7-story-165-9-2026-12-18`, cut at `9964cfdb92`; lane A `v7-165-9-a`; lanes M and S sweep the
  baseline; the lead runs the trial and the gates and joins the lanes.

## Verification

Each verdict read from its exit code.

- `pixi run -e pyforge-guild canonical-names-check`, `governance-currency`, `docs-currency-check`, `docs-map-hygiene-check`;
  `pixi run -e site docs-site-validate-links`; herald's `tests/unit/test_docs_site_nav.py` in `pyforge-herald`.
- `pixi run -e pyforge-guild python scripts/bmad_v7_cutover.py deps` exits 0 on the head.
- Both halves of steward's and scribe's suites in their environments: no failing id that did not fail at `9964cfdb92`.
- The lead's trial and gates as the table names them.

## Result

**Lane A** (branch `v7-165-9-a` from `9964cfdb92`; merged the Story tip `915c915f28` with lane S's sweep; status
`in-review`; the separate review judges it).

- `scripts/bmad_v7_cutover.py`: `deps`, `copy`, `verify`, `restore`; exit 0, 1, 2. On the head before lane S and M
  joined, `deps` exits 0: the Deps hold 80 Stories, 79 read `done` and 139.24 (`planned`) is the one exception;
  139.24 and 74.6 (`blocked`, no Dep) are named with their gates.
- `guild-roster.json` `protected_refs` gains `refs/tags/pre-bmad-v7`; `protected-refs.json` is written again from the
  roster; nine pages citing either file re-verified (`purge-preserved-refs.md` names the tag).
- The on-trigger page's freeze detail moved to the notes page; the notes page re-verified against lane S's two moved
  sources.
- Baseline: lane A's five entries reasoned (none re-pointed: each names a harness folder to do its work or is
  history), and the runbook's own entry added with its reason. After lanes A and S: 130 entries without a reason,
  all marshal's (lane M).

Three findings outside the Story (the planning-freeze check outlives the freeze; the pre-push hook's execution-branch
block has no owner for its removal; a push of the tag runs the full preflight) are in lane A's hand-back as
`deferred:` entries for the lead's intake.

**Lane S** (five commits `dffbcaaedf` to `ad846dc1b2`, merged as `915c915f28`): steward's and scribe's 169 baseline
entries, 33 re-pointed to live paths and 136 given a reason; the guard exits 0, and the five entries it left without a
reason were lane A's, which lane A reasoned. The lane found no failing id in steward's or scribe's suites that did not
fail at the base.

**Lane M** (marshal's 130 entries without a reason; two rounds). Sixteen of the reasons rested on a deferral, and the
lead sent them back under decision L2. Merged as `58ab8fe2ec`, the baseline's conflict resolved by keeping both
tables: 674 entries, none empty, the guard exit 0, the Story's tests 104 passed. Marshal's suites had no failing id at
either end (package 14014, live 713, as the lane measured).

**Lane G** (merged as `0e861ff425`): the guard's closed list of removed `_bmad/` paths grows from 12 to 29 with the
Skill Forge files an apply removed (`04d9ccc40c`; `_bmad/render/.gitignore` stays off it, since the v7 render folder
still holds that file), and a Python file that spells a store path, an `tickets.toml` or a sprint-status file by `+`
of constants is read (`83515e7acb`; every tracked Python file is a candidate, about two seconds more on the real
tree).

**Lane F** (`0d4b432657`, merged as `e1a20964fd`): three tests hold the fresh-clone proof's readiness guard (`all`,
not `any`), its dispatch phase's call of it and its check timeout, each red on the planted change first; they close
Story 165.12's three low deferrals.

**The freeze line** left `AGENTS.md` in `1d1f440c6b`, the way `a9b5ec8842` added it, under operator ruling (cy) of
2026-12-18, 'Approve one-line removal (Recommended)', with its provenance stamp and scribe's `Surface reconcile` line;
the freeze test (6), scribe's parity and memlog tests (231) and governance-currency passed after it.

The session hook refused two push forms, and the trial pushed by literal local paths.

**The lead's joins:** six pages re-verified against lane M's sources (`b8d70db5e6`); the cutover script and the
guard's baseline listed among Tier 3's readers (`54dd0ee0fd`); the pixi tasks page regenerated after the task
descriptions moved (`a4107e3084`); the regression net's baseline reason names the archived Spec (`1fc387983d`); nine
pages re-verified against the descriptions and filters the reasons sweep moved (`3393ca6383`).

**The gates** of the table (a full-scope `pr-preflight` and `detectors-ci` on the head, and both again in the fresh
clone of Story 165.12 with the lock and layout checks) are the lead's runs after this close.

### Reviews and `done`, 2026-12-18 (the lead session)

- **Review 1** (a separate session; lane A and the freeze line's removal): PASS. As the reviewer measured: `deps` reads
  80 Deps, 79 `done` and 139.24; the copy, `verify` and `restore` were probed (twelve planted differences exit 1,
  nothing written in the repository, seven bad destinations exit 2); the session hook denies each deletion form of
  `pre-bmad-v7` and over-matches no sibling tag; 35 of 38 mutants killed. Its deferrals were fixed now by lane A2
  (seven commits `3e7ac1cdf6` to `be96739fab`, merged as `634dc4b08c`; 149 passed): the runbook test holds each
  operator step's own mark; the freeze test reads `GEMINI.md` and the Copilot instructions too; the `deps` message
  counts 79 of the 80; `restore` checks every live folder before it moves one; a copy destination inside any git work
  tree is refused; the copy step names `--date`. The team-memory record that states the freeze is the one it left for
  after the merge (scribe's; a deferral above).
- **The trial record's review** (a separate session): PASS, every cell true, the isolation held (no tag in a shared
  repository; GitHub and `~/.bmad-loops` untouched). Four of its deferrals went to lane A2's runbook wording; B's own
  checks against its pin stay a deferral (the operator's, in B); the trial ran on `58ab8fe2ec`, and the later changes
  touch no lock, `_bmad/` or skill tree, so it was not run again.
- **Review 2** (lane M): SEND BACK, on reasons only: every behaviour change of lane M correct, 15 of 17 mutants killed,
  the suites as the builder measured them. Three reason groups were false (the provenance-map reasons of marshal's
  superseded skill versions and the 0.1.5 snippet's tail; an incidental `tickets.toml` in two verification tests; the
  spec-surface baseline's "each carried"), and lane R fixed them. Its deferrals are in the list above, at the
  severities it set; its note on `referenced_deps` joins the open DW-marshal-139-17-5.
- As the reviewer measured: `tests/scripts` 3995 passed, scribe 585 and 459, steward's package half 2984, its live
  half 2380 with the three trigger-map failures. The reasons of atlas, doctor, herald, mason and warden were in no
  review's share, so lane R read every table.
- Suites as the lane measured: steward 2984 and 2458, marshal 14013 and 702, `tests/scripts` 3995, doctor live 1632,
  herald live 834, mason live 86. **Lane T** (`ab3ff1c389`, `ce69c5de70`, merged as `6f2c075962`), under decision L3:
  the seven tier C team-memory rules that named a retired artifact are re-pointed, each Why paragraph left as written,
  and the retired-names list's kept reasons name marshal Story 139.24 alone; scribe 585 and 459, team-memory meta 76.
- **The one re-review** (operator ruling (bx)): SEND BACK on eleven reasons, the provenance-map reasons of superseded
  atlas, mason and warden skill versions and doctor's 0.1.8 called an earlier version among them; every earlier fix
  clear; about 30 mutants killed; the suites green (`tests/scripts` 4015; steward 2951, 33, 2383 and 75; the trigger
  map 69; marshal live 713; scribe 585 and 459). Ruling (bx)'s review budget being spent, the lead applied the
  reviewer's fixes as written (`5abda743ed`), read the guard at exit 0, and re-verified the nine pages the sweep moved
  (`3393ca6383`, docs-currency exit 0). Its three remaining deferrals are the last three above.
- **Decisions of the lead session** (2026-12-18, under the operator's standing word 'Pre-approve, keep final gate
  (Recommended)', ruling (cd); not the operator's words): **L1**, marshal Story 139.24 runs after the merge as its own
  Story, as herald's 74.6 does, and the runbook's Deps check names both; **L2**, a baseline reason rests on one of the
  four grounds and never on a deferral; **L3**, the seven tier C team-memory rules are re-pointed now (lane T).
- **The operator:** ruling (cy), 'Approve one-line removal (Recommended)'; and on 2026-12-18, "keep going, merge when all
  hold", which the lead reads as ruling (cx) restated for this Story's pull request and the execution branch's merge.
- **Landed** on the Story branch `bmad-v7-story-165-9-2026-12-18`, cut at `9964cfdb92`, by the lane merges
  `e1a20964fd` (F), `915c915f28` (S), `c288664df0` (A), `58ab8fe2ec` (M), `0e861ff425` (G), `6ee789afa1` (the trial),
  `634dc4b08c` (A2), `49521e6e9a` (R) and `6f2c075962` (T), and the lead's commits `1d1f440c6b`, `2f38c2caef`,
  `6aa164ac3a`, `b8d70db5e6`, `54dd0ee0fd`, `a4107e3084`, `1fc387983d`, `5abda743ed` and `3393ca6383`. It is the last
  Story of the move; Epic 165's ticket reads `done` with this close.
- **Open:** 22 deferrals (above), 3 medium and 19 low; DW-steward-165-4-3, the guard's documented limit (a name, a
  `.format` or a `%` pattern, a non-Python file built from parts), stays open; marshal Story 139.24 and herald Story 74.6
  run after the merge; the tag, the Tier-3 copy, the merge, the ruleset change on GitHub and B's re-pin are the
  operator's; the gates are the lead's.

## Covers

The entry covers `STEWRD-REQ-72` (FR-73).
