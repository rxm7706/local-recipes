---
title: "oracle, pixi pages and CI config stop being one shared rewrite"
ticket: "2"
status: built
interactive: false
review: none
baseline_revision: "92b2ad0c35f0f098bf91ca657116754a725a4b79"
---

# Result

Story 243.2 derives the oracle map from steward test metadata, stores each capability contract in its own file, renders pixi-derived pages on demand, and splits the CI surface registry per workflow and the preflight budgets per station. Flag `pyforge.steward.derived_registries` is on. OFF keeps the oracle map, pixi pages and CI config as one shared file each. The assembled `oracle-map.md`, `contract.md`, `docs/governance/ci-surfaces.yaml` and `docs/governance/preflight-budgets.toml` stay tracked so existing readers keep working. `pixi.lock` and `environment.yaml` stay tracked.

Ruling: per-capability oracle files live under the initiative's `pyforge-steward/oracle-map/`, contracts under `pyforge-steward/contract/`, CI surfaces under `docs/governance/ci-surfaces/`, and budgets under `docs/governance/preflight-budgets/` — the story surface already covers those trees — cost if wrong: readers of a new path would need a later story.

Ruling: while the flag is on, doctor's `docs-currency` generated-page check skips `docs/how-to/pixi-tasks.md` and `docs/reference/environments.md`, so a pixi task edit need not rewrite those pages — cost if wrong: a stale pixi page would stay on the docs site until an on-demand render.

## Verification & AC Proof

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| STEWRD-CAP-220 oracle | `src/shared/packages/pyforge-steward/src/pyforge/steward/shared_registries.py` `derived_oracle_rows` | `src/shared/packages/pyforge-steward/tests/meta/test_shared_registries_live.py` | pass |
| STEWRD-CAP-220 contracts | `pyforge-steward/contract/*.md` | `src/shared/packages/pyforge-steward/tests/meta/test_shared_registries_live.py` | pass |
| STEWRD-CAP-220 pixi | `pixi_task_edit_paths`; doctor `docs_currency.py` skips on-demand pixi pages | `src/shared/packages/pyforge-steward/tests/unit/test_shared_registries.py` | pass |
| STEWRD-CAP-220 tracked | git tree | `src/shared/packages/pyforge-steward/tests/meta/test_shared_registries_live.py` | pass |
| STEWRD-CAP-220 ci | `docs/governance/ci-surfaces/*.yaml`, `docs/governance/preflight-budgets/*.toml` | `src/shared/packages/pyforge-steward/tests/unit/test_shared_registries.py` | pass |
| STEWRD-CAP-220 live | live-tree readers of the split records | `src/shared/packages/pyforge-steward/tests/meta/test_shared_registries_live.py` | pass |
| STEWRD-CAP-220 flag states | `src/shared/packages/pyforge-steward/tests/unit/test_derived_registries_flag.py` | flag ON and OFF | pass |
| Must not change tickets.py | unchanged | — | held |
| steward package suite | — | `pixi run -e pyforge-steward pyforge-steward-test` | exit 0 |
| steward live suite | — | `pixi run -e pyforge-steward pyforge-steward-live-test` | exit 0 |
| spec-surface-check | — | `pixi run -e pyforge-guild spec-surface-check` | exit 0 |

## Review

Independent review has not run. Status stays `built`.
