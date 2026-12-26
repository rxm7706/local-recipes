---
title: '83.2: Chain-completeness and forward-dependency judge entries and plans'
type: feature
ticket: 2
created: '2026-12-16'
status: done
story: 83-2-chain-completeness-and-forward-dependency-judge-entries-and-plans
spec: spec-pyforge-doctor
difficulty: 'high'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (the Story's Flag line)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deps.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_board_chain_completeness.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_deps_forward_dependency.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_board.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_cutover_parity_chain_and_deps.py", "src/shared/packages/pyforge-doctor/tests/fixtures/ticket_tree/", "src/shared/packages/pyforge-doctor/tests/fixtures/cutover_parity/", "src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py", "src/shared/packages/pyforge-doctor/tests/meta/test_no_source_reads_a_retired_planning_path.py", "src/shared/packages/pyforge-doctor/tests/meta/retired_planning_path_baseline.json", "tests/scripts/test_detectors_doctor_sources.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - docs/foundry/capability-id-map.yaml
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-core/src/pyforge/core/ticket_tree.py
  - src/shared/packages/pyforge-testing-kit/src/pyforge/testing_kit/ticket_store.py
warnings:
  - >-
    Built on doctor's lane `v7-w2-doctor-e` from `1b99c78728` (the folded wave tip `8d1da2b825` plus doctor 83.10 and
    its fix, both under review). Doctor 83.5 (lane doctor-d) and 83.3, 83.4, 83.7 (lane doctor-f) build beside it; this
    Story touches none of their files. It shares `sources/board.py` with 83.10 and changes none of 83.10's lines.
