---
type: epic
title: "Marshal reads the file a v7.3.0 build writes (MARSHL-CAP-314)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-314, MARSHL-REQ-267, MARSHL-REQ-268, MARSHL-REQ-269, MARSHL-REQ-270, MARSHL-CAP-313, MARSHL-CAP-317, MARSHL-REQ-273, MARSHL-REQ-274, MARSHL-REQ-275, MARSHL-REQ-276]
sources: [docs/dreams/pyforge-marshal.md]
companions: []
after: []
status: done
risk: medium
refined: true
---

# Marshal reads the file a v7.3.0 build writes (MARSHL-CAP-314)

## Description

Minted 2026-12-24 from the station Dream's entry of that date, "Marshal reads the file a v7.3.0 build writes, by the operator's ruling". Epic 141 made a dispatch launch `bmad-agent-dev` and read a Story's status from its plan or result file. Marshal still reads `followup_review_recommended`, `risk`, a `deferred:` list, `## Auto Run Result` and `## Review Triage Log`, none of which a v7.3.0 build writes. The operator ruled on 2026-12-24 that marshal reads what v7.3.0 writes.

## Outcome

A dispatch of a v7.3.0 build is read as it ended: blocked when it stopped blocked, failed when its review failed, reviewed in full, with its deferrals in the ledger. The compiled skill and the seed template say what the code does.

## Requirements

- MARSHL-CAP-314: Marshal shall read a build's status, blocked reason and review verdict from the keys and headings a v7.3.0 result file carries
- MARSHL-REQ-267 (FR-267): WHEN a build stops `blocked` or its review fails, Marshal shall read that from the result file's keys and its Markdown-parsed `## Review` heading ← MARSHL-CAP-314
- MARSHL-REQ-268 (FR-268): WHEN a result file carries no `risk`, Marshal shall review the Story in full and ask for no follow-up review by key ← MARSHL-CAP-314
- MARSHL-REQ-269 (FR-269): WHEN a build records a deferral, Marshal shall carry it to the initiative's deferred-work ledger from the file v7.3.0 writes ← MARSHL-CAP-314
- MARSHL-REQ-270 (FR-270): WHEN a result file carries `## Verification & AC Proof`, Marshal's verification shall bind to the commands that table records ← MARSHL-CAP-314
- MARSHL-CAP-313: Marshal shall dispatch a Story's build to `bmad-agent-dev` in auto mode
- MARSHL-CAP-317: Marshal shall refuse a dispatch whose status file does not join its Story
- MARSHL-REQ-273 (FR-273): WHEN marshal launches a Story build, the launch prompt shall name that Story's entry id as the status file's `ticket` value ← MARSHL-CAP-317
- MARSHL-REQ-274 (FR-274): WHEN a Story's status file does not join that Story, marshal's verification shall refuse the build ← MARSHL-CAP-317
- MARSHL-REQ-275 (FR-275): WHEN a Story's status file does not join that Story, marshal's landing shall refuse to land ← MARSHL-CAP-317
- MARSHL-REQ-276 (FR-276): WHEN marshal's landing refuses an unjoined status file, marshal's landing shall name the `ticket` value `tickets.py` skipped ← MARSHL-CAP-317

## Done when

- Stories 142.1 to 142.6, bug 142.7 and Story 142.8 are done.
- A v7.3.0 result file that ends `built`, with its proof table, passes marshal's verification binding in a test that fails on the code as it stood.
- A v7.3.0 result file that reads `blocked`, and one whose review failed, are each read so by a test that fails on the code as it stood.
- A build that ends `built` with a failed review is not merged by the landing that ends its run, in a test that fails on the code as it stood.
- A deferral a v7.3.0 build records reaches the initiative's deferred-work ledger in a test.
- `test_skill_follows_the_v7_store.py` passes on the rebuilt skill.
- A status file whose `ticket` does not join is refused at verification and at landing, in a test that fails on the code as it stood.

## Boundaries

- Non-goal: a live dispatch; un-parking the loop homes (MARSHL-CAP-309); the bmad-loop policy template, which waits with the park.
- A plan an earlier build wrote keeps its reading: the old keys and headings are still read where a file carries them.
- MARSHL-CAP-48, MARSHL-CAP-57 and MARSHL-CAP-155 named `bmad-build-auto` until 2026-12-24; the initiative's memlog holds the decisions of that date that reworded each.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
- dream — docs/dreams/pyforge-marshal.md, the entry of 2026-12-24, "Marshal reads the file a v7.3.0 build writes, by the operator's ruling"
- dream — docs/dreams/pyforge-marshal.md, the entry of 2026-12-29, "A built Story lands only when its result file joins"
