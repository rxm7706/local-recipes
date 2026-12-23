---
id: 3
type: story
title: "live BMAD surfaces read only 7.3.0"
parent: epic-every-harness-finds-current-bmad-v7-knowledge
covers: [SCRIBE-CAP-44, SCRIBE-REQ-27]
after: [2]
refined: true
hitl: false
risk: low
---

# live BMAD surfaces read only 7.3.0

## Description

The operator asked that every live surface read only BMAD 7.3. This story moves remaining how-tos, instruction notes, the knowledge snapshot session path and the local recipe. Builds after Story 47.2.

## Requirements

- **SCRIBE-CAP-44 — how-tos:** Live how-tos shall name `bmad-agent-dev` as the build skill.
- **SCRIBE-CAP-44 — notes:** Instruction notes shall name `bmad-agent-dev` and `bmad-agent-po` as the live planning and build skills.
- **SCRIBE-CAP-44 — knowledge:** The knowledge snapshot session path shall name 7.3.0 and `bmad-agent-dev`.
- **SCRIBE-CAP-44 — recipe:** The local `bmad-method` recipe shall name version 7.3.0.

## Invariants & Boundaries

- Must not delete installer-owned 7.3.0 skill folders the lock requires.
- Must not rewrite dated Dream or memlog history.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| how-to | `docs/how-to/driving-a-pyforge-station-backlog.md` | names `bmad-agent-dev` | read |
| recipe | `recipes/bmad-method/recipe.yaml` | version 7.3.0 | read |
| lock | `skill-lock-check` | exit 0 | run |
| docs | `docs-currency-check` | exit 0 | run |

Verify: live how-tos name `bmad-agent-dev`; `recipes/bmad-method/recipe.yaml` is 7.3.0; `skill-lock-check` and `docs-currency-check` exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-finds-current-bmad-v7-knowledge/epic-every-harness-finds-current-bmad-v7-knowledge.md
- dream — docs/dreams/pyforge-scribe.md, 2026-12-23
