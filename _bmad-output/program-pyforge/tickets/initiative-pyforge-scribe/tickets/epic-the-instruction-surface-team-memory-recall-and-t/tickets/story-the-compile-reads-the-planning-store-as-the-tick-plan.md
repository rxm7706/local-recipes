---
title: '44.1: the compile reads the planning store as the ticket tree'
type: chore
ticket: 1
created: '2026-12-12'
status: done
story: 44-1-the-compile-reads-the-planning-store-as-the-ticket-tree
spec: spec-pyforge-scribe
difficulty: 'hard'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py", "src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py", "src/shared/packages/pyforge-scribe/tests/unit/test_compile.py", "src/shared/packages/pyforge-scribe/README.md", "src/shared/packages/pyforge-scribe/tests/unit/scribe_ticket_tree_fixture.py", "src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md
  - docs/dreams/pyforge-scribe.md
  - docs/dreams/pyforge-steward.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
  - tests/scripts/test_planning_store_has_one_resolver.py
  - _bmad/method/scripts/tickets.py
  - .agents/skills/bmad-retrospective/workflow.md
warnings: []
deferred:
  - summary: >-
      `docs/how-to/schedule-the-scribe-nightly-compile.md` (lines 42 to 47) says the compile reads retros and
      in-flight story specs, the v6 surfaces; it should name the ticket tree as the compile's module docstring now
      does. It lists no compile source, so `docs-currency` does not red it.
    evidence: |-
      2026-12-12, read on `13de5b8393`: the page's text points at "the later additions the `compile.py` module
      docstring lists", whose lines 6 to 12 this Story rewrote. Outside this Story's Surface.
    location: docs/how-to/schedule-the-scribe-nightly-compile.md:44
    severity: low
  - summary: >-
      `docs/reference/agent-memory-lifecycle.md` (line 48) says `scribe graph compile` rebuilds the graph from "the
      Spec memlogs, git history, retros and CHANGELOGs"; it should say the compile reads the planning store as the
      ticket tree. It lists `compile.py` and `cli.py` under `sources:` with `verified: 2026-12-12`, so `docs-currency`
      does not red it today.
    evidence: |-
      2026-12-12, read on `13de5b8393`; `docs-currency` on `0758726639` names no finding for the page. Outside this
      Story's Surface.
    location: docs/reference/agent-memory-lifecycle.md:48
    severity: low
  - summary: >-
      The compile finds a ticket's plan by its own rule, `compile.py` line 1251 in `_in_flight_plans` (line 1241,
      with `_LEAF_TICKET_TYPES` at line 453): a `*.md` of a `tickets/` folder whose frontmatter names a `ticket` and
      whose `type` is not `story`, `spike` or `bug`. That repeats the ticket-tree reader's rule for a plan, and the
      compile counts an in-flight plan that joins no ticket, where the reader skips it.
      `pyforge.core.ticket_tree.TicketRow` now carries the `story` and `plan` paths (landed on the wave's branch as
      `1aa8f08bac`), so the compile should read the plan through `TicketRow.plan` and drop its own rule.
    evidence: |-
      2026-12-12, the separate review of Story 44.1. Read again on the wave's branch at `f12de1779b`: line 1251 holds
      the rule above. Owner: scribe Story 44.12, minted by the lead session on 2026-12-12 and in build, which reads
      in-flight plans from `TicketRow.plan`, so that a plan that joins no ticket yields no node. The plan named no
      owner before, since no Story of Epic 44 after this one had `compile.py` on its Surface.
    location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:1251
    severity: low
  - summary: >-
      The ticket-index pointer is cut at the 4,000-character pointer bound (`_MAX_POINTER_TEXT_CHARS`, applied at
      `compile.py` line 1297), so on the real converted tree the entry titles are dropped from the pointer of seven of
      the eight initiatives that have a ticket index; their indexes hold 103 to 660 entries.
    evidence: |-
      2026-12-12, the separate review of Story 44.1. The lead session kept this a deferral and not a send-back: the
      Then is met on the kit-built fixture, an index of 103 to 660 entries cannot fit the existing 4,000-character
      bound, and every epic has its own pointer. Owner: scribe Story 44.12, which gives the index a bound of its own
      or one pointer for each epic, so that every entry title is in the compiled graph.
    location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:1297
    severity: medium
  - summary: >-
      The compile reads a ticket index under `except (tomllib.TOMLDecodeError, ticket_tree.TicketTreeError)`
      (`compile.py` lines 1283 and 1284), which misses the `UnicodeDecodeError` that `read_statuses` raises on a file
      with an invalid UTF-8 byte, so one such file crashes the whole compile. The v6 compile read with
      `errors="replace"`.
    evidence: |-
      2026-12-12, the separate review of Story 44.1. Owner: scribe Story 44.12, which turns a file the compile cannot
      read into a warning that names it and lets the compile finish with the other nodes.
    location: src/shared/packages/pyforge-scribe/src/pyforge/scribe/compile.py:1284
    severity: medium
  - summary: >-
      `tests/meta/test_no_store_path_literals.py` scans each line for the three names (`NAMES`, line 23; the scan,
      line 54), so a literal split across two strings passes, and scribe's `README.md` and `ops/` folder are not
      scanned. The AST check of `recall.py` in `test_recall.py` has the same gap for a concatenated
      `"_bmad-output/" + "projects/"`.
    evidence: |-
      2026-12-12, the separate review of Story 44.1. No owner Story is named by the review or by the lead session.
    location: src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py:54
    severity: low
