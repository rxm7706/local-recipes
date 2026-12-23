---
type: epic
title: "Marshal dispatches builds to bmad-agent-dev (MARSHL-CAP-313, MARSHL-CAP-47)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-313, MARSHL-CAP-47, MARSHL-REQ-266]
sources: [docs/dreams/pyforge-marshal.md]
companions: []
after: []
risk: medium
refined: true
---

# Marshal dispatches builds to bmad-agent-dev (MARSHL-CAP-313, MARSHL-CAP-47)

## Description

Minted 2026-12-22 from the station Dream's entry of that date, "Marshal dispatches a Story's build to `bmad-agent-dev` in auto mode". BMAD v7.3.0 deprecates `bmad-build` and `bmad-build-auto`. This epic moves marshal's dispatch to `bmad-agent-dev` in auto mode, whose factory contract writes the status marshal reads, and retires the `.cursor/rules/*.mdc` pilot (MARSHL-CAP-47) whose only subjects were those two skills.

## Outcome

A dispatch launches `bmad-agent-dev` in auto mode and lands a Story as it does today.

## Requirements

- MARSHL-CAP-313: Marshal shall dispatch a Story's build to `bmad-agent-dev` in auto mode
- MARSHL-CAP-47: (retired 2026-12-23, Story 170.5/141.2) Marshal shall provide a `.cursor/rules/*.mdc` file per BMAD skill, or one generated router, derived mechanically from each skill's `SKILL.md`
- MARSHL-REQ-266 (FR-266): The build harness shall launch `bmad-agent-dev` in auto mode and read the Story's status from its plan or result file ← MARSHL-CAP-313

## Done when

- Story 141.1 is done and MARSHL-CAP-313 holds.
- Story 141.2 is done and MARSHL-CAP-47 is retired with its pilot artifacts removed.

## Boundaries

- Non-goal: a live dispatch, which is the operator's to run, and bmad-loop's own engine.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
- dream — docs/dreams/pyforge-marshal.md, 2026-12-22
