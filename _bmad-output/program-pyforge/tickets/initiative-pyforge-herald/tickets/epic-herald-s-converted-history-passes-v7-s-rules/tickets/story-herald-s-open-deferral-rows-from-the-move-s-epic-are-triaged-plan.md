---
title: "75.3: herald's open deferral rows from the move's Epic are triaged"
type: chore
ticket: 3
created: '2026-12-19'
status: done
story: 75-3-herald-s-open-deferral-rows-from-the-move-s-epic-are-triaged
spec: spec-pyforge-herald
difficulty: 'medium'
declared_low_risk: false
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-converted-history-passes-v7-s-rules/tickets/tickets.toml", "scripts/deck_currency.py", "tests/scripts/test_deck_currency.py", "src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py", "docs/map.yaml", "src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py", "src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/tickets/epic-herald-s-converted-history-passes-v7-s-rules/epic-herald-s-converted-history-passes-v7-s-rules.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-herald/marshal-policy.toml
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - scripts/deferred_work_check.py
  - docs/dreams/pyforge-steward.md
---

## Intent

**Problem:** the move's Epic 74 left 19 rows of herald's deferred-work ledger `status: open` (counted on `main` at
`7978755c61`). Operator rulings 2026-12-18 (dh) and (di) give each station one triage Story that ends every such row.

