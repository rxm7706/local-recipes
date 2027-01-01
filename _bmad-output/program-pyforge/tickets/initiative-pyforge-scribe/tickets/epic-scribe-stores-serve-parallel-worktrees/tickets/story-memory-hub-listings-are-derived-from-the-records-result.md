---
title: "memory hub listings are derived from the records"
ticket: 1
status: built
interactive: false
review: none
baseline_revision: "f40164b45d1f29d245d720384b52928f874c2b27"
---

# 73.1 result

Independent review is a later session. Full `pr-preflight` was not run.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| SCRIBE-CAP-53 derive | `src/shared/packages/pyforge-scribe/src/pyforge/scribe/cli.py:1046` `scribe hub` prints `read_hub` (`capture.py:312`), which rebuilds `## Entries` from the records | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_hub_listings.py::test_the_documented_hub_read_lists_a_flag_on_capture` | red exit 1 (`No such command 'hub'`); green exit 0 |
| SCRIBE-CAP-53 documented read | `.agents/memory/MEMORY.md:3-4` names `scribe hub <name>`; live `scribe hub skills-tooling` lists the session-close slug | `pixi run --frozen -e pyforge-guild scribe hub skills-tooling` | exit 0; listing contains `a-pre-commit-ruff-fix-that-collapses-a-return-onto-one-line`; hub file grep exit 1 |
| SCRIBE-CAP-53 capture | `src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py:167` skips the hub append WHILE the flag is on; the record carries `hub:` at `models.py:83` | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_hub_listings.py::test_a_capture_writes_only_the_new_record` | red exit 2; green exit 0 |
| SCRIBE-CAP-53 flag | `src/shared/packages/pyforge-scribe/src/pyforge/scribe/gate_flags.py:24` `bmad_estate_hubs_derived`; OFF still calls `_append_hub_line` | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_hub_listings.py::test_flag_off_a_capture_still_edits_the_shared_hub_listing` | red exit 2; green exit 0 |
| flag states | `src/platform/config/flags.json:2103`; overlays `flag-overlays.json:141`, `:282`, `:423` | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_bmad_estate_flag.py` | exit 0; on and off |
| two-state test file | `src/shared/packages/pyforge-scribe/tests/unit/test_bmad_estate_flag.py` names `pyforge.scribe.gate.bmad_estate` with `flag_states` | same file | exit 0 |
| public capture text | `cli.py:168`, skill `SKILL.md:132`, package `README.md:50-53` no longer claim every capture appends a hub line | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_documented_hub_read.py` | red exit 1; green exit 0 |
| live retired-name reader | `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py:124-137` judges derived hub-listing lines | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py src/shared/packages/pyforge-scribe/tests/meta/test_documented_hub_read.py -q` | red exit 1; green exit 0 (72 passed) |
| contract | `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md:28` `scribe hub` | live `scribe --help` | lists `hub` |
| SKF block | `AGENTS.md` unchanged | `git diff -- AGENTS.md` | empty |
| station suites | scribe package and live-tree halves | `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` then `pyforge-scribe-live-test` | exit 0 (782 passed, 5 skipped), exit 0 (748 passed, 1 skipped) |
| steward trigger map | new live test no longer hands the repo root | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | red exit 1 (undeclared handoff); green exit 0 (72 passed) |
| core flags | `src/shared/packages/pyforge-core/tests/unit/test_flags.py:230` | `pixi run --frozen -e pyforge-core python -m pytest src/shared/packages/pyforge-core/tests/unit/test_flags.py -q` | exit 0 |
| platform CI | `src/platform/tests/test_openfeature_file_flags.py:1331` | `pixi run --frozen -e pyforge-guild platform-ci-local -- --test` | exit 0 |
| detectors-ci | repo-scope detectors after commit `320d41e9f` | `pixi run -e pyforge-guild detectors-ci` | exit 0 |
| spec-surface stamp | WHILE `pyforge.doctor.narrowed_docs_checks` is on | `pixi run --frozen -e pyforge-guild python scripts/spec_surface_check.py --write-baseline --spec scribe/pyforge-scribe` | exit 0; baseline untouched |

Ruling: existing records have no `hub:` field, so `record_hubs` maps them from the hub files that still list them; a new capture writes `hub:`. Cost if wrong: a record listed on two hub files stays doubly assigned until it gains `hub:`.

Ruling: the documented hub read is `scribe hub <name>`, named from `MEMORY.md`. Raw `hubs/<name>.md` still lacks a flag-on capture. Cost if wrong: a session that opens the hub file by path misses new records.

Ruling: `AGENTS.md:74` still says open a hub and was left unchanged because the send-back held `AGENTS.md` unchanged. Cost if wrong: a session that reads only `AGENTS.md` may open the hub file instead of running `scribe hub`.
