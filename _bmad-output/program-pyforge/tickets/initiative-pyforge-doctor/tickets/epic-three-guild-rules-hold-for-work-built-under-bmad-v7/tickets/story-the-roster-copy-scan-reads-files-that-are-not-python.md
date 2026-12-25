---
id: 5
type: story
title: "the roster-copy scan reads files that are not Python"
parent: epic-three-guild-rules-hold-for-work-built-under-bmad-v7
after: []
refined: false
hitl: false
risk: low
flag-exempt: detector-or-gate   # a test that reports a hand-typed copy; nothing a user runs changes
---

# the roster-copy scan reads files that are not Python

## Description

The test of Story 89.1 finds a hand-typed copy of a roster list in Python files alone. Four copies of the station list outside Python have nothing holding them to `docs/governance/guild-roster.json`: `src/platform/compose/compose.yml`, herald `web/src/components/Sidebar.jsx`, the chart template `consume-events-deployment.yaml` and `.github/workflows/pyforge-station-tests.yml`. The scan also reads tracked code and configuration files that are not Python, and the copies that stay are listed and compared both ways (GLDCHR-CAP-3).

## Requirements

Verify: the test names the four copies with no kept row and passes with them; a name added to the roster, or one taken from any of the four, turns it red; a planted copy in a YAML, a JavaScript and a shell file is found and named; a document in Markdown is not read; doctor suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-three-guild-rules-hold-for-work-built-under-bmad-v7/epic-three-guild-rules-hold-for-work-built-under-bmad-v7.md
