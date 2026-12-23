---
title: '83.11: Ticket trace and spec lint are Doctor sources, advisory'
type: feature
ticket: 11
created: '2026-12-16'
status: done
story: 83-11-ticket-trace-and-spec-lint-are-doctor-sources-advisory
spec: spec-pyforge-doctor
difficulty: 'high'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
flag-exempt: detector-or-gate   # a check that judges; a gated gate is a silent green (the Story's Flag line)
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/ticket-trace-baseline.json", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/models.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__main__.py", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/report-schema.json", "src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py", "src/shared/packages/pyforge-doctor/tests/unit/test_live_sources_ticket_trace.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_spec_lint.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_store.py", "src/shared/packages/pyforge-doctor/tests/unit/test_models.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_registry.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_dispatch.py", "src/shared/packages/pyforge-doctor/tests/meta/test_source_independence.py", ".agents/skills/pyforge-doctor/0.1.8/pyforge-doctor/SKILL.md", ".agents/skills/pyforge-doctor/0.1.8/pyforge-doctor/metadata.json", ".agents/skills/pyforge-doctor/0.1.8/pyforge-doctor/provenance-map.json", ".agents/skills/pyforge-doctor/skill-brief.yaml", "scripts/fleet_picture.py", "tests/scripts/test_fleet_picture_ticket_trace.py", "tests/scripts/scripts-lib-test.txt", "scripts/v6_planning_path_baseline.toml", "pixi.toml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/archive-v6/epics.md
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/deck_currency.py
  - src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py
  - _bmad/method/scripts/tickets.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/bmad_spec_lint/spec_lint.py
warnings:
  - >-
    Built on lane `v7-w2-doctor-h` from `c52271d62d` (doctor 83.8, under review), beside lane `v7-w2-doctor-i`
    (doctor 83.13 and 83.14). The shared doctor files this Story touches (`models.py`, `sources/__init__.py`,
    `sources/__main__.py`, `report-schema.json`, `sources/store.py` and the tests that list sources) gain lines for the
    two new sources only.
  - >-
    The baseline was stamped on this lane's tree (`0dfdd0234d`, the wave tip plus doctor 83.8). Every Story that lands
    beside it can open or close a gap, so the baseline is stamped again on the wave branch at landing; the stamping
    command is in the Result.
deferred:
  - summary: >-
      The joined reading sees only the covers the script reports as dangling: an entry's cover in an epic that declares
      no id is never checked by the script, so a cover of another initiative's id there is neither a cover there nor
      dangling
    evidence: >-
      `_bmad/method/scripts/tickets.py:2331` checks an entry's covers only `if declared_set:` (its epic declares an id);
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py` joins the dangling covers the
      reports carry and reads no cover the reports leave out (Doctor keeps no coverage rule of its own)
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:233
    severity: low
  - summary: >-
      ticket-trace-undeclared compares two readers of one grammar: the store adapter reads requirement lines by the id
      grammar of tickets.py, so an id form the script cannot parse (the rehearsal's colon forms) reads zero on both
      sides and raises nothing; only a repeated id or a divergence of the two readers raises it
    evidence: >-
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/store.py` `_DECLARED_ID` follows `tickets.py`'s
      `DECLARED_ID_RE` (doctor Story 83.3); on the tree at `0dfdd0234d` every initiative's declared count equals its
      requirement lines (no undeclared finding)
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:399
    severity: low
  - summary: >-
      A mutant that turns the undeclared test into `declared < lines` survives, since the tests plant only a report that
      declares fewer ids than the ticket holds
    evidence: >-
      2026-12-12, the separate review of Story 83.11 (28 mutants, 26 killed). `ticket_trace.py` line 399 compares
      `trace.declared != trace.requirement_lines`; no test plants a report that declares more ids than the ticket holds.
      The lead session gives it to Story 83.12 as fix-now work.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:399
    severity: low
  - summary: >-
      The non-zero exit of the script is pinned by no test that gives a valid JSON report with an exit of 1
    evidence: >-
      2026-12-12, the separate review of Story 83.11. `ticket_trace.py` line 277 and `spec_lint.py` line 107 test
      `returncode != 0`; the unavailable tests plant an exit of 1 with output that is no JSON, so a mutant that drops the
      exit test survives. The lead session gives it to Story 83.12 as fix-now work.
    location: src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py:277
    severity: low
  - summary: >-
      No test pins that neither source is in `detectors-ci`, in `doctor check`'s default set or in `monitor --fleet`'s axes
    evidence: >-
      2026-12-12, the separate review of Story 83.11. The review found the two sources in none of them
      (`scripts/detectors.py` `_DOCTOR_SOURCE_TASKS` holds neither, and no workflow runs them), but nothing holds that
      absence. The lead session gives it to Story 83.12, whose contract meta-tests can hold it, as fix-now work.
    location: scripts/detectors.py:271
    severity: low
