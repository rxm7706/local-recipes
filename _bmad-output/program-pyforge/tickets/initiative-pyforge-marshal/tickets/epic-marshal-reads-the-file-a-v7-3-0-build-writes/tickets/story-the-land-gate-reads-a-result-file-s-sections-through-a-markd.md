---
id: 5
type: story
title: "the land gate reads a result file's sections through a markdown parser"
parent: epic-marshal-reads-the-file-a-v7-3-0-build-writes
covers: [MARSHL-CAP-314, MARSHL-REQ-267]
after: [1]
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # the land gate's line rules become a markdown parser; what counts as a verdict stays
---

# the land gate reads a result file's sections through a markdown parser

## Description

The land gate finds review sections, code fences and headings with line rules of its own, and a review of Story 142.1 found six forms in which they differ from markdown (the row DW-marshal-142-1-3). The gate asks `markdown-it-py` instead, which marshal declares as a dependency, and keeps no fence or heading rule of its own; what counts as a verdict does not change. A plan's `blocked_reason` reads as it did before Story 142.1 in the three forms the same row names.

## Requirements

Verify: a test for each of the six forms the row names fails on the code as it stood and passes after, with an inner fence indented eight blanks, a fence line indented four, a level-1 and an underlined heading after a failing verdict, a review heading inside an HTML comment, the list markers `+ ` and `1. `, and the heading `## The review_model key` among them; a test for each of the three forms of a plan's `blocked_reason` does the same; every tracked result file and plan gives the gate's verdict it gave before, by a count over the store; `markdown-it-py` is declared in marshal's two manifests and in the lock; the row DW-marshal-142-1-3 is resolved with a line that cites path:line; marshal's two suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/epic-marshal-reads-the-file-a-v7-3-0-build-writes.md
