---
id: 2
type: story
title: "atlas makes no deprecated Kedro call, and the kedro-skills tasks name 0.3.0's ids"
parent: epic-atlas-runs-on-vizro-1-0-1-and-kedro-1-9-0
covers: [ATLAS-REQ-80, ATLAS-REQ-61]
after: []
refined: false
hitl: false
risk: low
flag-exempt: no-new-user-surface   # the MCP runner, the span and two pixi tasks follow Kedro 1.9.0 and kedro-skills 0.3.0; no tool, task or option is added
---

# atlas makes no deprecated Kedro call, and the kedro-skills tasks name 0.3.0's ids

## Description

Atlas's MCP runner passes `pipeline_names` to `KedroSession.run`, and the observability span reads the key Kedro 1.9.0 writes. Atlas's tests raise Kedro's deprecation warning as an error. The pixi tasks `kedro-skills-audit` and `kedro-skills-install` name the ids `kedro-skills` 0.3.0 ships, while the tracked skill copy keeps the audited 0.1.1 text.

## Requirements

Verify: a test of the MCP runner fails while it passes `pipeline_name` and passes with `pipeline_names`; a test holds the span's pipeline attribute to the name of the pipeline run under Kedro 1.9.0; atlas's suite passes with `kedro.KedroDeprecationWarning` raised as an error; `kedro-skills-audit` exits 0 and lists seven skills; the install task passes `kedro-catalog-config`; the tracked copies of the catalog skill and `.installed.json` are unchanged

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tickets/epic-atlas-runs-on-vizro-1-0-1-and-kedro-1-9-0/epic-atlas-runs-on-vizro-1-0-1-and-kedro-1-9-0.md