---

<intent-contract>

## Intent

**Problem:** v7 ships a coverage trace (`tickets.py trace`) and a specification linter (`spec_lint.py`); nothing in
Doctor relays either, so no count exists for the rewrite Stories of Epic 84 to start from, and the three tree flags of
`tickets.py status` (`unpinned_after`, `undeclared_after`, `order_conflict`) that doctor 83.2 left unread have no
reader.

**Approach:** two new Doctor sources, advisory. `ticket-trace` runs Doctor's checkout copy of the ticket tree's script
(`trace` and `status`, one initiative at a time, four runs at once) through `cli_bridge.run_argv` (AD-5), reads the
nine reports together, and compares every gap with a tracked baseline. `spec-lint` runs Doctor's checkout copy of the
linter through `cli_bridge.run_argv` over the ticket files the store adapter lists for each initiative. Neither joins a
gate.

### Readings this Story makes

- **The script Doctor runs** is its own checkout's copy, never the judged tree's (Charter §5, the trust model of
  `deck-currency`); the store adapter finds it from the core resolver (`planning_store.tickets_script`), and the linter
  beside it.
- **Classes.** One WARN `ticket-trace-<class>` per initiative and class that is not empty, over every list the two
  reports carry: the initiative's and each epic's `uncovered_ids` (`uncovered`, `epic-uncovered`), `dangling_covers`,
  `covers_drift`, `dangling_invariants`, `unmapped_okrs`, `missing_context`, each plan's `missing_ids` and
  `missing_context` (a plan the script marks `legacy_done` is clean by the script's own rule), and the three tree flags
  of `status`. The three flags are 83.2's deferral (`deps.py`), given to this Story by the lead.
- **The joined reading.** A cover the script reports as dangling is a cover of the id where any initiative declares
  it (at the initiative or at an epic), and is dropped from the uncovered ids there; it stays `dangling` only when no
  initiative declares it.
- **`ticket-trace-undeclared`** compares the number of ids the report declares with the number of requirement lines
  the store adapter reads from the initiative ticket.
- **A gap** is `<class> <where> <id>` as the baseline keeps it: the bare id for the initiative's uncovered ids,
  `<epic folder> <id>` for an epic's, `<ref> <id>` for a dangling cover or a plan's missing id, `<ref> <names>` for an
  undeclared wait, `<epic> <after>` for an unpinned wait or an order conflict.
- **The linter's files** are the initiative ticket, each epic's ticket and each leaf ticket core's reader joins
  (`store.lint_tickets`); no plan, nothing under `archive-v6/`, no ledger, no research, no companion folder, no memlog.
  A ticket is known by core's join, not by its name: a story titled "... no plan" has a file name ending in `-plan.md`.
- **fleet-picture** folds ticket-trace's WARNs into one ATTENTION line (the Surface's "probe line only"), since the
  source raises a WARN per initiative and class (41 on the tree). spec-lint has no probe (DOCTOR-CAP-106 names none).

## Boundaries & Constraints

**Always:** reach the store through `sources/store.py`; launch a child process only through `cli_bridge`; show each new
test red first; read every verdict from its exit code.

**Never:** edit a `SPEC.md`, a memlog, a ledger, a `tickets.toml`, the contract or a Dream; edit any file under
`_bmad-output/` but this plan; add either source to `detectors-ci`, a blocking step, `doctor check`'s default set or
`monitor --fleet`'s axes; decide the operator's open question on `chain-completeness`; reach the network.

## Acceptance Criteria

The Story's Given / When / Then / And, as `archive-v6/epics.md` § Story 83.11 holds them.

## Binding

