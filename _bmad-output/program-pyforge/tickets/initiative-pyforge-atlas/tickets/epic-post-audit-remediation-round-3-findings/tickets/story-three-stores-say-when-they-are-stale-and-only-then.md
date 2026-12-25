---
id: 9
type: story
title: "three stores say when they are stale and only then"
parent: epic-post-audit-remediation-round-3-findings
after: []
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # existing markers are corrected; no command, option or setting is added
---

# three stores say when they are stale and only then

## Description

A read that finds the data removes the stale marker an earlier read left in the Basilisk advisory and detail stores and in both migration stores, and a read no longer writes over what a refresh said; data that is there and cannot be read is said. The GitHub store marks itself stale when GitHub refuses one repository, or a field of one, inside a batch it answered, and when only some repositories fail with the flag off; what GitHub did not give keeps its last-good value.

## Requirements

Verify: red tests first, with no request sent: a store read empty, then filled, then read again gives its rows and no marker, while a refresh's marker stays through an offline read and a good one; a refused upstream repository keeps its last-good version and marks the store, and one that is gone does not; a partly failed flag-off refresh marks the store and keeps the last-good values; `DW-atlas-10-8-2` and `DW-atlas-35-6-4` carry `fixed` lines and their row proofs exit 0; both halves of atlas's suite pass.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/epic-post-audit-remediation-round-3-findings.md
