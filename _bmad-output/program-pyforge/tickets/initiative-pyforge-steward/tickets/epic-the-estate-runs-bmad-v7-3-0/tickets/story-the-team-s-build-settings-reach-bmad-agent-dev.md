---
id: 3
type: story
title: "the team's build settings reach bmad-agent-dev"
parent: epic-the-estate-runs-bmad-v7-3-0
covers: [STEWRD-CAP-210, STEWRD-REQ-77]
after: [2]
refined: true
hitl: false
risk: medium
---

# the team's build settings reach bmad-agent-dev

## Description

The workflow settings the team keeps in the two Build override files move to `_bmad/custom/bmad-agent-dev.toml`, each with its disposition row, because v7.3.0 builds through `bmad-agent-dev`.

## Requirements

- **STEWRD-CAP-210 — settings:** `bmad-agent-dev.toml` shall carry each workflow setting of the two Build files that v7.3.0 renders.
- **STEWRD-CAP-210 — dispositions:** Each override shall have one row in `docs/governance/bmad-override-dispositions.toml`.
- **STEWRD-CAP-210 — commit:** `bmad-agent-dev.toml` shall state the team's value for `workflow.commit`.
- **STEWRD-CAP-210 — check:** `bmad_override_check.py` shall exit 0 on the tree.

## Invariants & Boundaries

- Must not change: what the two deprecated Build skills read while they still run, or a personal `*.user.toml` file.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| render | `render_skill.py` on `bmad-agent-dev` with `workflow.interactive=false` | the workflow carries the marshal front-door fact | run, read the text |
| dispositions | `docs/governance/bmad-override-dispositions.toml` | one row for each override | `bmad_override_check.py` |

Verify: bmad_override_check.py exits 0; every override of bmad-agent-dev.toml has a disposition row; the rendered bmad-agent-dev workflow carries the marshal front-door fact

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-runs-bmad-v7-3-0/epic-the-estate-runs-bmad-v7-3-0.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-22
