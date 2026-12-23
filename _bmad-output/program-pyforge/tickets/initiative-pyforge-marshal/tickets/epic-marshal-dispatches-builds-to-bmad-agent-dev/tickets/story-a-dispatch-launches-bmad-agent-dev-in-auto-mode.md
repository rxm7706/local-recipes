---
id: 1
type: story
title: "a dispatch launches bmad-agent-dev in auto mode"
parent: epic-marshal-dispatches-builds-to-bmad-agent-dev
covers: [MARSHL-CAP-313, MARSHL-REQ-266]
after: []
refined: true
hitl: false
risk: high
---

# a dispatch launches bmad-agent-dev in auto mode

## Description

The build harness launches `bmad-agent-dev` in auto mode for a ticket and for a story spec, and every live caller leads with the new skill id. Builds after steward Stories 170.2 and 170.3.

## Requirements

- **MARSHL-CAP-313 — launch:** The build harness shall write launch text that names `bmad-agent-dev` and auto mode.
- **MARSHL-CAP-313 — status:** WHEN a ticket's status sits in a result file, marshal shall read the status as a plan's.
- **MARSHL-CAP-313 — template:** The plan template path and the retrieval override shall name the new skill.
- **MARSHL-CAP-313 — callers:** No live caller shall name `bmad-build-auto` outside history.
- **MARSHL-CAP-313 — session:** The Story shall start no harness session.

## Invariants & Boundaries

- Must not change: the build-harness port, the landing, the status table of MARSHL-CAP-312, or bmad-loop's engine.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| launch | the adapter's launch text for a ticket and for a story spec | names `bmad-agent-dev` and auto mode | unit test, red before the change |
| result file | a ticket whose status sits in a result file | reads `built` | unit test |
| callers | a search of live callers | no `bmad-build-auto` outside history | meta-test |

Verify: the launch text names bmad-agent-dev and auto mode; a ticket whose status sits in a result file reads as built; no live caller outside history names bmad-build-auto; both marshal suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-dispatches-builds-to-bmad-agent-dev/epic-marshal-dispatches-builds-to-bmad-agent-dev.md
- dream — docs/dreams/pyforge-marshal.md, 2026-12-22