---

<intent-contract>

## Intent

**Problem:** `compile_graph` reads the planning store on five surfaces by paths `compile.py` builds itself, all under the v6 layout (`_bmad-output/projects/*/planning-artifacts/`): story-spec files judged by the sprint ledger, folder `SPEC.md` files, `retros/`, and the pointers `epics.md`, `prds/*/prd.md`, `briefs/*/brief.md` and `architecture/*/ARCHITECTURE-SPINE.md`. The converted store (steward Story 164.3) keeps none of them, so after the move those four surfaces compile nothing, and the repo-wide memlog walk reads the store's `archive-v6/` trees.

**Approach:** `compile.py` asks `pyforge.core.planning_store` for every initiative it names (`initiatives()`, `initiative_dir()`, `store_root()`) and reads each one that exists, the guild's among them, typing no count and no name of an initiative; under an initiative folder it composes only the ticket tree's own names (`tickets/`, `tickets.toml`, an `epic-*` folder, `<folder>.md`, `<epic>-retrospective.md`). The five surfaces become: each `.memlog.md` under an initiative folder; each epic's retrospective; each initiative ticket whose `status` is not `done` or `dropped`; each plan whose own `status` reads `ready-for-dev`, `in-progress`, `in-review` or `built`; and one pointer each for the initiative's ticket index (its epic and entry titles, the entries read through `pyforge.core.ticket_tree.read_statuses`), each epic ticket and the main file of each `brief-`, `prd-` and `architecture-` run folder. `archive-v6` joins the excluded directory names. A unit test reds a string constant in `compile.py` that names a v6 tracking artifact, and a meta-test reds a store-path literal anywhere in scribe's package `src/` or `tests/`.

