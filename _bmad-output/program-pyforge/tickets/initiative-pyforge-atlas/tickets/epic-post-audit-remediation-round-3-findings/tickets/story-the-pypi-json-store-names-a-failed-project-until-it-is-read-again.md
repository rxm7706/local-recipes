---
id: 11
type: story
title: "the PyPI JSON store names a failed project until it is read again"
parent: epic-post-audit-remediation-round-3-findings
after: []
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # an existing marker is corrected; no command, option or setting is added
---

# the PyPI JSON store names a failed project until it is read again

## Description

The PyPI JSON store keeps, beside its rows, the name and the cause of each project whose last request failed or whose answer could not be written, until the store holds an answer for it. Its stale marker counts every one of them that is still a candidate, whichever run it failed in, not only the failures of the last run. What is asked, and when, does not change.

## Requirements

Verify: red tests first, with no request sent: with the flag off, and with the flag on under a limit, a project that failed is still named after a run that asked only others, and is no longer named once it is read, answers 404, or leaves the mapping; a run with nothing to ask keeps the marker while a failed project stands and removes it when none does; a project whose answer could not be written is named after the next good write; no kept cause holds an exception's text; `DW-atlas-10-10` carries a `fixed` line and its row proof exits 0; both halves of atlas's suite pass.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-post-audit-remediation-round-3-findings/epic-post-audit-remediation-round-3-findings.md
