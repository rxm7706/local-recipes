---
title: '139.11: one table maps every ticket status, built among them'
type: chore
ticket: 11
created: '2026-12-12'
status: done
story: 139-11-one-table-maps-every-ticket-status-built-among-them
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_harness_done.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/promotion.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_landing.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/schemas/status.json", "src/shared/packages/pyforge-marshal/tests/unit/test_bmad_loop_status_vocabulary.py", "src/shared/packages/pyforge-marshal/tests/meta/", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/findings.py", "src/shared/packages/pyforge-marshal/tests/unit/test_findings.py", "src/shared/packages/pyforge-marshal/tests/unit/test_ticket_status.py", "src/shared/packages/pyforge-marshal/tests/unit/test_promotion.py", ".agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md", ".agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/provenance-map.json"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-factory-dispatch-and-drain-run-one-ticket-on-the-plan.md
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
warnings: []
deferred:
  - summary: "marshal status and marshal watch still read the v6 ledger and epics.md, so neither shows a station's tickets through the status table yet; this Story gives them the projection (core/status.py ticket_board_view) and Story 139.18, whose Surface holds both CLIs and schemas/status.json, wires it"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/watch.py` _parse_queue reads the ledger; `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/status.py` _DONE_STATUS (:471); the projection is `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/status.py` ticket_board_view (:2365) 2026-12-12, the separate review of Story 139.11. `cli/status.py:471` still reads the v6 ledger too. Nothing in production calls `ticket_status.evaluate`, `tally`, `meets_prerequisite` or `ticket_board_view`, so `MRS-STATUS-019` is reachable from no verb. The Then that `marshal status` and `marshal watch` show a built ticket as awaiting landing is met only through the projection at `core/status.py:2365`. The projection's row count, title, order and finding subject are pinned by no test (mutants M84 to M86 and M88). Owner: marshal Story 139.18, whose Surface holds both CLIs (the lead session's decision of 2026-12-12)."
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/watch.py:556
    severity: medium
  - summary: "--stories' closed set and the dispatch's plan reads still compare ticket-status literals of their own (pinned at 10 and 3 by the meta-test); on the lanes of Stories 139.4, 139.5 and 139.17, not this Story's Surface -- each should read ticket_status (the closed set is the rows whose count is not not-started or in-flight, plus in-review)"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py` TICKET_CLOSED_STATUSES (:1226); `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` (:2886, :3707, :3821); pins in `src/shared/packages/pyforge-marshal/tests/meta/test_ticket_status_literals_stay_in_the_table.py`"
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_fleet.py:1226
    severity: low
  - summary: "The landing's v6 ledger union ranks the ledger's own statuses (pinned at 11 in core/dispatch_landing.py); on this Story's Surface but left, since Story 139.6 retires the union with the ledger"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_landing.py` _LEDGER_STATUS_RANK and three_way_ledger_statuses"
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_landing.py:82
    severity: low
  - summary: >-
      An unknown or missing status in the stopped-session test is pinned by no test.
    evidence: |-
      2026-12-12, the separate review of Story 139.11. The line decides whether a session stopped on a plan whose
      status the table does not know, or on a plan with none. No owner Story is named.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/dispatch_harness_done.py:164
    severity: low
  - summary: >-
      The `built` case of the launch's follow-up-pass rule is untested.
    evidence: |-
      2026-12-12, the separate review of Story 139.11. The line reads `done` or `built` as the status a follow-up
      review may start from. No owner Story is named.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py:3707
    severity: low
  - summary: >-
      The test that the launch's status rewrite leaves every other shape unchanged lacks `draft`, `planned` and
      `built` as inputs.
    evidence: |-
      2026-12-12, the separate review of Story 139.11. No owner Story is named.
    location: src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py:3297
    severity: low
  - summary: >-
      The meta-test's literal scanner sees a status literal only in some places.
    evidence: |-
      2026-12-12, the separate review of Story 139.11. It misses keyword and default arguments, return values and dict
      values, so a same-count swap of a literal inside a pinned module passes. No owner Story is named.
    location: src/shared/packages/pyforge-marshal/tests/meta/test_ticket_status_literals_stay_in_the_table.py:82
    severity: low
  - summary: >-
      The severity of `MRS-STATUS-019` is pinned by no test.
    evidence: |-
      2026-12-12, the separate review of Story 139.11. Mutant M11 survives: the code reads unevaluable at this line
      and nothing holds it. No owner Story is named.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/verdict.py:1047
    severity: low
  - summary: >-
      Four v6 spellings the table reads (`review`, `drafted`, `contexted`, `ready`) appear nowhere in the store, and
      two of them widen what a landing promotes.
    evidence: |-
      2026-12-12, the separate review of Story 139.11. `drafted` and `contexted` read as rows a landing advances to
      `done`. The review gave this as low or information only; it is written low. No owner Story is named.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py:62
    severity: low
  - summary: >-
      The live status-vocabulary test hands the repository root to the ticket-script resolver, which steward's trigger
      map does not declare.
    evidence: |-
      2026-12-12, the separate review of Story 139.11. `tests/unit/test_bmad_loop_status_vocabulary.py` passes the
      root to `planning_store.tickets_script`; steward's `ROOT_HANDOFF_INPUTS` does not list it and
      `_bmad/method/scripts` is not in `marshal_paths`. Remedy: declare both, or move the live pin to a module wholly
      marked `live_tree` under `marshal_live`. Owner: the wave 2 integration change (the lead session's decision of
      2026-12-12).
    location: src/shared/packages/pyforge-marshal/tests/unit/test_bmad_loop_status_vocabulary.py:122
    severity: low
  - summary: >-
      The landing's finalize step compares a literal pair of statuses and ignores `TERMINAL_SPEC_STATUSES`.
    evidence: |-
      2026-12-12, the separate review of Story 139.11. The line reads `blocked` and `superseded` as the terminal
      statuses. Owner: marshal Story 139.6.
    location: src/shared/packages/pyforge-marshal/src/pyforge/marshal/dispatch_land_finalize/__main__.py:834
    severity: low
---

<intent-contract>

## Intent

**Problem:** marshal decides on a ticket's status in many places, each with its own literals and sets
(`dispatch_harness_done.py`'s relaunch, land-only and send-back sets, `promotion.py`'s pre-done and terminal sets,
`dispatch.py`'s launch rewrite), and none of them knows v7's `built` as anything but one more word. A status none of
them knows falls silently to whichever branch is left; a `built` ticket can be read as finished work and counted with
`done`.

**Approach:** one table, `core/ticket_status.py`: a row for each of the eight plan statuses of the installed script's
`STATUSES` and the two board states (`planned`, `backlog`), each saying what marshal does with it (the total it is in,
the label a view shows, whether it meets a prerequisite, whether a build finished on it, whether a land-only re-dispatch
may land it, whether a landing leaves it as it is). The v6 words the records still hold read as the row they name
(`superseded` as `dropped`). A status the table lacks is `MRS-STATUS-019`, unevaluable (exit 1). The readers on this
Story's Surface read the table; a projection in `core/status.py` shows a station's tickets through it for
`marshal status` and `marshal watch` (whose wiring to the ticket tree is Story 139.18's); a meta-test holds every other
module to the table against a pin list that only shrinks; a live-tree test pins the plan statuses to the installed
script. Tests first, red.

Ledger key: `139-11-one-table-maps-every-ticket-status-built-among-them`. Type / Effort / Deps: chore / M / S-139.2
(on this lane's start commit, `e85059205a`, built and in review). Flag: none (a chore).

## Boundaries & Constraints

**Always:** each test first and red, its log in the lane's scratch; one importable table, no second copy (Stories
139.14, 139.18, herald 74.2, steward 165.11 and scribe 44.5 read it); fixture stores built with
`pyforge.testing_kit.ticket_store`.

**Never:** re-derive what the ticket tree's script judges (which ticket is ready, what an `after` holds back); wire
`cli/status.py` or `cli/watch.py` (Story 139.18's Surface); change `core/dispatch_fleet.py` or `cli/dispatch.py`
(Stories 139.4, 139.5 and 139.17's lanes); commit under `_bmad-output/` except this plan; edit a `tickets.toml`,
`SPEC.md`, memlog, ledger or Dream.

## Acceptance Criteria

As the Story's Given / When / Then / And in the archived `epics.md` (`### Story 139.11:`), read on a kit-built store.

