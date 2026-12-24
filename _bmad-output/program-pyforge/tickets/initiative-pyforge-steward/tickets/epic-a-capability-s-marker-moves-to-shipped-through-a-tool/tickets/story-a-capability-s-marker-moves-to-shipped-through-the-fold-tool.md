---
id: 1
type: story
title: "a capability's marker moves to `shipped` through the fold tool, and the cutover check fails on a stale one"
parent: epic-a-capability-s-marker-moves-to-shipped-through-a-tool
covers: [STEWRD-CAP-215, STEWRD-REQ-86, STEWRD-REQ-87]
after: []
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # the finding is a change of an existing check, and the option is on `scripts/bmad_v7_fold.py`, a tool the repository runs on itself
---

# a capability's marker moves to `shipped` through the fold tool, and the cutover check fails on a stale one

## Description

Since the move to BMAD v7 a capability's dated marker is the `marker` field of `docs/foundry/capability-id-map.yaml`, and nothing moves it: six capabilities built by Stories that read `done` still read `(ready …)`, and the tool's repair step would write a `shipped` marker over the `retired` one of MARSHL-CAP-47; no step of the tool may write over a `retired` marker. The fold tool gains an option that writes a capability's `shipped` marker and refuses a capability with a covering Story that does not read `done`. Steward's cutover check gains a finding for a `ready` marker whose covering Stories all read `done`. Every marker the finding reports on the tree is moved through the tool. `AGENTS.md` item 2, the chain standard's section on statuses and the mode rules' section on marker tokens say where the marker is written and what moves it. It builds after doctor Story 89.3, which corrects the same section of the chain standard.

## Requirements

Verify: a test with a `ready` marker whose covering Stories all read `done` fails while the cutover check passes it and passes after; the fold tool's option writes `(shipped <date>)` for such a capability and refuses one with a covering Story that does not read `done`, each by a test that is red first; `steward cutover plan --check` exits 0 on the tree once the tool has moved every marker the finding reports; `AGENTS.md` stays within its byte limit and scribe's instruction-surface tests pass

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-a-capability-s-marker-moves-to-shipped-through-a-tool/epic-a-capability-s-marker-moves-to-shipped-through-a-tool.md
