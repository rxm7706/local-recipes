---
name: "story-245-1-remaining-live-gates-parked-loop-checks-and-stat"
description: "Remaining gate switches are read through pyforge.core.gate_flags because stations cannot import pyforge.doctor"
metadata:
  type: feedback
hub: "station-contracts"
---

Story 245.1: remaining live gates, parked-loop checks and station suites read their switches from origin/main (the pull request base in CI) through pyforge.core.gate_flags. Stations cannot import pyforge.doctor. pyforge.steward.gate_flags turns the reader on and is missing on origin/main until this Story lands, so a missing key reads on. A missing or unreadable gate switch also reads on.

Enforcement: prose — Story 245.1