## Binding

- Capability: spec-pyforge-marshal:MARSHL-CAP-312 (minted 2026-12-06; re-derived 2026-12-07; the clause on a superseded story
  spec narrowed 2026-12-10); FR-262; MARSHL-CAP-37, MARSHL-CAP-160 and MARSHL-CAP-252 realized; AD-8 and AD-78 as written.
- Dream: `docs/dreams/pyforge-marshal.md` (2026-12-06, 2026-12-07); rulings (b), (af), (aw), (bm), (cb).
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', read as the converted-tree rules read it.

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal pyforge-marshal-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-marshal pyforge-marshal-live-test` -- expected: no failing id the start commit lacked
- `pixi run --frozen -e pyforge-ci python -m pytest tests/scripts/test_planning_store_has_one_resolver.py -q` -- expected: exit 0
- `pixi run --frozen -e pyforge-guild lint-types` -- expected: exit 0

</intent-contract>

## Result

Built on branch `v7-w2-marshal-h` from `e85059205a`, to the Story's text and the lead's note of 2026-12-12 (one
importable table, no second copy; Stories 139.14, 139.18, herald 74.2, steward 165.11 and scribe 44.5 read it).

**The table.** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/ticket_status.py`; readers write
`from pyforge.marshal.core import ticket_status` and use:

