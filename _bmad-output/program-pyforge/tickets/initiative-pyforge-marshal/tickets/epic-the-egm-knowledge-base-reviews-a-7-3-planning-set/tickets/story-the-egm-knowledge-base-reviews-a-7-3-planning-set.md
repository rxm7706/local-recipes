---
id: 1
type: story
title: "the EGM knowledge base reviews a 7.3 planning set"
parent: epic-the-egm-knowledge-base-reviews-a-7-3-planning-set
covers: [MARSHL-CAP-316]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: docs-only   # knowledge-base wording; no behaviour a flag could switch
context: ["docs/dreams/pyforge-marshal.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-egm-knowledge-base-reviews-a-7-3-planning-set/epic-the-egm-knowledge-base-reviews-a-7-3-planning-set.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md", ".claude/docs/egm-knowledge-base.md", "AGENTS.md"]
surface: [".claude/docs/egm-knowledge-base.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# the EGM knowledge base reviews a 7.3 planning set

## Description

The live EGM knowledge base still treats a Story plan as the readiness target, skips Stage 9 when a target has no implementation plan, and names a plan for each Story in a planning set. A 7.3 Story often has a result file and no plan. The knowledge-pack move is unbuilt, so the live file stays `.claude/docs/egm-knowledge-base.md`.

Wrong knowledge-base wording skips Stage 9 on a Story with no plan, so risk is medium.

## Requirements

- **MARSHL-CAP-316 — planning-set review:** The EGM knowledge base shall name a planning-set review whose target is the Story file, the epic, or the initiative ticket.
- **MARSHL-CAP-316 — has-plan review:** WHEN a Story has a plan, the EGM knowledge base shall name that Story's plan as the Story-level review target.
- **MARSHL-CAP-316 — no-plan review:** WHEN a Story has no plan, the EGM knowledge base shall name that Story's result file as the Story-level review target.
- **MARSHL-CAP-316 — no-plan status:** WHEN a Story has no plan, the EGM knowledge base shall name that Story's result file as the status file.
- **MARSHL-CAP-316 — has-plan readiness:** WHEN a Story has a plan, the EGM knowledge base shall name that Story's plan as the readiness target.
- **MARSHL-CAP-316 — no-plan readiness:** WHEN a Story has no plan, the EGM knowledge base shall name that Story's result file as the readiness target.
- **MARSHL-CAP-316 — plan for each Story:** The EGM knowledge base shall not require a plan for each Story in a planning set.
- **MARSHL-CAP-316 — Stage 9:** WHEN this repo's planning-set reading reviews a Story with a result file and no plan, the EGM knowledge base shall run Stage 9.
- **MARSHL-CAP-316 — live path:** The EGM knowledge base this Story changes shall stay `.claude/docs/egm-knowledge-base.md`.

## Invariants & Boundaries

- Must not change: the EGM plugin, and classic plugin protocol that skips Stage 9 when a target has no implementation plan.
- Not in this Story: moving the knowledge base into a pack, and running a governed-analytics EGM review.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| planning-set review | the live knowledge base | the review target is the Story file, the epic, or the initiative ticket | re-read |
| has-plan review | a Story with a plan | the Story-level review target is that Story's plan | re-read |
| no-plan review | a Story with no plan | the Story-level review target is that Story's result file | re-read |
| no-plan status | a Story with no plan | the knowledge base names that Story's result file as the status file | re-read |
| has-plan readiness | a Story with a plan | readiness names that Story's plan | re-read |
| no-plan readiness | a Story with no plan | readiness names that Story's result file | re-read |
| plan for each Story | the live knowledge base | a planning set does not require a plan for each Story | re-read |
| Stage 9 | this repo's planning-set reading of a Story with a result file and no plan | Stage 9 runs | re-read |
| classic protocol | classic plugin mapping lines | they may still skip Stage 9 when a target has no implementation plan | re-read |
| live path | the changed file | the path is still `.claude/docs/egm-knowledge-base.md` | re-read |

Verify: a re-read of the live EGM knowledge base names a planning-set review whose target is the Story file, the epic, or the initiative ticket; a Story with a plan keeps that plan as the Story-level review target and the readiness target; a Story with no plan names that Story's result file as the status file, the Story-level review target, and the readiness target; a planning set does not require a plan for each Story; this repo's planning-set reading runs Stage 9 on a Story with a result file and no plan; classic plugin protocol may still skip Stage 9 when a target has no implementation plan

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-egm-knowledge-base-reviews-a-7-3-planning-set/epic-the-egm-knowledge-base-reviews-a-7-3-planning-set.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/capabilities-pyforge-marshal/capabilities-pyforge-marshal.md, MARSHL-CAP-316
- knowledge base — .claude/docs/egm-knowledge-base.md, sections 9.2 and 10
- dream — docs/dreams/pyforge-marshal.md, 2026-12-29
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md, Currency reconciliation — 2026-12-29 (MARSHL-CAP-316)

## Notes

- Decision: 2026-12-29 — Operator: "Both: planning-set review uses the Story file / result file when there is no plan, and readiness is not only a plan."
- Decision: 2026-12-29 — Operator: "Keep classic plugin protocol; a 7.3 Story with a result file and no plan still runs Stage 9 in this repo's planning-set reading."
- Decision: 2026-12-29 — Operator: "The plan stays the target when the Story has a plan; the result file is the target only when there is no plan."
- Decision: 2026-12-29 — Operator: "approved"
