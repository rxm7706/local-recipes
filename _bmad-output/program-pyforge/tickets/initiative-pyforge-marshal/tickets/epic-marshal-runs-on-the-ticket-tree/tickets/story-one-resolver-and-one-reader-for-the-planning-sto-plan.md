---
title: '139.1: one resolver and one reader for the planning store, in pyforge-core'
type: chore
ticket: 1
created: '2026-12-12'
status: done
story: 139-1-one-resolver-and-one-reader-for-the-planning-store-in-pyforge-core
spec: spec-pyforge-core
difficulty: 'high'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py", "src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py", "src/shared/packages/pyforge-core/tests/unit/test_planning_store.py", "src/shared/packages/pyforge-core/tests/unit/test_ticket_tree.py", "src/shared/packages/pyforge-core/tests/unit/test_ticket_tree_reads_the_tracked_store.py", "src/shared/packages/pyforge-core/tests/meta/test_public_contract.py", "src/shared/packages/pyforge-core/README.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-core/contract.md", "src/shared/packages/pyforge-core/tests/by_path/read_fixture_store.py", "src/shared/packages/pyforge-core/tests/fixtures/ticket_store/", "tests/scripts/test_planning_store_has_one_resolver.py", "tests/scripts/scripts-lib-test.txt", ".github/workflows/pyforge-station-tests.yml", "src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py", "docs/reference/github-workflows.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-core/contract.md
  - docs/dreams/pyforge-steward.md
  - docs/dreams/pyforge-marshal.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - _bmad/method/scripts/tickets.py
  - .agents/skills/bmad-agent-po/assets/tickets-template.toml
warnings: []
deferred:
  - summary: >-
      `uv` is in neither the `pyforge-core` environment nor the CI job that runs core's live test, and
      `pyforge.core.ticket_tree` starts `uv run` for the ticket tree's script, so a runner that carries no `uv` fails
      the core live test, which no longer skips.
    evidence: |-
      2026-12-12, the separate review of Story 139.1. `pixi.toml:3281` opens `[feature.pyforge-core.dependencies]` and
      lists no `uv`; the job `core-live-test` in `.github/workflows/pyforge-station-tests.yml` (lines 777 to 792) has no
      step that sets `uv` up. The re-review found the exposure wider than at the first review: the live test
      `test_ticket_tree_reads_the_tracked_store.py` no longer skips, so a CI runner without `uv` fails that job. The
      owner is steward Story 164.16 (`uv` is in each environment that runs a ticket script), minted 2026-12-12 in the
      steward initiative with the prerequisites marshal 139.1 and 139.3. The kit's half of the same gap is in the plan
      of Story 139.3.
    location: pixi.toml:3281
    severity: medium
  - summary: >-
      `read_statuses` and the other calls that run the ticket tree's script read every exit 2 as the script's
      refusal and raise `TicketStoreRefused`, so a failure of `uv` itself that exits 2 reads as a refusal carrying
      `uv`'s text.
    evidence: |-
      2026-12-12, the separate review of Story 139.1 (unchanged at the re-review). The test of the exit code is
      `if result.returncode == _EXIT_REFUSED:` in `src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py`
      at line 349. No owner Story is named in the review or in the running notes.
    location: src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:349
    severity: low
  - summary: >-
      The script run in `pyforge.core.ticket_tree` has no time limit, so a script that hangs holds the caller.
    evidence: |-
      2026-12-12, the separate review of Story 139.1 (unchanged at the re-review). The call at line 344 of
      `src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py` passes no timeout to the process seam, which
      takes one (`src/shared/packages/pyforge-core/src/pyforge/core/process.py:227-232`). No owner Story is named in
      the review or in the running notes.
    location: src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:344
    severity: low
---

<intent-contract>

## Intent

