---
id: 2
type: story
title: "the cursor mdc pilot retires with its build skills"
parent: epic-marshal-dispatches-builds-to-bmad-agent-dev
covers: [MARSHL-CAP-47]
after: [1]
refined: false
hitl: false
risk: medium
---

# the cursor mdc pilot retires with its build skills

## Description

MARSHL-CAP-47 retires: bmad-build and bmad-build-auto left the estate (steward Story 170.5), so the .cursor/rules/*.mdc pilot generator-detector, its test, its two pixi tasks, its detectors.md row and its task-match entry are removed, and the marshal Dream and docs/how-to/pixi-tasks.md are glossed. Builds after Story 1.

## Requirements

Verify: scripts/bmad_cursor_mdc_check.py and tests/scripts/test_bmad_cursor_mdc_check.py are gone; pixi has no bmad-cursor-mdc-check/-generate task; detectors.md and the detector task-match test name no bmad_cursor_mdc_check; detectors-ci and both marshal suites exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-dispatches-builds-to-bmad-agent-dev/epic-marshal-dispatches-builds-to-bmad-agent-dev.md
