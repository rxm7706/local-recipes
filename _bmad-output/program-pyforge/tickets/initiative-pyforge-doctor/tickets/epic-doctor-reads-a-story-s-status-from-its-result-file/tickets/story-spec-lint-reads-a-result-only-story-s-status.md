---
id: 2
type: story
title: "spec-lint reads a result-only Story's status"
parent: epic-doctor-reads-a-story-s-status-from-its-result-file
covers: [DOCTOR-CAP-115]
after: [1]
refined: false
hitl: false
risk: low
flag-exempt: detector-or-gate   # the spec-lint gate reads a result-only Story's status
---

# spec-lint reads a result-only Story's status

## Description

The specification linter reads a Story's status from its plan only. It is the copy Doctor holds by its digest, so Doctor's own code beside it supplies the status of a Story that has a result file and no plan, and keeps a result file from being linted as a spec.

## Requirements

Verify: a done Story with a result file and no plan is skipped as a done Story with a plan is; a result file at `built` or `blocked` is not linted as a spec; the digest test of the linter's copy passes with the copy unchanged; `spec-lint` exits 0 on the live tree

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-doctor-reads-a-story-s-status-from-its-result-file/epic-doctor-reads-a-story-s-status-from-its-result-file.md