- `ticket_status.row(status) -> TicketStatus | None` (case and whitespace folded; a v6 word read as its row; `None` for
  a status the table lacks) and `ticket_status.evaluate(status, *, where=None) -> (row | None, findings)`, whose
  finding for an unknown status is `ticket_status.unknown_status_finding(...)`, code `MRS-STATUS-019`
  (`ticket_status.UNKNOWN_STATUS_CODE`), classified `unevaluable` (exit 1);
- `TicketStatus` fields: `status`, `kind` (`plan` or `board`), `count` (a `ticket_status.Count`: `not-started`,
  `in-flight`, `built`, `done`, `blocked`, `dropped`), `shows_as` (`built` shows as `awaiting landing`, `done` as
  `landed`), `meets_prerequisite` (`done` only), `build_finished` (`built`, `done`), `land_only` (`in-review`, `built`,
  `done`), `final` (`done`, `blocked`, `dropped`);
- `ticket_status.TABLE` (read-only mapping, status to row), `PLAN_STATUSES` (the script's order), `BOARD_STATES`,
  `V6_SPELLINGS` (`superseded` to `dropped`, `review` to `in-review`, `drafted` to `draft`, `contexted` and `ready` to
  `ready-for-dev`), `KNOWN_SPELLINGS`, the spelling constants (`DRAFT` ... `DROPPED`, `PLANNED`, `BACKLOG`);
- `ticket_status.meets_prerequisite(status)`, `ticket_status.tally(statuses) -> StatusTally` (one total per `Count`,
  plus `unknown`; `built` is its own total and in no `done` figure), `ticket_status.spellings_where(predicate)`;
- for a board: `pyforge.marshal.core.status.ticket_board_view(tickets) -> TicketBoardView` (rows of ref, title,
  status, shown-as label; totals; one `MRS-STATUS-019` finding per unknown status), fed by
  `pyforge.core.ticket_tree.read_statuses`.

**Readers moved onto the table:** `core/dispatch_harness_done.py` (relaunch gate, refused-landing and
verification-refusal land-only gates, the send-back check, the follow-up review, the land-only spec gate;
`BUILT_STATUS` kept as a name for `cli/dispatch.py`'s import), `core/promotion.py` (`SPEC_STATUS_DONE`,
`PRE_DONE_SPEC_STATUSES`, `TERMINAL_SPEC_STATUSES` derived from the table), `core/dispatch.py` (the launch rewrite).
Behaviour change, by the table: a landing now advances `built`, `planned`, `drafted` and `contexted` to `done` (each was
"neither set", a WARN, before), and leaves `dropped` alone (also a WARN before).

**Thens, each with its test and red-first log** (logs under the lane's scratch,
`/tmp/claude-1000/s/559319152636/scratchpad/lane-marshal-h/logs/`):

| Then | Test | Red first |
|---|---|---|
| each of the eight plan statuses and two board states maps to one row | `tests/unit/test_ticket_status.py::test_each_plan_status_and_each_board_state_maps_to_one_row` | `rf-1-no-table.log` (collection error, no module) |
| an unknown status yields a registered finding and the unevaluable exit code | `::test_an_unknown_status_yields_a_registered_finding_and_the_unevaluable_exit_code` (7 cases), `::test_the_board_view_holds_a_status_the_table_lacks_unevaluable`; `tests/unit/test_findings.py::test_registered_codes_contains_the_real_codes` | `rf-1-no-table.log`; `rf-2-table-only.log` (board view absent) |
| `built` shown as awaiting landing on a kit-built store, never a met prerequisite | `::test_a_built_ticket_shows_as_awaiting_landing_on_a_kit_built_store`, `::test_a_built_prerequisite_is_not_met_on_a_kit_built_store`, `::test_built_awaits_its_landing_and_is_never_a_met_prerequisite` | `rf-1`, `rf-2-table-only.log` |
| every total holds `built` as its own count, in no `done` figure | `::test_every_total_holds_built_as_a_count_of_its_own_and_adds_it_to_no_done_figure`, the totals of the kit-built store test | `rf-1`, `rf-2` |
| `superseded` maps to the row of `dropped` | `::test_superseded_maps_to_the_row_of_dropped`, `::test_the_v6_words_the_records_still_hold_read_through_the_table` | `rf-1` |
| a `live_tree` test: the table's plan statuses equal the installed script's `STATUSES` | `tests/unit/test_bmad_loop_status_vocabulary.py::test_the_status_table_s_plan_statuses_equal_the_installed_ticket_script_s` | `rf-1`; `rf-3-live-pin-planted.log` (the table with `built` dropped, on the working tree, restored after) |
| every reader goes through the table | `::test_the_relaunch_gate_reads_build_finished_from_the_table`, `::test_the_land_only_gate_reads_land_only_from_the_table`, `::test_a_refused_landing_takes_land_only_only_while_the_plan_is_in_flight`, `::test_the_landing_s_status_sets_are_the_table_s`, `tests/unit/test_promotion.py::test_pre_done_and_terminal_spec_statuses_are_disjoint_and_pre_done_is_every_status_a_landing_advances` (restated) | `rf-2-table-only.log` (readers untouched); `rf-4-promotion-reverted.log` (`promotion.py` reverted) |
| And: a meta-test, no other module compares a status literal, against a pin list that only shrinks | `tests/meta/test_ticket_status_literals_stay_in_the_table.py` (scanner forms, a planted module named, the pin list reds a count below its pin) | `rf-2-table-only.log` (pins empty); `rf-5-meta-planted-module.log` (a planted module in the package) |

**Not met here, and where it goes.** `marshal status` and `marshal watch` themselves still read the v6 ledger and
`epics.md` (`cli/watch.py:556`, `cli/status.py:471`); this Story gives them the one projection to show
(`core/status.ticket_board_view`) and Story 139.18 wires it (its Surface holds both CLIs and `schemas/status.json`).
`contract.md`'s vocabulary paragraph and the `MRS-STATUS-019` row go to the lead as text (the file is not this lane's to
commit). Twenty-nine modules keep status literals under pins: sixteen of them another vocabulary (bmad-loop phases and
stages, step and report states, the completion verdict), the rest v6-ledger or feed code other Stories retire; each pin
names its owner.