- Capability: spec-pyforge-doctor DOCTOR-CAP-105 and DOCTOR-CAP-106 (each minted 2026-12-06 and amended 2026-12-07);
  AD-2, AD-5, AD-12 and AD-15 hold; no AD moves.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)', as the converted tree's build rules read it.

## Verification

**Commands:** `pixi run --frozen -e pyforge-doctor pytest
src/shared/packages/pyforge-doctor/tests/unit/test_sources_ticket_trace.py
src/shared/packages/pyforge-doctor/tests/unit/test_sources_spec_lint.py -q`; doctor's two halves, `tests/scripts` and
`scripts-lib-test` compared by failing test id with the start commit (`c52271d62d`); `lint-types`; the planning-store
guard; the two cross-station ratchets; the citation guard, the v6 planning path guard and the fold repair.

## Result

Built, in review. Commits on `v7-w2-doctor-h` from `c52271d62d`: `0dfdd0234d` (the store adapter hands
`lint_tickets`, `checkout_tickets_script` and `checkout_spec_lint_script`, with their tests), `3a68528aed` (the two
sources, their registration, dispatch rows, schema values, listing tests, their own tests and the stamped baseline),
`73620fee94` (the compiled doctor skill re-anchored in place at 0.1.8), `2729be2fe8` (the two pixi tasks),
`e1f6655413` (the fleet-picture ATTENTION line and its test), `11dc50dfe1` and `aa2fd0046e` (the v6 planning path
guard).

**Each Then, its test** (`tests/unit/test_sources_ticket_trace.py`, `tests/unit/test_sources_spec_lint.py`; live =
marked `live_tree`, running Doctor's checkout copy of the script over a kit-built store):

- a clean tree is one OK row for each initiative from each source: `test_a_clean_tree_is_one_ok_row_for_each_initiative`
  (live), `test_a_fixture_with_no_finding_is_one_ok_row_for_each_initiative` (live);
- one uncovered requirement and one plan that covers none are two WARNs and one `ticket-trace-new-gap` naming both,
  and with both in the baseline no new gap and still the two WARNs:
  `test_one_uncovered_requirement_and_one_plan_that_covers_none_are_two_warns_and_one_new_gap` (live);
- three requirement lines and a report that declares none are `ticket-trace-undeclared` with no OK row:
  `test_a_report_that_declares_none_of_three_requirement_lines_is_undeclared_with_no_ok_row`;
- a cover of an id the other initiative declares is a cover there, and one neither declares is `dangling`:
  `test_a_cover_of_an_id_another_initiative_declares_is_a_cover_there_and_one_neither_declares_is_dangling` (live);
- one vague qualifier on the initiative ticket is one lint WARN naming the initiative:
  `test_one_vague_qualifier_on_the_initiative_ticket_is_one_warn_naming_the_initiative` (live);
- the argv names every ticket file, a `done` story's among them, and no archive, ledger, research or companion file:
  `test_the_argv_names_every_ticket_file_and_no_archive_ledger_research_or_companion`;
- the same line in a `done` story's ticket is skipped by the linter and listed under `files_skipped`:
  `test_the_same_line_in_a_done_storys_ticket_is_skipped_by_the_linter_not_reported` (live);
- exit 1 or output that is not JSON is the `-unavailable` WARN with no OK row:
  `test_a_run_that_gives_no_report_is_unavailable_with_no_ok_row` in each file;
- `python -m pyforge.doctor.sources ticket-trace --json` and `spec-lint --json` exit 0 on a fixture with findings:
  `test_the_dispatcher_exits_0_on_a_fixture_with_gaps` and `test_the_dispatcher_exits_0_on_a_fixture_with_a_finding`
  (live, a real child process);
- a baseline row whose gap has closed fails the baseline's own test:
  `tests/unit/test_live_sources_ticket_trace.py::test_every_baseline_row_is_still_a_gap_on_the_tree` (red on a planted
  closed row), and `test_a_baseline_row_whose_gap_has_closed_is_named_for_removal`.

Red first: every new test failed at collection on the untouched source (the modules absent, `red-sources.log`); the
undeclared and the joined tests failed again with each rule removed (`red-rules.log`); the baseline's own test failed on
a planted closed row (`red-baseline.log`); the store tests failed on the adapter as it stood (`red-store.log`); the
fleet-picture test failed before the probe existed (`red-fleet.log`). Logs in
`/home/rxm7706/.cache/pyforge-wave2-work/lane-doctor-h/b2/`.

**The counts the rewrite Stories start from** (the tree at `0dfdd0234d`; each class as `joined/script's own`; the
joined reading moved nothing, since no report carries a dangling cover; no initiative is `undeclared`; the baseline
holds every gap, 1,825 rows, none new):

| Initiative | Gaps | uncovered | epic-uncovered | plan-missing-id | undeclared-after | order-conflict |
|---|---|---|---|---|---|---|
| pyforge-atlas | 159 | 95/95 | 3/3 | 2/2 | 48/48 | 11/11 |
| pyforge-doctor | 170 | 78/78 | 30/30 | 17/17 | 43/43 | 2/2 |
| pyforge-herald | 136 | 89/89 | 5/5 | 5/5 | 34/34 | 3/3 |
| pyforge-marshal | 613 | 463/463 | 6/6 | 6/6 | 126/126 | 12/12 |
| pyforge-mason | 143 | 23/23 | 51/51 | 54/54 | 13/13 | 2/2 |
| pyforge-scribe | 78 | 26/26 | 6/6 | 16/16 | 28/28 | 2/2 |
| pyforge-steward | 399 | 113/113 | 20/20 | 69/69 | 184/184 | 13/13 |
| pyforge-warden | 97 | 27/27 | 2/2 | 54/54 | 11/11 | 3/3 |
| guild | 30 | 30/30 | 0 | 0 | 0 | 0 |

No other class is non-empty. The linter's findings (2,973; every one on an initiative or an epic ticket; every story
ticket it reads is clean or skipped as `done`):

