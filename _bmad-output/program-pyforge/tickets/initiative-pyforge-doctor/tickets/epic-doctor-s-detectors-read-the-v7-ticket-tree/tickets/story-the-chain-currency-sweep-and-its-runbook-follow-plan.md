---
title: '83.10: The chain-currency sweep and its runbook follow the stages the ticket tree holds'
type: feature
ticket: 10
created: '2026-12-12'
status: done
story: 83-10-the-chain-currency-sweep-and-its-runbook-follow-the-stages-the-ticket-tree-holds
spec: spec-pyforge-doctor
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (the Story's Flag line)
surface: ["scripts/chain_currency_sweep_check.py", "scripts/fleet_scan.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py", "_bmad-output/projects/pyforge-doctor/CHAIN-CURRENCY-RUNBOOK.md", "tests/scripts/test_fleet_scan_consumers.py", "tests/scripts/test_chain_currency_sweep_check.py", "tests/scripts/test_fleet_scan_fold_dating.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_layers_audit.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board_chain_layers_audit.py", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-s-detectors-read-the-v7-ticket-tree/tickets/story-the-chain-currency-sweep-and-its-runbook-follow-plan.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - docs/dreams/pyforge-doctor.md
  - scripts/fleet_scan.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
warnings:
  - >-
    Built on doctor's lane `v7-w2-doctor-e` from the folded wave tip `8d1da2b825`. Doctor 83.5 (lane doctor-d) and
    83.3, 83.4, 83.7 (lane doctor-f) build beside it; this Story touches none of their files. Story 83.2 is built
    after it in the same lane, on top, and shares `sources/board.py`.
  - >-
    `scripts/fleet_scan.py` is marshal Story 139.14's file and joins this Story's Surface at the fix pass of
    2026-12-12, with its new test `tests/scripts/test_fleet_scan_fold_dating.py`, on the lead's decision (a) under the
    operator's standing word (not the operator's words): the sweep this Story reports on was red fleet-wide for a
    reason only that file could clear, the fold's dating read as staleness, and the audit degraded under
    `-e pyforge-doctor` for a reason in the same file, an import that ran after the loader restored `sys.path`. The
    lead decides whether marshal's Spec gets a surface reconcile line for the file.
deferred:
  - summary: >-
      The fleet scan blames the whole line range of a memlog in one `git blame` call, from its first contract or fold
      line to its last, though only those lines are read; the cost rose from 6.75 s to 13.9 s of CPU on the real tree
    evidence: >-
      2026-12-12, the separate review of Story 83.10. `scripts/fleet_scan.py` `_memlog_contract_updated` passes
      `line_nums + fold_lines` to `_git_blame_lines`, which blames `-L <lowest>,<highest>`; the review measured CPU 6.75
      s to 13.9 s and wall 33 s to 65 to 82 s under load. Owner: marshal (Story 139.14's file); the review and the lead session name no Story.
    location: scripts/fleet_scan.py:1722
    severity: low
  - summary: >-
      `_is_citation_rewrite` reads each cited id and each cited `.md` path as one token, so a change of a number only, a
      swap of one path for another, or a reorder of lines reads as the fold's mechanical rewrite and not as an edit
    evidence: >-
      2026-12-12, the separate review of Story 83.10. `scripts/fleet_scan.py` `_is_citation_rewrite` compares
      `masked(removed) == masked(added)`, where `masked` replaces every `_CITED_ID` with `ID` and every `_CITED_PATH`
      with `PATH` and sorts the lines. Owner: marshal (Story 139.14's file); the review and the lead session name no Story.
    location: scripts/fleet_scan.py:1454
    severity: low
  - summary: >-
      A memlog line is read as the fold's by its shape alone, so a later hand-written `(note)` or `(event)` line of the
      same shape reads as bookkeeping; the review proposes that the line's blame commit must also be a fold commit
    evidence: >-
      2026-12-12, the separate review of Story 83.10. `scripts/fleet_scan.py` `_memlog_line_is_the_folds` tests the tag
      and `_FOLD_NOTE` or `_FOLD_EVENT` against the text and nothing else. Owner: marshal (Story 139.14's file); the review and the lead session name no Story.
    location: scripts/fleet_scan.py:1606
    severity: low
  - summary: >-
      An entry the fold carried in from a Spec's memlog is skipped even when its own date, before the fold, is later
      than the PRD's, so a real contract change the fold carried in is not judged
    evidence: >-
      2026-12-12, the separate review of Story 83.10. `scripts/fleet_scan.py` `_memlog_contract_updated` sets
      `carried = True` and continues for a line whose blame commit is a fold commit; the entry's own date is lost with
      the move. Owner: marshal (Story 139.14's file); the review and the lead session name no Story.
    location: scripts/fleet_scan.py:1734
    severity: low
  - summary: >-
      The widening of the `git log --follow` window in `_content_touched_uncached` (`limit *= 8`, taken when the first
      eight commits are all moves or rewrites) is reached by no test
    evidence: >-
      2026-12-12, the separate review of Story 83.10. A mutant that removes the widening survived
      `tests/scripts/test_fleet_scan_fold_dating.py`; one of the review's two surviving mutants of 18. Owner: marshal (Story 139.14's file); the review and the lead session name no Story.
    location: scripts/fleet_scan.py:1519
    severity: low
---

<intent-contract>

## Intent

**Problem:** on the converted tree the chain-layers audit, and the chain-currency sweep that calls it, read the v6
store. `_gather_chain_layers_audit` refuses every station whose `_bmad-output/projects/<p>/planning-artifacts/`
folder is gone (`chain-layers-audit-unevaluable`), so three live tests of
`test_live_sources_board_chain_layers_audit.py` are red (marshal Story 139.14's review, DEFER 1). The feeds graph is
judged on every edge although after the move one file can hold two stages (operator ruling 2026-12-07 (al)), and
the runbook names `SPEC.md`, `epics.md`, `sprint-ledger-sync`, v6 paths and three skills v7 removes.

**Approach:** the audit asks the store adapter (`sources/store.py`, Story 83.1) for the station's initiative folder
instead of the v6 folder, and reads the stages marshal's reader (`scripts/fleet_scan.py`, marshal Story 139.14)
reports for it. A feeds edge is judged only where both of its ends are files of their own: an edge one of whose ends
the reader reports as merged into another stage is retired, its finding dropped, and the edge named in the staleness
checkpoint's evidence and in the sweep's output. The sweep names the runbook in its JSON failure output too. The
runbook is rewritten for the ticket tree's stages, the v7 skills and the adapter's paths; its Worked Examples stay as
dated record.

## Boundaries & Constraints

**Always:** read the store through `sources/store.py`; build fixture trees with `pyforge.testing_kit.ticket_store`;
show each new or restated test red first; read every verdict from its exit code; keep every check code, `Source`
member and exit code.

**Never:** edit `scripts/fleet_scan.py` (marshal's; the fix pass of 2026-12-12 alone does, as the Result says), a `SPEC.md`, a memlog, a ledger, a `tickets.toml`, an initiative
ticket's requirement lines or a Dream; clear another station's currency finding by editing its planning documents.

## Acceptance Criteria

The Story's Given / When / Then / And, as `archive-v6/epics.md` § Story 83.10 holds them.

## Binding

- Capability: DOCTOR-CAP-22 (amended 2026-12-06 and 2026-12-07); DOCTOR-CAP-20, DOCTOR-CAP-21, DOCTOR-CAP-23,
  DOCTOR-CAP-24 and DOCTOR-CAP-25 realized with no text change; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** the layers-audit unit and live tests and the sweep's tests; the sweep on the lane's tree
(`-e pyforge-guild`); `governance_currency_check.py --file` on the runbook; doctor's two halves, `tests/scripts` in
`pyforge-ci` and doctor's aggregate scripts tests, compared by failing test id with the start commit (`8d1da2b825`);
the two cross-station ratchets; `lint-types`; the planning-store guard; the retired-path guard.

## Result

Built on `v7-w2-doctor-e` from `8d1da2b825`: `3b3d59aa7e` (the audit reads the initiative through the store adapter
and retires a feeds edge with an end the reader merges), `b1554065da` (the sweep names its runbook in `--json` and
lists retired edges), `80edaf97ae` (the runbook rewritten, its run of 2026-12-12 appended, the contract's
`chain-layers-audit` Reads row). Plan moves: `d0098fb26b`, `e97884451e`, `d80e5c3686`. The fix pass before review (`fbdeca183d`, `89d656dac5` and this plan
move) is the last part of this Result.

**Then, each with its test** (red logs in the lane's scratch, `red-live-8310.log`, `red-sweep-8310.log`,
`red-unit-8310.log`, `red-rule-retire-8310.log`):

- An edge whose two ends are separate files more than two days apart is that edge's finding:
  `test_live_sources_board_chain_layers_audit.py::test_a_feeds_edge_whose_two_ends_are_separate_files_more_than_two_days_apart_is_its_finding`;
  the pair inside the window passes: `::test_the_same_pair_inside_the_grace_window_passes`. Red on the source as it
  stood: the audit called every kit store `chain-layers-audit-unevaluable`.
- An edge one of whose ends is no file of its own is not judged and is named retired:
  `::test_an_edge_one_of_whose_ends_is_no_file_of_its_own_is_not_judged_and_is_named_retired` (the PRD written in
  the initiative ticket: `brief→prd`, `prd→arch` and `spec→prd` retired, each naming `prd` held by `spec`;
  `arch→epics` judged), the sweep's output `::test_the_sweep_names_a_retired_edge` and
  `tests/scripts/test_chain_currency_sweep_check.py::test_a_retired_edge_is_read_from_the_staleness_checkpoint_and_named`,
  the rule's own unit tests in `test_sources_board_chain_layers_audit.py` (`_feeds_edges`). With the rule removed
  (every edge judged, none retired) the first test fails on the `brief→prd` finding (`red-rule-retire-8310.log`).
- An initiative with no architecture folder is the layer gap: `::test_an_initiative_with_no_architecture_folder_is_the_layer_gap`,
  and with it `::test_the_same_initiative_with_its_architecture_folder_has_no_arch_gap`.
- `chain_currency_sweep_check.py --project pyforge-doctor --json` exits 1 on the stale fixture and 0 on the current one,
  its failure output naming the runbook: `::test_the_sweep_exits_1_on_the_stale_fixture_naming_the_runbook_and_0_on_the_current_one`
  (the script run as `main()` over a kit store), and the sweep's unit tests `test_a_red_sweep_names_the_runbook_in_its_json`,
  `test_a_red_sweep_names_the_runbook_in_its_text`; `test_a_current_sweep_names_no_runbook` is a guard that passed
  before and after.
- The three ids of marshal Story 139.14's review DEFER 1 (`test_the_judged_trees_fleet_scan_is_data_never_executed`,
  `test_reports_present_and_missing_layers`, `test_full_applicable_layers_reports_ok`) are restated on kit stores
  and green. The three keep their ticketless initiatives (epics with no entries); the ticketed case the import
  failed on is the fix pass's own test (below).

**And:**

- The sweep fleet-wide (`-e pyforge-guild`), as the build left it on `80edaf97ae`: exit 1, four findings: `spec→prd` on
  atlas, mason and warden and `research→brief` on herald, each the fold's date (`1030de6cba`, 2026-12-12) against the
  companion's. Cleared by the fix pass below, which reads the fold's own work as bookkeeping; no PRD or brief was
  reconciled, since no input had moved.
- The derived edge list (ruling (al)), from `marshal:139.14`'s reader over the lane's tree, as handed to the lead to
  show the operator once: every station's initiative keeps all six edges (`research→brief`, `brief→prd`,
  `prd→arch`, `spec→prd`, `arch→epics`, `code→retro`), none retired; the reader's `merged` map is `sprint→epics`
  alone, and no feeds edge has `sprint` at an end. `spec→prd` stays, against the text under the ruling's label,
  because each station's PRD is a companion file of its own. The guild's initiative is not a ninth cascade.
- `governance_currency_check.py --file` on the runbook: exit 0 (four dead names at the start; the fourth, in a
  dated Worked Example, is fenced with a reasoned ignore block).
- The guard's baseline: board.py's `planning-artifacts` row drops from 9 to 5. No line of the layers audit holds a
  retired literal now; the rows left are chain-completeness's (Story 83.2). The sweep never had a row.
- The bar (ruling (p)), start `8d1da2b825` against `80edaf97ae`: no new failing id in any lane. Repaired: the three DEFER-1 ids above (`doctor-live`, 112 failing ids at the start, 109 at the end). `doctor-unit` exit 0 at both; `doctor-live`, `doctor-speed` (1), `tests/scripts` (7) and doctor's aggregate scripts tests (1) hold exactly the start commit's failing ids, none of this Story's. Ratchets: `test_station_exclusions_only_shrink.py` 18 passed at both; `test_station_tests_trigger_map.py` the start's 8 failing ids with identical failure lines, none naming a file of this Story.
- `lint-types` exit 0; the planning-store guard: its one failing id is the start commit's (`scripts/bmad_v7_fold*.py`,
  not this Story's); the retired-path guard: exit 0.
- Adapter: no extension was needed.

### Fix before review, 2026-12-12

Two fixes on the lead's decision (a), under the operator's standing word (the lead's decision, not the operator's words),
in `fbdeca183d` (the import) and `89d656dac5` (the dating). `scripts/fleet_scan.py` is marshal Story 139.14's file; it
joins this Story's Surface, with its new test `tests/scripts/test_fleet_scan_fold_dating.py`, because the sweep this
Story reports on was red fleet-wide for a reason only that file could clear and the audit degraded under
`-e pyforge-doctor` for a reason in the same file. Both deferrals the build left are closed (`deferred: []`).

**1. The fold's dating is not staleness** (`89d656dac5`). The fold (`1030de6cba`, 2026-12-12) wrote its lines into each
memlog, moved each station's Spec into its initiative ticket and rewrote the capability ids in files it did not move, all
in one commit. The scan read that commit as a touch. What changed, all in `scripts/fleet_scan.py`:

- The fold's own memlog lines are bookkeeping, identified by their shape and never by their date
  (`_memlog_line_is_the_folds`, read by `_memlog_entry_is_bookkeeping`): `(note) <section>, from spec-<name>: ...` and
  `(event) folded spec-<name>/ into <ticket>.md...`, the two forms `.agents/skills/bmad/scripts/migrate_v6.py` writes
  (a `(decision)` or `(direction)` line of the same words stays a contract entry). The entries the fold's commit carried
  in from the Spec's memlog are skipped too: `_git_blame_lines` returns the commit with the date, and a contract entry
  whose blame commit also wrote a fold line is the fold's carry (`_memlog_contract_updated`).
- A Spec folded into its initiative ticket is dated by its archived `SPEC.md` (`archive-v6/specs/spec-<station>/SPEC.md`,
  now in the spec stage's files), by its frontmatter `updated:`. Why the frontmatter and not `git --follow`: the fold
  moved `SPEC.md` byte for byte, so the Spec's own date survived the move, and `--follow` on all eight archived files
  answers 2026-12-12, the move itself. The ticket the Spec is folded into is not read for the `spec→prd` edge, since the
  fold and each later repair of its citations write it (`_spec_feeds_updated`).
- A file with no date of its own (no `updated:`, no date in its path, no `date:`) is dated by the last commit that changed
  what it says, followed across a move with `git log --follow -p -U0` (`_content_touched`), where git's last-touched named
  the day the conversion or the fold swept it. A commit that only moves the file, or only rewrites ids and cited `.md`
  paths (a line for a line, equal once each id and each path reads as one token: `_is_citation_rewrite`), is skipped.
  This applies to the stages that feed another (`_CONTENT_DATED`: research, brief, PRD, architecture); a file with a date
  of its own keeps the strict precedence (frontmatter, then path, then git). The answers are cached for the run.
- Doctor's runbook says so (rules 4 and 5, and the 2026-12-12 worked example), and the contract's `chain-layers-audit`
  Reads row names the archived `SPEC.md`.

The test, `tests/scripts/test_fleet_scan_fold_dating.py` (24 cases, on kit stores in a scratch git repository whose
commits carry the dates the fold's history has): the fold's two line forms are bookkeeping and look-alikes (a
`(decision)` with the fold's words, a `(note)` citing a story, an unrelated `folded` event) are not; the fold does not make
a folded Spec newer than its PRD; a Spec rendered after the PRD (`archived_updated` 2026-12-05) is still its finding; a
contract entry appended after the fold is still its finding; a research file the conversion moved and the fold rewrote
keeps its last real edit (2026-08-08), and a real edit after the fold is still its date (2026-12-10); and seven rows for
`_is_citation_rewrite`, four of them edits that are not rewrites. Red first on `scripts/fleet_scan.py` as it stood: 17
failed, 7 passed (the first run), and 16 failed, 8 passed in the last run on the untouched script, each of the failing
ids asserting the fold's date where the rule says otherwise (`'2026-12-12T09:14'` against `[]` for the Spec,
`'2026-12-12'` against `'2026-08-08'` for the research file) or lacking the helpers; green 24 passed. The logs
(`red-fold-dating.log`, `red-fold-dating-1.log`, `green-fold-dating.log`) were under the scratch root `/tmp` cleared on
2026-12-13 and are gone; the separate review re-proves red by reverting `89d656dac5`'s edit to `scripts/fleet_scan.py`.

The real sweep (`pixi run --frozen -e pyforge-guild chain-currency-sweep-check -- --json`, read-only), logs under
`/home/rxm7706/.cache/pyforge-wave2-work/lane-doctor-e-fix/sweep/`:

- Before, on `d80e5c3686` (`before.json`): exit 1, 4 findings: atlas `spec→prd` 2026-12-12T09:14 / 2026-12-03, herald
  `research→brief` 2026-12-12 / 2026-12-07, mason `spec→prd` 2026-12-12T09:14 / 2026-11-26, warden `spec→prd` 2026-12-12 /
  2026-11-29.
- After, on `89d656dac5` (`after.json`, `after.txt`): exit 0, 0 findings, 0 errors, 0 retired edges; "all 8 station spine(s)
  current". The four stations' dates (`rows-after.txt`): atlas Spec 2026-12-05 against PRD 2026-12-03, herald research
  2026-11-10 against brief 2026-12-07, mason Spec 2026-11-26 against PRD 2026-11-26, warden Spec 2026-11-29 against PRD
  2026-11-29. No finding remains to name. Atlas's two days are the edge's full grace window (a gap over two days fires): a
  real Spec date, not the fold's, and the margin the next honest Spec edit crosses.
- The sweep's wall time on this machine under load: about 22 s before, 29 s to 2 min after (the `git blame` and
  `git log --follow` calls, once per undated file and per memlog).

**2. The audit counts a ticketed initiative under `-e pyforge-doctor`** (`fbdeca183d`; build deferral 1). The checkout's
script put marshal's source on `sys.path` when it loaded, Doctor's loader restored `sys.path` after the load, and the
count of the initiative's tickets ran later and failed on `pyforge.marshal`. `_ticket_status()` in `scripts/fleet_scan.py`
now imports marshal's status table where the count runs: the installed package, or else the checkout's source put on
`sys.path` for the import and taken off again, so Doctor's import path is left as the loader restored it. The test,
`test_live_sources_board_chain_layers_audit.py::test_an_initiative_with_tickets_is_counted_though_the_stations_environment_installs_no_pyforge_marshal`,
builds a kit initiative with three tickets (`done`, `built`, `in-progress`) and asserts no `*-unevaluable` finding, no
`ModuleNotFoundError` message, a `chain-layers-audit` summary and `sys.path` unchanged. Red first under
`-e pyforge-doctor`: 1 failed, `chain-layers-audit could not be evaluated here — ModuleNotFoundError: No module named
'pyforge.marshal'`; green 1 passed. The same WARN on the real tree
(`board.gather_chain_layers_audit(<lane root>, "pyforge-doctor")`) is now `chain-layers-audit ok ... 15/15 chain layers
present`. The red and green logs (`red-marshal-import.log`, `green-marshal-import.log`) are gone with the cleared scratch
root; the review re-proves red by reverting `fbdeca183d`'s edit to `scripts/fleet_scan.py`. The three DEFER-1 fixtures stay
ticketless; the ticketed case is this test.

**The bar after the fix** (ruling (p)), start `d80e5c3686` against `89d656dac5`, ids compared one for one (logs under
`/home/rxm7706/.cache/pyforge-wave2-work/lane-doctor-e-fix/bar/{start,final}/`): no new failing id in any lane, none
repaired; the failing ids are the same in every lane. `doctor-unit` exit 0, 3059 passed at both; `doctor-live` 109 failing
ids at both (21 failed, 88 errors; 1472 passed at the start, 1473 at the end: the new test); `doctor-speed` exit 0 at both
(4 passed); `tests/scripts` in `pyforge-ci` 7 failing ids at both (2125 passed at the start, 2149 at the end: the 24 new
cases); doctor's aggregate scripts tests 1 failing id at both; marshal's fleet-scan tests (the three files
`grep -rl fleet_scan src/shared/packages/pyforge-marshal/tests` finds) 41 passed at both; the cross-station ratchets:
`test_station_exclusions_only_shrink.py` 18 passed at both, `test_station_tests_trigger_map.py` the same 8 failing ids with
identical failure lines at both, none naming a file of this Story; `lint-types` exit 0. The retired-path and planning-store
guards ride in `doctor-unit` and `tests/scripts` and hold their start ids. The speed lane's one failing id of the build's
start run did not recur at either end here (its budget is load-sensitive).

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build and the fix (reviewer `a02eba5b2c7447989`, lane `v7-w2-doctor-e`,
`8d1da2b825..1b99c78728`), passed the Story with six deferrals and no send-back, so `review_loop_iteration` is 1. The
review judged the build and the fix before review together.

Measures, as the reviewer took them against `8d1da2b825`: the doctor unit half 3,059 passed (two more), 0 failing; the
live half 112 failing ids at the start and 109 at the end (the three ids of marshal Story 139.14's review DEFER 1
repaired), none new; the speed half 4 passed; `tests/scripts` 7 failing ids at both ends (28 more tests passing); the
aggregate scripts test 1 and 1; marshal's fleet-scan tests 41; both ratchets and scribe's memlog guard unchanged;
`lint-types` exit 0. The fix's own red logs were lost with `/tmp`, so the review re-proved red: reverting `fbdeca183d`
gives `ModuleNotFoundError`; reverting the `scripts/fleet_scan.py` hunks of `89d656dac5` gives 16 failed; reverting the
build's `board.py` and sweep changes gives 17 of 32 doctor tests and 8 of 9 sweep tests failed. Of 18 mutants 16 were
killed; the two survivors are an equivalent read of the checkpoint and the `limit *= 8` widening (the fifth deferral).
The fold's dating rule is no blanket excuse: planted decisions and directions, and real edits of a PRD, a brief and
research after the fold, were all still judged. The real tree's date sources match the pre-fold ones (eight archived
`SPEC.md` files moved at rename similarity 100, one file dated by its content). The sweep exits 0 and the derived edges
are all six on all eight stations, none retired. The cost: the fleet scan's CPU time rose from 6.75 s to 13.9 s and its
wall time from 33 s to 65 to 82 s under load, from the memlog blame.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. The fix before review stands (the lead's decision (a)): the fold's dating is not staleness, so marshal's
   `scripts/fleet_scan.py` reads the fold's own memlog lines and the entries its commit carried in as bookkeeping, dates
   a folded Spec by its archived `SPEC.md`, dates a file with no date of its own by the last commit that changed what it
   says, and the audit counts a ticketed initiative under `-e pyforge-doctor`.
2. The review's pass is accepted. Its DEFERs 1 to 5 (all low) are the five `deferred:` entries above, with marshal as
   owner, since `scripts/fleet_scan.py` is marshal Story 139.14's file; no Story is named for them.
3. DEFER 6 (medium) is closed by the text of this close, not by code. The runbook's per-station Verify step,
   `chain-layers-audit-check -- --project pyforge-<station>`, was read red on all eight stations because the audit's
   orphan checkpoint asks `dream_chain_orphan_index` (`sources/chain.py:957`), which still collects Specs from the v6
   folders; no cascade causes that red. Doctor Story 83.3 repairs that reader: it is built, passed its re-review and is
   not landed. The runbook's Verify section now says the whole sweep is the bar until 83.3 lands, and that the
   per-station step is green on a current station once it has. 83.3's builder was told of the reader.
4. The derived edge list (ruling (al)) was shown to the operator in chat on 2026-12-16: every station's initiative keeps
   all six edges and none is retired. The runbook's worked example of 2026-12-12 now says so, marks its 'not cleared'
   deviation as the first pass, and the ignore block of its run of 2026-09-14 carries that run's date.
5. The status tag of DOCTOR-CAP-22, `(unbuilt; Story 83.10)`, reads `(built 2026-12-12; Story 83.10)`, since it names
   only this Story and the Story is `done`. No other word of the capability moves.
6. The Story's own memlog holds the reconcile of `scripts/fleet_scan.py` and `tests/scripts/test_fleet_scan_fold_dating.py`,
   which joined its Surface at the fix. Marshal's memlog line for the same two files is left to the lead session.

Landed on the wave's branch by cherry-pick: lane `v7-w2-doctor-e`, 9 picks, `fbc9dcf55b` (the plan, ready for dev) to
`67f41d483f` (the plan's record of the fix). At landing the lead session read: the doctor tests 32 passed, the scripts
tests 33 passed, scribe's memlog test 26 passed, and the fold script's repair changed nothing.

Stays open: five low deferrals (marshal's, above); the runbook's per-station Verify step, which reads red until Story 83.3
lands; marshal's reconcile line (decision 6). No operator-run proof is owed.

## Spec Change Log

- 2026-12-12: written at ready-for-dev by the build session.
- 2026-12-12: moved to in-progress by the build session; start ids measured on `8d1da2b825`.
- 2026-12-12: built and moved to in-review by the build session; the bar measured on `80edaf97ae`; two deferrals.
- 2026-12-12: fix pass before review (the lead's decision (a)): the fold's dating read as bookkeeping and the marshal import scoped (`fbdeca183d`, `89d656dac5`); the sweep on the real tree exits 0; both deferrals closed; `scripts/fleet_scan.py` joins the Surface.
- 2026-12-12: `done`, closed by the lead session after one separate review that passed it (`review_loop_iteration` is
  1). The Result's last part holds the review, the lead session's decisions and what stays open; the review's DEFERs 1
  to 5 are `deferred:` entries; the runbook's Verify step is reworded for DEFER 6.

</intent-contract>

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-CAP-23`, `DOCTOR-CAP-24` and `DOCTOR-CAP-25`. Restored `DOCTOR-CAP-23` on `archive-v6/epics.md` line 5006: Story 83.10's `FR/AD` line names `CAP-23`; `DOCTOR-CAP-24` on `archive-v6/epics.md` line 5006: Story 83.10's `FR/AD` line names `CAP-24`; `DOCTOR-CAP-25` on `archive-v6/epics.md` line 5006: Story 83.10's `FR/AD` line names `CAP-25`.