Ledger key: `44-1-the-compile-reads-the-planning-store-as-the-ticket-tree`. Type / Effort / Deps: chore / L / marshal:S-139.1, marshal:S-139.3, steward:S-164.3 (each built and under review, on this lane's provisional base `b04c01cc82`). Flag: none (`type: chore`).

### Readings this Story makes

1. **Paths under an initiative.** `pyforge.core.planning_store`'s docstring says a station "builds any path under the initiative from `initiative_dir`" and composes a companion's folder "with the folder its own read of that rule gives". The compile builds no path to the program or an initiative (it asks the resolver) and composes under an initiative only the names v7's own tree defines: `tickets/` and `tickets.toml` (`_bmad/method/scripts/tickets.py`), an epic's folder `epic-*` holding its ticket `<folder>.md`, the epic retrospective `<epic folder>-retrospective.md` (`.agents/skills/bmad-retrospective/workflow.md`), and a run folder's main file `<folder>/<folder>.md` (`tickets.py` `_primary_doc`, the preferred name).
2. **A plan, and the in-flight oracle.** `pyforge.core.ticket_tree.TicketRow` carries no path of the plan that joins a ticket, and the Story's Then needs the plan's path as the node's citation and needs "no plan" told from a story file's own status. So the compile reads each `*.md` of an epic's `tickets/` folder (and of the initiative's own, which holds tickets when it has no epic) whose frontmatter names a `ticket` and whose `type` is not `story`, `spike` or `bug` (the reader's own rule for a plan), and takes the plan's own `status` as the only in-flight oracle (SCRIBE-CAP-10 as amended). A reader field `TicketRow.plan` would let the compile drop this rule; it is handed to the lead, not built (pyforge-core is marshal's).
3. **The companion run folders.** "The main file of each companion run folder the conversion keeps there (the brief, the PRD and the architecture spine)" is read as each direct sub-folder of an initiative whose name's first segment is `brief`, `prd` or `architecture` (the conversion's names, and `tickets.py` `_prefix_template`), and in it the file named after the folder. Marshal's five `architecture-<part>` folders, which v6 kept as root files outside the pointer surface, become pointers too: a pointer carries title, ids and headings and never a body.
4. **Retrospectives.** "Each epic's retrospective" is the epic folder's `<epic folder>-retrospective.md`. The converted store also keeps each station's dated retros (v6 `retros/retro-*.md`) in an initiative-level `retros/` folder (and some under `archive-v6/retros/`); they are no epic's retrospective, no run folder of the three kinds, and leave the compile (SCRIBE-CAP-12 as amended: "retros are only the epic retrospectives of the ticket tree"). Their count is in the Result.
5. **Memlogs.** The repo-wide walk keeps reading memlogs outside the store (`docs/governance/spec-*/`, `_bmad-output/brainstorming/`) and no longer descends into `store_root()`; inside the store, each initiative the resolver names is walked under the same exclusions plus `archive-v6`.
6. **The guild.** This plan reads operator rulings 2026-12-07 (ah), "Move into the store now", and (ai), "A ninth initiative (Recommended)", as making `initiative-pyforge-guild` a planning surface like a station's; the compile reaches it only because `planning_store.initiatives()` names it.
7. **The fixture.** The ticket tree of every fixture is built by `pyforge.testing_kit.ticket_store.build_store` through one helper, `tests/unit/scribe_ticket_tree_fixture.py`. Where the kit cannot yet write a part the Then needs (lead's note of 2026-12-12: marshal Story 139.23 extends it), the reading code is unit-tested against text the test writes into `tmp_path` outside any ticket tree, and the fixture clause waits, as the Acceptance Criteria mark.

### Living CAP citations

- spec-pyforge-scribe SCRIBE-CAP-2, SCRIBE-CAP-10, SCRIBE-CAP-12, SCRIBE-CAP-13 and SCRIBE-CAP-20 (each amended 2026-12-06; SCRIBE-CAP-2 and SCRIBE-CAP-13 again 2026-12-07); FR-58; works with SCRIBE-CAP-11 and SCRIBE-CAP-26, which do not move.

## Boundaries & Constraints

**Always:**
- Reach the program and every initiative only through `pyforge.core.planning_store`; read ticket titles and order through `pyforge.core.ticket_tree`.
- Build every fixture ticket tree with the kit; write each new test red first, its log in the lane's scratch folder.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never change `pyforge-core` or `pyforge-testing-kit`; never hand-write a `tickets.toml`, an initiative, epic, story or plan file in a test.
- Never run a compile that writes a tracked file or the shared Postgres cluster; never edit a `SPEC.md`, a memlog, a ledger or a Dream.
- Never touch `catalog.py`, `recall.py` (Story 44.2) or another lane's file.

## Acceptance Criteria

**Given** `compile_graph` reads the v6 planning layout on five surfaces by paths `compile.py` builds, and the converted store keeps no sprint ledger, no `epics.md` and no tracked v6 layout
**When** each surface is read through the resolver and the ticket-tree reader as the Approach says, the compile reads every initiative the resolver names and types none, and the walks also exclude `archive-v6`
**Then** a compile against a kit-built fixture writes exactly those nodes, each cited under its initiative folder: an in-flight plan compiles; a plan that reads `done`, `dropped`, `blocked` or `draft`, or an entry with no plan, yields no node and no warning; the guild's initiative yields its Spec node and its pointers as a station's does; a pointer's text carries titles and ids and never a story file's body or an epic's description; no node cites a path with a segment `archive-v6`, `planning-artifacts` or `implementation-artifacts`
**And** a unit test reds, naming the line, a string constant in `compile.py` that names `planning-artifacts`, `sprint-status-ledger.yaml`, `epics.md` or `SPEC.md`; `tests/meta/test_no_store_path_literals.py` exits 0 on scribe's package and 1, naming file and line, on a planted `program-pyforge`, `initiative-pyforge-` or `method/scripts/tickets.py` literal in a source, a test and a fixture file, each shown red first; marshal's guard exits 0; a compile of the converted store exits 0 with no warning naming a planning path, its node count by kind recorded beside the v6 store's; two compiles of an unchanged tree are byte-identical; both halves of scribe's suite meet the lane's bar

**Built on marshal Story 139.23's kit fields (merged into this lane at `591e6631aa`); each clause below waited on them until then, and each test is now in `test_compile.py`:**
- "an initiative that reads `done` yields no Spec node": needs the initiative ticket's frontmatter (`status: done`). Test to add: `test_fixture_initiative_that_reads_done_yields_no_spec_node`.
- "a fixture initiative ... yields ... its memlog nodes": needs an initiative's `.memlog.md` and an epic folder's `.memlog.md` (a file by a path relative to the epic folder). Test to add: `test_fixture_memlogs_compile_under_each_initiative_the_guilds_among_them`.
- epic retrospective nodes: needs `<epic folder>-retrospective.md` by a path relative to the epic folder. Test to add: `test_fixture_epic_retrospective_compiles_as_one_doc_node`.
- the companion pointer (SCRIBE-CAP-20: a PRD with a unique body marker and `FR-1`): needs a run folder and its main file by a path relative to the initiative. Test to add: `test_fixture_companion_prd_pointer_carries_ids_not_the_body`.
- "no node cites a path with a segment `archive-v6`": needs an `archive-v6/` folder with a memlog and a retro by a path relative to the initiative. Test to add: `test_fixture_archive_v6_is_never_cited`.
- "never an entry's `description` or `verify` text": needs `description` and `verify` on an entry of an epic's `tickets.toml` (not in Story 139.23's list as minted). Test to add: `test_fixture_ticket_index_pointer_never_carries_an_entry_description_or_verify`.

**Commands (each verdict read from its exit code):**

- `PYTHONPATH=src/shared/packages/pyforge-scribe/src:scripts pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_compile.py src/shared/packages/pyforge-scribe/tests/meta/test_no_store_path_literals.py -rs` exits 0, `skipped == 0` in its JUnit report.
- `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` and `pyforge-scribe-live-test`: no failing id beyond the start commit's.
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` exits 0.
- `pixi run --frozen -e pyforge-guild lint-types` exits 0.

</intent-contract>

## Binding

- Capability: spec-pyforge-scribe SCRIBE-CAP-2, SCRIBE-CAP-10, SCRIBE-CAP-12, SCRIBE-CAP-13 and SCRIBE-CAP-20; FR-58; no AD moves.
- Dream: `docs/dreams/pyforge-scribe.md`, the entries of 2026-12-06 and 2026-12-07 on the move; `docs/dreams/pyforge-steward.md`, rulings (a), (e), (ae), (ah) and (ai).
- Epic: Epic 44, wave 2 of the execution branch; this Story's branch is `v7-w2-scribe-c`, cut from the provisional base `b04c01cc82`, built in one session with Story 44.2 (operator ruling of 2026-12-12, 'Group by station (Recommended)').
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the lead session reads it for a converted tree.
- Spec surface, ledger, `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

**Built and committed; ready for review.** Commits on `v7-w2-scribe-c`: `40d8e6c420` (the compile, its tests, the
fixture helper, the `graph compile` help text and the README), `31bf96145c`
(`tests/meta/test_no_store_path_literals.py`), `0758726639` (the README's status paragraph back to four lines, so
the lines the compiled skill cites stay), `13de5b8393` (the compile module's docstring), `591e6631aa` (the merge of
marshal Story 139.23's kit lane, `v7-w2-kit` at `95a46d6402`, with no conflict), `9284799c7c` (the six fixture tests
and the fixture's new parts), `330950dc07` (`docs/how-to/station-cli-operations.md` re-verified: an edit outside the
Surface the lead session allowed). The commit that writes this section moves the status to `in-review`. Logs are in
the lane's scratch folder, `lane-scribe-c/`.

- **Red first.** The new `test_compile.py` on the untouched `compile.py`: exit 1, 13 failed and 9 passed (the
  in-flight, every-initiative, ticket-index, epic-pointer, memlog, initiative-ticket (five cases), retrospective,
  companion and v6-constant tests red; `red/test_compile_red.log`). The meta-test against a stub scanner that finds
  nothing: exit 1, 11 failed and 2 passed (`red/meta_stub_red.log`); against a copy of the package with a literal
  planted in `compile.py`, in `test_compile.py` and in `tests/fixtures/planted.json`: exit 1, three findings, the
  first "src/pyforge/scribe/compile.py:1300 names the planning store's path" (`red/meta_planted_package_red.log`).
- **The six fixture tests, red first.** On a copy of the package whose `compile.py` is `b04c01cc82`'s: exit 1, all six
  failed (`red/test_compile_139_23_red.log`). Six targeted mutants of this Story's `compile.py`, each on a scratch
  copy, each killed (`red/test_compile_139_23_mutants.log`): `archive-v6` no longer excluded (the memlog and archive
  tests), no closed initiative status (the done-initiative test), `research-` read as a companion (the PRD test),
  each epic's `tickets.toml` copied into the index pointer (the description-and-verify test), a dated retro of
  `retros/` read as the retrospective (the retrospective and PRD tests), the guild's initiative skipped by the memlog
  walk (the memlog test). The fixture now holds four initiatives (warden's reads `done`).
- **Green on `330950dc07`.** The Acceptance Criteria's first command: exit 0, 90 passed, JUnit `skipped="0"`. Two
  compiles of an unchanged fixture are byte-identical (`test_ticket_tree_compile_is_byte_identical_on_rerun`).
  Marshal's guard: exit 0, 15 passed. `lint-types`: exit 0. `test_skf_skill_ownership.py`: exit 0, no re-anchor.
- **The converted store against the v6 store**, each compiled read-only into a scratch store with no transcripts
  (`count_compile.py`). The v6 tree is `git archive 3f9df02a0a` compiled by `b04c01cc82`'s `compile.py`: 586 nodes
  (doc 213, memlog 44, memory 329); its planning surfaces read memlog 44, retro 84, Spec 14, story spec 1,
  pointer 36. The converted tree, `git archive` of this branch compiled by this Story's code: 1,167 nodes (doc 794,
  memlog 44, memory 329); memlog 44, epic retrospective 11 (marshal 5, warden 6), initiative ticket 9 (each reads
  `in-progress`, the guild's among them), in-flight plan 2, pointer 694 (epic 655, architecture 13, brief 10,
  ticket index 8, PRD 8). Each archive compile warns only that `git log` exited 128 (an archive has no `.git`); the
  same code on the worktree compiles 1,267 nodes (100 commits more) with no warning. No node of the worktree's
  graph cites a path with a segment `archive-v6`, `planning-artifacts` or `implementation-artifacts`.
- **The dated retros that leave the compile.** 84 files, the 84 v6 retros, none an epic's retrospective (Reading 4):
  71 in the initiatives' own `retros/` folders (atlas 19, doctor 6, herald 11, marshal 11, mason 5, scribe 6,
  steward 8, warden 5) and 13 under `archive-v6/retros/` (marshal 5, warden 8).
