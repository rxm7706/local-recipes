---
title: "170.3: the team's build settings reach bmad-agent-dev"
type: chore
ticket: 3
created: '2026-12-22'
status: ready-for-dev
story: 170-3-the-team-s-build-settings-reach-bmad-agent-dev
spec: spec-pyforge-steward
difficulty: medium
covers: [STEWRD-CAP-210, STEWRD-REQ-77]
surface: ["_bmad/custom/**", "docs/governance/bmad-override-dispositions.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/**", "docs/foundry/capability-ledger.yaml", "docs/foundry/capability-id-map.yaml", "docs/reference/roadmap.md"]
---

# 170.3 plan

## Intent

Give the skill that builds under v7.3.0 the settings the team wrote for the two Build skills; it inherits none of them.

## Tasks

1. Read v7.3.0's `customize.toml` for `bmad-agent-dev` and map each key of the two Build files to its key there, or record why it has none.
2. Write the mapped settings into `_bmad/custom/bmad-agent-dev.toml` and their disposition rows.
3. Render the skill in auto mode and read the facts in its workflow.

## Verification

- `pixi run -e pyforge-guild python scripts/bmad_override_check.py --project-root .`
- `pixi run -e pyforge-guild detectors-ci`
