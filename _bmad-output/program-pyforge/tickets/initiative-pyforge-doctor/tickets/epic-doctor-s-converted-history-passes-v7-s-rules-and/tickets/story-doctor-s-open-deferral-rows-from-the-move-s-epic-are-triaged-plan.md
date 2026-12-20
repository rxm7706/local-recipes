---
title: "84.5: doctor's open deferral rows from the move's Epic are triaged"
type: chore
ticket: 5
created: '2026-12-18'
status: done
spec: spec-pyforge-doctor
difficulty: 'medium'
surface: ["_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md", "scripts/detectors.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_deferred_work.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/__main__.py", "src/shared/packages/pyforge-doctor/tests/unit/test_cli_check.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_status_body_open_questions.py", "scripts/deferred_work_promote.py", "tests/scripts/test_deferred_work_promote.py", "scripts/spec_surface_check.py", "scripts/spec_surface_allowlist.txt", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_spec_surface.py", "src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_spec_surface.py", "src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_hunk_survival_citations.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_ledger.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_docs_currency.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_bmad_method.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_chain_source_spec_resolution.py", "docs/how-to/run-and-understand-detectors.md", "docs/how-to/diagnose-with-doctor.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-converted-history-passes-v7-s-rules-and/epic-doctor-s-converted-history-passes-v7-s-rules-and.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - docs/dreams/pyforge-steward.md
  - scripts/deferred_work_check.py
---

## Intent

Every `### DW-doctor-83-...` row of doctor's deferred-work ledger whose body reads `status: open` ends one of three
ways (STEWRD-CAP-200, operator rulings 2026-12-18 (dh) and (di)): fixed, with the row's `fixed:` resolution in the fix
commit; closed as obsolete or retired on file:line evidence read in this Story; or kept open with a dated `verified:`
reason. Fix-now is the default. Built on lane `v7c-dw-doctor`, cut from the integration branch
`bmad-v7-completion-2026-12-18` at `f8cc31fc9f`; the lead merges, a separate agent reviews.

## Boundaries & Constraints

- Doctor's `spec_lint` and `ticket_trace` sources and `ticket-trace-baseline.json` are not edited: doctor Stories 84.3
  and 84.4 change them later in this effort. A row on them stays open with that reason.
- A row whose `location` is under `_bmad-output/program-pyforge/` waits for the rewrite lanes and is left untouched.
- Shared files (`pixi.toml`, `pixi.lock`, `environment.yaml`, `AGENTS.md`, `CLAUDE.md`, `.github/**`, `.claude/**`,
  `.agents/**`, `docs/governance/**`, `_bmad/**`, other planning files) and another station's code are not edited; a row
  whose fix needs one stays open and its change goes to the lane's shared-file proposals for the lead.
- No row id or other field changes; only `status:` and an added `resolution:` or `verified:` line.
- No other plan's `status` moves; no `baseline_revision` is written.

## Acceptance Criteria

- No Epic 83 row of doctor's ledger reads `status: open` without a dated `verified:` reason.
- Each fixed row's fix commit carries its `status: resolved` and `fixed:` line; `prove-rows --per-hunk` exits 0.
- Each code fix has a test recorded red without the fix (command and exit code, below).
- Each obsolete or retired row cites file:line evidence read in this Story.
- `pyforge-doctor-test` and `pyforge-doctor-live-test` exit 0 in `pyforge-doctor`.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-doctor pyforge-doctor-test` -- expected: exit 0

**Manual checks:**

- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk` exits 0.
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-guild lint-types` exits 0.
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-guild deferred-work-check` (warns only; doctor's line reported).
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test` exits 0.
- `git diff f8cc31fc9f --stat` shows no change to doctor's `spec_lint` or `ticket_trace` source or
  `ticket-trace-baseline.json`.

## Result

### Starting count (2026-12-18, at `f8cc31fc9f`, equal to main `7978755c61`)

100 open rows: 1 high, 17 medium, 82 low. By location: doctor `src/` 65 (tests and code), `scripts/` 20, planning
store 6 (they wait), docs 4, `pixi.toml` and `.agents/` (proposals only).

### Final count (2026-12-18, at the close)

All 100 rows are triaged. Three other Epic 83 rows (DW-doctor-83-6, 83-10-2 and 83-12) were already `resolved` at the
start by doctor Stories 83.15 and 83.16 and are not in the 100.

| Outcome | Rows | High | Medium | Low |
| --- | --- | --- | --- | --- |
| Fixed (`fixed:`, proved by `prove-rows --per-hunk`) | 16 | 0 | 1 | 15 |
| Test-only fix (`test-only fix:`, shown red against a scratch mutant) | 6 | 0 | 0 | 6 |
| Corrected (comment or text, `corrected:`) | 3 | 0 | 0 | 3 |
| Obsolete (`obsolete:`) | 35 | 1 | 11 | 23 |
| Retired (`retired:`) | 2 | 0 | 0 | 2 |
| Kept open with a dated `verified:` reason | 32 | 0 | 4 | 28 |
| Waiting for the rewrite (planning location, untouched) | 6 | 0 | 1 | 5 |
| **Total** | **100** | **1** | **17** | **82** |

Resolved: 62 rows (1 high, 12 medium, 49 low). Still `status: open`: 38 rows, of which 32 carry a dated reason and 6
wait for the rewrite lanes.

### Row log

One line per row; the row's own `resolution:` or `verified:` line in the ledger holds the full evidence
(`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/deferred-work-ledger.md`). No resolution line
carries a commit SHA of this branch; find a fix by the row id in its commit subject.

**Fixed (16).** Each has its own commit and a new test that fails without it (the red runs are below).

- DW-doctor-83-2-5 (medium) and DW-doctor-83-15 (low): board's v6 citation parsers, which no caller reaches, are deleted.
- DW-doctor-83-15-2 (low): capability_effect's v6 `SPEC.md` reader, which no source reaches, is deleted.
- DW-doctor-83-3-5 (low): a one-space list item and an indented table row read as requirement lines, as `tickets.py` does.
- DW-doctor-83-3-6 (low): a marker-less `ID: text` line of a requirement section reads as a requirement.
- DW-doctor-83-2-8 (low): chain-completeness reads each initiative's tickets once per run.
- DW-doctor-83-7-4 (low): the follow-up-review finding names its project as every other deferred-work finding does.
- DW-doctor-83-7-5 (low): `promote` says the guild has no Tier 3 instead of naming its ledger as the missing file.
- DW-doctor-83-7-6 (low): intake accepts a deferral location that is a bare file name with a line.
- DW-doctor-83-12-5 (low): `doctor check --durability` help says the category judges the committed plans.
- DW-doctor-83-6-9 (low): the follow-up-review WARN names which read failed, and whose.
- DW-doctor-83-13-3 (low): the marker an entry opens with is its own when a decision quotes it.
- DW-doctor-83-4-6 (low): a first stamp's reason keeps the governed-file count beside it.
- DW-doctor-83-14-2 (low): a skill the lock installs is not dead though its folder is absent.
- DW-doctor-83-9-5 (low): a module locked at two refs above the floor is named in the divergence WARN.
- DW-doctor-83-15-3 (low): a prefix of another id space reads under its own spec slug.

**Test-only fix (6, all low).** Each test shown red against a scratch mutant that was never committed.

- DW-doctor-83-1-8: epic order, the stem join and the `capabilities matrix` section name are held by tests.
- DW-doctor-83-2-6: the no-initiative branch of chain-completeness is reached by a test.
- DW-doctor-83-2-7: the live test that could no longer fail is restated.
- DW-doctor-83-2-9: the independence meta-test sees the ticket reader reached through the `pyforge.core` package.
- DW-doctor-83-7-7: a project folder holding several ledgers yields no v6 home, held by a test.
- DW-doctor-83-12-6: the live regression reads herald's `DW-FU-15-1` row through the store adapter.

**Corrected (3, all low).** Comment or text only; no test can hold it.

- DW-doctor-83-4-5: the stamp lock's comment no longer says the script must stay stdlib-only.
- DW-doctor-83-4-7: the cutover parity test's docstring says both reports are recordings.
- DW-doctor-83-6-8: the baseline stamper's allowlist row names `--convert` and `--prune`.

**Obsolete (35).** Each closed on file:line evidence read in this Story.

- High: DW-doctor-83-7 (the 213 `spec-frontmatter-only-deferral` FAILs are gone).
- Medium (11):
  - DW-doctor-83-1-2: steward's trigger-map meta-test is green on the merged tree.
  - DW-doctor-83-1-3 and 83-1-4: the store adapter raises `StoreUnavailable` where the row feared a silent read.
  - DW-doctor-83-2-2: the forward-dependency meta-test no longer calls `find_epics_files`.
  - DW-doctor-83-2-3: the three tree flags are read by `ticket-trace`.
  - DW-doctor-83-2-4: the public-contract test reads the moved contract, with the two missing rows in it.
  - DW-doctor-83-7-2: every plan deferral of doctor, steward, herald and marshal has its tracked twin.
  - DW-doctor-83-4-3: the 128 `ungoverned` FAILs are gone.
  - DW-doctor-83-3-3: the layer audit reads the initiative.
  - DW-doctor-83-3-10: the live caller-reach test holds what the v7 tree yields.
  - DW-doctor-83-6-7: marshal's dispatch hands the flag gate the ticket's declared plan path.
- Low (23):
  - Store adapter and guards: DW-doctor-83-1, 83-1-5, 83-1-6, 83-1-7, 83-1-9, 83-1-10, 83-1-11, 83-3-7, 83-9, 83-9-2.
  - Removed or moved v6 code: DW-doctor-83-2 (`_canonical_epics` is gone), 83-3-4 (the flag inventory moved to the
    ticket tree's join).
  - Chain and intake: DW-doctor-83-7-3, 83-13-2.
  - Pages, task descriptions, test modules and token tables their owners already corrected: DW-doctor-83-14, 83-14-3,
    83-14-4, 83-8-4, 83-8-5, 83-6-4.
  - Mutants now killed or contract now holds: DW-doctor-83-11-3, 83-11-4, 83-11-5.

**Retired (2, both low).** DW-doctor-83-6-6 and DW-doctor-83-6-10: the v6 conversion they judge ran once and ended.

**Kept open with a dated `verified:` reason (32).**

- Marshal's `scripts/fleet_scan.py` (a file that is not doctor's), 8 rows: DW-doctor-83-10, 83-10-3, 83-10-4, 83-10-5,
  83-16, 83-16-2, 83-16-3, 83-16-4.
- Marshal's other code, or marshal Story 139.24 (4 rows): DW-doctor-83-8-6 (`cli/init.py`), 83-8, 83-12-2, 83-12-3
  (83-12-3 also has a shared-file proposal).
- Another station's or package's code (2 rows): DW-doctor-83-5 (pyforge-core's `_breakdown`) and DW-doctor-83-9-3
  (medium; steward's trigger-map declaration omits `skills-lock.json`; the workflow already lists it).
- Doctor Stories 84.3 and 84.4 change `sources/ticket_trace.py` later in this effort (2 rows): DW-doctor-83-11, 83-11-2.
- Needs a requirement change or a new capability (5 rows): DW-doctor-83-3-9, 83-8-3, 83-5-2, 83-12-4, 83-3-8.
- More than about an hour (6 rows):
  - DW-doctor-83-6-5 (medium): the fix was tried and turned 45 tests red, because their fixtures are built on stores
    with no story; it was reverted.
  - DW-doctor-83-9-4: a mutation re-run is needed.
  - DW-doctor-83-8-2: the hygiene sweep takes 11.6 s.
  - DW-doctor-83-5-3: ledger-direction takes 6.4 s.
  - DW-doctor-83-5-5 and 83-8-7: the speed budget is PRD SM-C1 and measured red once at load average 10.
- Shared files or other stations' planning tickets, change in the proposals below (4 rows): DW-doctor-83-2-10, 83-5-4,
  83-4 (medium) and 83-3 (medium).
- Waits on the history rewrite (1 row): DW-doctor-83-3-2 (373 caller-reach WARNs).

**Rows for after the rewrite (6, untouched, still `status: open`):** DW-doctor-83-13, 83-4-2 (medium), 83-4-4, 83-4-8,
83-6-2 and 83-6-3. Their `location` is under `_bmad-output/program-pyforge/`; the rewrite lanes own those files.

### Shared-file proposals

Each row below stays `open`; its change is the lead's to make or hand on. The substance is here, not in a file outside
the repo.

| Row | File and line | Change |
| --- | --- | --- |
| DW-doctor-83-9-3 | `src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py:1615` (steward's code) | Add `"skills-lock.json"` to the paths of `_H["BMAD_SUITE_PINS"]`: `("recipes/bmad-suite/suite-members.yaml", "pixi.toml", "_bmad/**", "skills-lock.json"),`. The `doctor_live` filter of `.github/workflows/pyforge-station-tests.yml` already lists `skills-lock.json` (`:357`), so no workflow change is needed. |
| DW-doctor-83-5 | `src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py:157-160` (pyforge-core, marshal Story 139.1's reader) | In `_breakdown`, change `except tomllib.TOMLDecodeError as exc:` to catch `(tomllib.TOMLDecodeError, OSError, UnicodeDecodeError)` and raise `TicketTreeError` naming the file; a core test plants an undecodable breakdown. Doctor's adapter already wraps both (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py:466-467`), but any other caller of `read_statuses` sees a raw `UnicodeDecodeError` or `OSError`. |
| DW-doctor-83-2-10 | `pixi.toml:1646` (`[feature.guild-tasks.tasks.forward-dependency-check]`, `description`) | New text: "Detector: an entry's after waits on an entry or a whole epic later in build order that is not done, read from the v7 ticket tree through the store adapter (doctor Story 83.2, DOCTOR-CAP-93): each [[entry]]'s after over the nine initiatives, a story's status its plan's, a prerequisite met only at done. Only a forward wait of an actionable entry (no plan, backlog or ready-for-dev) is judged; tickets.py's tree flags are ticket-trace's (doctor Story 83.11). A store the adapter cannot read is one cannot-evaluate coverage WARN, an initiative it cannot read that initiative's unmeasured WARN." Then regenerate `docs/how-to/pixi-tasks.md` (`pixi run -e pyforge-guild docs-pixi-tasks`). The Assumption naming `DEFERRED_SPECS` at `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md:233` also changes (planning, the doctor rewrite lane). The source it describes reads the ticket tree (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deps.py:18-39`). |
| DW-doctor-83-5-4 | `pixi.toml:1444` (`story-status-check`, `description`) | Change the opening "Detector: no story reads `done` in a sprint feed without having landed." to "Detector: no story whose plan reads `done` lacks its landing (the plan, not a sprint feed, since doctor Story 83.5)."; regenerate `docs/how-to/pixi-tasks.md`. The source judges plans (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/marshal.py:663`). |
| DW-doctor-83-12-3 | `pixi.toml:1915` (`sprint-ledger-sync`) and `pixi.toml:1444` | Remove the `sprint-ledger-sync` task, or mark it retired in its description, when marshal Story 139.24 stops marshal writing the sprint feed (ruling (ae)); the `story-status-check` half is the DW-doctor-83-5-4 change above. |
| DW-doctor-83-4 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:11` and `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/initiative-pyforge-atlas.md:11` (planning, the rewrite lanes') | Re-point eleven v6 planning paths in the surface globs to their homes in the initiative folder (the map is `_bmad-output/program-pyforge/migration-v6-v7/homes-pyforge-marshal.tsv`): marshal's nine `_bmad-output/projects/*/planning-artifacts/marshal-policy.toml` globs and `_bmad-output/projects/pyforge-marshal/planning-artifacts/upstream-register.json`; atlas's `_bmad-output/projects/pyforge-atlas/planning-artifacts/deferred-work-ledger.md`. Put a `Surface reconcile` line on each initiative's memlog, then a scoped stamp. The `spec-surface` run lists the eleven as stale-surface WARNs on 2026-12-18. |
| DW-doctor-83-3 | `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/initiative-pyforge-<station>.md` (planning, the rewrite lanes') | Restore eight fold-damaged requirement lines from their FR's definition in the station's PRD, through `bmad-agent-po` (memlog first), ids kept: herald `:80` (HERALD-REQ-49), marshal `:268` and `:271` (MARSHL-REQ-229, MARSHL-REQ-232), warden `:75` (WARDEN-REQ-44), mason `:30` and `:87` (MASON-REQ-1, MASON-REQ-58), steward `:104` and `:118` (STEWRD-REQ-60, STEWRD-REQ-74). An FR the PRD only mentions (HERALD FR-14.2) is the operator's to rule. |
| DW-doctor-83-15-3 (fixed) | `docs/governance/flag-inventory/pyforge-steward.md` (generated) | Regenerate it (`pixi run -e pyforge-guild flag-inventory`): after the fix its `### ACCEL (in-progress)` and `### PLTFRM (in-progress)` headings read under `pyforge-unifying-strategy`. No gate checks the report's currency; regenerate it with the lane's merge. |
| none | `docs/reference/roadmap.md` (generated) | `scripts/docs_roadmap.py` counts each initiative's open deferred-work entries, so every deferral lane's closures make the page stale (`docs-currency` exits 2 with `docs-currency-generated-stale` on it). Regenerate it once, after every lane has merged (`pixi run -e pyforge-guild python scripts/docs_roadmap.py`), not in each lane. |

### After the separate review (2026-12-18)

The review returned CHANGES: one medium and four low findings, fixed in new commits on the same branch.

- DW-doctor-83-9-3: the workflow half of the row was already done (`.github/workflows/pyforge-station-tests.yml:357`
  lists `skills-lock.json`). Its `verified:` line now names only steward's trigger-map declaration; the workflow change is
  gone from the proposals above.
- Commit SHAs are out of every resolution and `verified:` line: DW-doctor-83-8-4, 83-6-10, 83-16-2 and 83-16-4 now say
  the date and the commit's title or the pull request. (The row headings and summaries of 83-16-2 and 83-16-4 keep the
  SHAs the ingest wrote; a row's fields are not edited.)
- Citations moved by this lane's own edits are re-pointed to the lines they name at the tip: `store.py` for
  DW-doctor-83-1, 83-1-3, 83-1-5 and 83-1-8; `capability_effect.py` for 83-3-2, 83-3-4 and 83-3-9; `board.py` for
  83-3-3.
- DW-doctor-83-16-3 now names the real call site, `scripts/fleet_scan.py:1557`: the helper at `:1489` is tested with
  multi-hunk inputs, and only a first-hunk-only mutant at the call site is untested.
- Not re-pointed: the `fixed:` lines of DW-doctor-83-7-4 (cites `chain.py:4574`, the line is now `:4584`) and
  DW-doctor-83-6-9 (cites `chain.py:4550`, the two steps are now `:4556-4565`). A ledger-only commit that rewrites a
  `fixed:` line is read by `hunk-survival` as that row's fix commit, and it exits 2 with `hunk-survival-unbacked-fix`
  (tried in a scratch worktree on 2026-12-18); the lines' tests and files still resolve, so both checks pass. The next
  commit that changes `sources/chain.py` for either row can correct them.

### Red-first runs

- DW-doctor-83-2-5 and DW-doctor-83-15 (one fix): `pixi run --frozen -e pyforge-doctor python -m pytest -q
  src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py::test_board_keeps_no_v6_citation_parser`
  on the unfixed `sources/board.py`: exit 1, 4 failed; with the fix: exit 0.
- DW-doctor-83-15-2: `pixi run --frozen -e pyforge-doctor python -m pytest -q
  src/shared/packages/pyforge-doctor/tests/unit/test_sources_capability_effect_verified.py` with the restated tests and
  the new `test_the_v6_spec_md_reader_is_gone` on the unfixed sources: exit 1, 8 failed (the new test's eight cases),
  9 passed (the restated tests pass on the ticket tree before and after); with the fix: exit 0.
- DW-doctor-83-3-5: `pixi run --frozen -e pyforge-doctor python -m pytest -q
  src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py::test_an_item_indented_by_one_space_and_an_indented_table_row_are_requirements`
  on the unfixed `sources/store.py`: exit 1 (the fixture's first capability id read where its three were expected); with the fix: exit 0,
  and the nine initiatives' 1,630 requirement lines read identically before and after.
- DW-doctor-83-3-6: `pixi run --frozen -e pyforge-doctor python -m pytest -q
  src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py::test_a_line_with_no_list_marker_is_a_requirement_as_tickets_py_declares_it`
  before the fix: exit 1 (the fixture's fourth capability line missing); with it: exit 0, the live 1,630 lines unchanged.
- DW-doctor-83-1-8 (test only): `test_a_capabilities_matrix_section_is_a_requirement_section` run with
  `"capabilities matrix"` removed from `_REQUIREMENT_SECTIONS`: exit 1; restored: exit 0. A test-only row is closed
  `test-only fix:`, not `fixed:`, because `prove-rows` needs a non-test fix commit and exits 2 on a `fixed:` line
  without one.
- DW-doctor-83-2-8: `test_each_initiative_s_tickets_are_read_once_per_run` before the fix: exit 1 (`read_statuses` ran
  for doctor and guild twice each); with it: exit 0.
- DW-doctor-83-7-4: `test_followup_review_uncarried_orphan_reports_fail`, its helper asserting `pyforge-doctor`, before
  the fix: exit 1 (`initiative-pyforge-doctor`); with it: exit 0, the file's 239 tests pass.
- DW-doctor-83-12-5: `test_check_help_says_durability_reads_the_committed_plans` before the fix: exit 1; with it: exit 0.
- DW-doctor-83-6-9: `test_followup_review_names_which_read_failed_and_whose` on the unfixed `sources/chain.py`: exit 1;
  with the fix: exit 0, the file's 240 tests pass.
- DW-doctor-83-13-3: `test_the_marker_an_entry_opens_with_is_its_own_when_a_decision_quotes_it` before the fix: exit 1
  (no finding: the quoted `(1)` closed item 1); with it: exit 0, and the live open-question test passes.
  A test node that already exists on `origin/main` passes there, so `prove-rows` refuses it; the follow-up adds
  `test_followup_review_uncarried_names_its_project_as_every_deferred_work_finding_does`, red on the pre-fix
  `sources/chain.py` (exit 1) and green with the fix (exit 0), and the row's `fixed:` line names it.
- DW-doctor-83-7-6: `test_intake_location_that_is_a_bare_file_name_with_a_line_is_resolvable` before the fix: exit 1
  (2 of 5 cases failed, the two line-suffixed file names); with it: exit 0, and `tests/scripts/test_deferred_work_intake.py`
  passes (11).
- DW-doctor-83-7-5: `test_the_guild_has_no_tier3_and_says_so_without_naming_its_ledger_as_one` (in `pyforge-guild`)
  before the fix: exit 1 (the message named `initiative-pyforge-guild/deferred-work-ledger.md`); with it: exit 0, and the
  promote tests pass (53).
- DW-doctor-83-4-6: `test_a_first_stamp_given_a_reason_still_names_the_count` before the fix: exit 1 (the line held the
  reason and no count); with it: exit 0, and the spec-surface script tests pass (36). DW-doctor-83-4-5 and
  DW-doctor-83-6-8 are comment and text corrections closed `corrected:`; no test can hold a comment, and `prove-rows`
  would read a `fixed:` line on one as not proved.
- DW-doctor-83-2-9 (test only): the three new cases of `test_the_adapter_check_sees_every_binding_of_the_ticket_tree`
  before the helper changed: exit 1 (3 failed, 6 passed); after: exit 0 (the file's 124 pass).
- DW-doctor-83-2-6 and DW-doctor-83-2-7 (test only): `test_a_store_that_holds_no_initiative_is_one_unevaluable_warn_never_an_ok`
  with the `held == 0` branch disabled: exit 1; `test_live_tree_reports_none_of_the_retired_spec_status_codes` with a
  `spec-status-missing` finding planted: exit 1; both green on the real code (exit 0). The mutants were scratch edits,
  reverted (no diff on `sources/board.py`).
- DW-doctor-83-7-7 (test only): `test_a_project_folder_holding_several_ledgers_yields_no_v6_home` with `v6_ledger`
  loosened to `homes[0] if homes else None`: exit 1; on the real code: exit 0 (scratch mutant, reverted).
- DW-doctor-83-14-2: `test_a_skill_the_lock_installs_is_not_dead_though_its_folder_is_absent` before the fix: exit 1
  (`bmad-locked` read dead); with it: exit 0, the docs-currency tests and the contract test pass (188).
- DW-doctor-83-9-5: `test_one_modules_skills_locked_at_two_refs_above_the_floor_is_the_divergence_warn` before the fix:
  exit 1 (CAP-1's OK row alone); with it: exit 0, the version-check tests and the contract test pass (322).
- DW-doctor-83-12-6 (test only): `test_the_regression_reads_heralds_live_row` with the fixture constant changed (a
  scratch edit, reverted): exit 1; as written: exit 0.
- DW-doctor-83-15-3: `test_a_prefix_of_another_id_space_reads_under_its_spec_slug` before the fix: exit 1 (`PLTFRM`);
  with it: exit 0, the capability-effect tests and `tests/scripts/test_flag_inventory.py` pass (157).

### Checks

After the review fixes (2026-12-19), on the branch tip:

- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-guild hunk-survival-check`: exit 0 (every fix of the 16 resolved rows
  still stands; 46 planning-only closures, 0 reopened rows; 62 resolution lines cited, all exist at the tip).
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-guild pyforge steward preflight prove-rows --per-hunk`: exit 0 (16 fixed
  rows proved; one hunk not judged, the allowlist `.txt`).
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-guild deferred-work-check`: exit 0 (`deferred-work: ok`).
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-guild lint-types`: exit 0.
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-doctor pyforge-doctor-test`: exit 0 (3264 passed).
- `DO_NOT_TRACK=1 pixi run --frozen -e pyforge-doctor pyforge-doctor-live-test`: exit 1. The first half passes (1630
  passed); in the second half only `test_doctor_check_completes_within_the_five_second_budget` fails (3 passed), at a
  median 7.83 s of CPU against the 5.0 s budget, on a host at load average 20 and rising to 45. This is the standing red
  DW-doctor-83-5-5 records (the budget is PRD SM-C1); this lane's earlier run passed it at lower load, and none of the
  lane's changes touches what `doctor check` runs.

Run earlier, before the review, on the same sources:

- `python -m pyforge.doctor.sources docs-currency`: exit 2 on `docs/reference/roadmap.md` generated-stale only; the
  lead regenerates it once after every lane has merged (see the proposals).
