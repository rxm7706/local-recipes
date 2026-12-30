---
id: 3
type: story
title: "the instructions name the gate switches"
parent: epic-instructions-name-the-ci-merge-gate
covers: [SCRIBE-CAP-52]
after: [1]
refined: true
hitl: false
risk: medium
flag:
  key: pyforge.scribe.gate.instruction_parity
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "the instruction parity test runs"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-instructions-name-the-ci-merge-gate/epic-instructions-name-the-ci-merge-gate.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md"]
surface: ["AGENTS.md", ".agents/rules/invariants-card.md", ".cursor/rules/invariants-card.mdc", "docs/reference/agents-md-on-trigger.md", "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py", "src/shared/packages/pyforge-scribe/tests/**", "tests/scripts/**", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md"]
---

# the instructions name the gate switches

## Description

AGENTS.md and the invariants card say that each gate sits behind a binary on/off switch and that workflow triggers decide when work runs.

Stale instructions hide the gate switch from agents, so this is medium risk.

## Requirements

- **SCRIBE-CAP-52 — flags:** `AGENTS.md` shall say that each gate sits behind a binary on/off switch read from `main`.
- **SCRIBE-CAP-52 — triggers:** `AGENTS.md` shall say that GitHub workflow triggers decide when work runs.
- **SCRIBE-CAP-52 — card flags:** The invariants card shall state the same gate-switch rule as `AGENTS.md`.
- **SCRIBE-CAP-52 — markers:** `AGENTS.md` shall keep the `bmad:context` markers.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the merge-gate and preflight-switch wording, which Story 72.1 carries.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| SCRIBE-CAP-52 flags | AGENTS.md | the gate switches are described | parity test |
| SCRIBE-CAP-52 triggers | AGENTS.md | the workflow triggers are named | parity test |
| SCRIBE-CAP-52 card flags | the invariants card and its projection | both state the same gate-switch rule | parity test |
| SCRIBE-CAP-52 markers | AGENTS.md | both markers are present | parity test |
| SCRIBE-CAP-52 flag states | `pyforge.scribe.gate.instruction_parity` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-scribe/tests/unit/test_instruction_parity_flag.py` |

Verify:

- SCRIBE-CAP-52 flags: given AGENTS.md, the gate switches are described (parity test).
- SCRIBE-CAP-52 triggers: given AGENTS.md, the workflow triggers are named (parity test).
- SCRIBE-CAP-52 card flags: given the invariants card and its projection, both state the same gate-switch rule (parity test).
- SCRIBE-CAP-52 markers: given AGENTS.md, both markers are present (parity test).
- SCRIBE-CAP-52 flag states: `src/shared/packages/pyforge-scribe/tests/unit/test_instruction_parity_flag.py` runs `pyforge.scribe.gate.instruction_parity` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-instructions-name-the-ci-merge-gate/epic-instructions-name-the-ci-merge-gate.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-52
- dream — docs/dreams/pyforge-scribe.md, 2026-12-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)

## Notes

- Only the affected rules change. The bmad:context block is refreshed through bmad-project-context, and the markers stay.
- This Story follows 72.1, because the gate-switch sentences amend the same instruction files.
- Decision: 2026-12-30, operator: 'approved'. The wording of this Story is approved, and the Story is refined.
- Decision: 2026-12-30 — this Story still follows 72.1 and still waits on doctor Story 96.4.
- needs: doctor:96.4
