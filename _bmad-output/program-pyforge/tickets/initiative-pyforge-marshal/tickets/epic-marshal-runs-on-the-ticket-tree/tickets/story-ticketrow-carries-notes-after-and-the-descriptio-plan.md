---
title: "139.27: TicketRow carries notes, after and the description so three readers stop parsing the breakdown"
type: chore
ticket: 27
created: '2026-12-17'
status: done
story: 139-27-ticketrow-carries-notes-after-and-the-description-so-three-readers-stop-parsing-the-breakdown
spec: spec-pyforge-core
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py", "src/shared/packages/pyforge-core/tests/unit/test_ticket_tree.py", "src/shared/packages/pyforge-core/tests/unit/test_ticket_tree_reads_the_tracked_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-core/contract.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py", "src/shared/packages/pyforge-marshal/tests/unit/test_drain_plan.py", "src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py", "src/shared/packages/pyforge-steward/tests/unit/test_sprint_ledger_query.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deps.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-core/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/deferred-work-ledger.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-one-resolver-and-one-reader-for-the-planning-sto-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-a-dependency-on-another-station-s-story-holds-a-plan.md
  - _bmad/method/scripts/tickets.py
  - docs/dreams/pyforge-marshal.md
warnings: []
deferred:
  - summary: >-
      `TicketRow` carries no `covers`, so two more readers still parse each epic's `tickets.toml` for an entry's
      `covers`: steward's cutover ledger check and doctor's board and capability sources.
    evidence: |-
      2026-12-17, the build of Story 139.27. `src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger_check.py`
      `_covers` (lines 308 to 320) reads each epic's `[[entry]]` tables with `tomllib` for `covers`; doctor reads
      `entry.table.get("covers")` in `sources/capability_effect.py` (line 703) and `_covers(entry.table)` in
      `sources/board.py` (line 379). The Story names three fields and three readers; `covers` is none of them.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger_check.py:308
    severity: low
  - summary: >-
      Steward's ledger query still reads the initiative's `[[epic]]` tables itself for each epic's id and title;
      `pyforge.core.ticket_tree` has no reader of an initiative's epics.
    evidence: |-
      2026-12-17, the build of Story 139.27. `_listed_epics` in
      `src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py` (line 1032) reads the
      initiative's `tickets.toml` with `tomllib`; doctor's `store.epics` reads the same tables. The Story moves an
      entry's `after` and `description` onto the row; no row carries an epic's title.
    location: src/shared/packages/pyforge-steward/src/pyforge/steward/sprint_ledger_query.py:1032
    severity: low
  - summary: >-
      `marshal factory drain --plan` still runs one `tickets.py find` for each story it evaluates, for the paths of
      the ticket's plan and story file, which the reader's row also gives.
    evidence: |-
      2026-12-17, the build of Story 139.27. `_StationReads.ticket` in
      `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py` (line 175) runs `find` for the
      evaluation's spec path (line 321) and the binding (line 447); about 0.8 s a ticket on an idle machine, 2.4 s under
      load. `find` names the path a plan would have when none exists, and `TicketRow.plan` is `None` then, so the
      swap is not a one-line change. The Story removed only the prose-park scan's `find`.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/drain_plan.py:175
    severity: low
  - summary: >-
      No test holds that marshal's `ticket_notes` leaves out a ticket with no notes, as its docstring says; a mutant that
      keeps empty notes survives.
    evidence: |-
      2026-12-17, the separate review of Story 139.27 (its third deferral); the owner is marshal's tests. Dropping
      `if row.notes` passes `test_needs_holds_a_ticket.py`, `test_ticket_feed.py` and `test_drain_plan.py` (130 passed);
      the same gap stood before the Story, and downstream reads `needs.get(ref, ())`, so the effect is nil.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:5526
    severity: low
  - summary: >-
      `marshal challenge` still parses each epic's `tickets.toml` with `tomllib` for each entry's `description`, a fourth
      reader of the breakdown beside the three this plan defers.
    evidence: |-
      2026-12-17, the separate review of Story 139.27 (its fourth deferral); the owner is marshal's challenge command.
      `cli/challenge.py` reads the entries' descriptions itself where `TicketRow.description` now carries them.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/challenge.py:798
    severity: low
