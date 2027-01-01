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
| SCRIBE-CAP-53 derive | `src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py:312` `read_hub` rebuilds `## Entries` from the records | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_hub_listings.py::test_a_hub_read_derives_its_listing_from_the_records` | red exit 2 (collection: `read_hub` missing); green exit 0 |
| SCRIBE-CAP-53 capture | `src/shared/packages/pyforge-scribe/src/pyforge/scribe/capture.py:167` skips the hub append WHILE the flag is on; the record carries `hub:` at `models.py:83` | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_hub_listings.py::test_a_capture_writes_only_the_new_record` | red exit 2; green exit 0 |
| SCRIBE-CAP-53 flag | `src/shared/packages/pyforge-scribe/src/pyforge/scribe/gate_flags.py:24` `bmad_estate_hubs_derived`; OFF still calls `_append_hub_line` | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_hub_listings.py::test_flag_off_a_capture_still_edits_the_shared_hub_listing` | red exit 2; green exit 0 |
| flag states | `src/platform/config/flags.json:2103`; overlays `flag-overlays.json:141`, `:282`, `:423` | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/unit/test_bmad_estate_flag.py` | exit 0; on and off |
| two-state test file | `src/shared/packages/pyforge-scribe/tests/unit/test_bmad_estate_flag.py` names `pyforge.scribe.gate.bmad_estate` with `flag_states` | same file | exit 0 |
| SKF block | `AGENTS.md` unchanged | `git diff -- AGENTS.md` | empty |
| station suites | scribe package and live-tree halves after the ruff reflow of `models.py` | `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` then `pyforge-scribe-live-test` | exit 0, exit 0 |
| steward trigger map | new test files | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | exit 0 |
| core flags | `src/shared/packages/pyforge-core/tests/unit/test_flags.py:230` | `pixi run --frozen -e pyforge-core python -m pytest src/shared/packages/pyforge-core/tests/unit/test_flags.py -q` | exit 0 |
| platform CI | `src/platform/tests/test_openfeature_file_flags.py:1331` | `pixi run --frozen -e pyforge-guild platform-ci-local -- --test` | exit 0 |
| detectors-ci | repo-scope detectors after commit `751c6cd58` | `pixi run --frozen -e pyforge-guild detectors-ci` | exit 0 |

Ruling: existing records have no `hub:` field, so `record_hubs` maps them from the hub files that still list them; a new capture writes `hub:`. Cost if wrong: a record listed on two hub files stays doubly assigned until it gains `hub:`.

Ruling: live retired-name checks still read hub files. Cost if wrong: Wave 5 instruction work must switch those readers to `read_hub`.

Follow-up: skill and how-to prose still say capture appends a hub line. Epic 73 remainder stays Wave 5.
