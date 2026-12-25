---
id: 4
type: story
title: "the Basilisk package store keeps the marker of a partial walk"
parent: epic-basilisk-the-ot-identity-sources-and-the
covers: [ATLAS-REQ-74, ATLAS-CAP-66]
after: []
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # an existing answer is corrected; no command, option or setting is added
---

# the Basilisk package store keeps the marker of a partial walk

## Description

A run inside the cadence leaves the marker of a partial catalog walk in place. It deleted it, so a catalog cut short on a store with no last-good copy read as complete from the next run on. The run still fetches nothing.

## Requirements

Verify: a test walks the catalog part way with no last-good store and then saves inside the cadence, and holds that the marker and its reason are still there and nothing was asked; it fails on the code as it stood; a marker of any other kind is still cleared by a run that is not due, since the operator may have refreshed the file by hand; `DW-atlas-35-6-2` carries a `fixed` line and its row proof exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-basilisk-the-ot-identity-sources-and-the/epic-basilisk-the-ot-identity-sources-and-the.md
