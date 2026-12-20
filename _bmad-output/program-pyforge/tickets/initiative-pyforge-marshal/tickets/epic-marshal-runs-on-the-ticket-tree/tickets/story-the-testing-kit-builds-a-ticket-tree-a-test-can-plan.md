---
title: '139.3: the testing kit builds a ticket tree a test can read'
type: chore
ticket: 3
created: '2026-12-12'
status: done
story: 139-3-the-testing-kit-builds-a-ticket-tree-a-test-can-read
spec: spec-pyforge-testing-charter
difficulty: 'medium'
review_loop_iteration: 2
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py", "src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/__init__.py", "src/shared/packages/pyforge-testing-kit/tests/unit/", "src/shared/packages/pyforge-testing-kit/tests/meta/", "src/shared/packages/pyforge-testing-kit/README.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-testing-charter/contract.md", ".github/workflows/pyforge-station-tests.yml", "docs/reference/github-workflows.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-testing-charter/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-one-resolver-and-one-reader-for-the-planning-sto-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad/method/scripts/tickets.py
  - .agents/skills/bmad-agent-po/assets/tickets-template.toml
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred:
  - summary: >-
      `uv` is in neither the `pyforge-testing-kit` environment nor the CI job that runs the kit's live test, and the
      ticket tree's script runs through `uv run`, so a runner that carries no `uv` fails the kit's live half.
    evidence: |-
      2026-12-12, the separate review of Story 139.3 (the re-review of Stories 139.1 and 139.3). `pixi.toml:3489`
      opens `[feature.pyforge-testing-kit.dependencies]` and lists no `uv`; the job `testing-kit-live-test` in
      `.github/workflows/pyforge-station-tests.yml` (lines 825 to 840) has no step that sets `uv` up. The owner is
      steward Story 164.16 (`uv` is in each environment that runs a ticket script), minted 2026-12-12 in the steward
      initiative with the prerequisites marshal 139.1 and 139.3. The core half of the same gap is in the plan of
      Story 139.1.
    location: pixi.toml:3489
    severity: medium
---

<intent-contract>

## Intent

**Problem:** after the move each station's tests need a planning store to read, and the layout `tickets.py` accepts
(a program file, a `tickets.toml` at each level, `story-<slug>.md` and `story-<slug>-plan.md` under an epic's
`tickets/`) is written by hand nowhere in the estate's tests yet. Marshal's tests alone name `planning-artifacts` in
99 files; if each station writes its own `tickets.toml`, a change of the layout is a change of every station's tests.

**Approach:** a sixth kit family, `pyforge.testing_kit.ticket_store`. A test describes the store with four frozen
dataclasses (`Initiative`, `Epic`, `Entry`, `Plan`) and `build_store` writes it under the directory the test gives,
every path from `pyforge.core.planning_store` (Story 139.1). Package-half tests hold the written layout by shape and
read it back with `pyforge.core.ticket_tree`'s reader; a live-tree test copies the installed script into a built store
and runs it through `pyforge.core.ticket_tree`. Tests first, red on a stub.

Ledger key: `139-3-the-testing-kit-builds-a-ticket-tree-a-test-can-read`. Type / Effort / Deps: chore / M / S-139.1
(built in this session, commits `57d8460379` and `0da67f5bdf`). Flag: none (a chore).

### Readings this Story makes

1. **The public names are seven, in the module only.** `Plan`, `Entry`, `Epic`, `Initiative`, `BuiltStore`,
   `build_store` and `install_tickets_script`, imported from `pyforge.testing_kit.ticket_store`; the package's
   `__all__` does not re-export them, as it does not re-export `cfe_surface`'s, so `Entry`, `Epic` and `Plan` stay out
   of the package namespace. The package's docstring names the family. Doctor's Story 83.1 and scribe's Story 44.1
   build their stores with these names, so this set is theirs too. *For the lead:* re-exporting them is one edit of
   `__init__.py` and `contract.md`.
2. **`install_tickets_script` is beyond TEST-CAP-8's list.** `pyforge.core.ticket_tree` runs `tickets_script(root)` with
   `--project-root root`, both from the one root it is given, so the script must sit in the built store's root for the
   live test to run it. The function copies the script's folder from a checkout (the script loads `frontmatter.py`
   beside it) to `pyforge.core.planning_store.tickets_script(root)`. A test that only reads statuses needs no script.
