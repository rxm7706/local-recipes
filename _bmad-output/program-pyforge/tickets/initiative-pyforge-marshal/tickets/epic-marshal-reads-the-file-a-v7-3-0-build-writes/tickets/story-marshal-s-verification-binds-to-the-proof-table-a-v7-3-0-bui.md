---
id: 4
type: story
title: "marshal's verification binds to the proof table a v7.3.0 build writes"
parent: epic-marshal-reads-the-file-a-v7-3-0-build-writes
covers: [MARSHL-REQ-270, MARSHL-CAP-314]
after: [1]
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # marshal's verification reads the proof table of a result file; no command or option is added
---

# marshal's verification binds to the proof table a v7.3.0 build writes

## Description

Marshal's verification binds a build's success signal to a `## Verification` section with a `**Commands:**` list. A v7.3.0 build writes `## Verification & AC Proof` with a table whose third column holds the command it ran, so the binding finds nothing and a build that ends `built` is refused with `MRS-GATE-010`. Marshal binds to the table's commands where a file carries the table, and reads an earlier plan's section as it did.

## Requirements

Verify: a test with a real v7.3.0 result file that ends `built` fails while the binding returns `MRS-GATE-010` and passes after; a table with no command in a row, and a file with neither section, are each refused with a message that says what is missing; the tests that hold an earlier plan's `## Verification` reading pass unchanged; the row DW-marshal-142-1 is resolved with a line that cites path:line; marshal's two suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/epic-marshal-reads-the-file-a-v7-3-0-build-writes.md
