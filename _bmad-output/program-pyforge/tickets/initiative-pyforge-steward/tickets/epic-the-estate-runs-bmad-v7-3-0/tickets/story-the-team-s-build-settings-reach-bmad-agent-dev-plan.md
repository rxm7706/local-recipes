---
title: "170.3: the team's build settings reach bmad-agent-dev"
type: chore
ticket: 3
created: '2026-12-22'
status: done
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

## Result

- `_bmad/custom/bmad-agent-dev.toml` carries the two Build overrides' settings under v7.3.0's keys: `agent.activation_steps_prepend` (output compression), `agent.activation_steps_append` (planning-graph retrieval), `agent.persistent_facts` (six facts), `workflow.commit = "local"`, and `workflow.extra_review_lenses` (the `fr-arrow` and `flag-mandate` lenses, one project check each).
- Mapping notes: the activation steps and facts are `[agent]` keys in v7.3.0; the skill has no lens table and no `intent_gap` or `bad_plan` class, so the preserve fact covers any revert or discard, and the frontmatter fact names the result file and the plan.
- Found while rendering: the three recipe principles rendered into every session, and this skill now builds every Story. Each opens with `For conda-forge recipe work`.
- `bmad-build.toml` and `bmad-build-auto.toml` are unchanged: the two deprecated skills still read them.
- `docs/governance/bmad-override-dispositions.toml`: five new rows and the principles row's note.
- Red first: `tests/scripts/test_bmad_agent_dev_override.py`, 7 of 8 cases failed before the override; 8 pass after. `bmad_override_check.py` exit 0 (10 overrides, 37 rows).

## Review

Reviewed on 2026-12-23 by an independent session (pull request 12): one major finding, the front-door fact said `factory spin` launches this skill while `spin` is parked; fixed there. Since steward Story 170.5 the two Build override files this Result calls unchanged are gone, and their rows of the dispositions table name `bmad-agent-dev.toml`. Marked `done` through `tickets.py mark` on 2026-12-23, after the landing (merge `506a2822a9`).