**Files outside the Story's Surface, and why:** `core/findings.py` (registers `MRS-STATUS-019`),
`tests/unit/test_findings.py` (its exact list), `tests/unit/test_ticket_status.py` (the unit tests),
`tests/unit/test_promotion.py` (restated set test), `.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md` and
`provenance-map.json` (line anchors only: `core/verdict.py` gained two lines above `classify`).

**Commits, in order:** `fac594184b` (plan, `ready-for-dev`), `846f4c7741` (plan, `in-progress`), `37658b7c1d` (the
table, its readers, the board view, `MRS-STATUS-019`, the tests), `a6c30b1964` (the skill's line anchors), `f2b39ae021`
(the table's docstring names the script by its resolver; the store guard found the path), then this plan's move to
`in-review`.

**The bar, at `f2b39ae021` against the start `e85059205a`, id for id from junit:** package half segment 1, 7 failing at
both (all seven `tests/unit/test_dispatch_cfe_commit.py`, none new, none gone; 14182 passed at start, 14236 at the end);
segment 2, 0 failing at both; live half, 71 failing or erroring at both, the same ids (526 passed at start, 527 at the
end). `pixi run --frozen -e pyforge-guild lint-types` exit 0. The store guard
(`tests/scripts/test_planning_store_has_one_resolver.py`, `-e pyforge-ci`) exit 0, after `f2b39ae021`; at `a6c30b1964`
it was red on the table's docstring. The live half's `test_public_contract.py` stays red, as at the start (it reads
`contract.md` at the v6 path); `MRS-STATUS-019`'s row is the lead's to add.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, on the lane's head `ddac409f0e`, found the code right and sent the Story back on one finding of
text, F1: the "Not met here" sentence said eleven of the twenty-nine modules that keep status literals under pins hold
another vocabulary, and the pins hold sixteen (9, 6 and 1); the 29 modules and the 78 literals were right. The sentence
is corrected above. The reviewer advised, and the lead session decided, that a correction of text needs no second
review of the code, so there is one review round and `review_loop_iteration` is 1. Measures, as the reviewer took
them: every Then by the reviewer's own run; the live pin red on planted changes of `STATUSES`; 71 mutants, 58 killed
by the Story's modules, 3 by older tests and 10 survived, each classified; the package half the same 7 failing ids, its
second segment clean; the live half the same 71 ids; the store guard 15 passed; the `lint-types` sub-tasks exit 0;
21 plan sentences checked and 20 true (the 21st is F1). The behaviour change is confirmed end to end: a landing now
advances `built`, `planned`, `drafted` and `contexted` to `done`, and `dropped` keeps its `MRS-DISP-047` warning. The
reviewer ran a pattern kill (`pkill -f "pytest -p no:cacheprovider"`) early, which may have signalled another lane's
pytest and cannot be checked; the briefs now forbid pattern kills.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words): F1 is applied at this close with the code unchanged. D1, the two
CLIs that still read the v6 ledger, is accepted as a deferral: both are on Story 139.18's Surface with its matching
Then. D8, the undeclared root handoff of the live vocabulary test, is left to the wave 2 integration change, and D9 to
Story 139.6. Marshal's contract gains the row `MRS-STATUS-019` (`unevaluable`) after the `MRS-STATUS-018` row. The
lane was landed by cherry-pick, 6 commits, and its 5 test files pass on the wave's branch (195 passed).

Landed on the wave's branch as `98fef5617d` (the plan, `ready-for-dev`) to `89f1608c52` (the plan, `in-review`).

Stays open: eleven deferrals in this plan, one medium (the two CLIs, Story 139.18) and ten low. The prose paragraph on
the status vocabulary that the builder proposed for the contract after its line 246 is not added by this close: its
text is in no kept file. No operator-run proof is open.

## Spec Change Log

- 2026-12-12: written on branch `v7-w2-marshal-h` from the Story's text in the archived `epics.md`, released by
  ruling (cb). `draft`, then `ready-for-dev`.
- 2026-12-12: build started; `in-progress`.
- 2026-12-12: built to the Story's Thens and the lead's note of 2026-12-12; the bar holds; `in-review`, for a
  separate review.
- 2026-12-12: `done`, closed by the lead session after one separate review (it sent the Story back on one
  sentence of text and passed the code; `review_loop_iteration` is 1). The Not-met sentence counts sixteen
  modules of another vocabulary, and eight deferrals are added from the review.

## Covers (v7 ids)

Added 2026-12-19 by marshal Story 140.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `MARSHL-REQ-262` (FR-262). Restored: `MARSHL-REQ-262` from `archive-v6/epics.md` line 12961 (Story 139.11's `**FR/AD:**` line: `FR-262`).

Also added 2026-12-19 by marshal Story 140.2: the entry covers `MARSHL-REQ-204` (FR-204). Restored: `MARSHL-REQ-204` by operator ruling (dz) of 2026-12-19 (group B of `uncovered-proposals.md`, all 63 covered as proposed): the PRD's arrow ties it to `MARSHL-CAP-252`, which Story 139.11 covers.