- **Scribe's suite on `13de5b8393`.** `pyforge-scribe-test`: exit 0, 497 passed and 5 skipped (start: 468 and 5),
  no failing id. `pyforge-scribe-live-test`: exit 1, 1 failed, 342 passed, 1 skipped and 7 errors, the start's eight
  ids exactly (`test_public_contract`: one error on the contract test and six on the checker's cases;
  `test_spec_not_behind_memlog::test_scribe_spec_is_judged_with_no_known_row`, failed). No new id; none repaired.
- **Scribe's suite on `330950dc07`** (the code of both Stories with the kit merged). `pyforge-scribe-test`: exit 0,
  527 passed and 5 skipped, no failing id. `pyforge-scribe-live-test`: exit 1, 1 failed, 342 passed, 1 skipped and 7
  errors, the start's eight ids exactly. No new id; none repaired.
- **Other checks on `13de5b8393`.** Marshal's guard `test_planning_store_has_one_resolver.py`: exit 0, 15 passed.
  `lint-types`: exit 0. `test_skf_skill_ownership.py`: 5 passed with no re-anchor; the lines the compiled skill
  cites (`compile.py` 1 to 107, 177, 185, 195, 203, 237, 384 and 1155; `cli.py` 320 to 347; README 29 to 34) hold
  the same statements, the help text and the docstrings rewritten in their own line counts.