**Problem:** after the move every station must find its stories in one BMAD v7 program store, `program-pyforge`, with
nine initiatives (the eight stations and the guild's), and read their statuses, without each station building the
path, parsing the tree or depending on which initiative a checkout calls active (v7's `core.active_initiative` is one
value for a checkout; this estate selects a station per invocation with `BMAD_ACTIVE_PROJECT`).

A stdlib guard in `tests/scripts/` reds any other Python file that holds the store's names. The tests come first, red.

Ledger key: `139-1-one-resolver-and-one-reader-for-the-planning-store-in-pyforge-core`. Type / Effort / Deps: chore /
L / steward:S-164.2 (done; setup laid `_bmad/method/scripts/tickets.py`), steward:S-164.3 (the program store, for the
live-tree half; not on this branch). Flag: none (a chore).

### Readings this Story makes

1. **The order of the build (the lead session's decision under ruling (cd), not the operator's words).** Story
   164.3 is built beside this lane, so the program store does not exist on this tree. Everything that does not need
   the live store is built now: both modules, their unit tests on written trees and a fake runner, the by-path script
   and its tracked fixture, the contract, the README and the guard. The live-tree test is written and runs once the
   store is on the tree (*Waits on the live store*, below); the Story stays `in-progress` until it does.
2. **The live-tree test is its own module.** The Story's Then asks `test_ticket_tree.py` to exit 0 from a copy of the
   package alone, and a test that runs the script on the tracked store cannot. As
   `test_roster_matches_the_guild_roster.py` and `test_league_measure_reads_the_tracked_catalog.py` do, it is a
   separate module under `tests/unit/` marked `live_tree`: `test_ticket_tree_reads_the_tracked_store.py`. It is
   outside the Story's minted Surface (added to `surface:` here). The skip is the visible form of the wait: the AC
   reads `skipped == 0`.
3. **The guild initiative before Story 164.10.** Story 164.3 lays the guild initiative holding no epic. The live test
   runs `status` and `program_status` on all nine; `NOT_YET_FOLDED = {"guild"}` names it as not yet folded, and the
   case that finds a reference asserts it holds none, so once Story 164.10 folds the four Specs the case reds until the
   name is removed, and the cases cover nine from then on.
4. **Seven public names in the resolver.** The Story's And says the resolver's six public names stay six, meaning no
   seventh function for a Spec's companions; CORE-CAP-16 names the exception the resolver raises, `PlanningStoreError` (a
   `PyforgeError`). The module binds the six functions and that class, and nothing else public: every constant is
   private. A test pins the seven. *For the lead:* if "six stay six" is meant to count the class, the class moves to
   `pyforge.core.errors` (off this Surface) and the test changes with it.
