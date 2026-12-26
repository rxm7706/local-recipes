---
name: "operator-ruling-2026-12-23-on-whether-the-two-build-skills-b"
description: "No deprecated BMAD skill stays in the estate; bmad-loop verbs stay off until bmad-loop supports BMAD 7.3+"
metadata:
  type: project
---


**Why:** the operator wants one line of BMAD in the estate, 7.3, with no legacy code, docs, knowledge, surface or skills.

**How to apply:** do not reinstall either skill to make bmad-loop run. The Story that un-parks the loop homes needs a bmad-loop release that drives bmad-agent-dev. Ruled the same day, on whether a feature flag should replace the park's switch in code: 'lets go with the recommendation - Recommend: both, each for its own job. That flag is a retrofit kill switch with cleanup_by 2027-01-24, and marshal Story 110.38 removes it on that date if it still reads on in every environment, as it does today (a key the operator has turned off in any environment stays, and its removal is a Story of its own); the recommendation the operator ruled on named the date and not what follows from it, so after that date only the switch in code remains unless the operator turns the flag off first or rules otherwise. Still open on 2026-12-23: whether marshal factory dispatch, which runs no bmad-loop, stays on (it does today); and whether the flag leaves on 2027-01-24 as its row schedules.

Enforcement: detector — src/shared/packages/pyforge-steward/tests/meta/test_deprecated_build_skills_gone.py