---

# 139.27: TicketRow carries notes, after and the description so three readers stop parsing the breakdown

## Intent

**Problem:** `pyforge.core.ticket_tree.TicketRow` held ref, title, type, `ledger_key`, status, `story` and `plan`, and
`read_statuses` dropped each entry's `notes`, `after` and `description` although it parses the `tickets.toml` that
holds them. Three readers parsed the breakdown again beside it: marshal's `ticket_notes` (with `_breakdown_tables`
and `_BREAKDOWN_FILENAME`, DW-marshal-139-5-2), steward's ledger query `_breakdowns` (DW-steward-165-5), and doctor's
store adapter, whose dependency and capability sources read `entry.table` for `after` and `description`. The drain
plan's prose-park scan ran `tickets.py find` for each backlog ticket to get the entry's text.

**Approach:** append `notes`, `after` and `description` to `TicketRow` with defaults, fill them in `read_statuses`
from the table it already parses, as the script reads them (each note `str`, each `after` item as written, the
description `str`), with no process and no new import. Each reader then takes them from the row: `ticket_notes` is a
view over the rows; the prose-park scan reads the story file and the entry's text from the row (the entry's copy
only while no story file exists, as `find` gives it); steward's query takes `after` and `description` from the row;
doctor's `EntryTicket` carries both from the row it already holds.

## Boundaries & Constraints

- `TicketRow` stays frozen; the three fields go after `plan` with defaults, so no construction by position changes.
- In `cli/dispatch.py` only `ticket_notes`, the two helpers it used and the imports they left unused change (marshal
  lane a edits the file for Stories 139.26 and 139.28); in `cli/drain_plan.py` only `_StationReads` gains `row`,
  `_ticket_entry_text` takes a row, and `_scan_prose_park` reads it.
- `core/dispatch.py` is outside the Story's Surface: its own `_BREAKDOWN_FILENAME` (the file-name constant of
  `ticket_initiative`, which reads no table) is renamed `_TICKETS_TOML` so the Then's `git grep` prints nothing.
- `test_needs_holds_a_ticket.py` and doctor's tests are not edited.
- No initiative ticket, memlog, Dream, ledger or `tickets.toml` is edited; CORE-CAP-17's amendment goes to the lead.

## Acceptance Criteria

From the Story's Then:

- **AC1:** `test_ticket_tree.py` (package half, `-e pyforge-core`, from the package alone) holds each new field by
  value for an entry that sets it and by its default for one that does not, an integer `after` item staying an
  integer; red first.
- **AC2:** `git grep -n -e _breakdown_tables -e _BREAKDOWN_FILENAME -- src/shared/packages/pyforge-marshal/src`
  prints nothing; `test_needs_holds_a_ticket.py` exits 0 with no assertion changed, its tracked-store case for each
  of the nine initiatives among them.
- **AC3:** steward's `test_sprint_ledger_query.py` exits 0 and the ledger query's output over the tracked store is
  byte for byte what it was before the change.
- **AC4:** a test with a counting process double holds that `_scan_prose_park` over a kit-built ticket runs no
  `tickets.py find`; red first.
- **AC5:** doctor's source tests exit 0 with no assertion changed, and `entry.table.get("after")` and
  `entry.table.get("description")` are read nowhere in `sources/`.
- **AC6:** `contract.md` of `pyforge-core` lists the three fields and `test_public_contract.py` exits 0; core's,
  both marshal halves, steward's and doctor's suites and lint-types exit 0.

## Binding

