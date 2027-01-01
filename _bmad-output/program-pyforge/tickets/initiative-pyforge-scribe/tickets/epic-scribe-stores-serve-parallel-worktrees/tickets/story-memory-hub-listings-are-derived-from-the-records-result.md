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
| skill Architecture / API / CLI | `SKILL.md:266`, `:280`; `full-api-reference.md:11-13`; `full-cli-contracts.md:42` | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_documented_hub_read.py` | red exit 1 (6 failed); green exit 0 after the send-back 2 text |
| documented boot | `AGENTS.md:74` names `scribe hub <name>`; `docs/reference/agents-md-on-trigger.md:266`; `GEMINI.md:17` | same test file, `test_agents_md_boot_names_the_public_hub_read`, `test_agents_md_on_trigger_names_the_public_hub_read`, `test_gemini_boot_names_the_public_hub_read` | red exit 1; green exit 0 |
| live retired-name reader | `src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py:124-137` judges derived hub-listing lines | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_team_memory_retired_names.py src/shared/packages/pyforge-scribe/tests/meta/test_documented_hub_read.py -q` | red exit 1; green exit 0 (72 passed) on send-back 1; send-back 2 live suite exit 0 |
| contract | `_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md:28` `scribe hub` | live `scribe --help` | lists `hub` |
| SKF block | `AGENTS.md:151` SKF block unchanged; `AGENTS.md:178` stays as written | `git diff ea947de13 -- AGENTS.md` | only line 74 moved |
| brief template listing read | `docs/reference/agent-brief-template.md:15-18` names `scribe hub orchestration`; the hub file keeps title and `Read when:`. The docs-site path is the same file (`docs-site/src/content/docs` -> `../../../docs`) | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_documented_hub_read.py::test_brief_template_does_not_tell_the_lead_to_read_the_hub_file_as_the_listing` | red exit 1; green exit 0 |
| on-trigger briefing line | `docs/reference/agents-md-on-trigger.md:153` names `scribe hub orchestration`; the hub file is identity | `pixi run --frozen -e pyforge-scribe python -m pytest src/shared/packages/pyforge-scribe/tests/meta/test_documented_hub_read.py::test_on_trigger_briefing_instruction_names_the_public_hub_read` | red exit 1; green exit 0 |
| steward brief-template meta-test | `src/shared/packages/pyforge-steward/tests/meta/test_agent_brief_template.py:245-248` still requires the hub-file citation | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_agent_brief_template.py -q` | exit 0 (104 passed) |
| station suites | scribe package and live-tree halves after send-back 3 | `pixi run --frozen -e pyforge-scribe pyforge-scribe-test` then `pyforge-scribe-live-test` | exit 0 (782 passed, 5 skipped), exit 0 (757 passed, 1 skipped) |
| steward trigger map | live tests; `scribe_live_paths` now lists `docs/reference/agent-brief-template.md` at `.github/workflows/pyforge-station-tests.yml:499` | `pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta/test_station_tests_trigger_map.py -q` | exit 0 (72 passed) |
| core flags | `src/shared/packages/pyforge-core/tests/unit/test_flags.py:230` | `pixi run --frozen -e pyforge-core python -m pytest src/shared/packages/pyforge-core/tests/unit/test_flags.py -q` | exit 0 |
| platform CI | `src/platform/tests/test_openfeature_file_flags.py:1331` | `pixi run --frozen -e pyforge-guild platform-ci-local -- --test` | exit 0 |
| detectors-ci | repo-scope detectors after commit `88a1fdd08` | `pixi run -e pyforge-guild detectors-ci` | exit 0 |
| spec-surface stamp | WHILE `pyforge.doctor.narrowed_docs_checks` is on | `pixi run --frozen -e pyforge-guild python scripts/spec_surface_check.py --write-baseline --spec scribe/pyforge-scribe` | exit 0; baseline untouched |

Ruling: existing records have no `hub:` field, so `record_hubs` maps them from the hub files that still list them; a new capture writes `hub:`. Cost if wrong: a record listed on two hub files stays doubly assigned until it gains `hub:`.

Ruling: the documented hub read is `scribe hub <name>`, named from `MEMORY.md`, `AGENTS.md`, the on-trigger page, `GEMINI.md`, the compiled skill contracts, the brief template and the on-trigger briefing line. Raw `hubs/<name>.md` still lacks a flag-on capture. Cost if wrong: a session that opens the hub file by path misses new records.

Ruling: `MEMORY.md:26` keeps the hub-index link as hub identity; the surrounding instruction at `MEMORY.md:3-4` names `scribe hub`. The brief template keeps `.agents/memory/hubs/orchestration.md` as identity and source citation because the same instruction names `scribe hub orchestration`. Cost if wrong: a reader treats the markdown link as the listing path.

Ruling: `AGENTS.md:178` stays in the SKF block as the send-back held it. Cost if wrong: a session that reads only the SKF gotcha still sees the old capture hub-append wording.
