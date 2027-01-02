---
name: "story-245-1-preflight-maps-each-station-suite-lane-to-statio"
description: "Each station suite's pytest conftest and preflight lane map consult station_suites"
metadata:
  type: feedback
hub: "preflight-gates"
---

Story 245.1: preflight maps each station-suite lane to station_suites, and each station-suite package's tests/conftest.py calls skip_script_if_off('station_suites') at pytest_sessionstart, so turning that switch off on main skips local preflight and pytest of those suites.

Enforcement: prose — Story 245.1
