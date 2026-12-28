---
id: 2
type: story
title: "The front door runs a roster station that is not installed here in its own environment"
parent: epic-the-front-door-names-the-environment-a-roster-st
covers: [CORE-CAP-18, MARSHL-REQ-272, MARSHL-REQ-226]
after: [1]
hitl: false
risk: medium
flag:
  key: pyforge.marshal.front_door_rerun               # minted by this story; a kill switch
  provider: openfeature-file                          # the one tree, src/platform/config/flags.json (canopy:AD-11)
  default: {production: on, staging: on, dev: on}     # operator ruling 2026-12-27, "On by default, with the guards"
  scope: global                                       # v1 is global only
  fallback: 'the front door refuses an uninstalled roster station as CORE-CAP-11 says, exit 2, as before this story'
  cleanup: 90 days after ON in every environment, 2027-03-27 (spec-feature-flag-governance Q4)
surface: ["src/shared/packages/pyforge-core/src/pyforge/core/dispatch.py", "src/shared/packages/pyforge-core/tests/unit/test_dispatch.py", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json"]
---

# The front door runs a roster station that is not installed here in its own environment

## Description

`pyforge atlas …` from the session default to run in `-e pyforge-atlas` when that environment is installed, instead of exiting 2

## Requirements

Verify: inside a workspace where the station's environment is installed, the front door runs `pixi run --as-is … -e <env> pyforge <station> …` and returns its exit code; not installed, outside a workspace, no pixi, already a re-run or the switch off, it refuses as CORE-CAP-11 says

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-the-front-door-names-the-environment-a-roster-st/epic-the-front-door-names-the-environment-a-roster-st.md
