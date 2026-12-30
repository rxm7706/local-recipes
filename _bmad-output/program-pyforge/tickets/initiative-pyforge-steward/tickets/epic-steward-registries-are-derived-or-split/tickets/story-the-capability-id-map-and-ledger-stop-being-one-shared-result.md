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

Ruling: `--append` writes only the minted capability's ledger file; `--regenerate` (landing) writes derived fields and refreshes the shared ledger - cost if wrong: a mint PR would still rewrite one shared ledger.

Herald 77.1 overlap: this change regenerated `docs/reference/roadmap.md` because marking 243.1 in-progress moved Epic 243 from Next to Now. Herald 77.1 is the Story that stops a status change from committing that generated page.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-220 map | `src/shared/packages/pyforge-steward/src/pyforge/steward/capability_registries.py:167` `derived_map_rows` | `src/shared/packages/pyforge-steward/tests/meta/test_derived_registries_live.py` | pass |
| STEWRD-CAP-220 finish | `scripts/bmad_v7_fold.py:1378` `--ship` writes the per-capability map file | `src/shared/packages/pyforge-steward/tests/meta/test_derived_registries_live.py` | pass |
| STEWRD-CAP-220 ledger | `docs/foundry/capability-ledger/*.yaml` | `src/shared/packages/pyforge-steward/tests/meta/test_derived_registries_live.py` | pass |
| STEWRD-CAP-220 mint | `src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger.py:814` | `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries.py` | pass; mutation of the mint path made the test fail |
| STEWRD-CAP-220 header | per-capability ledger files | `src/shared/packages/pyforge-steward/tests/meta/test_derived_registries_live.py` | pass |
| STEWRD-CAP-220 landing | `src/shared/packages/pyforge-steward/src/pyforge/steward/cutover_ledger.py:764` | `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries.py` | pass |
| STEWRD-CAP-220 flag states | `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries_flag.py` | flag ON and OFF | pass |
| Must not change tickets.py | unchanged | — | held |
| steward package suite | — | `pixi run -e pyforge-steward pyforge-steward-test` | exit 0 |
| steward live suite | — | `pixi run -e pyforge-steward pyforge-steward-live-test` | exit 0 |
| detectors-ci | — | `pixi run -e pyforge-guild detectors-ci` | exit 0 |
| cutover plan --check | — | `pixi run -e pyforge-guild pyforge steward cutover plan --check` | exit 0 |

## Review

Review was not run in this session. The parent asked for the build and the cheap checks only.

