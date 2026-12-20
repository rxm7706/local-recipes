---
title: "74.4: the currency check judges decks against the ticket tree"
type: chore
ticket: 4
created: '2026-12-16'
status: done
story: 74-4-the-currency-check-judges-decks-against-the-ticket-tree
spec: spec-pyforge-herald
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["scripts/deck_currency.py", "tests/scripts/test_deck_currency.py", "src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py", "src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/architecture-pyforge-herald-2026-08-01/architecture-pyforge-herald-2026-08-01.md
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
warnings: []
deferred:
  - summary: "No test shows that the two store modules are loaded from the tree at `--root`"
    evidence: |-
      2026-12-12, the separate review of Story 74.4. `store_modules` builds the shared leaf's path from `--root`
      (`scripts/deck_currency.py` line 277, `src = root / CORE_SRC`), and its docstring says a process that has
      loaded the modules already, as a test run has, keeps its copy; the review found no test that shows them
      loaded from the tree at `--root`.
    location: "scripts/deck_currency.py:277"
    severity: low
  - summary: "No test reads a companions folder that is not the initiative folder itself"
    evidence: |-
      2026-12-12, the separate review of Story 74.4. `scripts/deck_currency.py` line 422 joins a row's `companions`
      folder to the initiative folder (`folder if sub == "." else folder / sub`); the review found no test with a
      row whose `companions` is other than `.`.
    location: "scripts/deck_currency.py:422"
    severity: low
  - summary: "No test plants a dropped story to show it is in no volatile count"
    evidence: |-
      2026-12-12, the separate review of Story 74.4. `scripts/deck_currency.py` line 520 leaves a `dropped` status out
      of the stories counted; the review found no case of the volatile counts that plants a dropped story.
    location: "scripts/deck_currency.py:520"
    severity: low
  - summary: "The script's docstring still calls the two store modules standard library themselves"
    evidence: |-
      2026-12-12, the separate review of Story 74.4 found the phrase imprecise in the AD-24 text the build proposed,
      and the lead session corrected the docstring's other sentence at the landing. Read at the close:
      `scripts/deck_currency.py` lines 10 to 12 say the two modules are "standard library themselves" and line 275
      calls them "standard library modules"; they import `errors`, `roster` and `process` of the same folder, which
      import the standard library alone. herald:AD-24 and HERALD-CAP-66 are amended without the phrase by this close.
    location: "scripts/deck_currency.py:11"
    severity: low
---

# 74.4: the currency check judges decks against the ticket tree

## Intent

`scripts/deck_currency.py` finds what it judges against where the conversion and the fold left it. Each station's
`contract.md` and the core contract are read from the folder of the Spec's companions, which the capability id map's
`prefixes` name (read as data from the judged tree) and `pyforge.core.planning_store` resolves. A cited capability's
marker is read from the map's `capabilities`: by its prefixed id (`HERALD-CAP-12`, the Spec its prefix names, in
whichever of the nine initiatives holds it), as `spec-<slug>:CAP-n`, or bare (`CAP-n`, the deck's own Spec's). The
volatile story and epic counts come from the ticket tree through `pyforge.core.ticket_tree.read_statuses` and the
initiatives' epic files, as `scripts/deck_facts.py` counts them, the ninth initiative in the fleet totals. A path under
`planning-artifacts/` cited in a code span is a `moved-path` finding. The two store modules are loaded from the judged
tree's shared leaf; the script still imports nothing else beyond the standard library and PyYAML.

## Boundaries & Constraints

