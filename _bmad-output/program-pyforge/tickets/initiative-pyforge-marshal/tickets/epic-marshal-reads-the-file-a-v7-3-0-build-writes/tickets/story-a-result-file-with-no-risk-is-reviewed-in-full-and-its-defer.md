---
id: 2
type: story
title: "a result file with no `risk` is reviewed in full, and its deferrals reach the ledger"
parent: epic-marshal-reads-the-file-a-v7-3-0-build-writes
covers: [MARSHL-REQ-268, MARSHL-REQ-269]
after: [1]
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # marshal's review depth and the deferral intake read the result file; no command or option is added
---

# a result file with no `risk` is reviewed in full, and its deferrals reach the ledger

## Description

Where v7.3.0 has no twin of a key, marshal takes the careful reading: no `risk` means a full review, and no key asks for a follow-up review. A deferral a build records is carried to the initiative's deferred-work ledger from the file v7.3.0 writes it to.

## Requirements

Verify: a test holds a result file with no `risk` at full review depth; a test with a deferral in the file v7.3.0 writes fails while no row reaches the ledger and passes after; the module text that says the v7 plan template carries `risk` says what v7.3.0 writes; marshal's two suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/epic-marshal-reads-the-file-a-v7-3-0-build-writes.md