| Initiative | Total | ears-missing-pattern | ste-sentence-length | ste-vague-qualifier | Initiative ticket | Epic tickets |
|---|---|---|---|---|---|---|
| pyforge-atlas | 237 | 160 | 73 | 4 | 228 | 9 in 4 |
| pyforge-doctor | 285 | 177 | 107 | 1 | 255 | 30 in 2 |
| pyforge-herald | 207 | 139 | 68 | 0 | 199 | 8 in 2 |
| pyforge-marshal | 1,069 | 730 | 336 | 3 | 941 | 128 in 6 |
| pyforge-mason | 160 | 114 | 44 | 2 | 154 | 6 in 3 |
| pyforge-scribe | 115 | 77 | 38 | 0 | 102 | 13 in 3 |
| pyforge-steward | 708 | 446 | 261 | 1 | 623 | 85 in 8 |
| pyforge-warden | 132 | 80 | 52 | 0 | 131 | 1 in 1 |
| guild | 60 | 30 | 30 | 0 | 60 | 0 |

Run times on the tree: `ticket-trace` 24 s (18 runs, four at once), `spec-lint` 7 s; the fleet-picture line adds the
24 s to each fleet-picture run.

**Stamping the baseline again** (the warning above): from the repository root with Doctor's environment,
`python /home/rxm7706/.cache/pyforge-wave2-work/lane-doctor-h/b2/stamp.py . src/shared/packages/pyforge-doctor/src/pyforge/doctor/data/ticket-trace-baseline.json`
(it writes `ticket_trace.gaps(<root>)`, sorted, with the stamping commit).

