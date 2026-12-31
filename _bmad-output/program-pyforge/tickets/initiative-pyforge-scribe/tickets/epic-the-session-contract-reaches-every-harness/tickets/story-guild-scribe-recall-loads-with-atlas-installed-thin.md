---
id: 5
type: story
title: "Guild scribe recall loads with atlas installed thin"
parent: epic-the-session-contract-reaches-every-harness
covers: [SCRIBE-CAP-28, SCRIBE-REQ-17]
after: []
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.scribe.guild_recall
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "guild scribe recall fails when a thin-atlas hook cannot load"
  cleanup: 90 days after ON in every environment (Q4)
context: ["docs/dreams/pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-session-contract-reaches-every-harness/epic-the-session-contract-reaches-every-harness.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md"]
surface: ["src/shared/packages/pyforge-scribe/**", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/cap18.py", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/admission.py", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/hooks.py", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/observability.py", "src/shared/packages/pyforge-atlas/src/pyforge/atlas/validation.py", "src/shared/packages/pyforge-atlas/pyproject.toml", "src/shared/packages/pyforge-atlas/tests/**", "src/shared/packages/pyforge-core/src/pyforge/core/hooks.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# Guild scribe recall loads with atlas installed thin

## Description

`pixi run -e pyforge-guild scribe recall` exits 2. Atlas is on the guild as its front alone. Its CAP-18 plugins import Kedro, and the shared hook load fails the whole group. SCRIBE-REQ-17 already requires recall from the session default.

Risk is medium: every guild session that recalls loses the answer.

Steward Epic 240 (`epic-every-station-installs-as-its-front-alone`) waits on this Story because both touch `pyforge-scribe` and `pyforge-atlas`; `tickets.py after` cannot name a Story from another initiative, so that wait is recorded in Epic 240's Notes and in this Story's References.

## Requirements

- **SCRIBE-REQ-17 — guild recall:** WHEN `scribe recall` runs in `pyforge-guild`, `scribe recall` shall exit 0.
- **SCRIBE-REQ-17 — thin atlas:** WHEN atlas is installed as a thin front, guild `scribe recall` shall exit 0.
- **SCRIBE-REQ-17 — hook load:** IF guild `scribe recall` cannot load a declared hook, THEN `scribe recall` shall not exit 0.

## Invariants & Boundaries

- The guild lock shall hold no kedro.
- The guild lock shall hold no pandas.
- Must not change: the guild lock gaining kedro or pandas; Epic 240; Story 33.3's thin-front lock rule.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| SCRIBE-REQ-17 guild recall | `pixi run --frozen -e pyforge-guild scribe recall "atlas front" --mode memory` | exit 0 | live CLI |
| SCRIBE-REQ-17 thin atlas recall | the guild recall command above, run while atlas is the thin front of `pyforge-guild` | exit 0 | live CLI |
| SCRIBE-REQ-17 thin atlas presence | `pixi list --frozen -e pyforge-guild` | lists `pyforge-atlas` | lock list |
| guild lock no kedro | `pixi list --frozen -e pyforge-guild` | no package named `kedro` | lock list |
| guild lock no pandas | `pixi list --frozen -e pyforge-guild` | no package named `pandas` | lock list |
| SCRIBE-REQ-17 hook load | a declared `pyforge.core.hooks` entry whose import raises; then the guild recall command | exit code is not 0 | live CLI |

Verify:

- SCRIBE-REQ-17 guild recall: `pixi run --frozen -e pyforge-guild scribe recall "atlas front" --mode memory` exits 0.
- SCRIBE-REQ-17 thin atlas presence: `pixi list --frozen -e pyforge-guild` lists `pyforge-atlas`.
- guild lock no kedro: `pixi list --frozen -e pyforge-guild` lists no `kedro` package.
- guild lock no pandas: `pixi list --frozen -e pyforge-guild` lists no `pandas` package.
- SCRIBE-REQ-17 hook load: a declared `pyforge.core.hooks` entry whose import raises makes the guild recall command above exit non-zero.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-the-session-contract-reaches-every-harness/epic-the-session-contract-reaches-every-harness.md, section Requirements
- dream — docs/dreams/pyforge-scribe.md, section 2026-12-29 — Guild scribe recall loads with atlas installed thin
- capabilities — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, section SCRIBE-CAP-28
- contract — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/contract.md, section CLI verbs and flags
- cross-initiative handoff — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-every-station-installs-as-its-front-alone/epic-every-station-installs-as-its-front-alone.md, section Description (Epic 240 waits on this Story)

## Notes

- Paths kept for the builder: `src/shared/packages/pyforge-scribe/src/pyforge/scribe/graph_store_plugins.py`, `src/shared/packages/pyforge-atlas/src/pyforge/atlas/cap18.py`, `src/shared/packages/pyforge-core/src/pyforge/core/hooks.py`.
- Decision: 2026-12-29, operator: 'yes, finish planning'. Success stays exit 0. Epic 240 waits until this Story is done.
- Decision: 2026-12-29. Lock bans sit in Invariants. Verification names `pixi list --frozen -e pyforge-guild` and a declared hook whose import raises.
