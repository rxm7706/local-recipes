---
id: 6
type: story
title: "the GitHub store keeps its stale marker on a run that is not due"
parent: epic-vcs-and-registry-fetches-cover-the-full-universe
covers: [ATLAS-REQ-73, ATLAS-CAP-65]
after: []
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # one line of a store's gate; no command, option or setting is added
---

# the GitHub store keeps its stale marker on a run that is not due

## Description

`GitHubRequestDataset.save` leaves the store as it is when its cadence has not passed, the stale marker included. It deleted the marker, so the rows a partly failed refresh could not read looked current from the next run on. The run still fetches nothing.

## Requirements

Verify: a test drives a partly failed `fetch_github` and then a `save` inside the cadence, and holds that the marker and its reason are still there and nothing was asked; it fails on the code as it stood; a clean store inside its cadence still asks nothing and gains no marker; both halves of atlas's suite pass in `-e pyforge-atlas`; `DW-atlas-2-5-2` carries a `fixed` line that names the test, and `pyforge steward preflight prove-row DW-atlas-2-5-2 --station atlas --per-hunk` exits 0; no other store's gate is changed.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-vcs-and-registry-fetches-cover-the-full-universe/epic-vcs-and-registry-fetches-cover-the-full-universe.md
