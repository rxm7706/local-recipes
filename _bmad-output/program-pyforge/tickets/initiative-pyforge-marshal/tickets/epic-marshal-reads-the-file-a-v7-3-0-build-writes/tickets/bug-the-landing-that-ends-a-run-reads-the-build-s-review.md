---
id: 7
type: bug
title: "the landing that ends a run reads the build's review"
parent: epic-marshal-reads-the-file-a-v7-3-0-build-writes
covers: [MARSHL-CAP-314, MARSHL-REQ-267]
after: []
refined: false
hitl: false
risk: medium
---

# the landing that ends a run reads the build's review

## Description

The land gate that reads a v7.3.0 build's review (`evaluate_land_only_spec_gate`) has two callers: the relaunch of a finished build and the drain's plan. The landing the supervisor starts at the end of a run (`execute_dispatch_land`) reads no review, so a build that ends `built` with `- Verdict: FAIL` is verified, pushed and merged. MARSHL-REQ-267 has marshal read a failed review, with no such limit. The gap is older than the epic; the result file of Story 142.1 names it, and no row held it. Found by the epic's retrospective and shown in a run by its closure check.

## Requirements

Verify: `execute_dispatch_land` refuses, before any call of the forge, a plan or a result file with the `review` key whose review failed (`MRS-DISP-063`) or states no verdict the gate can read (`MRS-DISP-074`); it goes on for a review that passed, for `review: none` with no verdict, and for a file with no `review` key; the refusals are red on the code before the change

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-reads-the-file-a-v7-3-0-build-writes/epic-marshal-reads-the-file-a-v7-3-0-build-writes.md
