---
title: '165.7: the Frames, the foundry seed and the capability ledger name the v7 store'
type: chore
ticket: 7
created: '2026-12-16'
status: done
story: 165-7-the-frames-the-foundry-seed-and-the-capability-ledger-name-the-v7-store
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["docs/foundry/frames/pyforge.frame.md", "docs/foundry/frames/stations/", "docs/foundry/frames/README.md", "docs/foundry/capability-ledger.yaml", "src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger_check.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/frames.py", "src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger.py", "src/shared/packages/pyforge-steward/tests/unit/test_cutover_ledger_check.py", "src/shared/packages/pyforge-steward/tests/unit/test_cutover.py", "src/shared/packages/pyforge-steward/tests/unit/test_frame_preflight.py", "src/shared/packages/pyforge-steward/tests/meta/test_capability_ledger_live.py", "src/shared/packages/pyforge-steward/tests/meta/test_cutover_case_list.py", "scripts/memlog_fidelity_check.py", "tests/scripts/test_memlog_fidelity_check.py", "src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py", "docs-site/src/content/dossier/dossier.yml", "pixi.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-capability-ledger/extract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-capability-ledger/modes.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-regenerate-not-fold/ab-sync.md
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
warnings: []
deferred:
  - summary: >-
      Three case-list rows and three launch-slice rows name tests that doctor's chain-completeness Story and marshal's
      finalize Story renamed or retired, so the case-list meta test still fails two ids after this Story re-points its
      paths; the two companions are under the store and are the lead's to edit.
    evidence: |-
      2026-12-16, steward Story 165.7 build. `src/shared/packages/pyforge-steward/tests/meta/test_cutover_case_list.py`
      now reads the companions in the steward initiative; `test_every_case_list_nodeid_resolves` names
      `k-launch-mint`, `k-launch-land-finalize` and `k-launch-ledger-promote`, and
      `test_every_launch_slice_step_with_an_a_test_has_a_case_row` the same steps of `launch-slice.md` (lines 38, 49,
      50). The renames are in commits 577d861c13 (doctor) and 623e0c7516 (marshal, which retired the ledger
      promotion). The texts are in this plan's Result.
    location: _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/foundry-regenerate-not-fold/case-list.md:78
    severity: medium
  - summary: >-
      The capability ledger's leading comment still cites `fcl:CAP-1`, the id form of before the move; the generator
      keeps the comment block as written, so only a hand edit by the lead moves it.
    evidence: |-
      2026-12-16, steward Story 165.7 build. `docs/foundry/capability-ledger.yaml` line 1 reads "the strangler routing
      map (fcl:CAP-1)"; `src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger.py` `_comment_block`
      carries the leading comments unchanged. Proposed: "(CAPBLT-CAP-1)".
    location: docs/foundry/capability-ledger.yaml:1
    severity: low
  - summary: >-
      The extract's check and the generator spell the store's folder and file names as literals (`tickets`,
      `tickets.toml`, and the companion folders `foundry-capability-ledger` and `foundry-regenerate-not-fold`), because
      core's `TicketRow` carries no `covers` and no companion path
    evidence: >-
      2026-12-12, the separate review of Story 165.7. `src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger_check.py`
      holds `_TICKETS = "tickets"` and `_BREAKDOWN = "tickets.toml"` (lines 120 and 121) and the `CASE_LIST` companion path
      (line 114); `cutover_ledger.py` line 87 names `foundry-capability-ledger / extract.md`. A core Story that gives
      `TicketRow` its `covers` (the entry in Story 165.5's plan names `after`) lets the check stop reading the tables.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger_check.py:120
    severity: low
  - summary: >-
      The `planned` status of `_LIVE_STORY` is untested: a Story waiting as `planned` carries a never-built capability,
      and only the finding's message changes with it
    evidence: >-
      2026-12-12, the separate review of Story 165.7. `cutover_ledger_check.py` line 126 reads
      `_LIVE_STORY = frozenset({"blocked", "backlog", "planned"})`, and `_never_built` takes the live Stories from it (line
      526); no test plants a `planned` Story. No owner is named.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger_check.py:126
    severity: low
  - summary: >-
      The docstring of the memlog fidelity check says a `--compare` may report drift and the script still exits 0, but
      `main` returns 1 when `--compare` finds byte drift; the line is older than this Story
    evidence: >-
      2026-12-12, the separate review of Story 165.7. `scripts/memlog_fidelity_check.py` line 26 reads "0 = the seed is
      whole (compare may still report drift); 1 = findings", and `main` ends with
      `if findings or (args.compare and summary["byte_drift"]): return 1`. No owner is named.
    location: scripts/memlog_fidelity_check.py:26
    severity: low
  - summary: >-
      The re-key check of `test_cap_citations.py` flags 104 lines at the tip of this Story's lane where it flagged 3 at the
      start
    evidence: >-
      2026-12-12, the separate review of Story 165.7. `src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py`
      `test_rekey_pairs_follow_the_provenance_map` (line 787) is the re-key check; the review leaves the lines to Story
      165.13, which carries the capability meta-tests' reading of ids.
    location: src/shared/packages/pyforge-steward/tests/meta/test_cap_citations.py:787
    severity: low
---

# 165.7: the Frames, the foundry seed and the capability ledger name the v7 store

<intent-contract>

## Intent

**Problem:** after the conversion (Story 164.3) and the fold (Stories 164.4 and 164.10) no the initiative ticket of a
live Spec remains.


Ledger key: `165-7-the-frames-the-foundry-seed-and-the-capability-ledger-name-the-v7-store`. Type / Effort / Deps:
chore / M / S-164.4, S-164.10, S-165.5. Flag: none (`type: chore`).

### Readings this Story makes

1. **A live capability** is a requirement line `- <PREFIX>-CAP-<n>:` under `## Requirements` of an initiative ticket
   whose status is `ready` or `in-progress`, and whose id the map holds; its Spec, number, handle and dated marker are
   the map's. A requirement line the map lacks, and a map row no ticket holds, are findings of the check.
2. **A row's id** is the map's prefixed id (this plan's reading of operator ruling 2026-12-07 (be), 'Prefix every
   Spec', as the Story states it). A row's `station` stays what it read (`pyforge-<station>`, or `governance` for the
   guild's Specs) and its `spec` and number do not move.
4. **The seed** is the station Dream, the initiative ticket and its `.memlog.md` (ruling (as)); the memlogs archived
   before the move stay in it (assumed by the Story, the operator's to confirm). An archived the initiative ticket is history.

### Living CAP citations

- STEWRD-CAP-198; FR-72. No capability text moves here; the sentences to amend are handed to the lead.

## Boundaries & Constraints

**Always:**
- Each new or restated test red first (on the untouched tree or a planted input), its log in the lane's scratch folder.
- Reach the store through `pyforge.core.planning_store` and `pyforge.core.ticket_tree`; no store literal in a package
  or script file.
- The ledger file is written only by `steward cutover plan --regenerate`, in a commit of its own.

**Never:**
- Never edit a companion (`extract.md`, `modes.md`, `ab-sync.md`), the architecture document, a memlog, an initiative
  ticket, the id map or a `tickets.toml`: their texts go to the lead.
- Never edit `test_station_tests_trigger_map.py`, `.github/workflows/pyforge-station-tests.yml` or another lane's
  baseline group; never skip, xfail or delete a test.

## Acceptance Criteria


**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-steward frame-preflight` exits 0; `pixi run --frozen -e pyforge-guild
  memlog-fidelity-check` exits 0.
- `steward cutover plan --check` reports the findings and warnings of the commit before Story 164.3 (`38aee0ca14`:
  no finding; 56 `no-marker` and 16 `defaulted-row` warnings), ids read through the map, plus the `no-marker` warning
  of `ACCEL-CAP-1`.
- Both halves of steward's suite in `pyforge-steward`: no failing id that did not fail at `64dc6fbb28`, the ids this
  Story repairs listed; the two cross-station ratchets name no file of this Story.
- `canonical-names-check`, `ad_citation_check.py` and `lint-types` exit 0 or fail only on ids that failed at the start.

</intent-contract>

## Binding

- Capability: STEWRD-CAP-198; FR-72.
- Epic: Epic 165, wave 2 of the execution branch; branch `v7-w2-steward-i`, start commit `64dc6fbb28`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted-tree rules read it.
- Spec surface, initiative text, the ticket's status and `done`: the lead session's.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built on branch `v7-w2-steward-i` from `64dc6fbb28`; status `in-review`. The lead's separate review judges it.

**Prerequisite.** The `after` list names 165.5, whose plan reads `in-review` on the start commit (landed; its fix lane
pending, `build-next.md`). The launch message sent this build anyway; it reads nothing 165.5's fix could change.

**What changed** (commits after the plan's two):

- `c5899e4ac4` Frames: each station Frame names three `Seed:` lines (the Dream, the initiative ticket, its
  `.memlog.md`), one `Derived:` line (the station's `contract.md`, steward's `oracle-map.md` too) and one `History:`
  line (the archived the initiative ticket); the estate Frame states the seed as ruled (as) and points at `.agents/skills/`;
  `docs/foundry/frames/README.md` states the rule; `frames.py` gives `pointer-missing` for a pointer path that does
  not exist.
- `cf2f4f5eb2` `cutover_ledger.py`: `live_specs` reads the nine initiative tickets, `requirement_ids` their `##
  Requirements` lines, `id_map` the map; `live_caps` joins them (id = prefixed id, path = ticket, heading = the
  normalised handle, marker = the map's); `unmapped` names a line the map lacks and a map row no ticket holds; a
  row of before the move is re-keyed by the map's `ledger` column and keeps every decided field; `EXTRACT_PATH`
  comes from the resolver. `cutover_ledger_check.py`: `CASE_LIST` from the resolver; citing stories from each
  initiative's `tickets.toml` (read through the map) and the entries' `covers`, statuses from the ticket tree;
  three new findings (`unprefixed-id`, `unmapped-capability`, `path-drift`); an `archive-*` path is archived.
- `48bce749d0` `scripts/memlog_fidelity_check.py` inventories each initiative ticket, its memlog and its Dreams, and
  each dated spine's memlog; `--root`; the recipe is the v7 route (memlog decision, then `bmad-agent-po`).
- `cdd36e439a` herald's dossier test reads the case list in the steward initiative.
- `f3a7bda698` the ledger, written by `steward cutover plan --regenerate` (no hand edit): 969 rows re-keyed, every
  decided field and the cells unchanged (checked row by row against the map), header `extract:` re-pointed.
- `401e1b22ab` the dossier's three verified claims cite `CAPBLT-CAP-1` and `CUTOVR-CAP-12`.
- `a7b6e256ec`, `db8f6966c7`, `8591bb6e24`: the fixture cell's real folder; the guard baseline (7 entries pruned, 12
  given reasons); a mypy rename.

**Each Then, its test and its red run** (logs under `~/.cache/pyforge-wave2-work/lane-steward-i/red/`):

- `frame-preflight` passes (exit 0, 9 Frames) and a test fails on a missing `Seed:`/`Derived:` path:
  `test_frame_preflight.py::test_a_pointer_path_that_does_not_exist_fails[Seed|Derived|History]`, red before the
  check (`165-7-frames-pointer.log`); the live `test_live_repo_has_exactly_nine_valid_frames` red on the old Frames
  (`165-7-frames-live-red.log`).
- `steward cutover plan --check` on the tip: no finding, 57 `no-marker` and 16 `defaulted-row` warnings; on
  `38aee0ca14` (before 164.3, an archive of that commit): no finding, 56 and 16. Mapped through the map the sets are
  equal but for `no-marker ACCEL-CAP-1` (the row the move added for the accelerator contract).
- Every row's `path` exists, the rows equal the map's 969 (the guild's 30 among them), each id prefixed, a planted
  old-form id and a planted map or ledger row fail: `test_capability_ledger_live.py`
  (`test_the_ledger_rows_are_the_map_rows_by_their_prefixed_ids`, `test_every_row_path_exists`,
  `test_a_planted_map_or_ledger_row_is_named`, red on the unregenerated ledger, `165-7-meta-before-ledger.log`) and
  `test_cutover_ledger_check.py` (`test_a_row_id_in_the_form_of_before_the_move_is_unprefixed`,
  `test_a_map_row_whose_ledger_row_is_missing_fails`, `test_a_ledger_row_whose_id_the_map_lacks_is_an_orphan_row`;
  the module on the old code: 87 failed, `165-7-test_cutover_ledger_check-old-code.log`); the generator's module on
  the old code: 30 failed (`165-7-test_cutover_ledger-old-code-assert.log`), the re-key rule removed: 2 failed
  (`165-7-rekey-rule-removed.log`).
- `memlog-fidelity-check` exits 0 (9 tickets, 8 dated spines) and names no retired skill:
  `tests/scripts/test_memlog_fidelity_check.py`, 7 failed on the old script (`165-7-memlog-fidelity-red.log`).

**The bar** (start `64dc6fbb28`, final the commit that moves this plan): steward package half 0 → 0 failing (2833
passed at the start, 2853 at the tip, as the review measured); live half 19 → 15, none new, 4 repaired (`test_capability_ledger_live` two, `test_cutover_case_list`
`test_the_count_line_equals_the_rows` and `test_a_planted_count_is_reported`); herald 20 → 17, repaired the three of
`test_dossier_structure.py`; core-excl ratchet 0 → 0; steward trigger map 7 → 7 (same ids; it now names two files of
this Story as undeclared root handoffs, below); scripts lane 3 → 3, scripts-lib-test 13 → 13, core 5 → 5, none new.
`lint-types` exit 0; `canonical-names-check` exit 0; `ad_citation_check.py` exit 0; the resolver guard 15 passed;
`pixi lock --check` exit 0 (task description only). Still red and not this Story's: `test_cutover_case_list`'s
two node-id tests (the companions' rows, deferred above), `test_cap_citations` (165.13), `test_oracle_map` (165.13),
the trigger-map ids (the lead's integration), `test_no_station_assumes_local_recipes` and
`test_bmad_v7_conversion::test_two_runs_on_one_input_differ_in_no_byte` (red at start, no Story of this lane).

**Root handoffs for the lead** (`ROOT_HANDOFF_INPUTS`):
`src/shared/packages/pyforge-herald/tests/unit/test_dossier_structure.py` (herald_live) and
`src/shared/packages/pyforge-steward/tests/meta/test_cutover_case_list.py` (steward_live), each through
`planning_store.initiative_dir`.


**Texts for the lead (where; current; proposed):**

1. `foundry-capability-ledger/extract.md` § Scope. Current: "A Spec is in the inventory when its the initiative ticket sits at
   ... and is live: its frontmatter `status:` reads `ready` or `in-progress` ...". Proposed: "A capability is in the
   inventory when its requirement line, `- <PREFIX>-CAP-<n>:` under `## Requirements`, sits in the ticket of one of
   the nine initiatives (`pyforge.core.planning_store.initiatives()`, the guild's among them) and the ticket is live:
   its frontmatter `status:` reads `ready` or `in-progress` (a trailing `# comment` is ignored). The line is joined to
   its Spec, number, handle and dated marker by `docs/foundry/capability-id-map.yaml`; a line the map lacks and a map
   row no live ticket holds are findings. Nothing archived is read: an archived the initiative ticket is history."
2. Same file, § Id rule. Proposed in place of the list: "A row's id is the map's prefixed id (`STEWRD-CAP-191`,
   `CUTOVR-CAP-9`, `PLTFRM-CAP-1`, `ACCEL-CAP-1`). The form of before the move (the Spec's slug, or one of the short
   prefixes `fnd`, `fnr`, `fcl`, `pap` and `daf`, then a colon and the bare number) is the map's `ledger` column; a ledger row written in it is re-keyed by `--regenerate`
   and refused by `--check` (`unprefixed-id`). A row's `spec` and number are the map's." § Station rule, proposed:
   "A row's `station` is its initiative's long form (`pyforge-<station>`), so the kernel rows read
   `pyforge-marshal`; the guild initiative's rows read `station: governance`."
3. `foundry-capability-ledger/modes.md` § Rows, the `path` row. Current: "the Spec's the initiative ticket, relative
   to the repository root". Proposed: "the initiative ticket that holds the capability's requirement line, relative to
   the repository root".
4. `foundry-regenerate-not-fold/ab-sync.md`, the table's seed row.
5. `architecture-pyforge-steward-2026-07-25.md`, fnd:AD-20's Rule (line 795).
6. Initiative requirement lines (through `bmad-agent-po`, the decision first on the initiative memlog): CUTOVR-CAP-2
   "The BMAD chain is seeded from Dreams and memlogs." → "The BMAD chain is seeded from the Dreams, the initiative
   tickets and their memlogs."; CUTOVR-CAP-9 "re-derives Spec, spine and epics on B from Dream plus memlog" →
   "re-derives the initiative's capabilities, spine and epics on B from the Dream, the ticket and its memlog";
   CAPBLT-CAP-1 "Every extracted `CAP-N` of a live Spec, `docs/governance/spec-*/SPEC.md` and prefixed headings
   included, has a row" → "Every requirement line of a live initiative ticket, the guild's included, has a row keyed
   by its prefixed id".
7. `docs/foundry/capability-id-map.yaml` header: after "its capability-ledger row" add "(the `ledger` column is the
   row's id as written before steward Story 165.7; the row's id is now the map's `id`)".
9. `foundry-regenerate-not-fold/case-list.md`: line 78's node id →
   `pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py::test_an_entry_whose_plan_file_is_missing_fails_story_without_ledger_key`;
   line 88's → `pyforge-marshal/tests/unit/test_dispatch_land_finalize.py::test_finalize_resyncs_the_primary_after_the_mark`;
   line 89 (`k-launch-ledger-promote`): the promotion is retired (623e0c7516), so the row leaves and the count line
   reads one fewer, or it reads `oracle gap`. `python-foundry-cutover/launch-slice.md` lines 38, 49 and 50 the same.

**Decisions for the lead:**

- The ledger commit `f3a7bda698` is the generator's output, not a hand edit; if the wave branch's ledger has moved,
  drop it and run `pixi run -e pyforge-steward python -m pyforge.steward cutover plan --regenerate` there
  (recommended: keep it; it equals that run on this tree).
- STEWRD-CAP-198's row reads `B-only` under rule 7 with "steward Story 165.7 (backlog) carries it". When this Story
  closes `done`, rule 7 no longer holds and rule 10 gives `rebuild`, `state: planned`, the note gone (recommended:
  the lead moves the row at the close; a decided field is not the generator's).
- The citing-story rule reads `tickets.toml` beside `covers`, because 1045 of 2276 entries carry no
  `covers` and covers-only reading adds 11 `rebuild-never-built` findings; the file keeps a written reason in the
  guard baseline (recommended: keep until the covers are filled).
- Frames keep their History line's archived the initiative ticket and an entry with a reason in the guard baseline (recommended:
  keep; naming the folder instead would leave the guard without hiding what the line points at).

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build (reviewer `a106edac5c713dfd6`, lane `v7-w2-steward-i`,
`64dc6fbb28..f401373290`), passed the Story with seven deferrals and no send-back, so `review_loop_iteration` is 1. The
lead session had the ledger commit judged by the review.

Measures, as the reviewer took them. The ledger commit `f3a7bda698` is byte-identical to a regeneration at its parent (only
`source_sha` differs at the tip); no decided field differs across the 969 rows; 789 rows moved in order, since the generator
sorts. `steward cutover plan --check` gives no finding, and its warnings are those of `38aee0ca14` mapped through the id map,
plus the no-marker warning of `ACCEL-CAP-1` (`daf:ACCEL-CAP-1`, ruling (bn)), which is not a regression. Each planted input exits 1;
the plants of `frame-preflight` and `memlog-fidelity-check` are caught; the citing Stories are honest (reading `covers` alone
adds exactly 11). Of 20 mutants 19 were killed. Suites: steward package half 2833 passing at the start and 2853 at the tip,
0 failing; live half 19 failing ids at the start and 15 at the tip (four repaired); herald 20 and 17; the ratchets the same.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The build's four decisions are accepted, the review judging the ledger commit: `f3a7bda698` is the generator's output and
   stays; the row of STEWRD-CAP-198 moves at the close; the citing-story rule reads `tickets.toml` beside `covers`,
   since 1045 of 2276 entries carry no `covers`, with a written reason in the guard's baseline; the Frames keep their History
   line's archived the initiative ticket, each with a reasoned baseline entry.
2. The ledger note of STEWRD-CAP-198 reads built by this Story, and modes.md rule 10 replaces rule 7 in the landing change; the
   row's `mode` and `state` are the landing change's and are not touched here. The oracle map's row of STEWRD-CAP-198 takes
   the Story's modules and tests, written at this close.
3. The review's low deferrals are the four entries added above; its first two (the stale node ids of the case list and
   the launch slice, and the ledger's leading comment) were already entries. The plan's start count of 2833 is
   corrected to say the tip passes 2853.
4. Left for the lead session, since the review names none of them and they are texts of the store's companions, of the
   requirement lines and of other files: the ten texts of the plan's list above, each with its current and proposed
   sentence (the extract's Scope and Id rule, the modes file's `path` row and rule 7, the sync table's seed row, the two
   architecture rules fnd:AD-20 and fnd:AD-5, the requirement lines CUTOVR-CAP-2, CUTOVR-CAP-9 and CAPBLT-CAP-1 through
   `bmad-agent-po`, the id map's header, the seed sentence of `AGENTS.md`, the node ids of the case list and the launch slice,
   and the guard baseline's reason for `pixi.toml`), and the root handoffs of `test_dossier_structure.py` (herald_live) and
   `test_cutover_case_list.py` (steward_live) with the path on line 368 of `pyforge-station-tests.yml`.

Landed on the wave's branch by cherry-pick: lane `v7-w2-steward-i`, 13 picks, `2760cc9703` (the plan, ready for dev)
to `ead1b0b031` (the plan's ledger ids described without quoting them).

Stays open: six deferral entries (one medium, five low); the lead session's texts of decision 4; the case list's two node-id
tests, red until the companions are edited. No operator-run proof is owed.

## Spec Change Log

- 2026-12-16: written by the build session of lane `steward-i`.
- 2026-12-16: built by lane `steward-i` and moved to `in-review`.
- 2026-12-12: `done`, closed by the lead session after one separate review that passed it (`review_loop_iteration` is 1).
  The review's low deferrals are added as entries; the bar's start count is corrected; the Result's last part holds the
  review, the lead session's decisions and what stays open.

## Covers

The entry covers `STEWRD-REQ-71` (FR-72).