`spec-pyforge-core:CORE-CAP-17` (its row-fields sentence is amended for this Story by the lead) and
`spec-pyforge-marshal:MARSHL-CAP-308` (the `needs:` line lives in an entry's `notes`); no AD moves. Closes
DW-marshal-139-5-2 and DW-steward-165-5; doctor's reader is the third, its ledger doctor's lead's.

## Verification

- `src/shared/packages/pyforge-core/tests` package half and live half in `-e pyforge-core`.
- marshal's package half (unit and meta, then the rest) and live half in `-e pyforge-marshal`.
- steward's package half and live half (`test_sprint_ledger_query.py` is `live_tree`) in `-e pyforge-steward`.
- doctor's package half and live half in `-e pyforge-doctor`.
- The importers of `TicketRow` in their own envs: the testing kit's suite, scribe's `test_compile.py`, atlas's
  `test_planning_record.py`, herald's `test_dossier_cutover_claims.py`, `tests/scripts/test_fleet_picture_ci_pauses.py`
  and `tests/scripts/test_worktree_sweep.py`.
- The two cross-station ratchets: core's `test_station_exclusions_only_shrink.py`, steward's
  `test_station_tests_trigger_map.py`.
- `ruff check` and `ruff format --check` on every changed file; `mypy -p pyforge.<station>` for the four packages.
- `steward ledger-query --format markdown|summary|json|table` over the tracked store before and after.

## Result

Built on `v7-w3-marshal-core-139-27` from `3863529cdd` (doctor lane b's tip); code and tests in `d64bd86d6f`, the
marshal skill's anchors in `8bdfb66be6`. Every suite ran with the lane's code first on `PYTHONPATH`, in the lead's
station environment, exit codes read from files.

- **AC1:** `test_ticket_tree.py` gains three cases (each field by value, an integer `after` item an `int`, a note
  read as text; the defaults for an entry that sets none and for a story file no entry lists; a row built with its
  first seven fields), red on the start commit's module (`AttributeError: 'TicketRow' object has no attribute
  'notes'`), green after; 54 passed from a copy of the package alone. The live half gains a case per initiative: the
  row's `description` and `notes` are what `find` gives for a ticket whose text is still its entry's (8 red, the
  guild passing, on the start commit's core; 9 passed after).
- **AC2:** the `git grep` prints nothing (exit 1). `ticket_notes` over the tracked store gives the same keys and lines
  for all nine initiatives as before (`cmp` identical); `test_needs_holds_a_ticket.py` is not edited and passes in the
  live half.
- **AC3:** `test_sprint_ledger_query.py` 90 passed, one new case red first (the rows say other than the files, and
  the start commit read the files: `(['1.2'], 'S', None) != ([], 'XL', 'FR-7')`). `steward ledger-query` in all four
  formats over the tracked store: stdout identical with the run's timestamps masked, stderr identical.
- **AC4:** `test_the_prose_park_scan_reads_the_reader_s_row_and_runs_no_find` (kit-built store, marshal's
  `FakeProcess` counting): red on the start commit (five `uv run ... find` calls), green after. Measured on the
  tracked store with the real process over each station's not-done tickets: marshal 16 tickets, 18.9 s and 16
  processes before, 0.15 s and none after; steward 29 tickets, 37.4 s and 29 before, 0.17 s and none after; the same
  parks found. One `find` costs about 0.8 s on an idle machine and 2.4 s under load, not the 10 s the deferred-work
  row recorded. Evaluated stories still run one `find` each (deferred above).
- **AC5:** doctor's sources are not edited in a test; `entry.table.get("after")` and `entry.table.get("description")`
  appear nowhere in `sources/`. The forward-dependency, verified-line, caller-reach and capability-effect findings over
  the tracked store are identical before and after.
- **AC6:** `contract.md` names the three fields; `test_public_contract.py` passes in core's live half.

Suites, start commit then final: core package 640 passed, 1 skipped, then 643 passed, 1 skipped; core live 2276
then 2285 passed; marshal package 14149 passed, 17 skipped and 27 passed, 4 skipped, then 14150 passed, 17 skipped
and 27 passed, 4 skipped; marshal live 639 passed, then 639 passed; steward package 2863 passed, 4 skipped
both times; steward live 2379 passed, 7 skipped (final only); doctor package 3230 passed both times; doctor live 1628
passed (final only). The importers of `TicketRow`: the testing kit 267 passed and the same one setup error both times
(`test_station_api_contract.py::test_cli_client_and_portal_wrapper_emit_identical_headers`, `django_pyforge` not on
the runner's path); scribe's `test_compile.py` 95, atlas's `test_planning_record.py` 15, herald's
`test_dossier_cutover_claims.py` 22, the two `tests/scripts` files 113, each passing both times. The ratchets: core's
18 passed, steward's 69 passed. `ruff check` and `ruff format --check` clean on every changed Python file; `mypy -p`
clean for core, marshal, steward and doctor with the lane's core (run with `--no-site-packages`, because the lead's
environments resolve `pyforge.core` to the lead's checkout; the start commit is clean the same way).

On the commit of the code, marshal's live half had three new reds: two in `tests/meta/test_skf_domain_skill.py`
(the compiled skill's anchors into `cli/dispatch.py` moved with the removed imports), which `8bdfb66be6` repairs (9
passed), and `test_dispatch_land_marks_the_plan_live_tree.py::test_marking_a_plan_that_already_reads_done_on_origin_main_is_clean_and_pushes_nothing`,
a DNS failure inside `uv`, which passes on a rerun (3 passed).

The one-resolver guard (`tests/scripts/test_planning_store_has_one_resolver.py`, `-e pyforge-ci`) 15 passed;
`skill-lock-check` exit 0; core's live half 2285 passed again with this plan in the tree, and
`tickets.py status initiative-pyforge-marshal` exits 0 and reads 139.27 `in-review` (`review`).

Hunks for the lead's merge with marshal lane a: `cli/dispatch.py` loses `import tomllib` (old line 40) and the
`sibling_key` import (old line 142), and old lines 5608 to 5651 (`_BREAKDOWN_FILENAME`, `_breakdown_tables`,
`ticket_notes`'s body) become the seven-line view; `cli/drain_plan.py` gains `_StationReads._rows` and `row` after
old line 158, and changes `_ticket_entry_text` and the tree branch of `_scan_prose_park` (old lines 847 to 872);
`core/dispatch.py` renames the constant on lines 220 and 234; `tests/unit/test_drain_plan.py` gains one case at the
end; the marshal skill's anchors and provenance lines move with `cli/dispatch.py` and `cli/drain_plan.py`.

### Reviews and `done`, 2026-12-17 (the lead session)

- One full review, by a separate session (operator ruling (bx)): PASS, no send-back, four low deferrals. As the
  reviewer measured: 2291 rows of the real tree compared field by field with an independent `tomllib` read, 0
  mismatches, every row hashable; the readers' outputs before and after identical (marshal's `ticket_notes` for nine
  initiatives, steward's ledger query in ten formats and five filters, doctor's `deps` and `capability_effect`);
  the prose-park scan over 77 not-done tickets from 77 processes and 60.8 s to none and 0.46 s, with the same four
  parks; core's package half 643 passed and live half 2285; marshal's package half 14150 and live half 639; steward's
  2863 and 2379; doctor's 3230 and 1628; 21 mutants, 20 killed.
- Decisions of the lead session (under the operator's standing word 'Pre-approve, keep final gate (Recommended)'; not
  the operator's words): the builder's four decisions stand; the lane is cut from doctor Story 83.17's lane and both
  merge; the review's first two deferrals are fixed at integration rather than deferred, the prose-park scan looks a
  row up by its canonical key (`d443a15510`) and `TicketRow.after` is left out of the row's hash (`2af911fad7`); the
  marshal skill's anchors are moved once, by marshal Story 139.20's rebuild; the close renders CORE-CAP-17's two
  clauses (`ccc92ab802`).
- Landed on the wave-3 integration branch `bmad-v7-wave-3-2026-12-17` by the merge `a6e409e102` (lane commits
  `d64bd86d6f`, `8bdfb66be6` and `d9ea662230`), then `d443a15510` and `2af911fad7`.
- Open: five low deferrals (above). DW-marshal-139-5-2 and DW-steward-165-5 are resolved in the wave's closeout.
