---
id: 1
type: story
title: "the dashboard builds and renders on Vizro 1.0.1, and a failing page load fails a test"
parent: epic-atlas-runs-on-vizro-1-0-1-and-kedro-1-9-0
covers: [ATLAS-REQ-79]
after: []
refined: false
hitl: false
risk: medium
flag-exempt: no-new-user-surface   # the dashboard's pages move to the table model Vizro 1.0.1 has; no page is added
---

# the dashboard builds and renders on Vizro 1.0.1, and a failing page load fails a test

## Description

Atlas's dashboard names `vm.Table` where Vizro 1.0 removed `vm.AgGrid`: seven lines of the dashboard package and fifteen of its tests. A new test opens each page's data the way a browser does and fails when the answer carries an error notification, since Vizro 1.0 answers a failing page load with HTTP 200.

## Requirements

Verify: the page-load test fails on a page whose loader raises and passes on the dashboard as built; with the 22 names reverted the dashboard's tests fail on `vm.AgGrid`; both halves of atlas's suite pass in `-e pyforge-atlas` on the lock that holds `vizro` 1.0.1; `dashboard-dryrun` and `vizro-static-export` exit 0; a headless browser renders a data page and the factory-status page under Vizro 1.0.1 in both themes, and the screenshots are kept

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-runs-on-vizro-1-0-1-and-kedro-1-9-0/epic-atlas-runs-on-vizro-1-0-1-and-kedro-1-9-0.md
