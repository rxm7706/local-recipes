---
id: 1
type: story
title: "a blocked build and a failed review are read from the v7.3.0 result file"
parent: epic-marshal-reads-the-file-a-v7-3-0-build-writes
covers: [MARSHL-CAP-314, MARSHL-REQ-267]
after: []
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # marshal reads a build's status and a review's verdict from the result file; no command or option is added
---

# a blocked build and a failed review are read from the v7.3.0 result file

## Description

Marshal reads a build's status and blocked reason from the result file's frontmatter without the heading `## Auto Run Result`, and reads a review's verdict from the `review` key and the `## Review` heading, where it read `## Review Triage Log`. A plan an earlier build wrote reads as it did.

## Requirements

Verify: a test with a v7.3.0 result file that reads `blocked` and has no commit fails while the stop reads as stopped from outside and passes after; a test with a failed review under `## Review` fails while the land gate passes it and passes after; the tests that hold a plan's reading pass unchanged; marshal's two suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/epic-marshal-reads-the-file-a-v7-3-0-build-writes.md
