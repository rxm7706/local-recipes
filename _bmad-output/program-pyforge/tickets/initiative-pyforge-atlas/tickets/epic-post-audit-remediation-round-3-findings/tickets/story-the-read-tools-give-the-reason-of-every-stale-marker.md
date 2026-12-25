---
id: 8
type: story
title: "the read tools give the reason of every stale marker"
parent: epic-post-audit-remediation-round-3-findings
after: []
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # an existing answer is corrected; no command, option or setting is added
---

# the read tools give the reason of every stale marker

## Description

`read_dataset` adds `stale: <reason>` to the answer for every catalog entry that keeps a stale marker, with no time, where it said only that no provenance is available. The table and seed classes that never cleared a marker clear it on a good read, so what is shown is true. The Anaconda downloads entry, whose read fetches nothing, no longer says `live-fetch`.

## Requirements

Verify: a test walks atlas's own catalog, puts a marker beside every entry that can keep one, and holds that none is hidden; it fails on the code as it stood; an entry with no marker answers as before; a good read of a table or a seed removes the marker a degraded read left; `DW-atlas-10-7` carries a `fixed` line and its row proof exits 0; both halves of atlas's suite pass.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/epic-post-audit-remediation-round-3-findings.md
