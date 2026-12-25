---
id: 10
type: story
title: "the host, registry and PyPI JSON stores keep what a failed request did not give"
parent: epic-post-audit-remediation-round-3-findings
after: []
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # existing markers and values are corrected; no command, option or setting is added
---

# the host, registry and PyPI JSON stores keep what a failed request did not give

## Description

When only some requests of a refresh fail, the GitLab, Codeberg, registry and PyPI JSON stores mark themselves stale with how many failed and the first cause, and each repository, package or project that could not be read keeps its last-good values beside its error. One that is gone or has no version was read and is no failure. When a store is asked does not change.

## Requirements

Verify: red tests first, with no request sent: in a host, a registry and the PyPI JSON store, one failed request among good ones keeps the last-good version and marks the store with the count and the cause, and one that answers 404 does neither; an answer that is no JSON is a failed request; a tag does not stand in for releases the host failed to give; a store marked this way is not asked before its cadence and keeps its marker, while a run the host stopped is asked again at once; `DW-atlas-10-9` carries a `fixed` line and its row proof exits 0; both halves of atlas's suite pass.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/epic-post-audit-remediation-round-3-findings.md
