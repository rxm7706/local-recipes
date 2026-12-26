---
title: "141.2: the cursor mdc pilot retires with its build skills"
type: chore
ticket: 2
created: '2026-12-23'
status: done
story: 141-2-the-cursor-mdc-pilot-retires-with-its-build-skills
spec: spec-pyforge-marshal
difficulty: low
covers: [MARSHL-CAP-47]
surface: ["scripts/bmad_cursor_mdc_check.py", "tests/scripts/test_bmad_cursor_mdc_check.py", "tests/scripts/test_detectors_task_match.py", "pixi.toml", "docs/reference/detectors.md", "docs/how-to/pixi-tasks.md", "docs/dreams/pyforge-marshal.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 141.2 plan

## Intent

`MARSHL-CAP-47`'s `.cursor/rules/*.mdc` pilot had only `bmad-agent-dev` and `bmad-agent-dev` as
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
| MARSHL-CAP-47 — pilot files | `scripts/bmad_cursor_mdc_check.py`, `tests/scripts/test_bmad_cursor_mdc_check.py` and the two `.cursor/rules/*.mdc` files are absent; `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:11` `surface:` names none of the four | `ls`; `grep -c bmad-cursor-mdc pixi.toml`; `python -m pyforge.doctor.sources spec-surface` | no such file; 0; no `stale-surface` line for the four |
| MARSHL-CAP-47 — retire marker | `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md:352` ends `(retired 2026-12-23)`; `docs/foundry/capability-id-map.yaml:5276` carries the marker the ledger check reads | steward `tests/meta/test_capability_ledger_live.py` in `pyforge-steward-live-test` | pass (it failed `retire-without-marker` on the first head of this branch) |
| registry | `docs/reference/detectors.md`, `docs/how-to/pixi-tasks.md`, `tests/scripts/test_detectors_task_match.py` name no `bmad_cursor_mdc_check` | `scripts-lib-test`; `docs-currency` | exit 0; exit 0 |
| Dream | `docs/dreams/pyforge-marshal.md`, the entry of 2026-12-23 | `dream-chain` | ok |
| suites and detectors | both marshal halves | `pyforge-marshal-test`; `pyforge-marshal-live-test`; `pixi run --frozen -e pyforge-guild detectors-ci` | exit 0; exit 0; exit 0 |
| full gate, before the review | head `20ea8a73`, clean tree | `PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight -- --jobs 4` | exit 0, 53 of 53 lanes; the run on the final head is recorded on the pull request |

The decision line of 2026-12-23 on the memlog names the pilot's Spec as `ln-interactive-routing` by a slip of the first session; it is `spec-bmad-cursor-interactive-routing` (`docs/foundry/capability-id-map.yaml`, the `provenance` of MARSHL-CAP-47). The stamp's reconcile line of this date says so.

## Review

Reviewed on 2026-12-23 by independent sessions with no shared context, in two passes (pull request 12). Marked `done` through `tickets.py mark` on 2026-12-23, after the landing (merge `506a2822a9`).
