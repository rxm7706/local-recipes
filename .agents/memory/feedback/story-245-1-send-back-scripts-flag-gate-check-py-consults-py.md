---
name: "story-245-1-send-back-scripts-flag-gate-check-py-consults-py"
description: "flag_gate_check may import pyforge.core.gate_flags; the pin still fails on a station import"
metadata:
  type: feedback
hub: "station-contracts"
---

Story 245.1 send-back: scripts/flag_gate_check.py consults pyforge.core.gate_flags so the flag gate still reads pyforge.guild.gate.flag_gate from origin/main and skips when that switch is off. The gate runs in pyforge-guild. pyforge.core is not a station. The Charter pin allows that one consult import and still fails on any other pyforge import, including a station import, and on a second dynamically loaded station module.

Enforcement: detector — tests/scripts/test_flag_gate_check.py