- Standard library, PyYAML and the two store modules only; no store path literal in the script (marshal 139.1's
  guard) or in its test (herald's own check).
- The verdict still moves on structural drift only; a count never moves it. `herald deck currency`'s argv does not
  move, so `src/shared/packages/pyforge-herald/src/pyforge/herald/currency.py` is untouched. Doctor's source is not
  touched.
- No edit to the ticket tree, the id map, a `SPEC.md`, a memlog or the architecture spine: herald:AD-24's new clause
  goes to the lead as an exact text.
- The fixture ticket tree is built with `pyforge.testing_kit.ticket_store`, never by hand; its stations are roster
  stations the resolver addresses (atlas and warden stand where the fixture's alpha and beta stood).

## Acceptance Criteria

The Given / When / Then / And of `### Story 74.4` in `archive-v6/epics.md` of this initiative.

## Binding

HERALD-CAP-66 (the clause tagged for this Story); FR-17.3; herald:AD-24 is amended (to the lead).

## Verification

- `pixi run --frozen -e pyforge-guild pytest tests/scripts/test_deck_currency.py -q`.
- `python scripts/deck_currency.py --root <clone> --json` in a fresh blobless clone, with PyYAML alone; and `--root` a
  path that is not a readable tree (exit 2).
- Herald's two halves in `-e pyforge-herald`; `tests/scripts/test_planning_store_has_one_resolver.py` (`-e pyforge-ci`);
  the two cross-station ratchets; `lint-types`.

## Result

Built; in review. Commits on `v7-w2-herald-a`: `9055a788d4` (herald's check lists the script and its test),
`6d06a3edee` (the check on the ticket tree, its tests), `fe6ddf5797` (herald's history test plants the tree the
check now reads). Logs are under the lane's scratch folder `b2/`.

**Built.**
- `scripts/deck_currency.py` loads `pyforge.core.planning_store` and `pyforge.core.ticket_tree` from the judged tree's
  `src/shared/packages/pyforge-core/src` (`store_modules`; a process that has them loaded keeps its copy). The two are
  standard library; `read_statuses` reads a plan's status with no `uv` and no installed package.
- It reads `docs/foundry/capability-id-map.yaml` as data: `prefixes` give each Spec's initiative and companions'
  folder, resolved through `planning_store.initiative_dir`, where each station's `contract.md` and the core contract
  are read; `capabilities` give each capability's first dated marker and the map line it stands on. A tree with no
  map exits 2.
- A cited capability is read by its prefixed id (`HERALD-CAP-12`: the Spec its prefix names, in whichever of the nine
  initiatives holds it), as `spec-<slug>:CAP-n`, or bare (`CAP-n`, the deck's own Spec's); a retired one shown live is
  `retired-cap`, naming the map line. A prefix the map does not name is not judged.
- The volatile story and epic counts come from the ticket tree as `scripts/deck_facts.py` counts them (a `dropped`
  story in neither figure, a `built` one never done, an epic done where its file reads `done`), the ninth initiative
  in the fleet totals; a roster station the store holds no initiative for leaves the fleet totals unreported.
- A path under `planning-artifacts/` cited in a code span is a `moved-path` finding (in place of `missing-path`).
- `src/shared/packages/pyforge-herald/src/pyforge/herald/currency.py` and doctor's source are untouched: the argv
  does not move.

**Then.** `pixi run -e pyforge-guild pytest tests/scripts/test_deck_currency.py -q`: 79 passed.
- The fixture is a kit-built ticket tree (atlas, warden, herald and the ninth initiative), the capability id map and
  the shared leaf; atlas and warden stand where the v6 fixture's alpha and beta stood, since the resolver addresses
  roster stations only.
- Red first, on today's logic with only the two new constants planted (`b2/red/74-4-tests-on-todays-logic.log`):
  21 fail, among them the retired capability shown live (bare, qualified by its Spec's name, and both prefixed cases),
  the flags judged against the carried `contract.md` (`test_a_flag_*`, herald's own contract), both `moved-path`
  cases, the volatile counts and the tree with no map.
- The two prefixed cases, own station's (`ATLAS-CAP-2`) and the ninth initiative's (a fixture charter capability), red on today's
  pattern in the new script (`b2/red/74-4-prefixed-on-todays-pattern.log`).
- The import test admits the two store modules and nothing else new: `outside_imports` reads the import statements
  and each literal `import_module("...")`; three planted imports (`requests`, `pyforge.herald`,
  `pyforge.core.process`) are each named.
- Blobless clone: `git clone --filter=blob:none` of this branch (75,028 blobs missing from history), run by
  `python3.14 -S` with PyYAML alone on the path: `deck_currency.py --root <clone> --json` exits 0 and prints verdict
  `drifted` (62 findings: 40 `input-hash`, 12 `missing-path`, 9 `moved-path`, 1 `cited-task`; `b2/blobless-run.json`).
  `--root` a missing folder exits 2 ("is not a readable directory").

**And.**
- The verdict still moves on structural drift only (the volatile tests pass); `herald deck currency` and doctor's
  source are untouched, and doctor's source imports no `pyforge.herald`.
- Marshal 139.1's guard names nothing in `scripts/deck_currency.py`. Herald's own check lists the script and its
  test, exits 0, and exits 1 naming `tests/scripts/test_deck_currency.py:806` on a literal planted in the test
  (`b2/red/74-4-check-planted-test.log`).
- The Story's stop-and-ask did not fire: the two modules import only the standard library, need no `uv` to read a
  status, and the prefixes are data in the map, read with PyYAML alone in the blobless clone.

**What the real tree now shows.** On this branch the check reads 62 findings. The 9 `moved-path` and the 12
`missing-path` are prose citations of v6 paths in herald's docs pages and the decks (`_bmad/_config/manifest.yaml`,
the charter Spec's v6 folder under `docs/governance/`, `planning-artifacts/`): Stories 74.5 (docs pages) and 74.6 (deck prose). The
one `cited-task` is the `llm-knowledge-bases` example deck's `pixi run wiki-ask`, there at the start. The 40
`input-hash` findings are this lane's: Story 74.3's refresh rewrote marked literals in the Marp sources and the
posters, so each deck's four derived exports (two PPTX, the Marp HTML, the Infographic Deck) no longer match their
stamps; the refresh run's export step re-derives them (deferral in Story 74.3's plan).

**Bar** (start `9c5037b8dd`, `b2/start/`; final `6d06a3edee`, `b2/final-74-4/`, and `fe6ddf5797`, `b2/final-74-4b/`).
- Herald package half: 1186 passed, 3 skipped, at both ends.
- Herald live half, call 1: on `6d06a3edee` 10 new failing ids, all `test_deck_history.py` (its planted tree was a
  v6 Spec the check no longer reads); `fe6ddf5797` restates that tree (the station's markers in the map and the shared
  leaf; a planted `shipped` marker turns its retired-cap case red, `b2/red/74-4-history-planted-shipped.log`), and
  the call reads the start's 68 ids again, none new. Call 2: 5 passed.
- Deck scripts: 183 passed. Repaired by this Story: the three cases of
  `test_herald_s_own_contract_judges_a_flag_cited_for_herald`.
- Doctor's currency tests (`-k currency`): 153 passed. `tests/scripts/test_fleet_picture_deck_currency.py`: 7 passed.
- Ratchets: core's 18 passed. Steward's trigger-map test: the same 8 failing ids at both ends; its lines that name this
  lane's files are `herald_live` reads of `scripts/deck_facts.py`, `tests/scripts/test_deck_facts.py` and
  `tests/scripts/test_deck_currency.py` (root handoffs for the lead: the workflow's `herald_live` filter and
  `on.pull_request.paths`). Marshal 139.1's guard: the same failing id; its rows name the fold's three scripts, `scripts/bmad_v7_fold.py`,
  `scripts/bmad_v7_fold_check.py` and `scripts/bmad_v7_fold_guild.py` (corrected at the close; the text said
  `scripts/bmad_v7_fold.py` alone).
- `lint-types` exits 0; `git status --porcelain` is empty.

**File outside the listed Surface:** `src/shared/packages/pyforge-herald/tests/unit/test_deck_history.py` (herald's
own test of Story 67.7, whose planted tree this Story's change made unreadable).

**Exact texts for the lead** (where, current, proposed).
1. herald:AD-24, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/architecture-pyforge-herald-2026-08-01/architecture-pyforge-herald-2026-08-01.md`
   line 1221. Current: "judging the tree at `<path>` and importing only the standard library and PyYAML (the
   `scripts/deck_facts.py` pattern), registered as the Guild task `deck-currency`." Proposed: "judging the tree at
   `<path>` and importing only the standard library, PyYAML and the two store modules `pyforge.core.planning_store`
   and `pyforge.core.ticket_tree`, standard library themselves and loaded from the judged tree's
   `src/shared/packages/pyforge-core/src` (the `scripts/deck_facts.py` pattern; amended by Story 74.4), registered as
   the Guild task `deck-currency`. It reads each Spec's prefix, its companions' folder and each capability's marker
   from `docs/foundry/capability-id-map.yaml`, as data."
2. HERALD-CAP-66, `_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/initiative-pyforge-herald.md` line
   161. Current: "which judges the tree at `<path>` and imports only the standard library and PyYAML (the
   `scripts/deck_facts.py` pattern)". Proposed: "which judges the tree at `<path>` and imports only the standard
   library, PyYAML and the two store modules `pyforge.core.planning_store` and `pyforge.core.ticket_tree`, loaded from
   the judged tree (the `scripts/deck_facts.py` pattern)".

### Reviews and `done`, 2026-12-12 (the lead session)

One review round, so `review_loop_iteration` is 1. The separate review (reviewer `a01e554ff6728c6d5`, lane
`v7-w2-herald-a`, `789b56a144..f652fcb48f`, which covers this Story, Story 74.1, Story 74.3 and the fold's marker
fix) passed this Story with no send-back.

Measures, as the reviewer took them: the cited capability forms, the retired-capability finding, the moved-path
finding and the import rule are right, and a blobless re-run of the check prints 62 findings, all real. The deck
scripts' tests: 183 passed on the wave's branch after the landing.

Corrections to this plan, made at the close: the Bar line on marshal 139.1's guard said it names
`scripts/bmad_v7_fold.py` only, and the guard's rows name the fold's three scripts (corrected in place). The
citation check named the fixture prefix this plan once quoted; the lead session reworded it at the landing
(`8e7a4a1a56`).

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The 40 `input-hash` findings the check reads on the real tree go to Story 74.6's refresh run (they are the
   deferral of Story 74.3's plan), and the 9 moved-path and 12 missing-path findings, prose citations of v6 paths in
   herald's docs pages and the decks, go to Stories 74.5 (docs pages) and 74.6 (deck prose). The one `cited-task`
   finding is an example deck's, there at the start.
2. This close renders the texts the review found true. The three status tags of HERALD-CAP-66 read 'built
   2026-12-12; Story 74.4' where they read 'unbuilt; Story 74.4'; its sentence says the script imports "the standard
   library, PyYAML and the two store modules" ("Exact texts for the lead" item 2 above); and herald:AD-24 takes
   item 1 with the review's two corrections: the two store modules are not "standard library themselves" (they
   import their own siblings `errors`, `roster` and `process`, which import the standard library alone), and the
   parenthetical "the `scripts/deck_facts.py` pattern" holds for the import list only. A decision line on herald's
   memlog quotes each sentence before and after.
3. The lead session corrected the script's docstring at the landing (`e849aae05a`), where it said the judged tree
   supplies data and never code; the docstring's phrase "standard library themselves" is the fourth deferral.
4. For the wave 2 integration change: the workflow's `herald_live` filter and `on.pull_request.paths` gain
   `tests/scripts/test_deck_currency.py` as well as the two files of Story 74.3.

Landed on the wave's branch by cherry-pick with Stories 74.1 and 74.3, as 29 picks of lane `v7-w2-herald-a`: this
Story's `2548eaa4f5` to `117593a05c`.

Stays open: four deferral entries in this plan, all low (the three test gaps and the docstring's phrase); the 40
`input-hash` findings (Story 74.6), the 9 moved-path and 12 missing-path findings (Stories 74.5 and 74.6). No
operator-run proof is owed.

## Spec Change Log

- 2026-12-12: passed the separate review; closed `done` by the lead session (see "Reviews and `done`" in Result).
  `review_loop_iteration` is 1. Four low deferrals are added and one Bar line is corrected.

## Covers (v7 ids)

Added 2026-12-19 by herald Story 75.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `HERALD-REQ-63` (FR-17.3). Restored on the evidence of `archive-v6/epics.md` line 3776, the archived Story's `**FR/AD:**` field, which reads: spec-pyforge-herald CAP-66 (amended 2026-12-06 and 2026-12-07; the clause tagged for this Story); FR-17.3; herald:AD-24 is amended by this Story (the check also loads the two store modules from the tree it judges, and reads the ...
