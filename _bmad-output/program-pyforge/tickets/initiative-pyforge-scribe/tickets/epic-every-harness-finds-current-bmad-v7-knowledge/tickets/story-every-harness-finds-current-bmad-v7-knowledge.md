---
id: 1
type: story
title: "every harness finds current BMAD v7 knowledge"
parent: epic-every-harness-finds-current-bmad-v7-knowledge
covers: [SCRIBE-CAP-44, SCRIBE-REQ-27]
after: []
refined: true
hitl: false
risk: low
---

# every harness finds current BMAD v7 knowledge

## Description

A dated snapshot addendum, a harness-neutral operating card, a field-guide index and a BMAD boot how-to let Claude, Cursor, Copilot and Devin use the installed BMAD v7 line.

## Requirements

- **SCRIBE-CAP-44 — card:** WHEN asked how BMAD v7 is used, the operating card shall name skills, folders, and `bmad` first.
- **SCRIBE-CAP-44 — addendum:** WHEN the snapshot is opened, a dated addendum shall record 7.2.1 facts, source ranking, and the field-guide index without rewriting the 2026-12-05 body.
- **SCRIBE-CAP-44 — how-to:** WHEN an operator boots a named harness, the coding-agent how-to shall name the skill folder, `bmad` first, and retrieval routing.
- **SCRIBE-CAP-44 — pointers:** WHEN an agent follows the on-trigger pitfall or the notes page, those pages shall point at the harness-neutral card.
- **SCRIBE-CAP-44 — no vendor:** IF a vendor cocoindex-code or graphify skill is proposed, THEN the Story shall refuse it.

## Invariants & Boundaries

- Must not change: BMAD pins, skill folders, `_bmad/config.toml`, or `AGENTS.md` byte budget.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| card | `docs/reference/bmad-v7-agent-card.md` | file exists and names `bmad` | read |
| addendum | snapshot section 16 | dated 2026-12-22 addendum | read |
| how-to | configure-your-coding-agent | BMAD boot section | read |
| map | `docs/map.yaml` | new reference pages listed | docs-map-hygiene-check |

Verify: the addendum, card, field-guide index and how-to section exist; on-trigger and notes pages point at the card; map.yaml lists the new pages; no vendor retrieval skill is added; docs-map-hygiene-check and skill-lock-check exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-every-harness-finds-current-bmad-v7-knowledge/epic-every-harness-finds-current-bmad-v7-knowledge.md
- dream — docs/dreams/pyforge-scribe.md, 2026-12-22
