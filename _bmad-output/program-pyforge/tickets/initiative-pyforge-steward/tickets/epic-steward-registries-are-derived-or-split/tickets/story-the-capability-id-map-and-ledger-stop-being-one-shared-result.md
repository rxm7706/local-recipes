---
title: "the capability id map and ledger stop being one shared rewrite"
ticket: "1"
status: built
interactive: false
review: none
baseline_revision: "aefb32e756acb4d51bf758e451b6fe3a418d37d8"
---

# Result

Story 243.1 derives the capability id map from the initiative tickets and stores each ledger decision in its own file. Flag `pyforge.steward.derived_registries` is on. OFF keeps the shared files. The assembled `docs/foundry/capability-id-map.yaml` and `docs/foundry/capability-ledger.yaml` stay tracked so existing readers keep working.

Ruling: per-capability files live under `docs/foundry/capability-id-map/` and `docs/foundry/capability-ledger/` - the story surface already covers `docs/foundry/**` - cost if wrong: readers of a new path would need a later story.

Ruling: `--append` writes the minted capability's ledger file and refreshes the assembled ledger; `--append-row` and `--ship` write the per-capability map file and refresh the assembled map; `--regenerate` (landing) writes derived fields and refreshes both assembled files - cost if wrong: Doctor and other readers of the assembled files would miss a mint or a ship.

Herald 77.1 overlap: this change regenerated `docs/reference/roadmap.md` because marking 243.1 in-progress moved Epic 243 from Next to Now. Herald 77.1 is the Story that stops a status change from committing that generated page.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-220 map | `src/shared/packages/pyforge-steward/src/pyforge/steward/capability_registries.py:168` `derived_map_rows` | `src/shared/packages/pyforge-steward/tests/meta/test_derived_registries_live.py` | pass |
| STEWRD-CAP-220 finish | `scripts/bmad_v7_fold.py:1379` `--ship` writes the per-capability map file and refreshes the assembled map | `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries.py` | pass |
| STEWRD-CAP-220 ledger | `docs/foundry/capability-ledger/*.yaml` | `src/shared/packages/pyforge-steward/tests/meta/test_derived_registries_live.py` | pass |
| STEWRD-CAP-220 mint | `src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger.py:817` | `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries.py` | pass |
| STEWRD-CAP-220 header | per-capability ledger files | `src/shared/packages/pyforge-steward/tests/meta/test_derived_registries_live.py` | pass |
| STEWRD-CAP-220 landing | `src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger.py:764` | `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries.py` | pass |
| STEWRD-CAP-220 flag states | `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries_flag.py` | flag ON and OFF | pass |
| Must not change tickets.py | unchanged | — | held |
| steward package suite | — | `pixi run -e pyforge-steward pyforge-steward-test` | exit 0 |
| steward live suite | — | `pixi run -e pyforge-steward pyforge-steward-live-test` | exit 0 |
| detectors-ci | — | `pixi run -e pyforge-guild detectors-ci` | exit 0 |
| cutover plan --check | — | `pixi run -e pyforge-guild pyforge steward cutover plan --check` | exit 0 |

## Review

Independent review failed F1–F3 at `df3b78d4b`. This session keeps the assembled map and ledger current on mint, ship and landing, and reseeds the per-capability files so markers, handles and headings match the assembled registries.

Re-review failed F4 at `3b08b2d18`: `refresh_assembled_map` rewrote the assembled map with `yaml.safe_dump`, dropping the comment header and quoted ids that `rewrite_markers` reads. The refresh now keeps the fold map format.

