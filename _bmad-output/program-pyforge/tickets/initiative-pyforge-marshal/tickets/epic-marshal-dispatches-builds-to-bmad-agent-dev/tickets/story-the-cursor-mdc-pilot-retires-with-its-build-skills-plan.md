---
title: "141.2: the cursor mdc pilot retires with its build skills"
type: chore
ticket: 2
created: '2026-12-23'
status: in-review
story: 141-2-the-cursor-mdc-pilot-retires-with-its-build-skills
spec: spec-pyforge-marshal
difficulty: low
covers: [MARSHL-CAP-47]
surface: ["scripts/bmad_cursor_mdc_check.py", "tests/scripts/test_bmad_cursor_mdc_check.py", "tests/scripts/test_detectors_task_match.py", "pixi.toml", "docs/reference/detectors.md", "docs/how-to/pixi-tasks.md", "docs/dreams/pyforge-marshal.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 141.2 plan

## Intent

`MARSHL-CAP-47`'s `.cursor/rules/*.mdc` pilot had only `bmad-build` and `bmad-build-auto` as
subjects. They left the estate in steward Story 170.5, so the pilot retires with them.

## Tasks

1. Remove `scripts/bmad_cursor_mdc_check.py` and `tests/scripts/test_bmad_cursor_mdc_check.py`.
2. Remove the `bmad-cursor-mdc-check` and `bmad-cursor-mdc-generate` pixi tasks.
3. Drop the detector's row from `docs/reference/detectors.md` and its entry from
   `tests/scripts/test_detectors_task_match.py`.
4. Gloss the marshal Dream and `docs/how-to/pixi-tasks.md` so no live surface names the pilot as current.
5. Mark `MARSHL-CAP-47` retired in the initiative ticket and the capability ledger.

## Verification

- `scripts/bmad_cursor_mdc_check.py` and its test are gone; no `bmad-cursor-mdc-*` pixi task remains.
- `pixi run -e pyforge-guild detectors-ci` exits 0.
- `pixi run -e pyforge-marshal pyforge-marshal-test`
- `pixi run -e pyforge-marshal pyforge-marshal-live-test`

## Result

| ID | Implementation (file:line) | Executed Test / Command | Observed Result |
| --- | --- | --- | --- |
| MARSHL-CAP-47 — pilot files | `scripts/bmad_cursor_mdc_check.py`, `tests/scripts/test_bmad_cursor_mdc_check.py` and the two `.cursor/rules/*.mdc` files are absent | `ls`; `grep -c bmad-cursor-mdc pixi.toml` | no such file; 0 |
| MARSHL-CAP-47 — retire marker | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:352` ends `(retired 2026-12-23)`; `docs/foundry/capability-id-map.yaml:5276` carries the marker the ledger check reads | steward `tests/meta/test_capability_ledger_live.py` in `pyforge-steward-live-test` | pass (it failed `retire-without-marker` on the first head of this branch) |
| registry | `docs/reference/detectors.md`, `docs/how-to/pixi-tasks.md`, `tests/scripts/test_detectors_task_match.py` name no `bmad_cursor_mdc_check` | `scripts-lib-test`; `docs-currency` | exit 0; exit 0 |
| Dream | `docs/dreams/pyforge-marshal.md`, the entry of 2026-12-23 | `dream-chain` | ok |

## Review

Independent review is owed in another session. This build does not mark `done`.
