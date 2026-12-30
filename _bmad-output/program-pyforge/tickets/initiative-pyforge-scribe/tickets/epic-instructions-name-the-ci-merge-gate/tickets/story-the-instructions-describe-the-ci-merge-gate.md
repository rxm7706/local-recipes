---
id: 1
type: story
title: "the instructions describe the CI merge gate"
parent: epic-instructions-name-the-ci-merge-gate
covers: [SCRIBE-CAP-52]
after: []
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
surface: ["AGENTS.md", ".agents/rules/invariants-card.md", ".cursor/rules/invariants-card.mdc", "docs/reference/agents-md-on-trigger.md", "docs/how-to/run-and-read-pr-preflight.md", "docs/how-to/work-from-a-fresh-clone.md", "docs/how-to/run-a-deferral-burn-down.md", "docs/reference/station-cheat-sheet.md", "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py", "tests/scripts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "src/shared/packages/pyforge-scribe/tests/unit/test_instruction_parity_flag.py"]
---

# the instructions describe the CI merge gate

## Description

AGENTS.md, the invariants card and the preflight how-to pages describe the CI merge gate and the local preflight switch.

Stale instructions send agents back through a full preflight, so this is medium risk.

## Requirements

- **SCRIBE-CAP-52 — gate:** `AGENTS.md` shall name green required CI checks as the merge bar.
- **SCRIBE-CAP-52 — switch:** `AGENTS.md` shall name `PYFORGE_PREFLIGHT=off|touched|full` as the local preflight switch.
- **SCRIBE-CAP-52 — card:** The invariants card shall state the same merge bar and switch as `AGENTS.md`.
- **SCRIBE-CAP-52 — howto:** The preflight how-to pages shall describe the switch and the optional receipt.
- **SCRIBE-CAP-52 — markers:** `AGENTS.md` shall keep the `bmad:context` markers.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the gate-switch and workflow-trigger sentences, which Story 72.3 carries.
- Not in this Story: the later phases of the parallel-work effort.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| SCRIBE-CAP-52 gate | AGENTS.md | the merge bar names green required CI checks | parity test |
| SCRIBE-CAP-52 switch | AGENTS.md | the switch is named | parity test |
| SCRIBE-CAP-52 card | the invariants card and its projection | both state the same bar and switch | parity test |
| SCRIBE-CAP-52 howto | the preflight how-to pages | each describes the switch and the optional receipt | read-through |
| SCRIBE-CAP-52 markers | AGENTS.md | both markers are present | parity test |
| SCRIBE-CAP-52 flag states | `pyforge.scribe.gate.instruction_parity` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-scribe/tests/unit/test_instruction_parity_flag.py` |

Verify:

- SCRIBE-CAP-52 gate: given AGENTS.md, the merge bar names green required CI checks (parity test).
- SCRIBE-CAP-52 switch: given AGENTS.md, the switch is named (parity test).
- SCRIBE-CAP-52 card: given the invariants card and its projection, both state the same bar and switch (parity test).
- SCRIBE-CAP-52 howto: given the preflight how-to pages, each describes the switch and the optional receipt (read-through).
- SCRIBE-CAP-52 markers: given AGENTS.md, both markers are present (parity test).
- SCRIBE-CAP-52 flag states: `src/shared/packages/pyforge-scribe/tests/unit/test_instruction_parity_flag.py` runs `pyforge.scribe.gate.instruction_parity` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-instructions-name-the-ci-merge-gate/epic-instructions-name-the-ci-merge-gate.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-52
- dream — docs/dreams/pyforge-scribe.md, 2026-12-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)

## Notes

- Only the affected rules change. The bmad:context block is refreshed through bmad-project-context, and the markers stay.
- This Story lands in the same Phase 1 pull request as steward Epic 241.
- Decision: 2026-12-30 — the merge-gate and preflight-switch wording starts without the gate reader. This Story does not wait on doctor Story 96.4.
- Story 72.3 carries the gate-switch and workflow-trigger sentences.
- Decision: 2026-12-30 — this Story waits on steward Stories 241.3 and 241.4, because its text would otherwise describe unbuilt behavior as current.
- needs: steward:241.3
- needs: steward:241.4
