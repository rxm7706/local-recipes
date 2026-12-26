---
epic: epic-doctor-s-detectors-read-the-v7-ticket-tree
date: '2026-12-24'
verdict: accepted-with-open-items
criteria: declared
headless: true
---

# Retrospective: doctor Epic 83, Doctor's detectors read the v7 ticket tree

## Epic summary

- Tickets: seventeen Stories, 83.1 to 83.17, all `done` (`tickets.py status` on the epic folder: total 17, done 17). No `built` row and no pending ticket. Every plan reads `followup_review_recommended: false` and has a "Reviews and `done`" section.
- Criteria: declared, the epic file's `## Requirements` (35 lines) and `## Done when` (every Story done and 26 capabilities hold).
- Requirement copies: all 35 lines match the initiative ticket's lines, apart from the `(FR-n)` tag and the arrow.
- Deferrals: the plans hold 103 `deferred:` entries and the ledger holds a row naming its plan for each, plan by plan. Of the `DW-doctor-83-*` rows, 36 read `open`: 3 medium and 33 low.
- History: the repository was reset on 2026-12-20. The commit ids the review sections cite (`be706afec5`, `c28d62d156`, `6a8cf68320`, `3bc45ddada` were tried) are not objects of this repository, so no build diff was read.
- Sources checked: the epic file; the review sections of the seventeen plans and the `deferred:` lists; the capabilities companion, searched for retired forms; the initiative ticket; the deferred-work ledger; the doctor memlog by search; the retired-path guard's baseline; `scripts/detectors.py`; `scripts/flag_gate_check.py`. The plans' `## Result` sections were not read in full. No suite and no detector was run.

## Environment improvements

Ranked. Each is proposed; none is applied in this run.

1. **Automated check: an `(unbuilt; Story n)` tag that names a `done` Story fails.** `capabilities-pyforge-doctor.md:249` (DOCTOR-CAP-59) still reads `(unbuilt; Story 83.4)` and `:65` (DOCTOR-CAP-13) still reads `(unbuilt; Story 83.9)`, though both Stories are `done`. DOCTOR-CAP-13's text also says the module records are read under `_bmad/` and that an unreadable record is an unevaluable WARN; the built code reads them under `.agents/skills/` (`sources/bmad_method.py:181` to `:185`) and names an unreadable record as a divergence (the plan of Story 83.9, "Reviews and `done`"). The text and the code have disagreed since 2026-12-12 and nothing reported it.
2. **Brief: a proposed capability sentence is written into the plan, never only into a hand-back.** Three plans say the builder's amended sentence is in no note kept after the review, and leave the text to "the lead session": Story 83.4 (decision 5), Story 83.6 (the Contract paragraph) and Story 83.9 (the third decision). Item 1 is what that left behind.
3. **Brief: state the bar a Story closes under while its branch is red.** The epic's HARD boundaries say a Story is done when the doctor suites exit 0. Story 83.1 closed with the live half at exit 1 and 106 failing ids at both base and head, and later reviews of the wave compare failing-id sets the same way. The live half first reads 0 failed in the re-review of Story 83.12 (2026-12-17). Proposed: the brief names "no new failing id" as the bar where that is what is meant, with the base's list in a tracked file.
4. **Brief: a module that several parallel Stories extend has one owner lane, or its interface is fixed before the fan-out.** `sources/store.py` took semantic conflicts at landing twice: Story 83.2 against 83.5, and Story 83.7 against 83.2 and 83.5. Each needed a landing session.
5. **Reviewer guidance: a new test is shown to fail on the smallest wrong implementation, not only on the old code.** Stories 83.3 and 83.6 were sent back because a new test could not fail: one epic in a listing test (a listing of the first epic only passed), and a comment id the grammar refused anyway. Proposed: `.agents/memory/hubs/test-design.md` gains the rule that a listing fixture holds at least two items out of order, and a rejection fixture uses an input that only the rule under test rejects.

No line of `AGENTS.md` was found stale by this epic's work, and none is proposed for it.

## Optional code follow-ups

- The flag gate judges no story and reports `ok` on a store that lists none (`scripts/flag_gate_check.py:320` and `:1237`; `DW-doctor-83-6-5`, medium).
- The testing charter's surface still names `_bmad/scripts/bmad_tea_playwright.py` (`initiative-pyforge-marshal.md:13`; `DW-doctor-83-4-2`, medium).
- Steward's trigger map entry `BMAD_SUITE_PINS` omits `skills-lock.json` (`test_station_tests_trigger_map.py:1615`; `DW-doctor-83-9-3`, medium; the ledger says the workflow filter already lists the file).

## Verdict

`accepted-with-open-items`. All seventeen Stories are `done` and each had a review by a session apart from the build.

A closure check has to weigh:

- **Capability text against the code.** DOCTOR-CAP-13 (item 1) does not hold as its companion text is written, though its one-line requirement does. The same plans leave these to a later text pass: DOCTOR-CAP-59's key form (the text says `initiative-pyforge-<name>/<spec slug>`, the script keeps a shorter form), and success sentences of DOCTOR-CAP-9, -73, -75, -78 and -79 in the form of the earlier store; the companion still says "tracked ledger" or "sprint ledger" under -9, -78 and -79.
- **DOCTOR-CAP-106 and DOCTOR-REQ-39** say the gate runs upstream's `spec_lint.py`. Epic 87 (DOCTOR-CAP-114) made Doctor run the linter from its own package, and neither line was amended. The closer decides whether a byte-held copy of upstream's linter satisfies the line or the line is amended first.
- **DOCTOR-CAP-104.** The retired-path guard's baseline still holds two `sprint-status` rows (`scripts/bmad_drift_check.py`, `sources/factory.py`), by the operator's ruling (cu) recorded in Story 83.12's plan. They wait on marshal Story 139.24, which reads `planned`. The capability's one line says "naming a retired planning path in Doctor's code", which can be read the other way round; the id map's handle says it plainly (`docs/foundry/capability-id-map.yaml:4186`).
- **Three open medium rows** (Optional code follow-ups).
- **`Done when` is narrower than `covers`.** It does not name DOCTOR-CAP-15, -16, -23, -24, -25 or DOCTOR-REQ-35, -37, -38, -39, though each has a requirement line. The title names DOCTOR-CAP-57 as amended, and neither `covers` nor the requirements hold it. DOCTOR-REQ-35 traces to DOCTOR-CAP-102, which the epic does not cover.
- **The epic file has no `status` key.**
- **Whose decisions closed the Stories.** Each "Reviews and `done`" section says its decisions are the lead session's under the operator's standing word, not the operator's words. Closing accepts them.

One question Story 83.2 left open is answered: how the merge bar admits `chain-completeness-check`. The operator ruled "Advisory until Epic 84" (ruling (ci), `docs/dreams/pyforge-steward.md`), and the advisory list is now empty (`scripts/detectors.py:411`). The one scoped spec-surface stamp that Story 83.4 left to the lead session is recorded on the doctor memlog (line 1428).

## Assumptions

- The scope is the epic alone.
- The test counts and mutant results in the plans are the reviewers' and were not re-measured.
- Ledger statuses were taken as written; of the open rows, only the three medium ones were checked against the tree.
- The EGM drift stage of the skill applies to `pyforge-marshal` only and was skipped.
