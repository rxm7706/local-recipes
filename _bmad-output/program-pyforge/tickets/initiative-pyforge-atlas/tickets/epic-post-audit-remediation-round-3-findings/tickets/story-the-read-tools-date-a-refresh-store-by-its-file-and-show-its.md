---
id: 7
type: story
title: "the read tools date a refresh store by its file and show its stale marker"
parent: epic-post-audit-remediation-round-3-findings
covers: []
after: []
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # an existing tool's answer is corrected; no command, option or setting is added
---

# the read tools date a refresh store by its file and show its stale marker

## Description

`read_dataset` gives the GitHub store's own age and its stale marker, where it said `live-fetch` and now. The store's `load()` only reads its file; a fetch happens in `save`, on a request. The PyPI JSON store made the same false claim and is corrected with it.

## Requirements

Verify: a test reads each of the two stores through the real `read_dataset` with a store file of a known age and a stale marker, and holds the kind `file-mtime`, the file's own time and the marker's reason; it fails on the code as it stood; a clean store carries its file's time and no marker, and a store never written says so; a host or registry store, whose file a run that got nothing rewrites, is given no time; a dataset whose read is the fetch still says `live-fetch`; both halves of atlas's suite pass in `-e pyforge-atlas`; `DW-atlas-35-6-5` carries a `fixed` line, and `pyforge steward preflight prove-row DW-atlas-35-6-5 --station atlas --per-hunk` exits 0.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/epic-post-audit-remediation-round-3-findings.md