5. Each command function takes a keyword-only `runner` (a `ProcessPort`; default the leaf's `PosixProcess`), the seam
   the fake runner of the Then needs. Every name is in `contract.md`.
6. **What `read_statuses` reads.** CORE-CAP-17 names the plan's `status` and the story file's `id`. The installed script
   also reads a story file's own `status` when no plan joins it (`load_folder`, `tickets.py` 7.2.1) and reads a plan
   whose status is not a ticket status as `blocked`; the Then holds that `read_statuses` gives the status the script's
   row gives for every ticket, so the reader follows both. Its status is the plan's, else the story file's, else
   `backlog` when a story file (or an empty-status plan) exists and `planned` when none does. A plan joins by its
   `ticket` (an entry id, or a story file's stem); a plan that names nothing is skipped, as the script skips it; two
   plans for one ticket, a story file whose frontmatter does not close, an unknown status in a story file, two entries
   with one id and a `tickets.toml` that does not parse raise `TicketTreeError`, as the script exits 1 on each. The
   reference is the one `find` resolves on the initiative (`<epic id>.<entry id>`; the id alone for an initiative that
   holds its entries directly; the file name for a story file under no listed epic). The comparison the live test
   makes is the row's `status`, else its `state`.
7. **`active_station` takes both forms.** CORE-CAP-16 asks for "`BMAD_ACTIVE_PROJECT` in each form": the variable's value is
   `pyforge-<station>`, and the short name is accepted too, both answering the short name. The value is stripped.
   `guild` and `pyforge-guild` raise, as the And rules. `initiative_dir` takes `guild` and refuses `pyforge-guild`
   (CORE-CAP-16 names `guild` alone); say so if `pyforge-guild` should be accepted.
8. **The guard.** It scans the tracked Python files (a `*.py`, or an extensionless file whose `#!` names python) under
   `src/shared/packages/<pkg>/src/`, `scripts/` and `.claude/hooks/`, nothing under a `tests/` folder, for a string
   constant (a docstring and each literal piece of an f-string among them; CORE-CAP-16 says "a string constant", with
   no exception for prose) holding `program-pyforge`, `initiative-pyforge-` or `method/scripts/tickets.py`. Stdlib
   only, so it runs in `pyforge-ci` with the rest of `tests/scripts` (the loop-home guard's lane), and
   `tests/scripts/scripts-lib-test.txt`, on the Surface, does not change: that file lists the files that need a
   library `pyforge-ci` lacks, and the guard needs none.
9. The builder is `lane-marshal-a/tools/build_core_fixture.sh` in the build's scratch folder; its commands are in
   *Result*.
10. **Facts that differ from the Story's Given (read at build).** The `site` environment now carries `uv`
    (`.pixi/envs/site/bin/uv` exists after `pixi install --frozen -e site`); it still has no installed `pyforge-core`
    (`importlib.util.find_spec("pyforge")` is `None` there). Nothing depends on it: `read_statuses` starts no process.
    `tickets.py` 7.2.1 prints its error as one JSON object on standard error (`{"error": …}`), exit 2 for
    `StoreRefusal` and exit 1 for a malformed tree, an unknown reference among them.

### Living CAP citations

- spec-pyforge-core:CORE-CAP-16 (ready 2026-12-06, re-derived 2026-12-07): the resolver and the guard.
- spec-pyforge-core:CORE-CAP-17 (ready 2026-12-06): the reader, the by-path script and the live-tree test.
- spec-pyforge-core:CORE-CAP-1, CORE-CAP-6, CORE-CAP-7 and CORE-CAP-12 (realized): the leaf constraint, the process seam the reader runs
  through, the sole-ownership pattern the guard follows, and the public contract. No AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red (on stub modules, on the contract before its edit, or on a planted input).
- Read every verdict from its exit code, never through a pipe; run `uv` with `UV_OFFLINE=1` so no run reaches the
  network.

**Never:**
- Never re-point a station's reader, a detector or a generator to the new modules (each is a later Story's).
- Never edit the initiative ticket, a memlog, `tickets.toml`, a ledger or a Dream; never fake a check that needs the live store.
- Never touch the store conversion's files (Stories 164.3, 164.4, 164.10) or the other lanes' Surfaces.

## Acceptance Criteria


**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-core pytest src/shared/packages/pyforge-core/tests/unit/test_planning_store.py src/shared/packages/pyforge-core/tests/unit/test_ticket_tree.py -q`, and the same two files from a copy of the package alone (`PYTHONPATH=<copy>/src`).
- `pixi run --frozen -e site python src/shared/packages/pyforge-core/tests/by_path/read_fixture_store.py` and `python -S -I src/shared/packages/pyforge-core/tests/by_path/read_fixture_store.py`.
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q`.
- `pixi run --frozen -e pyforge-core pyforge-core-test`, `pixi run --frozen -e pyforge-guild scripts-lib-test`, `pixi run --frozen -e pyforge-guild lint-types`.
- Waits on the live store: `UV_OFFLINE=1 pixi run --frozen -e pyforge-core pytest src/shared/packages/pyforge-core/tests/unit/test_ticket_tree_reads_the_tracked_store.py -q --junitxml=<log>.xml` exits 0 with `skipped == 0` in the report.

</intent-contract>

## Binding

- Capability: spec-pyforge-core:CORE-CAP-16 and CORE-CAP-17; FR-263, FR-264; works with CORE-CAP-1, CORE-CAP-6, CORE-CAP-7 and CORE-CAP-12; no AD
  moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the entries "Marshal runs on the ticket tree" (2026-12-06) and "The
  operator's answers reach marshal's part of the move" (2026-12-07); `docs/dreams/pyforge-steward.md`, rulings (ae),
  (ah), (ai), (bf) and, for the build, (cb) and (ce).
- Epic: Epic 139 of `spec-pyforge-marshal`'s epics, wave 2 of the execution branch; this lane's branch is
  `v7-w2-marshal-a`, cut from the wave's branch at `77ed14bd36`, building Stories 139.1, 139.3 and 139.7 in turn.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.
- Spec surface, ledger key, `tickets.toml` Status line and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on branch `v7-w2-marshal-a` from `77ed14bd36`: commit `57d8460379` (the build) and the commit that carries
this section (the live test finds its root without raising at import, so a copy of the package alone collects the
package half). Logs and junit reports are in the build's scratch folder, `lane-marshal-a/logs/`.

**Red first.**
- Both unit modules on stub modules (a scratch copy): 98 failed, 15 errors, 5 passed (`red-139-1-units.log`); the 5
  are shape tests a stub meets (the refusal is a `PyforgeError`, the roster is eight, the seven public names, the
  module opens no file, the two failures are distinct `PyforgeError`s).
- The guard: five mutants of its scan each red (hollow scan 4 failed; no stale-pin check, `tests/` scanned, any
  package file scanned, docstrings skipped: 1 failed each). On the live tree, a planted literal in a marshal module
  exits 1 naming `src/shared/packages/pyforge-marshal/src/pyforge/marshal/zz_planted_store.py:5`
  (`red-guard-planted.log`), and a planted stale pin exits 1 naming `scripts/fleet_picture.py: stale pin`
  (`red-guard-stale.log`); both plants were removed.
- `test_public_contract.py` on the contract before its edit: exit 1, 21 unlisted items, both modules, their 18 public
  names and `BMAD_ACTIVE_PROJECT (read)` (`red-139-1-contract.log`).
- The live test from a copy of the package alone: collection error before this section's commit
  (`red-139-1-copy-package-half.log`), 626 passed, 1 skipped after it.

**Green (each read from its exit code).**
- `test_planning_store.py` and `test_ticket_tree.py`: 118 passed in the worktree, and 118 passed from a copy of the
  package alone (`PYTHONPATH=<copy>/src`; junit 0 failures, 0 errors, 0 skipped).
- `read_fixture_store.py`: exit 0 under `python -S -I` and in `site` (`pixi run --frozen -e site python …`), and from
  a `git archive` of the commit, printing `marshal 1.1 done 1-1-build-the-resolver`, `marshal 1.2 backlog
  1-2-build-the-reader`, `marshal 1.3 planned -`, `marshal 2.1 blocked 2-1-park-the-loop-homes`, `guild (no
  tickets)`; `tickets.py status` exits 0 on that export's program and guild folders.
- The guard in `pyforge-ci`: 15 passed, exit 0 (`f1-guard`).
- `pyforge-core-test`: exit 0; package half 626 passed, 1 skipped; live half 2241 passed, 28 skipped, the 28 being
  this Story's live module waiting on the store (`f1-core`). Start commit: 504 passed, 1 skipped; 2241 passed.
- `lint-types`: exit 0 (`f1-lint`), after one `no-any-return` mypy finding in `ticket_tree.py` was fixed.
- `scripts-lib-test`: exit 1, 2 failed, 1473 passed, 2 skipped (`f1-scripts-lib`). Scribe's Story 44.3 repairs
  them.
- Marshal, both halves (ruling (p)): package half exit 1, 7 failed, 14085 passed, 17 skipped; live half exit 1,
  27 failed, 503 passed. Each failed list equals the start commit's (0 new, 0 fixed).

**Steward's trigger map.** Steward's live half, run at the session's end, found this Story's by-path test reading
outside its package and its live test handing the repo root on undeclared; both are fixed in Story 139.3's spec
commit, and one case stays red on the CI `changes` step (Story 139.3's spec, *Result* and `deferred:`). When steward
Story 164.3 lands the store, `_bmad-output/program-pyforge/**` joins this test's `ROOT_HANDOFF_INPUTS` entry and the
`core` list of `.github/workflows/pyforge-station-tests.yml`.

**Waits on the live store.** The store is not on this tree (steward Story 164.3 is built beside this lane), so the
live-tree module skips its 28 cases with the reason "waits on the live store". The check, once the converted store
is on the branch:

`UV_OFFLINE=1 pixi run --frozen -e pyforge-core pytest src/shared/packages/pyforge-core/tests/unit/test_ticket_tree_reads_the_tracked_store.py -q --junitxml=<log>.xml`

exits 0 with `skipped="0"` in the report (`UV_OFFLINE=1` only where `uv`'s cache already holds `pyyaml`). The Story
stays `in-progress` until it does.

### Reviews and `done`, 2026-12-12 (the lead session)

**Two review rounds.** The first separate review found every acceptance criterion of the built code met, and sent
Stories 139.1 and 139.3 back on one finding: three reads of the two live tests did not fire their jobs in
`.github/workflows/pyforge-station-tests.yml`, so one case of steward's trigger-map test was red. The fix lane
`v7-w2-marshal-a2` fixed it on the converted tree. The second round, the separate re-review of that lane at its head
`6714d70a6c`, passed both Stories with no send-back.

**What the re-review measured (the reviewer's figures).**
- The trigger map on the lane head: exit 1, 3 failed, 64 passed. `test_every_read_and_declared_glob_fires_its_job`
  passes. Five mutants of the workflow lines each turn a test red. The store fires `core` only.
- The live test `test_ticket_tree_reads_the_tracked_store.py`: 28 passed, 0 skipped. With the store moved away it gives
  28 errors.
- The reader equals the script's own reading of the tree on 2,273 tickets, with 0 differences. Nine reader-rule tests
  are each killed by a mutant. `TicketRow.story` and `.plan` show 0 mismatches on the real store (story set for 13
  tickets, plan set for 2,194); the join is read once, and five path mutants kill the four cases.
- The core package half: 640 passed, exit 0. The core live half: exit 1 with 4 ids, none new; the base had 6, two
  repaired. The store guard: 15 passed. `lint-types`: exit 0.

**The lead session's decisions on this Story**, made under the operator's standing word of 2026-12-11, 'Pre-approve,
keep final gate (Recommended)' (they are not the operator's words):
- The finding is fixed on the converted tree, with the part of this Story that waited on the store, and one re-review
  covers both Stories.
- The first lane merged without `done`, so that the ledger key moved to `in-progress` and the conversion carried the
  story spec as this plan.
- The build's deviations stand: `PlanningStoreError` as a seventh public name; the row type `TicketRow`, read by
  attribute; the keyword-only `runner=`; `initiative_dir` refusing `pyforge-guild`, since the name is `guild`;
  `read_statuses` reading a story file's own status where no plan joins, and an unknown plan status as `blocked`, as the
  script does; the guard counting docstrings; the two exemptions by exact path; `install_tickets_script`.
- That `uv` is in neither the core environment nor the CI job, that every exit 2 reads as a refusal, and that the script
  runs with no time limit became the three deferrals of this plan.

**Commits on the wave's branch.** The first build: `57d8460379` and `0da67f5bdf`, merged into the wave by
`45561137aa`. The fix lane, as landed: `2f47cf8133` (nine reader-rule tests) first, then `1aa8f08bac` (`TicketRow`
`story` and `plan`), `6ee15b889c` (the live test never skips), `d53339917a` (the workflow, trigger-map and path
lists) and `be49679098` (core's public-contract test reads the converted contract) last.

**What stays open.** Three deferrals in the front matter: one medium (`uv` in the core environment and the CI job;
owner steward Story 164.16) and two low (`ticket_tree.py:349` and `:344`). The lead session's run on the landed tip
`f12de1779b` found the core package half exit 0 (640 passed) and the core live half exit 1 with 5 failed ids, which
running note 82 assigns to other Stories. There is no operator-run proof.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-marshal-a` from the Story's text in `tickets.toml`, released by ruling (cb), 'Release all 75 (Recommended)', built in one session with Stories 139.3 and 139.7 under ruling (ce), 'Group by station (Recommended)'. Status `draft`.
- 2026-12-12: readings and commands filled in; `ready-for-dev`, then `in-progress` as the tests were written red.
- 2026-12-12: *Result* filled in; the live test finds its root without raising at import. Stays `in-progress`: the live-store check waits.
- 2026-12-12: the fix lane `v7-w2-marshal-a2` merged and the separate re-review passed (second review round); the surface gained the station-tests workflow, steward's trigger-map test and `docs/reference/github-workflows.md`, and the contract path names the converted contract; three deferrals added (the kit's half of the `uv` gap is in Story 139.3's plan); closed `done` by the lead session's bookkeeping.

## Criteria (Story 139.1)

As a station that must find its stories after the move,
I want one function that answers where my initiative is and one module that runs the ticket tree's own script,
So that no station builds the path, parses the tree or depends on which initiative a checkout calls active.

The interface is what the other lanes' Stories call, so a change to a public name after this Story lands is a change
to their Stories too; herald's Stories 74.1 to 74.4 read statuses through `read_statuses`, by path, and never through
the script **Status:** backlog (released by the operator on 2026-12-11; unblocks on `steward:S-164.2` and
`steward:S-164.3`)

## Covers

The entry covers `CORE-CAP-1`, `CORE-CAP-12`, `CORE-CAP-16`, `CORE-CAP-17`, `CORE-CAP-6`, `CORE-CAP-7`, `MARSHL-REQ-263` (FR-263) and `MARSHL-REQ-264` (FR-264).