**Approach:** read each row's `location`, `evidence` and the code there now, medium rows first, then low, and end it
one way: fixed (test first, shown red; the row's `status: resolved` and `fixed:` resolution line in the fix commit;
`prove-rows --per-hunk` after it), obsolete or retired (a resolution line citing file:line read in this Story), or kept
open (a dated `verified: ... still-open ...` line citing `path:line` or a command with its exit code, and the reason: a
requirement change, a new capability, another station's code, a shared file, Story 74.6, or more than about an hour).
A row whose `location` is under `_bmad-output/program-pyforge/` waits for the rewrite lanes and is left untouched.
A row whose fix is the v7-present wording of a dossier, deck or docs page stays open with the reason "Story 74.6
rewrites this page", unless the fix is a one-line correction shown here.

**Binding:** spec-pyforge-steward:STEWRD-CAP-200 (amended 2026-12-18 for rulings (dg) to (di)).

## Boundaries & Constraints

**Always:**
- Write each code fix's test first and show it red without the fix; read every verdict from its exit code.
- Commit after each fixed row, or after about ten closed rows; stage only this Story's paths.
- Cite no commit id in a resolution or `verified:` line: cite `path:line` and dates.

**Never:**
- Never edit a shared file (`pixi.toml`, `pixi.lock`, `environment.yaml`, `AGENTS.md`, `CLAUDE.md`, `.github/**`,
  `.claude/**`, `.agents/**`, `docs/governance/**`, `_bmad/**`) or another station's code; such a fix goes to the
  lane's `shared-file-proposals.md` and the row stays open.
- Never edit a file under `_bmad-output/program-pyforge/` but herald's ledger and this Story's own files.
- Never change a row's id, severity or body above its status lines; never edit a dated Dream entry or an archive copy.
- Never write a plan's `baseline_revision`; none is written by this Story.

## Acceptance Criteria

1. No `### DW-herald-74-...` row reads `status: open` without a dated `verified:` line.
2. Each fixed row's fix commit carries its `status: resolved` and `fixed:` line; `prove-rows --per-hunk` exits 0.
3. Each code fix's new test is shown red without the fix (recorded under Result).
4. Each obsolete or retired row cites file:line evidence read in this Story.
5. Herald's two suites exit 0.

## Verification

**Commands:**
- `pixi run --frozen -e pyforge-herald pyforge-herald-test` -- expected: exit 0

**Manual checks:**
- `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` -- expected: exit 0 after each fix commit.
- `pixi run --frozen -e pyforge-guild hunk-survival-check` -- expected: exit 0 before `in-review`.
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0.
- `pixi run --frozen -e pyforge-guild deferred-work-check` -- warns only; its herald line is reported.
- `pixi run --frozen -e pyforge-herald pyforge-herald-live-test` -- expected: exit 0.
- Read the ledger: no Epic 74 row is open without a dated reason line.

## Result

**Start count**, 2026-12-19, on the lane branch `v7c-dw-herald` cut from `63979ba132` (the integration base; the same
rows as `main` at `7978755c61`): 19 `### DW-herald-74-...` rows, all `status: open`: 0 high, 2 medium, 17 low. By
location: 6 under `scripts/` or `tests/` (`scripts/deck_currency.py` x4, `scripts/deck_facts.py`,
`scripts/bmad_v7_fold.py`), 4 under `src/` (the herald package's meta tests), 3 under `docs/`, 2 under
`presentations/`, 2 under `.agents/`, 1 in `pixi.toml`, 1 under `docs-site/`. None sits under
`_bmad-output/program-pyforge/`, so no row waits for the rewrite lanes.

| Row | Severity | Location | Plan |
| --- | --- | --- | --- |
| DW-herald-74-3-2 | medium | presentations/pyforge-herald/src/pptx/...stamp.json:1 | keep open: Story 74.6's refresh run |
| DW-herald-74-2-2 | medium | docs/explanation/one-chain-lock-and-mop.md:3 | pages-check read, then close |
| DW-herald-74-3 | low | pixi.toml:1548 | read: description no longer names v6 sources |
| DW-herald-74-3-3 | low | presentations/pyforge-herald/facts.yaml:7 | keep open: Story 74.6's refresh run |
| DW-herald-74-3-4 | low | tests/meta/test_no_store_path_literals.py:43 | pin the ledgers' literals to `source:` lines |
| DW-herald-74-5 | low | scripts/deck_facts.py:657 | read: the v6 manifest fallback is gone |
| DW-herald-74-4 | low | scripts/deck_currency.py:277 | test: modules load from the tree at `--root` |
| DW-herald-74-4-2 | low | scripts/deck_currency.py:422 | test: a companions folder that is not `.` |
| DW-herald-74-4-3 | low | scripts/deck_currency.py:520 | test: a dropped story is in no volatile count |
| DW-herald-74-4-4 | low | scripts/deck_currency.py:11 | correct the docstring |
| DW-herald-74-2 | low | docs-site/src/loaders/dossier-loader.ts:30 | read: comment corrected |
| DW-herald-74-1 | low | docs/map.yaml:326 | fix: the roadmap row's sources, with a test |
| DW-herald-74-1-2 | low | scripts/bmad_v7_fold.py:1542 | keep open: steward's script |
| DW-herald-74-2-3 | low | tests/meta/test_no_store_path_literals.py:80 | pin the deck half of the count |
| DW-herald-74-2-4 | low | docs/how-to/driving-a-pyforge-station-backlog.md:7 | read: verified date moved |
| DW-herald-74-7 | low | .agents/skills/pyforge-herald/0.1.11/pyforge-herald/SKILL.md:26 | keep open: `.agents/**`, next rebuild |
| DW-herald-74-7-2 | low | tests/meta/test_skf_skill_and_persona.py:126 | test: the four version homes agree |
| DW-herald-74-7-3 | low | tests/meta/test_skf_skill_and_persona.py:213 | read: skill-check's config is not in the repo |
| DW-herald-74-7-4 | low | .agents/skills/pyforge-herald/0.1.11/pyforge-herald/SKILL.md:116 | keep open: `.agents/**`, next rebuild |

The table is the plan at the start; the outcomes follow.

**End count**, 2026-12-19, at the lane's head: of the 19 rows, 13 are `status: resolved` and 6 stay `status: open`
(1 medium, 5 low). Each of the 6 carries a dated `verified: 2026-12-19 — still-open` line with its reason and its
`path:line` or command. No row waits for the rewrite, and none is fixed with a `fixed:` line: each code or data change
here has no behaviour a new test function can show red against a commit that changed non-test code, or is a test, so
the verdicts are `pinned`, `corrected` and `obsolete` (the brief's verdict words).

| Outcome | high | medium | low | total |
| --- | --- | --- | --- | --- |
| fixed (`fixed:` line, `prove-rows` proved) | 0 | 0 | 0 | 0 |
| pinned (a test-only row; test red against a planted mutant or the old code) | 0 | 0 | 6 | 6 |
| corrected (a docstring or a docs-map data change; no code behaviour) | 0 | 0 | 2 | 2 |
| obsolete | 0 | 1 | 4 | 5 |
| retired | 0 | 0 | 0 | 0 |
| kept open with a reason | 0 | 1 | 5 | 6 |
| waits for the rewrite | 0 | 0 | 0 | 0 |
| **total** | 0 | 2 | 17 | 19 |

**Pinned rows, each with its red run** (logs in the lane's scratch folder, `dw-herald/`; each green run is the whole
file, exit 0):

- `DW-herald-74-3-4`: a deck ledger's pin holds on a `source:` line and the header's catalog line only
  (`src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py:60`, `:69`). Red against the old pin:
  `pixi run --frozen -e pyforge-herald python -m pytest -q -p no:cacheprovider src/shared/packages/pyforge-herald/tests/meta/test_no_store_path_literals.py`
  exit 1, 6 failed (`red-74-3-4.log`); green, exit 0, 21 passed.
- `DW-herald-74-2-3`: the deck half of the count is written as ten (`test_no_store_path_literals.py:88`). Planted mutant:
  `"warden"` dropped from `DECKS`; the old assertion passes it (exit 0, `mutant-old-74-2-3.log`), the new one fails it
  (exit 1, `red-74-2-3.log`); `DECKS` restored, exit 0.
- `DW-herald-74-4`: `test_the_two_store_modules_load_from_the_tree_at_root` (`tests/scripts/test_deck_currency.py`).
  Mutant: `store_modules` reads the checkout the script sits in (`scripts/deck_currency.py:277`):
  `pixi run --frozen -e pyforge-guild python -m pytest -q -p no:cacheprovider tests/scripts/test_deck_currency.py -k load_from_the_tree`
  exit 1, 1 failed (`red-74-4.log`).
- `DW-herald-74-4-2`: `test_a_spec_whose_companions_folder_is_not_its_initiative_has_its_contract_read_there`. Mutant: the
  companions subfolder ignored (`scripts/deck_currency.py:422`); exit 1, 1 failed (`red-74-4-2.log`).
- `DW-herald-74-4-3`: `test_a_dropped_story_is_in_no_volatile_count` and its partner
  `test_a_story_that_is_not_dropped_moves_the_same_count`. Mutant: the `dropped` filter taken out
  (`scripts/deck_currency.py:519-520`); exit 1, 1 failed (`red-74-4-3.log`). The whole file after the three: exit 0,
  83 passed (`green-deck-currency.log`).
- `DW-herald-74-7-2`: `test_the_skills_four_version_homes_name_one_version` (and five planted-root cases) in
  `src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py`. Mutant: the `active` link put back on
  0.1.10 (restored at once with `git checkout`): `pixi run --frozen -e pyforge-herald python -m pytest -q -p no:cacheprovider <file> -k four_version_homes_name_one_version`
  exit 1, 1 failed (`red-74-7-2.log`); the tree as it stands, exit 0.

**Corrected rows**:

- `DW-herald-74-4-4`: the two docstrings of `scripts/deck_currency.py` (lines 10-13 and 274-276) say what the two store
  modules import; the file's line count is unchanged (1204), so no citation of its lines moved.
- `DW-herald-74-1`: `docs/map.yaml:322-325` declares the roadmap page's `sources` as the program store, the capability id
  map and the guild roster (the roster is a third source: `scripts/docs_roadmap.py:76` reads it). The first commit wrote
  `fixed:`; `prove-rows --per-hunk` read it and exited 2 ("no resolving commit": a docs-map change is not code), so a
  later commit changes the verdict to `corrected`. Test
  `src/shared/packages/pyforge-herald/tests/meta/test_roadmap.py::test_the_maps_row_for_the_page_declares_what_the_generator_reads`:
  exit 1 against the old row (`red-74-1.log`), exit 0 after (13 passed). `docs-currency-check` reports the same findings
  with and without the change (exit 2 both ways: authored pages stale, the roadmap page stale against its generator;
  `docs-currency-check-base.log`, `docs-currency-check.log`); `docs-map-render` finds `docs/MAP.md` current.

**Obsolete rows** (each read 2026-12-19): `DW-herald-74-3` (`pixi.toml:1550`), `DW-herald-74-5`
(`scripts/deck_facts.py:659-664`, `scripts/v6_planning_path_baseline.toml:482`), `DW-herald-74-2`
(`docs-site/src/loaders/dossier-loader.ts:30`), `DW-herald-74-2-4`
(`docs/how-to/driving-a-pyforge-station-backlog.md:7`) and the medium `DW-herald-74-2-2` (the three governance-Spec
links are gone and `PYFORGE_STATUS_PAGES=1 pixi run --frozen -e site pages-check` exits 0, `pages-check3.log`; the
fleet board's build input was written first with `scripts/pages_fleet_status.py`, as `.github/workflows/pages.yml:177-180`
does, since without it the flagged build stops at `/status/` on a missing `fleet-status.json`).

**Kept open** (6): `DW-herald-74-3-2` (medium) and `DW-herald-74-3-3`, Story 74.6 rewrites these decks and its refresh
run re-derives their exports and ledgers; `DW-herald-74-1-2`, steward's `scripts/bmad_v7_fold.py`; `DW-herald-74-7` and
`DW-herald-74-7-4`, the compiled skill under `.agents/**` (shared file, next rebuild); `DW-herald-74-7-3`, skill-check's
limits live in an npm package SKF runs through `npx`, with no repo-held configuration to read.

**Shared-file proposals**: the lane's `shared-file-proposals.md` holds the two skill rows (`DW-herald-74-7`,
`DW-herald-74-7-4`).

**Plans touched that have no `baseline_revision`**: none; this Story writes no `baseline_revision` and edits only its
own plan.

**Checks** (exit codes; logs `check-*.log` and `prove-rows-*.log` in the lane's scratch folder):

- `pixi run --frozen -e pyforge-herald pyforge-herald-test`: exit 0 (1189 passed, 3 skipped).
- `pixi run --frozen -e pyforge-herald pyforge-herald-live-test`: exit 0 (912 passed, then 5 passed).
- `pixi run --frozen -e pyforge-guild python -m pytest -q tests/scripts/test_deck_currency.py`: exit 0 (83 passed).
- `pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- `pixi run --frozen -e pyforge-guild deferred-work-check`: exit 0 (ok).
- `pixi run --frozen -e pyforge-guild hunk-survival-check`: exit 0 (23 resolved rows judged in the whole branch range, 0
  reopened, 128 resolution lines' citations exist).
- `pixi run --frozen -e pyforge-guild v6-planning-path-check`: exit 0.
- `pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk`: exit 2 here (`prove-rows-2.log`):
  it judges 21 `fixed:` rows of the branch range, all of other lanes (the integration base holds their merges); 1 is
  proved and 20 cannot be judged because the `pyforge-doctor` and `pyforge-marshal` environments are not installed in
  this worktree; none is a herald row, and 0 hunks are not judged. Its first run, on the commit that still wrote
  `fixed:` for `DW-herald-74-1`, named that row ("no resolving commit"), which is why the row is `corrected` now.

**Batch still open:** none; all 19 rows are triaged.
