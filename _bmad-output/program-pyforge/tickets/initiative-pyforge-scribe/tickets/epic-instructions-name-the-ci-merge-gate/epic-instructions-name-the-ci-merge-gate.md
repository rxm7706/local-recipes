---
type: epic
title: "The instructions name the CI merge gate (SCRIBE-CAP-52)"
parent: initiative-pyforge-scribe
covers: [SCRIBE-CAP-52]
sources: [docs/dreams/pyforge-scribe.md, docs/dreams/pyforge-steward.md]
companions: []
after: []
risk: low
refined: true
surface: [".agents/memory/**", ".cursor/rules/team-memory-index.mdc", "src/shared/packages/pyforge-scribe/tests/**", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "AGENTS.md", ".agents/rules/invariants-card.md", ".cursor/rules/invariants-card.mdc", "docs/reference/agents-md-on-trigger.md", "docs/how-to/run-and-read-pr-preflight.md", "docs/how-to/work-from-a-fresh-clone.md", "docs/how-to/run-a-deferral-burn-down.md", "docs/reference/station-cheat-sheet.md", "src/shared/packages/pyforge-scribe/tests/meta/test_instruction_surface_parity.py", "tests/scripts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md"]
updated: 2026-12-30
---

# The instructions name the CI merge gate (SCRIBE-CAP-52)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Scribe's instructions and stores follow parallel work". Phase 1 of the parallel-work effort. AGENTS.md, the invariants card and team memory still require a full preflight before a push, and two memory records describe settings that no longer hold.

## Outcome

An agent reading the instructions knows that CI holds the merge gate and that it may turn local preflight off.

## Requirements

- SCRIBE-CAP-52: Scribe shall make the instructions and team memory state that CI holds the merge gate and that each gate sits behind one on-or-off switch.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 72.1 | the instructions describe the CI merge gate | SCRIBE-CAP-52 |
| 72.2 | team memory matches the CI merge gate | SCRIBE-CAP-52 |
| 72.3 | the instructions name the gate switches | SCRIBE-CAP-52 |

## Done when

- Stories 72.1, 72.2 and 72.3 are done, and SCRIBE-CAP-52 holds.
- The instructions and memory records match the live CI gate and GitHub settings.

## Boundaries

- Non-goal: Rewriting the guard set.
- Non-goal: Removing the bmad:context markers.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/initiative-pyforge-scribe.md, SCRIBE-CAP-52
- dream — docs/dreams/pyforge-scribe.md, 2026-12-29
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-52
- dream — docs/dreams/pyforge-steward.md, 2026-12-29

## Notes

- Decision: 2026-12-29 — SCRIBE-CAP-52 declares the permanent flag `pyforge.scribe.gate.instruction_parity`.
- Decision: 2026-12-29 — scribe's Phase 1 work is its own epic, so that this epic holds only Phase 1 Stories; scribe's later work is Epic 73.
- Decision: 2026-12-29 — Story 72.2 follows 72.1, because the memory records cite the updated instructions. Both follow doctor Epic 96 and land with steward Epic 241 in one Phase 1 pull request.
- Decision: 2026-12-30 — Epic 72 waits only where its text depends on the new gate design. Story 72.1 describes the CI merge gate without the gate reader. Gate-switch wording waits on rewritten doctor Story 96.4.
- Decision: 2026-12-30 — Story 72.1 starts in Wave 1. Story 72.3 carries the gate-switch text and waits on 96.4. Story 72.2 follows 72.1 and does not wait on 96.4.
- Decision: 2026-12-29 — the operator approved the wording of each Story, and each Story reads refined: true.
- Decision: 2026-12-30 — the operator approved the wording of Story 72.3, and the Story reads refined: true.
- Decision: 2026-12-30 — Story 72.1 waits on steward Stories 241.3 and 241.4, because its text would otherwise describe unbuilt behavior as current. Stories 72.1 and 72.2 start after 241.4 in Wave 3. Story 72.2 still follows 72.1. Story 72.3 still follows 72.1 and waits on 96.4.
