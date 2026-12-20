---
title: '165.4: a guard names every reference to a v6 planning path'
type: feature
ticket: 4
created: '2026-12-12'
status: done
story: 165-4-a-guard-names-every-reference-to-a-v6-planning-path
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check, gate or hook that judges; a gated gate is a silent green (spec-feature-flag-governance Q1; roster list)
surface: ["scripts/v6_planning_path_check.py", "scripts/v6_planning_path_baseline.toml", "tests/scripts/test_v6_planning_path_check.py", "pixi.toml", "docs/reference/detectors.md", "docs/how-to/pixi-tasks.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - src/shared/packages/pyforge-steward/tests/meta/test_no_station_assumes_local_recipes.py
  - scripts/detectors.py
  - scripts/planning_freeze_check.py
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
warnings: []
deferred:
  - summary: >-
      A string expression after an assignment (an attribute docstring) is read as code, so a dated comment that names a
      v6 path in that form is a finding; herald's `webhook.py` is baselined only for one
    evidence: >-
      2026-12-12, the separate review of Story 165.4. `scripts/v6_planning_path_check.py` `python_findings` collects as
      docstrings only the first expression of a module, class or function; `src/shared/packages/pyforge-herald/src/pyforge/herald/webhook.py`
      line 181 is the string that follows `ON_PR_CLOSE_PATH` and names `epics.md`. Owner: herald Story 74.6.
    location: scripts/v6_planning_path_check.py:273
    severity: low
  - summary: >-
      `REMOVED_BMAD` omits `_bmad/render/.gitignore` and fourteen `_bmad/skf/*` files that the cleanup of Story 164.2
      also deleted, so a path that comes back there would not be named
    evidence: >-
      2026-12-12, the separate review of Story 165.4. `scripts/v6_planning_path_check.py` `REMOVED_BMAD` lists twelve
      paths; the review's read of `git log --diff-filter=D -- _bmad` found these as well. Owner: steward Story 165.9,
      which reviews the baseline's closed list.
    location: scripts/v6_planning_path_check.py:73
    severity: low
  - summary: >-
      The guard reads no reference that a non-Python file builds from parts, and no Python reference built from a
      constant held in a name, a `.format` pattern or a `%` pattern; none is on the real tree
    evidence: >-
      2026-12-12, the separate review of Story 165.4, kept by the narrow re-review. `python_findings` reads constants,
      f-strings, `/` joins, `Path`, `join`, `joinpath` and `+` of constants; the module docstring says what is not read.
      Owner: steward Story 165.9.
    location: scripts/v6_planning_path_check.py:250
    severity: low
  - summary: >-
      A reference built as `"epics" + ".md"` or `"planning" + "-artifacts"` is unread, because the prefilter wants the
      literal or a harness or `_bmad` hint; none is on the real tree
    evidence: >-
      2026-12-12, the narrow re-review of Story 165.4's fix. `scripts/v6_planning_path_check.py` `python_findings` returns
      no findings when `_kinds_in(text)` and `_may_join(text)` are both false. Owner: steward Story 165.9.
    location: scripts/v6_planning_path_check.py:251
    severity: low
  - summary: >-
      No entry of the baseline carries a written reason that names herald Story 74.6, though herald's `webhook.py` entry
      is held only for the dated comment of the first deferral and that Story is its owner
    evidence: >-
      2026-12-12, the separate review of Story 165.4. `scripts/v6_planning_path_baseline.toml` holds the entry
      `src/shared/packages/pyforge-herald/src/pyforge/herald/webhook.py` with an empty reason, and no line of the file
      names Story 74.6. Owner: herald Story 74.6.
    location: scripts/v6_planning_path_baseline.toml:280
    severity: low
---

# 165.4: a guard names every reference to a v6 planning path

<intent-contract>

## Intent

**Problem:** the move re-points references to the v6 planning store and to skill paths under a harness folder in
five lanes, and nothing checks that every share is done. Upstream's guide lists only literal references; a path built
from a pattern, an f-string or parts, a glob, a workflow filter or a task command is missed.

**Approach:** a repository-scope detector, `scripts/v6_planning_path_check.py` (`DETECTOR = {"scope": "repo"}`, pixi
task `v6-planning-path-check`, so `detectors-ci` runs it on every change), reads every tracked file outside the dated
records and names each reference by file and line. A Python file is read with `ast` (string constants, f-strings,
`/` joins, `Path(...)`/`join(...)` calls and adjacent list items; never a comment or a docstring, as the pattern test
`test_no_station_assumes_local_recipes.py` holds); every other text file line by line, comments included. A baseline,
`scripts/v6_planning_path_baseline.toml`, names the files that hold a reference when it lands, grouped by the lane that
owns each file (`[lane.<station>]`, each file mapped to its written reason, empty until one is given). An entry whose
file no longer holds a reference fails, so the baseline only shrinks; `--prune` removes such entries and adds none.

Ledger key: `165-4-a-guard-names-every-reference-to-a-v6-planning-path`. Type / Effort / Deps: feature / M / S-164.3,
S-164.4. Flag: `flag-exempt: detector-or-gate`.

### Readings this Story makes

1. **The form is a detector**, not a meta-test: a repository-scope guard must run on a change to any lane's files, and
   a station meta-test runs only when its station's job fires. It is registered the way doctor's aggregator discovers
   one (a `scripts/*_check.py` with a `DETECTOR` declaration and a pixi task).
2. **What a reference is** (each a kind the finding names): `planning-artifacts` (the v6 store; Tier 3's
   `implementation-artifacts` stays, by ruling (ae), and is not one); `epics.md`; `sprint-status`; a store `SPEC.md`
   (`spec-<name>/SPEC.md`); a `_bmad/` path the cleanup of Story 164.2 removed (read from `git log --diff-filter=D --
   _bmad`; the test holds that none of them is tracked again); `.claude/skills` or `.devin/skills`, written out or
   joined from parts.
3. **What is never read** (a dated record): anything under a folder named `archive` or `archive-*` or `retros`, a Dream
   (`docs/dreams/`), a memlog, a retro, a changelog, and the program store itself (found through
   `pyforge.core.planning_store.store_root`), whose plans and initiatives are the record the move keeps.
4. **The lane of a file** at seeding: the station whose package, skill or persona it is; `conda-forge-expert` and the
   `mason-*` skills are mason's; the locked BMAD skills, the workflows, `pixi.toml` and the shared files no station
   owns are steward's (Stories 165.5 and 165.11). Atlas's, mason's and warden's groups are carried by steward's Story
   165.6. A lane may move an entry to another group; the guard reads every group.
5. **Reasons at landing:** only the entries the And names get a reason here (the check and its test, the lock check
   and the layout check and move script of Stories 164.1 and 164.9, scribe's parity table, the planning-freeze check
   and its test, bmad-loop's three skills); every other entry is empty for its lane to clear or reason.

### Living CAP citations

- STEWRD-CAP-197 (the guard); FR-71; in the kind of STEWRD-CAP-152 and STEWRD-CAP-187.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red (the rule removed or on a planted input); keep its log in the lane's scratch
  folder.
- Reach the store through `pyforge.core.planning_store`; no store literal in the check.

**Never:**
- Never edit a file the baseline names to make the guard green; never weaken a test.
- Never edit a `SPEC.md`, memlog, initiative ticket, ledger, `tickets.toml` or the capability ledger.

## Acceptance Criteria

**Given** upstream's guide lists a reference outside the store and never edits it; the rehearsal's counts (warden 163
literal lines in 44 files and 241 pattern-built lines in 140 files; 6,560 lines in 1,343 tracked files naming
`.claude/skills`), counted again at build
**When** a guard reads executable and configuration text across the tracked tree for a v6 store path, an `epics.md`,
a `sprint-status` file, a store `SPEC.md`, a removed `_bmad/` file and a skill path under a harness folder; starts from
a baseline by file; and never reads a dated record
**Then** it exits 0 with its baseline and exits 1, naming file and line, on a planted literal path, f-string, glob,
`epics.md` read, `.claude/skills/<name>/` path and a path joining `.claude` and `skills` from parts; it exits 0 on the
same text under `archive/`, in a Dream, in a memlog and in a retro; a stale baseline entry fails; the baseline is
grouped by lane
**And** it is green the day it lands and reds no lane; steward's suite passes in `pyforge-steward` but for the ids
failing at the start commit

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_v6_planning_path_check.py -q -p no:cacheprovider`
- `pixi run --frozen -e pyforge-guild v6-planning-path-check` exits 0.
- Both halves of steward's suite, each pytest call by hand: no failing id that did not fail at `789b56a144`.
- `pixi run --frozen -e pyforge-guild lint-types` exits 0; `tests/scripts/test_planning_store_has_one_resolver.py`
  names no file of this Story.

</intent-contract>

## Binding

- Capability: STEWRD-CAP-197; FR-71.
- Epic: Epic 165, wave 2 of the execution branch; branch `v7-w2-steward-g`, cut from the folded wave tip `789b56a144`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted-tree rules read it.
- Spec surface, initiative text, the ticket's status and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on branch `v7-w2-steward-g` from `789b56a144`; status `in-review`. The lead's separate review judges it.

**What changed** (commits `491b06fa2c` the guard, `86de36d8e8` the generated pages):

- `scripts/v6_planning_path_check.py`: the detector (`DETECTOR = {"scope": "repo"}`; exit 0, 1, 2). `git grep` picks
  the candidate files among the tracked ones (`PREFILTER`), so only those are read; a Python file is parsed in one
  `ast` walk, and only when its text could hold a reference or a join. The store prefix comes from
  `pyforge.core.planning_store.store_root`, loaded from the tree as `scripts/bmad_tea_playwright.py` does.
- `scripts/v6_planning_path_baseline.toml`: 1,071 files in eight lanes (atlas 37, doctor 166, herald 115, marshal
  187, mason 54, scribe 85, steward 391, warden 36); 16 carry a reason (the guard and its test, the lock check and its
  test, the move script and its test, the planning-freeze check and its test, scribe's parity test, and bmad-loop's
  seven matching files). Seeded once by `seed_baseline.py` in the lane's scratch folder (the lane rules of reading 4;
  `scripts/cfe_rebuild_guard_check.py`, which mason's surface claims, moved to steward, since Stories 164.11 and
  165.11 rewrite its lines).
- `pixi.toml`: the task `v6-planning-path-check` in `guild-tasks`; its description names no reference itself.
- `tests/scripts/test_v6_planning_path_check.py`: 32 tests (14 planted kinds, 9 dated records, prose, Tier 3 and the
  real tree, stale and untracked entries, `--prune`, a file in two lanes, the removed `_bmad/` list untracked, the
  lanes, the registration, the live run).
- `docs/reference/detectors.md` and `docs/how-to/pixi-tasks.md` regenerated by their generators (`docs/map.yaml`'s
  stamp reverted). The detectors page now also prints the registry gap `scripts/bmad_v7_fold_check.py` that was
  already on the tree (the `deferred:` entry).

**Measured at build** (Given, counted again): the guard names 9,159 lines in 1,071 tracked files outside the dated
records: v6 store path 4,264, skill path under a harness folder 2,162 (447 files; 1,841 lines in 283 files outside
markdown), store `SPEC.md` 1,287, `sprint-status` 675, `epics.md` 612, removed `_bmad/` file 159. Files whose path
names warden: 49, with 160 lines. The rehearsal's counts were grep counts over every file (dated records and the
store included), so they are larger by construction.

**Each Then, its test, its red log** (logs under the lane's scratch folder, `red/`):

- exits 1 naming `path:line` on each planted kind (literal, f-string, format pattern, Python glob, workflow glob,
  `epics.md` read, `sprint-status` task, store `SPEC.md`, removed `_bmad/` file, `.claude/skills/<name>/`, a
  `.devin/skills` filter, `.claude`+`skills` joined by `/`, by `os.path.join`, in a list):
  `test_a_planted_reference_exits_1_naming_file_and_line[*]`, red with the rules removed
  (`red/165-4-rules-removed.log`, 16 failed).
- exits 0 on the same text under `archive/`, `archive-v6/`, a Dream, a memlog, a retro in `retros/` (the build also
  hid any file with `retro` in its name; that was wrong, see *Fix after review*), a changelog, a date-named file and the
  program store: `test_the_same_text_in_a_dated_record_exits_0[*]`, and a Python
  comment or docstring is no reference: red with `is_dated` returning false and Python read line by line
  (`red/165-4-dated-and-prose.log`, 9 failed).
- a stale entry (file clean or untracked) fails and `--prune` only removes: the two baseline tests, red with the
  stale rule removed (`red/165-4-rules-removed.log`).
- grouped by lane, registered, green on the tree: the three last tests, red before the baseline and the task existed
  (`red/165-4-no-baseline-no-task.log`, 3 failed).
- Green: `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_v6_planning_path_check.py -q` 32 passed;
  `pixi run --frozen -e pyforge-guild v6-planning-path-check` exit 0.

**Bar** (start `789b56a144`, final `86de36d8e8`; ids in the lane's scratch folder, `bar/start` and `bar/s1654`):
steward package half exit 1, the same 1 failing id as the start (`test_upgrade_native_path_spot_checks`), and its
second call exit 0; live half exit 1, the same 99 ids as the start, its second call exit 0; no new id, none repaired.
Core's ratchet 18 passed; the trigger-map test's failures are the start's and name no file of this Story; the store
guard fails as at the start, on the fold's three scripts only; `lint-types`, `skill-lock-check` and
`steward-share-tree-test` exit 0; `test-ci-meta` the same 8 failing ids as the start.

**Not run:** `detectors-ci` and `pr-preflight` (the lead's). The lanes the guard's discovery touches,
`tests/scripts/test_detectors_task_match.py`, fail before and after on the fold's `bmad_v7_fold_check.py` alone.

### Fix after review, 2026-12-16

The lead's separate review sent the Story back with two findings. Both are fixed on lane `v7-w2-steward-g-fix`, cut
from `cf970d93ac` (commits `a0eacfe7e5`, joined parts; `cf0ae41637`, the retro rule). Status stays `in-review`; the
reviewer re-reviews.

- **SEND BACK 1, a joined path was read only when it began from a bare name.** `_part()` turned every call into a
  placeholder, so `Path(".claude") / "skills"`, `Path(".claude").joinpath("skills")` and `".claude" + "/skills/x"` went
  unread, and the module docstring claimed the first. Now `_parts()` flattens `Path`, `PurePath`, `PurePosixPath`,
  `PosixPath`, `join` and `joinpath` calls (the receiver of a `.joinpath` is a part too) and `+` of string constants,
  and the prefilter `_may_join` asks for `skills` unquoted (`".claude" + "/skills/x"` holds no quoted `"skills"`).
  Tests, each red first on the untouched guard (`red/sb1-sb2-tests-first.log`: 11 failed, 7 of them these): the planted
  kinds `harness head built by Path, then joined by /`, `... then joinpath`, `joinpath chained one part at a time`,
  `joinpath on a name`, `harness parts joined by +`, `... in three pieces` and `removed _bmad file built with Path`.
  Two tests guard the fix against over-reach and were green before it:
  `test_joined_parts_that_name_no_v6_path_exit_0` (`.claude/hooks`, `.agents/skills`, `str.join`) and
  `test_a_reference_one_piece_holds_whole_is_named_on_that_piece_only` (a `Path(` call or a `+` chain whose constant
  sits on a later line is named once, on the constant's line, as before; red with the mutant that also names the call's
  line, `red/one-piece-holds-whole-duplicate-lines-mutant.log`). The docstring now claims only what is caught.
- **SEND BACK 2, the by-name retro rule hid live files.** `is_dated()` read any file whose name held a hyphen-delimited
  `retro` as a dated record: seven live files, four of them holding a reference. The rule is gone: a retro is a dated
  record only in a `retros` folder (or when a path part begins with its date). `test_a_file_named_retro_outside_a_retros_folder_is_read`
  (four names, one of them `.claude/memory/feedback/bmad-runs-cfe-retro.md`) was red first (4 failed). The four files
  that hold a reference enter `[lane.scribe]` of the baseline, in sort order and with no reason:
  `.claude/memory/feedback/a-pyproject-edit-needs-a-station-retro.md`, `bmad-runs-cfe-retro.md`,
  `commit-cfe-surface-changes-alone-under-a-retro-subject.md` and
  `renumber-a-cfe-retro-that-lands-second-on-one-version.md`. The baseline is 1,075 files (scribe 89); these four are
  its only change.
- **What the guard now catches in Python**, beside what the build listed: `Path(".claude") / "skills"` and any
  `Path`/`PurePath` head, `Path(".claude").joinpath("skills", "x")` and a chain of `.joinpath` calls, `joinpath` on a
  name, `".claude" + "/skills/x"` and a `+` of three pieces, `Path("_bmad") / "bmm"`. **Not read** (the docstring says
  so): a part held in a name (`H = ".claude"`), `.format` and `%` patterns.
- **Real tree:** `pixi run --frozen -e pyforge-guild v6-planning-path-check` exits 0. Its findings differ from the
  build's guard by the findings of those four files (the re-review counted 9,159 findings in 1,071 files before the
  fix and 9,165 in 1,075 after it); the reading of a call or a `+` named no other line.
- **Mutants**, on a scratch copy restored after each run: the flattening removed turns 8 planted cases red (the 7 above
  and `harness parts joined by a call`); the by-name rule restored turns the four retro cases red. The untouched copy
  passes the same 48 tests (47 without the live test).
- **Bar**, start `cf970d93ac`, final the commit before this plan's: `tests/scripts` in `pyforge-ci` 11 failed, the same
  ids as at the start, 2158 passed beside 2142 (the 16 tests added); the steward live half the same 99 ids, its second
  call exit 0; the core ratchet 18 passed; the steward ratchet the same 8 failing ids; `lint-types` and the guard's
  task exit 0; no id new, none repaired.

### Reviews and `done`, 2026-12-12 (the lead session)

Two review rounds, both by one reviewer (`a74824022761500f1`). The first, on lane `v7-w2-steward-g`
(`789b56a144..cf970d93ac`), sent the Story back on two findings. SB1: a joined path was read only when it began from a
bare name, so `Path(".claude") / "skills"`, `.joinpath`, `"+"` of constants and `os.path.join` with a name were missed,
though the module docstring claimed the first. SB2: the by-name retro rule hid seven live files, four of them holding a
real reference (team-memory records under `.claude/memory/feedback/`). The lead session had a fix session
(`aa35335f47a8758a8`, lane `v7-w2-steward-g-fix`, `cf970d93ac..b2527aa885`) make both. The narrow re-review passed it, so
`review_loop_iteration` is 2.

Measures, as the reviewers took them. First round: the real tree exits 0; the baseline is honest (1,071 files, 32 sampled,
0 stale); `--prune` is exact; of 20 mutants 19 went red; the suites hold the same ids (steward package half 1, live
half 98, `tests/scripts` 13, the ratchets the same); `lint-types` exit 0. Re-review: all eight missed forms are caught or
honestly listed as not read (a part held in a name, `.format`, `%`); the guard's tests 48 passed (47 without the live
test); the pixi task exits 0; 7 mutants each went red; the fixer's two additions hide nothing (6,000 fuzzed expressions,
none hidden); the baseline gained exactly four `[lane.scribe]` entries. The fixer's logs read 11 failing ids in
`tests/scripts` at the start and at the end, the same ids; the re-review counted 13 at both ends in its own run, and
neither file names the two extra ids. The guard costs 31 s of wall time at a load of 46 (the first review's note; no
action).

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The build's decisions 1 to 3 are accepted as recommended. (1) Story 165.5's Then reads as 'no entry without a written
   reason'; the review adds that if 165.5 gives a file of steward's package a reason, its Then 'names no file of
   `src/shared/packages/pyforge-steward`' needs the same change of words, which Story 165.5 owns. (2) The conversion and
   fold scripts and the locked upstream skills carry the reason 'must name the v6 store or a harness folder to do its
   work'; this extends the And's closed list and is reviewable at Story 165.9, and the 165.5 build writes the reasons of
   the steward lane's entries. (3) The live test, about 45 s inside `pyforge-doctor-scripts-test`, is acceptable.
2. The build's one `deferred:` entry, the fold's `scripts/bmad_v7_fold_check.py` declaring no `DETECTOR`, is closed by the
   lead session's commit `931f5ec889` (the file now reads `DETECTOR = None` at line 41), so it is replaced here by the
   review's five low deferrals: herald Story 74.6 owns two (the attribute docstring, and a reason that names it) and
   steward Story 165.9 owns three (the removed `_bmad/` list, the forms the guard does not read, and the
   `"epics" + ".md"` forms). The review's cost note is information only and is no entry.
3. The review's close texts are done as follows. (i) The detectors page still prints a stale 'Registry gaps' row for
   `scripts/bmad_v7_fold_check.py`; it is regenerated in the integration change, which is the lead session's. (ii) The
   guard's three files, `scripts/v6_planning_path_check.py`, `scripts/v6_planning_path_baseline.toml` and
   `tests/scripts/test_v6_planning_path_check.py`, are on no initiative's surface and not on
   `scripts/spec_surface_allowlist.txt`: the reconcile line is on the initiative's memlog, and the surface or allowlist
   lines are the integration change's (no scoped stamp is run here). (iii) The retro rule is tested only inside `retros/`;
   the fix section above lists the `Path(...)` heads, `.joinpath` and `+` as caught, and this close corrects two of its
   sentences (the untouched copy passes 48 tests, and the findings totals are the re-review's).
4. No capability text moves and no status tag changes: STEWRD-CAP-197 carries no tag for this Story. The ledger row
   `pyforge-steward:STEWRD-CAP-197` now names this Story as done on the execution branch. The oracle map's row for
   STEWRD-CAP-197 and STEWRD-CAP-198, which still reads 'unbuilt', is the lead session's to write; the rows proposed are in the
   hand-back of this close.

Landed on the wave's branch by cherry-pick: lane `v7-w2-steward-g-fix`, 8 picks, `f59bb68a68` (the plan, ready for
development) to `312f2ded2f` (the plan's record of the fix). The lead session's commit `d2156230f9` then pruned 25
baseline entries that other landed Stories had cleared and put the fold-dating test of doctor Story 83.10 into
`[lane.doctor]` with its reason; the guard went from exit 1 to exit 0 (without that entry it stays at exit 1). The
guard's tests passed (48) and the repair changed nothing.

Stays open: five low deferrals (herald Story 74.6, two; steward Story 165.9, three); the reading note for Story 165.5; the
regeneration of the detectors page and the surface or allowlist lines for the guard's three files, both the lead session's
at integration; the oracle-map row. No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: written by the build session of lane `steward-g`; built and moved to `in-review` the same day.
- 2026-12-16: the review's two findings fixed on lane `v7-w2-steward-g-fix`; the Result's claim about the retro rule corrected.
- 2026-12-12: `done`, closed by the lead session after two review rounds (a send-back and its narrow re-review, passed by
  the second; `review_loop_iteration` is 2). The build's closed `deferred:` entry is replaced by the review's five low
  deferrals; two sentences of the fix section are corrected; the Result's last part holds the reviews, the lead
  session's decisions and what stays open.

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-70` (FR-71). Restored on the evidence of `archive-v6/epics.md` line 12026, the archived Story 165.4's `**FR/AD:**` field: spec-pyforge-steward CAP-197 (the guard); FR-71; in the kind of spec-pyforge-steward CAP-152 and CAP-187; no AD moves