3. **What a story file and a plan hold.** A story file is written with the keys the script's `pull` writes (`id`,
   `type`, `title`, `parent`, `after`, `hitl: false`), `after` the same as its entry's so `status` reports no drift,
   then the chosen keys; a plan with `title`, `ticket` and `status`, then the chosen keys. A chosen key that is one of
   the builder's replaces it (a test can write a story file's own `status`, or an `after` that drifts). Strings are
   written double-quoted (a form TOML, YAML and `pyforge.core.ticket_tree`'s stdlib reader all read back), lists in
   flow form, a nested mapping (the flag block) as a block. A file is named `<type>-<slug of the title>` as `pull`
   names a title with an ASCII letter or digit; the script finds a story file by its `id` and a plan by its `ticket`,
   so a name never decides a read.
4. **Refused before written.** A name that is no initiative raises the resolver's `PlanningStoreError`; two
   initiatives, epic ids, epic slugs, entry ids or story file names that are one, a frontmatter key that is not a
   plain name, and a value that is not a string, an integer, a boolean, a list or a mapping raise `ValueError`. Each
   is a store the script would refuse or misread.
5. **The extra frontmatter is tolerated (the Story's stop condition does not fire).** The installed `tickets.py`
   7.2.1 reads a story file and a plan carrying `surface`, `difficulty` and a flag block and `status` exits 0 with no
   problem, on the live test's store; the home ruled by (ag) stands, and Story 139.2's assumption holds on this
   script. A story file with a status the script refuses makes the same case red with the script's error, so the case
   is not vacuous.
6. **Out of this Story.** Entries held directly by an initiative (the script's scope), backlog folders and
   `next_id` counters are not built: TEST-CAP-8 names epics and entries; a Story that needs them adds them.
7. **The live test runs the script through `uv`** as the script's header asks; with no `uv` on `PATH` it fails with
   `TicketTreeError` ("could not run"), never a skip. Its new test files sit in the kit's existing halves; no task,
   lane or `pixi.toml` line changes.

### Living CAP citations

- spec-pyforge-testing-charter:TEST-CAP-8 (ready 2026-12-06, re-derived 2026-12-07): the builder, its tests and its
  contract.
- spec-pyforge-testing-charter:TEST-CAP-3, TEST-CAP-6 and TEST-CAP-7 (realized): the kit's families, its public contract and its two
  halves. spec-pyforge-core:CORE-CAP-16 and CORE-CAP-17 (Story 139.1): the paths and the reader the builder and its tests use.
  No AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red; read every verdict from its exit code; run `uv` with `UV_OFFLINE=1` here.
- Find every path through `pyforge.core.planning_store`; the builder imports the standard library and `pyforge-core`
  only.

**Never:**
- Never re-point a station's tests to the builder (each station's own Story does).
- Never edit `SPEC.md`, a memlog, `epics.md`, a ledger or a Dream.

## Acceptance Criteria

**Given** the kit has five fixture families and none for a planning store, and the layout `tickets.py` accepts is
written by hand nowhere in the estate's tests
**When** `pyforge.testing_kit.ticket_store` writes, under a directory the test gives, the program file and its
`tickets.toml`, one initiative for each name given (a station's or the guild's), epics, entries with a chosen
`after`, `risk`, `notes` and `v6_key`, story files with a chosen frontmatter (`surface`, `difficulty` and a flag
block among its keys), and plans with a chosen `status` and frontmatter
**Then** package-half unit tests hold the written layout by shape and import nothing but the kit and `pyforge-core`;
a `live_tree` test runs the installed `tickets.py` on a built store through `pyforge.core.ticket_tree` and holds that
`status` exits 0 for the program and each initiative, that `find` resolves each reference, and that a story file and
a plan carrying `surface`, `difficulty` and a flag block do not make `status` fail
**And** `contract.md` lists the builder and `test_public_contract.py` exits 0;
`pixi run --frozen -e pyforge-testing-kit pyforge-testing-kit-test` exits 0; both marshal halves hold the one bar and
`lint-types` exits 0

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-testing-kit pyforge-testing-kit-test`
- `pixi run --frozen -e pyforge-testing-kit pytest src/shared/packages/pyforge-testing-kit/tests/unit/test_ticket_store.py src/shared/packages/pyforge-testing-kit/tests/meta/test_ticket_store_imports.py -q`, and the same from a copy of the package alone (`PYTHONPATH=<copy>/src`).
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` (the builder holds none of the store's names).
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test`, `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test`, `pixi run --frozen -e pyforge-guild lint-types`.

</intent-contract>

## Binding

- Capability: spec-pyforge-testing-charter:TEST-CAP-8; FR-265; works with TEST-CAP-3, TEST-CAP-6 and TEST-CAP-7, and with
  spec-pyforge-core:CORE-CAP-16 and CORE-CAP-17; no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the entries "Marshal runs on the ticket tree" (2026-12-06) and "The
  operator's answers reach marshal's part of the move" (2026-12-07); `docs/dreams/pyforge-steward.md`, rulings (a),
  (e), (ag) and (ai), and, for the build, (cb) and (ce).
- Epic: Epic 139 of `spec-pyforge-marshal`'s epics, wave 2 of the execution branch; branch `v7-w2-marshal-a`, the
  second of Stories 139.1, 139.3 and 139.7 built in one session.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)'.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on branch `v7-w2-marshal-a` after Story 139.1's commits. Logs and junit reports are in the build's scratch
folder, `lane-marshal-a/logs/`.

**Red first.**
- On a stub module (the same dataclasses, both functions raising), from a copy of the kit: the package-half modules
  15 failed, 10 errors, 4 passed (`red-139-3.log`); the 4 are the import checks, which a stub meets and whose own
  case plants `import yaml` and `from pyforge.marshal import cli` and reds naming both lines. The live module: 10
  errors, `NotImplementedError` (`red-139-3-live.log`).
- The flag-block case with a story file whose `status` the script refuses: exit 1 with the script's error
  (`story-build-the-reader.md: status 'nonsense' is not one of draft, …`; `red-139-3-refused-frontmatter.log`); the
  plant was removed.
- `test_public_contract.py` before the contract edit: exit 1, "module `pyforge.testing_kit.ticket_store` is in the kit
  and absent from contract.md § Modules" (`red-139-3-contract.log`); with the `install_tickets_script` bullet
  unticked: exit 1 naming that public name (`red-139-3-contract-name.log`).

**Green (each read from its exit code).**
- `pyforge-testing-kit-test`: exit 0; package half 137 passed, 50 deselected; live half 50 passed (`p3-kit`). The
  Story's own modules: 40 passed in the worktree (`test_ticket_store.py` 26, `test_ticket_store_runs_the_script.py`
  10, `test_ticket_store_imports.py` 4).
- The kit's package half from a copy of the package alone (`PYTHONPATH=<copy>/src`, `-m "not live_tree"`): exit 0,
  137 passed.
- The live module on a built store of three initiatives (`marshal` with two epics, `pyforge-doctor`, `guild`), with
  the installed `tickets.py` 7.2.1 copied in: `status` exits 0 for the program and each initiative, `find` resolves
  each of the six references, the script's `status or state` equals `read_statuses` for every ticket, and the
  tickets whose story file or plan carry `surface`, `difficulty` and a flag block read `done`, `backlog` and
  `in-review` with no problem reported.
- The store guard (`test_planning_store_has_one_resolver.py`): 15 passed with the builder on the tree (it holds none of
  the store's names).
- `lint-types`: exit 0 (`p3-lint`).
- Marshal, both halves (ruling (p)), on `f742a6a095`: package half exit 1, 7 failed, 14085 passed, 17 skipped; live
  half exit 1, 27 failed, 503 passed; each failed list equals the start commit's (0 new, 0 fixed).

**Steward's suite (the session's end check).** On `f742a6a095` the package half passed as on the start tree (2736
passed, 4 skipped; 33 passed) and the live half failed 5 cases the start tree passes, all in
`tests/meta/test_station_tests_trigger_map.py`: core's package-half `test_ticket_tree.py` ran the by-path script
from `src/shared/packages` (so it read outside its package), and the two new live-tree tests hand the repo root to
the code under test without a `ROOT_HANDOFF_INPUTS` declaration. The by-path test now runs from an empty folder, and
both tests are declared in steward's file (outside this Story's Surface; marshal Story 117.1 declared core's first
such test there). One case stays red: the CI `changes` step does not fire `core` and `testing_kit_live` on what the
two tests read. It is this spec's deferral; the workflow is in no Surface of the three Stories, so the lead decides
which Story edits it. `steward-share-tree-test` exit 0 (4 passed); `skill-lock-check` exit 0.

The Story stays `in-progress` while that case is red.

### Reviews and `done`, 2026-12-12 (the lead session)

**Two review rounds.** The first separate review found the built code sound and sent Stories 139.1 and 139.3 back on
one workflow finding: three reads of the two live tests did not fire their jobs in
`.github/workflows/pyforge-station-tests.yml`, so one case of steward's trigger-map test was red. It also found three
behaviours of the kit's builder with no test and a gap in the import test (a namespace import). The second round, the
separate re-review of the fix lane `v7-w2-marshal-a2` at its head `6714d70a6c`, passed both Stories with no send-back.
The kit lane's commit for the two kit findings (`f9a577d20e` as landed) was reviewed with Story 139.23 and passed.

**What the reviews measured (the reviewers' figures).**
- The re-review: the trigger map on the lane head exit 1, 3 failed, 64 passed; `test_every_read_and_declared_glob_fires_its_job`
  passes; the 3 red ids are red at the base `b04c01cc82` with the same assertion text. Five mutants of the workflow
  lines each turn a test red. The kit package half: 137 passed. The kit live half: 2 errors, both in
  `tests/meta/test_public_contract.py`, which the kit lane re-points. The store guard: 15 passed. `lint-types`: exit 0.
- The review of Story 139.23 and the findings commit: the kit task exit 0 (201 + 58 passed); the trigger map 4
  failed and 63 passed, the same four ids as the base; the store guard 15 passed; `lint-types` exit 0; 63 mutants of
  the builder, 55 killed.

**The lead session's decisions on this Story**, made under the operator's standing word of 2026-12-11, 'Pre-approve,
keep final gate (Recommended)' (they are not the operator's words):
- The finding is fixed on the converted tree, and one re-review covers both Stories.
- The first lane merged without `done`, so that the ledger key moved to `in-progress` and the conversion carried the
  story spec as this plan.
- The build's deviations stand, among them that the kit's names are not re-exported and that `install_tickets_script`
  is public.
- The kit's three behaviours with no test and its import test's gap went to the session that builds Story 139.23,
  which closed them in `f9a577d20e`.
- The kit's builder gains fields for readers' fixtures (the capability of the testing charter, TEST-CAP-8, amended on
  2026-12-12, and Story 139.23 minted for it); no public name of this Story changes.
- That `uv` is in neither the core nor the kit environment became a deferral when the Stories closed.
- The plan's own deferral of the CI `changes` step (the trigger-map case, severity major, location
  `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:2610`) is closed, because the
  re-review found the finding it describes fixed by `d53339917a`. The workflow and `docs/reference/github-workflows.md`
  now belong to this Story's surface.

**Commits on the wave's branch.** First `f742a6a095` (the build) and `3d79781986` (the trigger-map declaration); the
fix lane's `d53339917a` (the workflow, trigger-map and path lists, shared with Story 139.1); the kit lane's
`f9a577d20e` (the two kit findings) last.

**What stays open.** One deferral in the front matter: medium, `uv` in the kit's environment and the CI job, owner
steward Story 164.16. The kit's other findings are deferrals in the plan of Story 139.23. There is no operator-run
proof.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-marshal-a` from the Story's text in `epics.md`, released by ruling (cb), 'Release all 75 (Recommended)', built after Story 139.1 in one session under ruling (ce), 'Group by station (Recommended)'. Status `draft`, then `ready-for-dev`, then `in-progress` as the tests were written red.
- 2026-12-12: *Result* filled in; one deferral (the CI `changes` step). Stays `in-progress` while steward's trigger-map case is red.
- 2026-12-12: the fix lane `v7-w2-marshal-a2` merged and the separate re-review passed (second review round); the kit lane's commit for the review's two findings (three untested behaviours and a namespace import) passed its review; the surface gained the station-tests workflow and `docs/reference/github-workflows.md`, and the charter contract path names the converted contract; the deferral of the CI `changes` step is closed, since the review found its finding fixed, and a deferral for `uv` in the kit's environment is added; closed `done` by the lead session's bookkeeping.

## Criteria from v6 epics.md (Story 139.3)

As a station author whose tests need a planning store,
I want the testing kit to write a small v7 store with the statuses, prerequisites and keys I name,
So that no station's test hand-writes a `tickets.toml` and a layout change is one change of the kit.

**Type:** chore • **Effort:** M • **Deps:** S-139.1 • **FR/AD:** spec-pyforge-testing-charter:TEST-CAP-8 (minted 2026-12-06; re-derived 2026-12-07); FR-265; spec-pyforge-testing-charter:TEST-CAP-3, TEST-CAP-6 and TEST-CAP-7 (realized); no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py` (new), `src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/__init__.py`, `src/shared/packages/pyforge-testing-kit/tests/unit/`, `src/shared/packages/pyforge-testing-kit/tests/meta/`, `src/shared/packages/pyforge-testing-kit/README.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-testing-charter/contract.md`
**Given** the kit has five fixture families and none for a planning store; marshal's tests alone name `planning-artifacts` in 99 files and the sprint status in 38; and the layout `tickets.py` accepts (a program file, `tickets/tickets.toml` at each level, `story-<slug>.md` and `story-<slug>-plan.md` under an epic's `tickets/`) is written by hand nowhere in the estate's tests yet
**When** `pyforge.testing_kit.ticket_store` writes, under a directory the test gives, the program file and its `tickets.toml`, one initiative for each name given, a station's or the guild's (operator ruling 2026-12-07 (ai): 'A ninth initiative (Recommended)'), epics, entries with a chosen `after`, `risk`, `notes` and `v6_key`, story files with a chosen frontmatter, `surface`, `difficulty` and a flag block among its keys, and plans with a chosen `status` and frontmatter
**Then** package-half unit tests hold the written layout by shape and import nothing but the kit and `pyforge-core`; a `live_tree` test runs the installed `tickets.py` on a built store through `pyforge.core.ticket_tree` and holds that `status` exits 0 for the program and each initiative, that `find` resolves each reference, and that a story file carrying `surface`, `difficulty` and a flag block in its frontmatter, and a plan carrying them, do not make `status` fail (the home is ruled, operator ruling 2026-12-07 (ag): 'Story file frontmatter (Recommended)'; that the installed script tolerates the keys there is the assumption Story 139.2 reads its declared inputs on)
**And** `contract.md` lists the builder and `test_public_contract.py` exits 0; `pixi run --frozen -e pyforge-testing-kit pyforge-testing-kit-test` exits 0; if the script refuses the extra frontmatter keys, the Story stops and reports it to the operator: the home is ruled by (ag), so this Story does not move it; this builder is the estate's one ticket-tree fixture: doctor's Story 83.1 and scribe's Story 44.1 build their fixture stores with it (each waits on `marshal:S-139.3`), so a change to its public names after this Story lands is a change to those Stories too
**Status:** backlog (released by the operator on 2026-12-11)

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-265` (FR-265), `TEST-CAP-3`, `TEST-CAP-6`, `TEST-CAP-7` and `TEST-CAP-8`. Restored: `MARSHL-REQ-265` from `archive-v6/epics.md` line 12841 (Story 139.3's `**FR/AD:**` line: `FR-265`); `TEST-CAP-3` from `archive-v6/epics.md` line 12841 (Story 139.3's `**FR/AD:**` line: `spec-pyforge-testing-charter:CAP-3`); `TEST-CAP-6` from `archive-v6/epics.md` line 12841 (Story 139.3's `**FR/AD:**` line: `CAP-6`); `TEST-CAP-7` from `archive-v6/epics.md` line 12841 (Story 139.3's `**FR/AD:**` line: `CAP-7`); `TEST-CAP-8` from `archive-v6/epics.md` line 12841 (Story 139.3's `**FR/AD:**` line: `spec-pyforge-testing-charter:CAP-8`).
