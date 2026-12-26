---
name: "operator-ruling-2026-12-23-on-whether-the-two-build-skills-b"
description: "No deprecated BMAD skill stays in the estate; bmad-loop verbs stay off until bmad-loop supports BMAD 7.3+"
metadata:
  type: project
---

Operator ruling, 2026-12-23, on whether the two build skills that BMAD v7.3.0 deprecates and still ships stay installed for bmad-loop's sake: 'I dont want legacy -- I would rather have the estate have a message / be aware that bmad-loop is not available and dispatch / marshal functionality is disabled till bmad-loop is updated to suppored BMAD-METHOD 7.3+ than introduce / keep depereciated skills and methods around - we have a feature flag capability that we can use for this..'. Built as steward Story 170.5 (STEWRD-CAP-211) and marshal Stories 141.2 and 141.3: both skills are gone from the module set, the lock, the skill folders, the Cursor rules and `_bmad/custom`, and the park's finding `MRS-LOOP-019` names the missing build skill.

**Why:** the operator wants one line of BMAD in the estate, 7.3, with no legacy code, docs, knowledge, surface or skills. bmad-loop itself is not legacy: the operator kept both verbs on 2026-12-26, `marshal factory dispatch` and `marshal factory loop`, the second parked.

**How to apply:** do not reinstall either skill to make bmad-loop run. The Story that un-parks the loop homes needs a bmad-loop release that drives `bmad-agent-dev`. Ruled the same day, on whether a feature flag should replace the park's switch in code: 'lets go with the recommendation - Recommend: both, each for its own job. Estate already has both.' The switch in code (`LOOP_HOMES_PARKED`) says the loop verbs cannot work and changes only through a Story that proves `marshal factory loop` in one home, as operator ruling (bf) of 2026-12-07 set it; the flag `pyforge.marshal.loop_homes` is the operator's kill switch for a loop that works. That flag is a retrofit kill switch with `cleanup_by` 2027-01-24, and marshal Story 110.38 removes it on that date if it still reads on in every environment (a key the operator has turned off in any environment stays, and its removal is a Story of its own); the recommendation the operator ruled on named the date and not what follows from it, so after that date only the switch in code remains unless the operator turns the flag off first or rules otherwise. Still open on 2026-12-23: whether `marshal factory dispatch`, which runs no bmad-loop, stays on (it does today); and whether the flag leaves on 2027-01-24 as its row schedules.

Enforcement: detector — src/shared/packages/pyforge-marshal/tests/unit/test_loop_homes_parked.py
