---
id: 6
type: story
title: "a plan a v7.3.0 build wrote into is read as its result file is"
parent: epic-marshal-reads-the-file-a-v7-3-0-build-writes
covers: [MARSHL-CAP-314, MARSHL-REQ-267, MARSHL-REQ-269]
after: [1, 2]
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # marshal and doctor read a file they already read; no command, option or setting is added
---

# a plan a v7.3.0 build wrote into is read as its result file is

## Description

BMAD v7.3.0 writes its result into a Story's `-plan.md` where one exists. Marshal reads a blocked stop and a follow-up from a `-result.md` alone, so a Story with an earlier plan loses both (the rows DW-marshal-142-1-2 and DW-marshal-142-2-2). A plan whose frontmatter carries `review` or `blocked_reason` is one a v7.3.0 build wrote into, and marshal reads both from it as from a result file; any other plan reads as it did.

## Requirements

Verify: a test in real git where a session leaves a plan that reads `blocked` with a `blocked_reason` and no `## Auto Run Result` completes `stopped_externally` on the code as it stood and `blocked` after; a test where a bullet under `## Follow-ups` of a plan with a `review` key mints no row on the code as it stood and one row after, and none on a second run; a plan with neither key gives what it gave before, by a count over every tracked plan; the `deferred-work` source exits 0 on the live tree; the rows DW-marshal-142-1-2 and DW-marshal-142-2-2 are resolved with lines that cite path:line; marshal's two suites and doctor's two exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/epic-marshal-reads-the-file-a-v7-3-0-build-writes.md