**The bar:** on the final code commit `aa2fd0046e`, each environment's binaries run directly (pixi waited on a shared repodata lock): doctor's package half 3166 passed (start 3127); doctor's live half and the speed-budget test, with `tests/scripts` and `scripts-lib-test`, fail on the same ids as at the start commit `c52271d62d`: doctor 93 = 93, `tests/scripts` 3 = 3, `scripts-lib-test` 13 = 13; none new, none repaired (this Story is named to repair none). `tests/scripts` skips one test more, `test_no_runtime_library_is_importable_in_pyforge_ci`, which skips outside a `pixi run` of `pyforge-ci` (the direct binary), and the new fleet-picture module, which skips there by design and runs in `scripts-lib-test`. `lint-types`' five legs exit 0; the planning-store guard 15 passed; core's exclusion ratchet 18 passed; steward's trigger-map ratchet fails the same 7 tests as at the start, its root-handoff list one item longer: `tests/unit/test_live_sources_ticket_trace.py` hands the repository root to `ticket_trace.gaps` (for the lead's `ROOT_HANDOFF_INPUTS`). The citation guard and the v6 planning path guard exit 0; the fold repair changes nothing. Logs `final-*` in the scratch folder above.

### Reviews and `done`, 2026-12-12 (the lead session)

One separate review, in a session apart from the build (reviewer `a367d0ae9a16f6cf3`, lane `v7-w2-doctor-h`,
`c52271d62d..7faeb9f955`), passed the Story with three low deferrals and no send-back, so `review_loop_iteration` is 1.

Measures, as the reviewer took them. No gate: neither source is in `detectors.py`, any workflow, `doctor check` or `monitor
--fleet`; both exit 0 on the real tree, on a planted gap and with no store. The scripts run from Doctor's checkout through
`store.checkout_tickets_script` and core's `planning_store.tickets_script`, with `--project-root` passed to `tickets.py` only;
no second resolver (15 passed). On the real tree `ticket-trace` finds 1,825 gaps (the six classes 1,290, `undeclared_after` 487
and `order_conflict` 48) and none new; `spec-lint` finds 2,973 (1,953 `ears-missing-pattern`, 1,009 `ste-sentence-length`, 11
`ste-vague-qualifier`). The skill anchors land. Of 28 mutants 26 were killed. Suites: doctor package and meta 3,166; the live
half 92 and the speed budget equal the builder's 93, with no new id; the ratchets are the same.

Decisions of the lead session, made under the operator's standing word of 2026-12-11, 'Pre-approve, keep final gate
(Recommended)' (they are not the operator's words), with the builder's three questions answered on 2026-12-16:
1. The baseline is not re-stamped on the wave: at landing the baseline's own test passed, and a re-stamp would only have added
   gaps that are new since the cutover.
2. The fleet-picture ATTENTION line is kept: `fleet-picture` carries one ticket-trace line, which adds about 24 s to a run.
3. The three status flags (`unpinned_after`, `undeclared_after`, `order_conflict`) stay as classes of the source, and
   DOCTOR-CAP-105's sentence on what the source relays is amended to say so: the decision line of this close on the doctor memlog
   quotes the current and the proposed sentence, and the ticket takes the proposed one. The ledger notes of DOCTOR-CAP-105 and
   DOCTOR-CAP-106 say built.
4. The Story's contract rows, the compiled skill's text, the pages and the `deps.py` sentence (the builder's texts 1 to 7 and 9)
   are Story 83.12's, which is building; none is applied here. The review's three deferrals are Story 83.12's as fix-now work.

Landed on the wave's branch by cherry-pick: lane `v7-w2-doctor-h`, 10 picks, `0baf8eea31` (the plan, ready for dev) to
`014954fc52` (the plan in review).

Stays open: five deferral entries (all low), all of which Story 83.12 carries or can carry; the root handoff of
`tests/unit/test_live_sources_ticket_trace.py`, which the review found missing from the steward trigger map's list of root
handoffs (the lead session's integration change; the ratchet's problems rise from 26 to 27 without it); the `contract.md` rows
and the skill and page texts that Story 83.12 writes. No operator-run proof is owed.

## Spec Change Log

- 2026-12-16: written at ready-for-dev by the build session.
- 2026-12-16: in-progress.
- 2026-12-16: moved to in-review by the build session; two findings recorded under `deferred:`.
- 2026-12-12: `done`, closed by the lead session after one separate review that passed it (`review_loop_iteration` is 1).
  Three entries are added from the review, DOCTOR-CAP-105's sentence is amended by the decision line of this close, and the
  Result's last part holds the review, the lead session's decisions and what stays open.

</intent-contract>

## Covers (v7 ids)

Added 2026-12-19 by doctor Story 84.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `DOCTOR-REQ-38` (FR-38) and `DOCTOR-REQ-39` (FR-39). Restored `DOCTOR-REQ-38` on `archive-v6/epics.md` line 5021: Story 83.11's `FR/AD` line names `FR-38`; `DOCTOR-REQ-39` on `archive-v6/epics.md` line 5021: Story 83.11's `FR/AD` line names `FR-39`.
