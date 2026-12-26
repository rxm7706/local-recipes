---
type: epic
title: "Marshal dispatches builds to bmad-agent-dev (MARSHL-CAP-313)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-313, MARSHL-CAP-47, MARSHL-CAP-44, MARSHL-CAP-159, MARSHL-CAP-309, MARSHL-CAP-310, MARSHL-REQ-260, MARSHL-REQ-266]
sources: [docs/dreams/pyforge-marshal.md]
companions: []
after: []
status: done
risk: medium
refined: true
---

# Marshal dispatches builds to bmad-agent-dev (MARSHL-CAP-313)

## Description

Minted 2026-12-22 from the station Dream's entry of that date, "Marshal dispatches a Story's build to `bmad-agent-dev` in auto mode". BMAD v7.3.0 deprecates the build skill and its unattended form. This epic moves marshal's dispatch to `bmad-agent-dev` in auto mode, whose factory contract writes the status marshal reads, and retires the `.cursor/rules/*.mdc` pilot (MARSHL-CAP-47) whose only subjects were those two skills. It also moves marshal's capability text, tests and policy off the two skills' files, and names the skill bmad-loop needs in the park's finding (MARSHL-CAP-309).

## Outcome

A dispatch launches `bmad-agent-dev` in auto mode and lands a Story as it does today.

## Requirements

- MARSHL-CAP-313: Marshal shall dispatch a Story's build to `bmad-agent-dev` in auto mode
- MARSHL-CAP-47: Marshal shall provide a `.cursor/rules/*.mdc` file per BMAD skill, or one generated router, derived mechanically from each skill's `SKILL.md` (retired 2026-12-23)
- MARSHL-CAP-44: Every live caller shall lead with the live skill id, `bmad-agent-dev`, with history glossed and never rewritten
- MARSHL-CAP-159: Marshal shall let an operator launch exactly one story on a station as a fresh, worktree-isolated `bmad-agent-dev` session under marshal governance
- MARSHL-CAP-309: From the cutover to BMAD v7, marshal shall launch no bmad-loop run
- MARSHL-CAP-310: Marshal shall give each behaviour it added by editing the build skill's files one named home, because no local edit survives a v7 install
- MARSHL-REQ-260 (FR-260): Marshal shall give each behaviour it added by editing the build skill's files one named home, an override or a gate ← MARSHL-CAP-310
- MARSHL-REQ-266 (FR-266): The build harness shall launch `bmad-agent-dev` in auto mode and read the Story's status from its plan or result file ← MARSHL-CAP-313

## Done when

- Story 141.1 is done and MARSHL-CAP-313 holds.
- Story 141.2 is done and MARSHL-CAP-47 is retired with its pilot artifacts removed.
- Story 141.3 is done: the park's finding names `bmad-agent-dev`, and no marshal test or policy glob reads a file of the two skills.

## Boundaries

- Non-goal: a live dispatch, which is the operator's to run, and bmad-loop's own engine.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
- dream — docs/dreams/pyforge-marshal.md, 2026-12-22 and 2026-12-23