- **`docs/how-to/station-cli-operations.md`.** Re-read against scribe's `cli.py` as it reads after both Stories:
  the recall modes, `--scope <slug>` restricting to one project's planning tree, and the capture flags still hold;
  only `verified:` moved, to 2026-12-12. `docs-currency` then names 42 failures, the base's, and none for this page
  (`docs-currency-after.log`).
- **Reviews and `done`, 2026-12-12 (the lead session).** Stories 44.1 and 44.2 had one separate review, in one
  session, on the lane's head `856b5debae`. It passed both with no send-back: one round, so `review_loop_iteration`
  is 1. Measures, as the reviewer took them: `pyforge-scribe-test` exit 0 (527 passed, 5 skipped); the live half
  exit 1 with the builder's eight ids, seven `test_public_contract` errors and
  `test_spec_not_behind_memlog::test_scribe_spec_is_judged_with_no_known_row` (the reviewer did not run the base
  again); this Story's command 90 passed with `skipped` 0; marshal's `test_planning_graph.py` 18 passed and
  byte-identical to `main`'s; the store guard 15 passed; `lint-types` exit 0; the skill-ownership test 5 passed. A
  real compile of the lane's head wrote 1,169 nodes (doc 796, memlog 44, memory 329): retro 11, initiative ticket
  9, in-flight plan 4, pointer 694 (epic 655, architecture 13, brief 10, ticket index 8, PRD 8), and no node cites a
  path with a segment `archive-v6`, `planning-artifacts` or `implementation-artifacts`. The reviewer's mutants of
  the compile: 17 killed and 5 survive (M9, M13, M14 which is equivalent, M16 and M19).
  Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final
  gate (Recommended)' (they are not the operator's words): (1) the ticket-index bound stays a deferral and not a
  send-back: the Then is met, an index of 103 to 660 entries cannot fit the 4,000-character pointer bound, and
  every epic has its own pointer; scribe Story 44.12, minted the same day and in build, takes it with the
  unreadable-file crash and the plan that joins no ticket, together with the switch to `TicketRow.plan`. (2) The 84
  dated v6 retros that leave the compile (71 in the initiatives' own `retros/` folders and 13 under
  `archive-v6/retros/`; only marshal and warden have epic retrospectives, 11 nodes) match SCRIBE-CAP-12 as amended and are
  no deferral; the lead session names the count in the operator's wave report. (3) The 14 live `spec-*/SPEC.md`
  folders are not compiled, and SCRIBE-CAP-13's premise that the conversion archives them is false until the fold; this
  resolves with steward Story 164.4 and the lead session checks it after the fold. (4) On the lane's resume the
  lead session decided that an unknown slug still admits its own facts ledger (Story 44.2), that the `--scope` help
  text of `cli.py` may be edited in place, and that the guild's initiative, which has no `tickets/tickets.toml`,
  yields no ticket-index pointer, which is correct. The compile still joins plans by its own rule, since
  `TicketRow.plan` had not landed when the lane was built; Story 44.12 makes the switch. The `planning-artifacts`
  segment rule holds on the real tree only because no memlog or changelog of that name exists there; the reviewer
  gives it as information.
  Landed on the wave's branch as `1828cdac0a` (the plan, `ready-for-dev`) to `ac7a4ea332` (the plan, `in-review`),
  with Story 44.2's commits among them; the lane's `330950dc07`, the re-verified station CLI page, was skipped at
  landing as already applied.
  Stays open: six deferrals in this plan: two medium (the ticket-index bound and the unreadable-file crash), two
  low (the compile's own plan rule and the lexical literal scan) and the two docs pages the build recorded, whose
  entries carry no severity; Story 44.12 owns the first two and the plan rule. The review's notes on the wording of
  SCRIBE-CAP-2 and SCRIBE-CAP-20 are the lead session's. No operator-run proof is open.

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-scribe-c` from the Story's text in `archive-v6/epics.md`, released by ruling (cb), 'Release all 75 (Recommended)'. Status `draft`, then `ready-for-dev` with the readings above.
- 2026-12-12: built on `v7-w2-scribe-c` (`40d8e6c420` to `13de5b8393`); status `in-progress`, six fixture clauses
  waiting on marshal Story 139.23; four `deferred:` entries.
- 2026-12-12: the kit lane merged (`591e6631aa`), the six fixture tests built (`9284799c7c`), the station CLI page
  re-verified (`330950dc07`); status `in-review`; three `deferred:` entries (the CLI page's closed, the plan
  lookup's re-worded with its line and owner).
- 2026-12-12: `done`, closed by the lead session after one separate review (PASS, no send-back; `review_loop_iteration`
  is 1). The Result's last part holds the review, the lead session's decisions and what stays open. The plan-rule
  deferral gains its owner (scribe Story 44.12), its line and its severity, and three deferrals from the review are
  added: the ticket-index bound, the unreadable-file crash and the lexical literal scan.

## Criteria from v6 epics.md (Story 44.1)

See `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/archive-v6/epics.md`, `### Story 44.1: the compile reads the planning store as the ticket tree`.

## Covers (v7 ids)

Added 2026-12-18 by scribe Story 45.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `SCRIBE-REQ-25` (FR-58). Restored on the evidence of `archive-v6/epics.md` line 1977, the archived Story's `**FR/AD:**` field: spec-pyforge-scribe CAP-2, CAP-10, CAP-12, CAP-13 and CAP-20 (each amended 2026-12-06; the clauses tagged for this Story; CAP-2 and CAP-13 amended again 2026-12-07 for the ninth initiative); FR-58; works with CAP-11 and CAP-26, which do not move; no AD moves.
