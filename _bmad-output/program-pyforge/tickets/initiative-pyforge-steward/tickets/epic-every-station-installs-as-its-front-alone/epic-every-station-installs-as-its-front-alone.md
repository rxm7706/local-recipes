---
type: epic
title: "Every station installs as its front alone (UNIFY-CAP-22)"
parent: initiative-pyforge-steward
covers: [UNIFY-CAP-22, UNIFY-REQ-1, UNIFY-REQ-2, UNIFY-REQ-3, UNIFY-REQ-4]
sources: [docs/dreams/pyforge-unifying-strategy.md]
companions: []
after: []
refined: true
risk: medium
surface: ["src/shared/packages/pyforge-marshal/**", "src/shared/packages/pyforge-herald/**", "src/shared/packages/pyforge-scribe/**", "src/shared/packages/pyforge-steward/**", "src/shared/packages/pyforge-warden/**", "src/shared/packages/pyforge-doctor/**", "src/shared/packages/pyforge-mason/**", "src/shared/packages/pyforge-atlas/**", "tests/packaging/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/test-architecture.md", "pixi.toml", "pixi.lock", "environment.yaml"]
---

# Every station installs as its front alone (UNIFY-CAP-22)

## Description

Minted 2026-12-29 from the unifying-strategy Dream entry of 2026-12-27. Atlas Story 33.3 set the pattern. The operator ruled: finish Atlas in PR 60; plan the rest as one new cross-station epic with its own PR.

Cross-initiative handoff: this epic waits until scribe Story 19.5 (`story-guild-scribe-recall-loads-with-atlas-installed-thin`, `epic-the-session-contract-reaches-every-harness`) is done, because both touch `pyforge-scribe` and `pyforge-atlas`; `tickets.py after` cannot name a Story from another initiative, so the wait is kept here instead.

## Outcome

Each station's `--help` imports no heavy library, herald installs as its front alone, each pip-only extra has a conda twin, and a measurement records whether `mcp` should be an extra of doctor and marshal.

## Requirements

- UNIFY-CAP-22: Each station shall install as its front alone, with a heavy part as an extra.
- UNIFY-REQ-1 (canopy:FR-53): WHEN a station CLI is asked for `--help`, that CLI shall answer without importing a heavy library. ← UNIFY-CAP-22
- UNIFY-REQ-2 (canopy:FR-53): Herald shall install as its front alone, with rendering, slides, publishing and webhook hosting as extras. ← UNIFY-CAP-22
- UNIFY-REQ-3 (canopy:FR-53): Each pip-only extra shall have a conda twin whose parity test reads both directions. ← UNIFY-CAP-22
- UNIFY-REQ-4 (canopy:FR-53): WHEN doctor or marshal is measured, the Story shall record whether `mcp` belongs in an extra. ← UNIFY-CAP-22

## Done when

- Stories 240.1, 240.2 and 240.3 are done, Story 240.4 has recorded the mcp decision, and UNIFY-CAP-22 holds.

## Boundaries

- Non-goal: splitting warden's engine or mason's engine.
- Non-goal: moving marshal's copier or bmad-loop out of marshal's base install.
- Non-goal: reopening Atlas Story 33.3.
- Non-goal: implementing this epic in the planning pull request.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements
- dream — docs/dreams/pyforge-unifying-strategy.md, entry 2026-12-27

## Notes

- Decision: 2026-12-29, one capability and one epic, four entries in the Dream order. Operator approved the shown wording on 2026-12-29.
- Decision: 2026-12-29, after the PR 64 review FAIL, the operator widened each Story surface, named the 240.1 blocked modules, named marshal copier and bmad-loop as exceptions, and tightened 240.2. CAP and REQ lines stay. Each leaf keeps its own surface; policy 240 holds the union.
- Decision: 2026-12-29, operator: 'yes, finish planning'. This epic waits until Story 19.5 is done, because both touch pyforge-scribe and pyforge-atlas.
