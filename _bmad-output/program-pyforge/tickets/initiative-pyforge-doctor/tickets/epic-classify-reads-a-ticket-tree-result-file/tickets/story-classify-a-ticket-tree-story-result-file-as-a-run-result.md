---
id: 1
type: story
title: "classify a ticket-tree Story result file as a run result"
parent: epic-classify-reads-a-ticket-tree-result-file
covers: [DOCTOR-CAP-121]
after: []
refined: true
hitl: false
risk: medium
flag-exempt: detector-or-gate   # classify is a detector; a flag would split the class of one path
surface: ["src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/factory.py", "src/shared/packages/pyforge-doctor/tests/unit/test_sources_factory.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# classify a ticket-tree Story result file as a run result

## Description

Doctor's `classify()` currently matches a ticket-tree `story-<slug>-result.md` as `tracked:ticket`, because that path fits the story-leaf rule and no result-file rule covers a file beside the Story. A v7.3.0 build writes that result file. A result beside the initiative ticket already returns `tracked:run-result`.

## Requirements

- **DOCTOR-CAP-121 — result file:** WHEN `classify()` reads a ticket-tree `story-<slug>-result.md`, Doctor shall return `tracked:run-result`.
- **DOCTOR-CAP-121 — story file:** WHEN `classify()` reads a ticket-tree `story-<slug>.md`, Doctor shall return `tracked:ticket`.
- **DOCTOR-CAP-121 — plan:** WHEN `classify()` reads a ticket-tree `story-<slug>-plan.md`, Doctor shall return `tracked:plan`.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: moving the knowledge packs, and starting governed-analytics.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| result file | a fixture ticket-tree `story-<slug>-result.md` | `tracked:run-result` | unit test |
| story file | a fixture ticket-tree `story-<slug>.md` | `tracked:ticket` | unit test |
| plan | a fixture ticket-tree `story-<slug>-plan.md` | `tracked:plan` | unit test |

Verify: a fixture ticket-tree story result file classifies as tracked:run-result; a Story ticket file stays tracked:ticket; a plan stays tracked:plan

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-classify-reads-a-ticket-tree-result-file/epic-classify-reads-a-ticket-tree-result-file.md
- dream — docs/dreams/pyforge-doctor.md, 2026-12-29

## Notes

- Decision: 2026-12-29 — Operator: "approved"
