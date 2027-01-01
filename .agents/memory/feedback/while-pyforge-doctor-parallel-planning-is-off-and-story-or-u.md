---
name: "while-pyforge-doctor-parallel-planning-is-off-and-story-or-u"
description: "CLI memlog append stops after write_bookkeeping, including the flag-off shared write"
metadata:
  type: feedback
---

WHILE pyforge.doctor.parallel_planning is off and --story (or unique Story resolution) names a Story, scripts/memlog.py write_bookkeeping appends the shared memlog. cmd_append must then stop. A second append of the same line is a defect. WHILE the flag is on, the same stop keeps the line on the per-Story file only.

Enforcement: prose — scripts/memlog.py cmd_append