deferred:
  - summary: >-
      forward-dependency does not read the three tree flags of `tickets.py status` (`unpinned_after`,
      `undeclared_after`, `order_conflict`) that the Story's When names; it judges the entries' waits itself
    evidence: >-
      `_bmad/method/scripts/tickets.py` `status` took 5.4 s (doctor), 7.9 s (steward) and 8.6 s (marshal) per
      initiative through `uv run` on 2026-12-16, against the five-second pre-flight budget, and
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/cli_bridge.py` is Doctor's one subprocess site (AD-5);
      `undeclared_after` is non-empty on every station of the converted tree (no epic declares an `after`). Proposed
      home: Story 83.11's `ticket-trace`, which runs the script through `cli_bridge`
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deps.py:319
    severity: medium
  - summary: >-
      `_cited_cap_ids_by_spec` stays live in board.py for `capability_effect`, though the tests that pinned it went with
      the INV-A code they judged, so the helper that scopes a `CAP-<n>` citation to the Spec it belongs to has no test
    evidence: >-
      2026-12-12, the separate review of Story 83.2. `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/capability_effect.py`
      line 888 calls it, and no test file names it now. Owner: doctor Story 83.3, which moves `capability_effect`: restate
      about six of the retired tests or delete the helper with the move.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:206
    severity: medium
  - summary: >-
      The branch of `gather_chain_completeness` for a store that holds no initiative (`held == 0`, one cannot-evaluate
      WARN) is reached by no test
    evidence: >-
      2026-12-12, the separate review of Story 83.2. `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py`
      `gather_chain_completeness` returns the `store.unevaluable` WARN there; no test builds a tree with no initiative.
      No owner is named.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/board.py:1141
    severity: low
  - summary: >-
      `test_live_tree_reports_zero_spec_status_missing` can no longer fail: chain-completeness stopped emitting
      `spec-status-missing` when the ticket tree kept no Spec status
    evidence: >-
      2026-12-12, the separate review of Story 83.2. `src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py`
      filters the findings for a check code the source no longer emits. The review's remedy: delete it, or assert that
      the three retired codes are never emitted. No owner is named.
    location: src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_board.py:64
    severity: low
  - summary: >-
      The independence meta-test misses a use of the ticket reader bound as `from pyforge import core` and read as
      `core.ticket_tree.<name>`
    evidence: >-
      2026-12-12, the separate review of Story 83.2. `src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py`
      `_ticket_tree_names` binds `from pyforge.core import ticket_tree` (line 427) and the dotted path
      `pyforge.core.ticket_tree` (line 445), and nothing binds `core` itself. No owner is named.
    location: src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py:427
    severity: low
  - summary: "Doctor's initiative ticket still holds an Assumption about `DEFERRED_SPECS`, a list no code holds."
    evidence: "`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md` line 242 says `spec-pyforge-charter` is registered in `DEFERRED_SPECS`; `git grep DEFERRED_SPECS -- src scripts` prints nothing. The task descriptions this row also named read the ticket tree now. Fix: drop the Assumption through `bmad-agent-po`, with its decision line on doctor's memlog."
    location: "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md:242"
    severity: low
---

<intent-contract>

## Intent


**Approach:** both sources read the nine initiatives through the store adapter (`sources/store.py`, Story 83.1).
INV-A reads each initiative ticket's capability lines against the `covers` of every `[[epic]]` and `[[entry]]` of the
nine initiatives together; INV-B reads every entry against its plan; forward-dependency reads each entry's `after` in
build order and counts a prerequisite as met only when its plan reads `done`. The adapter first takes what the review
of Story 83.1 left for this Story.

## Boundaries & Constraints

**Always:** read the store through `sources/store.py`; build fixture trees with `pyforge.testing_kit.ticket_store`;
show each new or restated test red first; keep every `Source` member and exit code; read every verdict from its exit
code.


## Acceptance Criteria


## Binding

- Capability: DOCTOR-CAP-93 (amended 2026-12-06) and DOCTOR-CAP-57 (amended 2026-12-06 and 2026-12-07); FR-15;
  `spec-one-chain-per-station` keeps the rules; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** the chain-completeness, forward-dependency, store and parity unit tests; the guard and independence
meta-tests; doctor's two halves, `tests/scripts` in `pyforge-ci`, doctor's aggregate scripts tests and the
conda-forge-expert forward-dependency meta-tests, compared by failing test id with the start commit (`1b99c78728`);
the two cross-station ratchets; `lint-types`.

## Result

Built on `v7-w2-doctor-e` from `1b99c78728`: `75b0d5dabd` (the adapter: what the review of Story 83.1 left),
`5658fb07dc` (chain-completeness on the ticket tree), `aadff82127` (forward-dependency on the ticket tree),
`beca8c2439` (the cutover parity test and its fixtures). Plan moves: `d09df432d7`, `8ec84c48e3` and this one. Red
and green logs: `/home/rxm7706/.cache/pyforge-wave2-work/lane-doctor-e/b2/red/`.

INV-A judges every capability line (`- <PREFIX>-CAP-<n>: ...`) of the nine initiative tickets against the `covers` of
every `[[epic]]` and `[[entry]]` of the nine together: covered when a cover names the id verbatim, or names a
requirement line whose trace (`← <PREFIX>-CAP-<n>`) names it; a requirement line is not judged on its own; nothing
goes through the id map (the lead's decision (b)). One `spec-not-decomposed` FAIL per initiative and prefix, its
evidence `ids` the full list. INV-B: an entry with no plan reads `planned` or `backlog`, any other status with no plan
is `story-without-ledger-key`; a plan core's reader joins to no entry is `ledger-key-without-story`, or
`unparseable-ledger-key` when its `ticket` names no id; the epic arm reads `[[epic]]` tables against epic folders.
INV-D: an epic that lists no entry while its folder holds plans. INV-C: a `data.js` line, where one exists, against
the entries. One initiative that cannot be read is its own `chain-completeness-unevaluable` WARN and hides no other's
finding; its covers being unread is said in each INV-A message. Forward-dependency: an actionable entry (no plan,
`backlog`, `ready-for-dev`) whose `after` names an entry later in build order, or a whole later epic, that is not
`done` is `forward-dep`; `built` and `in-review` do not meet it.

**The adapter** (what the review of Story 83.1 left, all in `75b0d5dabd` and `5658fb07dc`): `entries()` takes the
story file and plan of core's row (`TicketRow.story`, `TicketRow.plan`) and raises `StoreUnavailable` for an entry
core gives no row (an epic folder not named `epic-*`), never `planned`; a ticket file that is not UTF-8, or a folder
named as one, is `StoreUnavailable`, not a crash; `initiatives()` refuses an initiative the program's `tickets.toml`
lists whose folder is missing. New: `unjoined_plans()`, `unlisted_epic_folders()`. The fixture gains a second epic
whose folder sorts first (build order pinned); the independence test reads every binding of
`pyforge.core.ticket_tree` (imported names, aliases, the dotted path, `x = ticket_tree`), and `TicketRow` joins the
names the adapter may use; the guard gains a test of a row that counts 2 where the file holds 1.

**Then, each with its test** (`tests/unit/test_sources_board_chain_completeness.py`,
`tests/unit/test_sources_deps_forward_dependency.py`), red on the source as it stood:

- chain-completeness passes a covered tree (`test_a_tree_whose_every_capability_is_covered_passes`) and FAILs with
  today's codes an uncovered capability line (`test_an_uncovered_capability_line_fails_spec_not_decomposed`), a guild
  capability no initiative covers (`test_a_guild_capability_no_initiative_covers_fails`; covered from the doctor's
  epic it passes: `test_the_same_guild_capability_covered_from_a_stations_epic_passes`), a plan no entry names
  (`test_a_plan_no_entry_names_fails_ledger_key_without_story`) and an entry whose plan file is missing
  (`test_an_entry_whose_plan_file_is_missing_fails_story_without_ledger_key`). Red log `red-chain-completeness.log`:
  26 failed, 9 passed (the old gather read every kit store as `chain-completeness-unevaluable`).
- forward-dependency passes a tree in build order (`test_a_tree_in_build_order_passes`), reports a wait on a later
  entry with no plan (`test_an_entry_waiting_on_a_later_entry_with_no_plan_is_reported`), reports it with that plan
  at `built` (`test_the_same_wait_on_a_later_entry_whose_plan_reads_built_is_reported`) and passes it at `done`
  (`test_the_same_wait_passes_once_the_later_entrys_plan_reads_done`). Red log `red-forward-dependency.log`: 13 failed,
  8 passed.
- The adapter's six cases: `red-store.log` (5 of the new tests failed on the old adapter: `DID NOT RAISE` twice, the
  plan core does not join handed anyway, `UnicodeDecodeError`, `IsADirectoryError`); the independence check on six
  planted bindings: `red-independence.log` (all six missed by the old check); the guard row: `red-guard-row2.log`
  (red on a copy whose stale rule reads only a row whose file holds none).
- The live half, restated: `test_live_tree_reads_all_nine_initiatives_and_every_entry_agrees_with_its_plan` (red on
  the old source, `red-board-live.log`) and `test_live_tree_reports_no_capability_a_cover_names` (red with the
  verbatim rule removed, `red-live-cover-mutant.log`).

**And: the cutover parity** (`tests/unit/test_cutover_parity_chain_and_deps.py`, fixtures in
`tests/fixtures/cutover_parity/`). The converted tree's reports at `aadff82127`: chain-completeness 20
`spec-not-decomposed` findings over 429 capability ids, nothing else; forward-dependency seven stations measured,
warden `no-dispatch`, four `forward-dep`.

The contract's `chain-completeness` check-code row loses the three codes that read a Spec's status, and the two
Reads rows say what each source reads now.

The 19 forward-dependency tests are restated on kit stores (16).

**The bar** (ruling (p)), start `1b99c78728` against `beca8c2439`, ids compared one for one (logs
`/home/rxm7706/.cache/pyforge-wave2-work/lane-doctor-e/b2/bar/{start,final}/`): `doctor-unit` exit 0 at both (3059 and
3047 passed); `doctor-live` 109 failing ids at the start, 108 at the end, none new, the one gone
`test_deferred_specs_entries_name_open_specs_live` (retired, not repaired); `doctor-speed` 0 and 0; `tests/scripts` in
`pyforge-ci` the same 7 ids (the planning-store guard's one among them, not this Story's); doctor's aggregate scripts
tests the same 1; `test_station_exclusions_only_shrink.py` 18 passed at both; `test_station_tests_trigger_map.py` the
same 8 ids with identical failure lines, none naming a file of this Story; marshal's fleet-scan tests 41 passed;
conda-forge-expert's `test_forward_dependency_check.py` and `test_actionable_statuses_conformance.py` 2 failing ids at
the start, 3 at the end: **new** `test_detector_exits_zero_on_the_live_tree` (the four forward waits; a deferral and a
decision for the lead); `lint-types` exit 0.

**Lanes left red on the converted tree**: `chain-completeness-check` (429 uncovered capability lines, every one a
parity row; cleared by the rewrite of converted history, ruling (an), Epic 84) and `forward-dependency-check` (the four
forward waits; cleared by an operator's planning act or the lead's decision to judge later epics only).

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build (reviewer `aa792ccbc15b22acf`, lane `v7-w2-doctor-e`,
`1b99c78728..4499fa7ed4`), passed the Story with nine deferrals and no send-back, so `review_loop_iteration` is 1.

The four forward waits (marshal 139.20 on 139.21 and 139.22; doctor 83.12 on 83.13 and 83.14; steward 109.4 on 109.5;
steward 165.9 on 165.10 to 165.13) are true planning defects: moving the `[[entry]]` tables (139.20 after 139.22;
83.12 last; 109.4 after 109.5; 165.9 last) leaves 0 forward waits, creates none and turns conda-forge-expert's
`test_detector_exits_zero_on_the_live_tree` green. The parity test is honest: seven planted wrong v7 changes were each
named. Chain-completeness emits exactly the contract's ten check codes, and `spec-status-roster-degraded` is still
emitted by `dream-chain` and `status-body-consistency`. Of the test changes, 66 tests became 27 (7 kept, 20 new) and
the Story's Thens are covered. The suites hold no new failing id but that one (the four waits).

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words):
1. D1, D2, D4 and D6 of the build's hand-back are accepted: chain-completeness retires the three codes that read a Spec's
   status (`spec-status-missing`, `delivered-spec-not-decomposed`, `spec-status-roster-degraded`); `DEFERRED_SPECS`
   retires and its governance Spec ids become expected-difference rows (ruling (am)); `board.py` keeps two guard rows
   until Story 83.3; the three tree flags of `tickets.py status` go to Story 83.11. The review judged D5 (the test
   changes) and found the Story's Thens covered.
2. D3: the build order is kept, and the four same-epic forward waits are a planning defect with no baseline: the lead
   session reorders them on the execution branch at the wave's close, through `tickets.py` (139.20 after 139.22; 83.12
   last; 109.4 after 109.5; 165.9 last). Blocking an entry stays the operator's and is not chosen. That reorder is not
   part of this close.
3. D7 was not accepted as the build stated it (naming the two lanes among the branch's red lanes): both
   `chain-completeness-check` and `forward-dependency-check` are `detectors-ci` detectors, and the execution pull request
   needs `detectors-ci` exit 0.
4. Landing met a semantic conflict with Story 83.5 in the store adapter's `entries()` (83.5's `joins` keyword and decode
   errors against 83.2's core join and refusal). The two plan-only picks were dropped and a landing session
   (`abcfb65c9115dd0ee`, lane `v7-w2-land-doctor`) merged 83.2 onto the wave's tip, keeping both Stories' tests, then the
   wave fast-forwarded to it.
5. The status tag of DOCTOR-CAP-57, `(unbuilt; Story 83.2)`, reads `(built 2026-12-12; Story 83.2)`, since it names only
   this Story and the Story is `done`. No other word of the capability moves.
6. Capability text left for the lead session: DOCTOR-CAP-57's trace clause (a capability is also covered by the trace of
   a requirement line a cover names, and requirement lines are not judged alone) and DOCTOR-CAP-93's exception (the three
   codes chain-completeness no longer reports, and a mark split of `(unbuilt; Stories 83.2 to 83.8)`). The review gives
   both as additions, and no kept file of the builder gives either sentence pair word for word.


Stays open: ten deferral entries in this plan (four medium, six low); the four forward waits until the lead session's
reorder; the two capability texts of decision 6. **The operator's decision, open and not made here:** whether and how the
merge bar admits `chain-completeness-check`. The review found no honest exit 0 for it inside the branch: 429 capability
lines stay uncovered until the converted history is rewritten (ruling (an), Epic 84), a ratchet baseline of them conflicts
with ruling (an) and Epic 84's hard boundary, and ruling (au) makes only `ticket-trace` and `spec-lint` advisory at the
merge. The question was put to the operator on 2026-12-16; no file records an answer.

## Spec Change Log

- 2026-12-16: written at ready-for-dev by the build session.
- 2026-12-16: moved to in-progress by the build session; start ids measured on `1b99c78728`.
- 2026-12-16: built and moved to in-review by the build session; the bar measured on `beca8c2439`; four deferrals.
- 2026-12-12: `done`, closed by the lead session after one separate review that passed it (`review_loop_iteration` is
  1). The review's other deferrals are `deferred:` entries; the Result's last part holds the review, the lead
  session's decisions, the open merge-bar question of the operator and what stays open.

</intent-contract>
