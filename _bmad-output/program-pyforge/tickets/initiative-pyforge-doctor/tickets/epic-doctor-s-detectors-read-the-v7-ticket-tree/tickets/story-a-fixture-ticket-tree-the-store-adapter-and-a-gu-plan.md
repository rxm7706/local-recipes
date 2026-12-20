---
title: '83.1: A fixture ticket tree, the store adapter and a guard that names every retired planning path'
type: feature
ticket: 1
created: '2026-12-12'
status: done
story: 83-1-a-fixture-ticket-tree-the-store-adapter-and-a-guard-that-names-every-retired-planning-path
spec: spec-pyforge-doctor
difficulty: 'high'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a guard that judges; a gated gate is a silent green (the Story's Flag line)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "src/shared/packages/pyforge-doctor/tests/fixtures/ticket_tree/", "src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md", "src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-a-fixture-ticket-tree-the-store-adapter-and-a-gu-plan.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - docs/dreams/pyforge-doctor.md
  - docs/dreams/pyforge-steward.md
  - .agents/skills/pyforge-doctor/SKILL.md
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
warnings:
  - >-
    The fixture's tickets and ledger use the testing kit's fields of marshal Story 139.23 (`Initiative(frontmatter=,
    body=, deferred_work=)`), merged into this lane from `v7-w2-kit` at `95a46d6402` while that Story is in its own
    review; a field it renames there changes `tests/fixtures/ticket_tree/program.py` here.
deferred:
  - summary: >-
      The adapter joins an entry to its story file and plan itself, repeating the rule `pyforge.core.ticket_tree`
      applies (a story file by its frontmatter `id`; a plan by its `ticket`, the id or the story file's name), because
      core's `TicketRow` carries no path. Core's `TicketRow` gains `story` and `plan` path fields in marshal's fix lane;
      Story 83.2 switches the adapter to them and drops this join.
    evidence: >-
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py` `_leaf_files` repeats the join of
      `src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py` `_read_folder`.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:325
    severity: low
  - summary: >-
      Steward's trigger-map meta-test fails four tests on this lane's last tree, none naming a Doctor file: a herald
      declaration of a v6 case-list path that no longer exists, two `_bmad/method/scripts` reads (core's ticket-tree
      test and the testing kit's script test) that fire no job, a core declaration of a v6 measure-catalog path with no
      tracked representative, and the marshal mutation premise on `_bmad-output/projects/*/planning-artifacts`. Not run
      on the start commit; the four belong to the lanes that moved those paths.
    evidence: >-
      `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py` run in `-e pyforge-steward`
      on `a0462c2adf`'s tree: exit 1, 4 failed and 63 passed; the herald row names
      `_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-foundry-regenerate-not-fold/case-list.md`.
    location: src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:2460
    severity: medium
  - summary: >-
      `status=statuses.get(ref, "planned")` (`sources/store.py` line 390) hides an entry the core reader did not
      list: an entry in a folder not named `epic-*`, or in a `tickets.toml` with no `[[epic]]` table (`_breakdown`
      returns no table at line 289), reads `planned` and is not reported.
    evidence: |-
      2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:390
    severity: medium
  - summary: >-
      `initiatives()` (`sources/store.py` line 173) silently drops an initiative whose folder is missing or is a
      file.
    evidence: |-
      2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:173
    severity: medium
  - summary: >-
      `entries()` (`sources/store.py` lines 366 to 369) catches only `TicketTreeError`, so invalid UTF-8 or a file
      with no read permission escapes as a raw exception and not as `StoreUnavailable`.
    evidence: |-
      2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:366
    severity: low
  - summary: >-
      `tests/meta/test_source_independence.py` (lines 398 to 404) sees only `ticket_tree.<name>` attribute use, so an
      aliased import of a call that runs the ticket script passes.
    evidence: |-
      2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
    location: src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py:398
    severity: low
  - summary: >-
      The adapter's requirement grammar (`sources/store.py` lines 58 to 61, and its reader at lines 225 to 253)
      differs from `tickets.py` on numbered items, table rows, the dash separator, lower-case ids and ids in HTML
      comments.
    evidence: |-
      2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.3, which decides whether the adapter's
      requirement grammar follows `tickets.py` (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:58
    severity: low
  - summary: >-
      The fixture program holds one epic (`tests/fixtures/ticket_tree/program.py` from line 75), so the order of
      epics is not pinned (`sources/store.py` lines 306 and 365), and no test covers the stem join at line 350 or the
      "capabilities matrix" section name at line 55.
    evidence: |-
      2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
    location: src/shared/packages/pyforge-doctor/tests/fixtures/ticket_tree/program.py:75
    severity: low
  - summary: >-
      A baseline row that counts more constants than its file holds (a row of 2 against a file with 1: partial
      staleness) has no test (`tests/meta/test_no_source_reads_a_retired_planning_path.py` line 165).
    evidence: |-
      2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.2.
    location: src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py:165
    severity: low
  - summary: >-
      The guard misses glob and split spellings of a retired literal: `pa.glob("epics*.md")` at `sources/board.py`
      line 651 and at `sources/deps.py` line 174.
    evidence: |-
      2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.12, which decides whether the guard also
      reads glob and split spellings (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:651
    severity: low
  - summary: >-
      `_CONTRACT` in `tests/meta/test_public_contract.py` (line 83) names the v6 contract path, so the three rows
      this Story added to `contract.md` (landed as `7169539bb8`) are held by no test until Story 83.12 points the
      test at the converted contract.
    evidence: |-
      2026-12-12, the separate review of Story 83.1. Owner: doctor Story 83.12, which makes the public-contract test
      read the contract at its v7 place (the lead session's decision of 2026-12-12).
    location: src/shared/packages/pyforge-doctor/tests/meta/test_public_contract.py:83
    severity: low
---

<intent-contract>

## Intent

**Problem:** after the move to BMAD v7 Doctor's sources still read the v6 planning store: on the start tree 19
modules of the package and 11 of the 29 scripts Doctor's chain holds name a retired planning path in a string
constant (319 constants in all), each building its path from a pattern of its own. Nothing hands a source the ticket
tree, and nothing counts the readers still pointed at a retired path.

**Approach:** a new module, `pyforge.doctor.sources.store`, wraps the `pyforge-core` resolver and ticket-tree reader
of marshal Story 139.1 and hands a source an initiative's folder, its initiative ticket (frontmatter and requirement
lines), its `[[epic]]` and `[[entry]]` tables, each entry's story file and plan with the frontmatter of each, its
deferred-work ledger and a station's Tier-3 folder; a store it cannot read raises one exception that a source turns
into one `<source>-unevaluable` WARN. A fixture program built at test time with the testing kit's builder (marshal
Story 139.3) holds two initiatives. A meta-test reads the string constants of the package's `src/` and of Doctor's
scripts against a baseline of today's offenders that only shrinks. No source moves in this Story.

Ledger key: `83-1-a-fixture-ticket-tree-the-store-adapter-and-a-guard-that-names-every-retired-planning-path`.
Type / Effort / Deps: feature / L / marshal:S-139.1, marshal:S-139.3 (both built and under review on the provisional
base `b04c01cc82`), and marshal:S-139.23 for the fixture's ticket parts (minted 2026-12-12 by the lead session).
Flag: none, `flag-exempt: detector-or-gate`.

### Readings this Story makes

1. **The adapter's public names.** The Story states what the adapter hands out, not the names, so the names are
   this Story's: `StoreUnavailable`, `unevaluable`, `initiatives`, `initiative_folder`, `initiative_ticket` with
   `InitiativeTicket` (and its `by_spec`) and `Requirement`, `epics` with `EpicTable`, `entries` with `EntryTicket`
   (and its `v6_key`), `deferred_work_ledger` and `tier3_folder`. Nothing else is public. The script's own calls
   (`tickets.py status` for Story 83.2's order flags, `trace` for Story 83.11) and an orphan plan (Story 83.2) are not
   handed out: the Story does not name them, and each is the later Story's to add.
2. **Statuses are the core reader's.** An entry's status is the one `pyforge.core.ticket_tree.read_statuses` gives
   its reference. The core reader's row carries no file path, so the adapter joins an entry to its story file (the
   leaf whose frontmatter `id` is the entry's) and its plan (the file whose frontmatter `ticket` names the entry's id
   or its story file) by the rule the core reader and the script follow, and reads each file's frontmatter with
   Doctor's one fence-aware reader (`chain._frontmatter_parse_text`, DOCTOR-CAP-81).
3. **A requirement line** is a top-level list item of a `## Requirements`, `## Capabilities` or
   `## Capabilities Matrix` section of the initiative ticket (the sections `tickets.py` reads), outside fenced code,
   whose first token is an id holding a digit, followed by an optional parenthetical and a `:`. Its id is handed out
   as written (`DOCTOR-CAP-104`, `DOCTOR-REQ-3` with provenance `FR-3`, or `R3`), with its line number and the
   indented lines under it (a `verified:` line among them). Whether an id is in the right form is the readers'
   (Story 83.3), never the adapter's.
4. **"A tree with no `tickets/` folder"** is a checkout with no program `tickets/` folder: the guild's initiative has
   no `tickets/` folder of its own on the converted tree and is a store all the same.
5. **The guard's literals** are DOCTOR-CAP-104's eight (`epics.md`, `sprint-status`, `SPEC.md`, `planning-artifacts`,
   `implementation-artifacts`, `specs/spec-`, `_bmad/_config/`, `_bmad/scripts/memlog.py`) and one more,
   `docs/governance/spec-`, because Story 83.3's Then holds that a planted reader of it fails this Story's guard.
   A literal is matched as a substring of any string constant; a docstring, a bare string statement and a comment are
   not read; each literal piece of an f-string is.
6. **The guard's scripts** are the 29 under `scripts/` that this Spec governs or Doctor's Stories built: the
   `scripts/` entries of the Spec's `surface:`, the scripts its contract gives Doctor's chain, and the
   `scripts/spec_surface_allowlist.txt` entries whose reason names a Doctor Story. Two are also written by marshal
   Stories (`scripts/bmad_drift_check.py`, 139.15; `scripts/fleet_picture.py`, 139.18).
7. **The baseline's grain** is one row per file and literal, with the number of string constants that hold it: line
   numbers move with every edit, and a count still names each new constant (a file holding a literal more often
   than its row fails, naming every line that holds it).
8. **No AD.** "Every source reaches the store through one adapter" is held by DOCTOR-CAP-104 and by this guard; an AD would
   restate it. The Story leaves the choice here, and the choice is not to write one.
9. **The fixture's form** (the lead session's decision of 2026-12-12): a module under `tests/fixtures/ticket_tree/`
   describes the program with the kit's dataclasses and has one build function; a test builds it into `tmp_path`, and
   no generated tree is tracked.

### Living CAP citations

- spec-pyforge-doctor DOCTOR-CAP-104 (minted 2026-12-06, amended 2026-12-07 and 2026-12-10); FR-37; AD-5, AD-11 and AD-15
  hold.

## Boundaries & Constraints

**Always:**
- Reach the store only through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`; no store-path literal in
  Doctor's source (`tests/scripts/test_planning_store_has_one_resolver.py`).
- Build every fixture ticket with `pyforge.testing_kit.ticket_store`; a string a test writes to `tmp_path` is a test
  input, never a fixture tree.
- Show each new test red first; read every verdict from its exit code.

**Never:**
- Never move a source to the adapter (Stories 83.2 to 83.14); never touch `sources/capability_ledger.py` (steward
  Story 164.4 changes it).
- Never change the testing kit (marshal's) or write a fixture ticket part by hand.
- Never edit a `SPEC.md`, a memlog, a ledger, a `tickets.toml` or a Dream.

## Acceptance Criteria

**Given** 19 modules under `src/shared/packages/pyforge-doctor/src/pyforge/doctor/` and 11 of Doctor's 29 scripts
name a retired planning path in a string constant (319 constants; `sources/factory.py`, `sources/chain.py` and
`sources/board.py` the most in the package), each building its path from a pattern of its own
**When** `sources/store.py` wraps the `pyforge-core` reader and hands a source an initiative's folder, its ticket, its
`[[epic]]` and `[[entry]]` tables, each entry's story file and plan with the frontmatter of each, its deferred-work
ledger and a station's Tier-3 folder; a fixture program of two initiatives is built with the kit's builder; and a
meta-test reads the string constants of the package's `src/` and of Doctor's scripts against a baseline of today's
offenders
**Then** `pixi run --frozen -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py -q`
exits 0; over the fixture the adapter returns each initiative's folder, four entries reading `done`, `built`,
`blocked` and no plan, every requirement id as written, the frontmatter's `surface` mapping by Spec slug, the story
file's frontmatter of the entry with no plan, and a station's Tier-3 folder, which may be absent; a tree with no
`tickets/` folder is one `<source>-unevaluable` WARN; the guard exits 1, naming file and line, on a planted constant
`planning-artifacts/epics.md`, exits 0 on the same text in a docstring, and exits 1 when a baseline row names a file
that no longer holds its literal
**And** the adapter imports no station package and spawns nothing, each test was shown red first, no source moves,
and the doctor package and live-tree suites fail no test that did not fail on the start tree

**Commands (each verdict read from its exit code):**

- `PYTHONPATH=src/shared/packages/pyforge-doctor/src:scripts pixi run --frozen -e pyforge-doctor pytest src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py -q` exits 0.
- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test`, both pytest calls of `pyforge-doctor-live-test`, and
  `pixi run --frozen -e pyforge-ci pyforge-doctor-scripts-test`: no test id fails that did not on `b04c01cc82`.
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` and
  `pixi run --frozen -e pyforge-guild lint-types` exit 0.

</intent-contract>

## Binding

- Capability: spec-pyforge-doctor DOCTOR-CAP-104; FR-37; AD-5, AD-11 and AD-15 hold; no AD moves.
- Dream: `docs/dreams/pyforge-doctor.md`, the entries of 2026-12-06 and 2026-12-07 on the move;
  `docs/dreams/pyforge-steward.md`, rulings (a), (ae), (ag), (ah), (ai), (aj), (be) and (bl).
- Epic: Epic 83, wave 2 of the execution branch; branch `v7-w2-doctor-a`, cut from the provisional base `b04c01cc82`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it: no test
  id fails at the end that did not at the start, and the Story's own new tests pass.
- Spec surface, ledger key, initiative records and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

**Built and committed; ready for review.** Commits on `v7-w2-doctor-a`, from the provisional base `b04c01cc82`:

- `a4d6f35354`: this plan, `ready-for-dev`.
- `7d7ad55036`: the contract's rows (that file alone).
- `19a46501d8`: the adapter, its unit tests, the fixture program and the source-independence change.
- `7bf0fbcb86`: the guard and its baseline.
- `7b398871ad`: this plan, `in-progress`.
- `90b698cff1`: the merge of `v7-w2-kit` (marshal Story 139.23, head `95a46d6402`), with no conflict.
- `e991f74068`: the fixture's tickets and ledger built with the kit's new fields, and the tests over them.
- `a0462c2adf`: the guard's module carries `live_tree` as a whole (the trigger-map finding below).
- The commit that writes this section moves the status to `in-review`.

- **Measured at the start (`b04c01cc82`), against the Given.** The guard's own reading finds 19 package modules and
  11 of its 29 scripts holding a retired literal in a string constant, 319 constants in all (212 in the package, 107
  in the scripts; `sources/factory.py` 90, `sources/chain.py` 23, `sources/board.py` 16; `scripts/bmad_drift_check.py`
  70). The Given's "23 modules and 11 scripts" counts with another reader; the Given above holds the guard's counts.
  By literal: `planning-artifacts` 170, `implementation-artifacts` 64, `SPEC.md` 28, `specs/spec-` 21,
  `sprint-status` 20, `epics.md` 14, `docs/governance/spec-` 2.
- **The baseline**, written by the guard's own writer (`--root . --write-baseline`): 79 rows (file and literal), 319
  constants, in `src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json`. Stories 83.2 to
  83.11 and 83.14 lower their modules' rows as each re-points its readers, and Story 83.12 empties it.
- **Red first** (logs under the lane's scratch folder, `red/`). `test_sources_store.py` on the tree without the
  adapter: exit 2, `ImportError` at collection. The three fixture tests and the fence test, written before the fixture
  held the kit's new fields: exit 1, 4 failed (empty requirements, an empty `surface` mapping, no ledger). Twelve
  mutants of the adapter (no requirement lines, a status not from the core reader, `by_spec` empty, no store check, no
  `unevaluable` marker, no plan join, fences ignored, every section read, no `verified:` detail, no provenance, no
  ledger, a non-mapping `surface` accepted), run on the kit-built tests: each exit 1, caught by the test named for it.
  The guard on the live tree with no baseline: exit 1, 80 finding lines. Five mutants of the guard (no literals,
  docstrings read, no stale check, no new-offender check, a writer that raises rows): each exit 1 (the docstring
  mutant, first written so that it changed nothing, was written again and caught). A constant
  `planning-artifacts/epics.md` planted in `sources/store.py`: the live guard exit 1, naming `sources/store.py:412`
  for both literals. `test_source_independence.py` with `store.py` added and not exempted: exit 1
  (`test_every_real_sources_file_is_mapped_by_at_least_one_source`); the new AD-11 test against five mutants of
  `store.py` (imports `subprocess`, a lazy station import, `ticket_tree.status`, a `bmad_loop` constant, imports
  `cli_bridge`): each exit 1. Steward's trigger-map test on `e991f74068` named this lane's guard in two failures
  (`test_the_package_half_reads_nothing_outside_its_package[doctor]`, and 29 `scripts/` reads that fire no job): the
  module-level `SCRIPTS` sat in the package half under per-test marks. On `a0462c2adf` neither names a Doctor file.
- **Green, on `a0462c2adf`.** The Story's command: exit 0, 27 passed. `pixi run --frozen -e pyforge-guild lint-types`:
  exit 0. The store guard (`tests/scripts/test_planning_store_has_one_resolver.py`, `-e pyforge-ci`): exit 0, 15
  passed. Doctor's public-contract test from a scratch copy whose `_CONTRACT` names the converted `contract.md`: exit
  0, 100 passed (on `7d7ad55036`'s rows; the adapter's public names have not changed since).
- **Doctor's suites, start and `a0462c2adf`, each read from its exit code.** `pyforge-doctor-test`: exit 0 both;
  2,996 then 3,016 passed. The live half's first call: exit 1 both; 18 failed and 88 errors both, 1,450 then 1,462
  passed, the same 106 failing ids (`test_public_contract.py`'s 88 errors are its v6 `_CONTRACT` path, Story 83.12's).
  The second call (`test_check_speed_budget.py`): exit 1 both, the same id (a median 7.37 s, then 7.13 s, of CPU
  against 5 s; it passed once on this lane, at `7bf0fbcb86`). `pyforge-doctor-scripts-test` (`-e pyforge-ci`): exit 1
  both, the same 5 failing ids. No id fails at the end that did not at the start.

### Then clauses

| Clause | Test | Over |
|---|---|---|
| the Story's command exits 0 | both modules | |
| each initiative's folder | `test_each_initiative_folder_is_the_one_the_resolver_names` | the kit-built fixture |
| four entries reading `done`, `built`, `blocked` and no plan | `test_the_four_entries_read_done_built_blocked_and_no_plan` | the kit-built fixture |
| every requirement id as written | `test_every_requirement_id_of_the_fixture_is_handed_as_written` | the kit-built fixture: `CHNSTN-CAP-1` and `FTFLAG-CAP-1` (two Specs sharing a number), `DOCTOR-CAP-104`, `DOCTOR-REQ-3 (FR-3)` with a `verified:` line, `R4 (FR-4)` |
| the frontmatter's `surface` mapping by Spec slug | `test_the_fixture_surface_mapping_comes_by_spec_slug` | the kit-built fixture (`surface`, `owner-dream`) |
| the story file's frontmatter of the entry with no plan | `test_each_plan_and_story_file_comes_with_its_frontmatter` | the kit-built fixture |
| a station's Tier-3 folder, which may be absent | `test_a_stations_tier3_folder_may_be_absent` | the kit-built fixture |
| the deferred-work ledger (the When) | `test_the_fixture_ledger_is_handed` | the kit-built fixture |
| a tree with no `tickets/` folder is one `<source>-unevaluable` WARN | `test_a_tree_with_no_tickets_folder_is_one_unevaluable_warn` | an empty `tmp_path` |
| the guard: a planted constant, a docstring, a stale row | the guard's planted cases | planted files, and the live plant above |
| the adapter imports no station and spawns nothing | `test_the_store_adapter_imports_no_station_and_spawns_nothing` | `test_source_independence.py` |

No test writes store text of its own any more. The requirement-line edge cases (a fence, prose, another section, a
`## Capabilities` section) and the `surface` that is no mapping are kit-built variants of the fixture
(`dataclasses.replace` on the guild's initiative). Two tests still change a file after the kit wrote it, since the
kit writes only frontmatter that parses: a ticket and a plan whose frontmatter cannot be read, and a `tickets.toml`
that does not parse.

### Outside the minted Surface

- `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py`: `store.py` joins `NON_SOURCE_MODULES`
  (it judges no station and gathers nothing), and a new test holds it to AD-11 for every station and to spawning
  nothing; without the change the meta-test fails on the new file.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, on the lane's head `ceeb4a0fc4`, passed this Story with no send-back: one round, so
`review_loop_iteration` is 1. Measures, as the reviewer took them, at the head and on a scratch clone of the base
`b04c01cc82`:

- `pyforge-doctor-test` exit 0, 3,016 passed (the base had 2,996, so 20 new ids, none failing). The live half's first
  call exit 1 with the same 106 ids at the base and at the head (88 `test_public_contract` errors and 18 failures);
  its second call, the speed budget, depends on load and passed at the head. `pyforge-doctor-scripts-test` exit 1 with
  the same 5 ids. The Story's command 27 passed, the store guard 15 passed, `lint-types` exit 0, and steward's
  trigger map has the same four failing ids, none naming a doctor file.
- The adapter over the real converted store: 2,273 entries, no difference from core's rows. The guard's recount: 79
  rows and 319 hits (212 in the package, in 19 modules; 107 in 11 scripts), in 280 distinct constants. The plan's
  "319 constants" is so 319 hits in 280 distinct constants, and where the plan says two tests change a file after the
  kit wrote it, the reviewer counts three. Mutants: the builder's 12 killed; the reviewer's of the adapter, 11 killed
  and 5 survive; of the guard, 11 killed and 1 survives.
- The prefixed requirement forms are proved on the fixture only until the fold: the real initiative tickets carry 661
  `R<n> (FR-<n>)` requirement lines and no prefixed CAP line on the unfolded tree (the reviewer's note).
- The guard reads 29 `scripts/` files, two of them marshal's (`scripts/bmad_drift_check.py`,
  `scripts/fleet_picture.py`); the reviewer gives it as information, with the command to run after each wave 2 merge:
  `pixi run --frozen -e pyforge-doctor python src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py --root .`.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words), and already on the Spec's memlog and on the Dream entry "Doctor's
Epic 83 takes what the build and the separate review of Story 83.1 found": the Given's counts are the guard's (19
modules, 11 scripts, 319 constants); the guard's two files are on this Story's Surface; Stories 83.2, 83.4 and 83.11
gain `sources/store.py` on their Surface, and each other Story that reads the store gains the sentence that a Story
needing more of the adapter extends it in a commit of its own; DOCTOR-CAP-104's list of literals names
`docs/governance/spec-`, which the guard as built already held (the reviewer's ninth-literal finding is closed by that
render); Story 83.2 switches the adapter to `TicketRow.story` and `TicketRow.plan` (landed on the wave's branch as
`1aa8f08bac`) and drops its own join; Story 83.3 decides whether the requirement grammar follows `tickets.py`; Story
83.12 makes the public-contract test read the contract at its v7 place and decides whether the guard also reads glob
and split spellings. The contract's three rows (`sources/store.py` `unevaluable`, and the `pyforge.core` and
`pyforge.core.errors` imports) landed as `7169539bb8`, so no row is added at this close.

Landed on the wave's branch as `be706afec5` (the plan, `ready-for-dev`) to `44b4d267a5` (the plan, `in-review`).

Stays open: eleven deferrals in this plan, three medium (the `planned` default, the dropped initiative, steward's
trigger map) and eight low. Doctor Story 83.2 owns seven of them, Story 83.3 one and Story 83.12 two; the trigger map
belongs to the lanes that moved the paths it names. No operator-run proof is open. DOCTOR-CAP-104 stays carried by Story
83.12 (the baseline holds no row only when Epic 83 closes).

## Spec Change Log

- 2026-12-12: minted on branch `v7-w2-doctor-a` from the Story's text in the archived `epics.md`, released by ruling
  (cb), 'Release all 75 (Recommended)'. Status `draft`, then `ready-for-dev` with the readings above.
- 2026-12-12: `in-progress`. The adapter, the fixture's kit-built parts, the guard and its baseline, and the contract's
  rows are built and committed; the fixture's ticket parts wait on marshal Story 139.23 (the Result's table). The
  Given's counts are the guard's own (19 modules, 11 scripts, 319 constants).
- 2026-12-12: `in-review`. Marshal Story 139.23's kit merged into the lane; the fixture's tickets and ledger built with
  it and the three waiting tests added over them; the guard's module marked `live_tree` whole. The Result holds the
  evidence; the join `deferred:` entry is the lead session's decision of 2026-12-12 (Story 83.2 owns the switch).
- 2026-12-12: `done`, closed by the lead session after one separate review (PASS, no send-back; `review_loop_iteration`
  is 1). The Result's last part holds the review, the lead session's decisions and what stays open; nine deferrals
  from the review are added, each with its owner Story.

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-REQ-37` (FR-37). Restored `DOCTOR-REQ-37` on `archive-v6/epics.md` line 4871: Story 83.1's `FR/AD` line names `FR-37`.
