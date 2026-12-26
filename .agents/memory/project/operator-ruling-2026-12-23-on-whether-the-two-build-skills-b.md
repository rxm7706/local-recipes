---
name: "operator-ruling-2026-12-23-on-whether-the-two-build-skills-b"
description: "No deprecated BMAD skill stays in the estate; bmad-loop verbs stay off until bmad-loop supports BMAD 7.3+"
metadata:
  type: project
---

Operator ruling, 2026-12-23, on whether a build skill that BMAD-METHOD deprecates stays installed for bmad-loop's sake: 'I dont want legacy -- I would rather have the estate have a message / be aware that bmad-loop is not available and dispatch / marshal functionality is disabled till bmad-loop is updated to suppored BMAD-METHOD 7.3+ than introduce / keep depereciated skills and methods around - we have a feature flag capability that we can use for this..'. The estate builds with `bmad-agent-dev` alone (STEWRD-CAP-211), and marshal's loop verbs refuse with a line that names the missing build skill.

**Why:** the operator wants one line of BMAD in the estate, 7.3, with no legacy code, docs, knowledge, surface or skills.

**How to apply:** never install a deprecated skill to make bmad-loop run. The loop homes un-park through a Story that proves the loop in one home, on a bmad-loop release that drives `bmad-agent-dev` (`TICKET_MODE_VERIFIED` in marshal's `core/status.py`). `marshal factory dispatch` runs no bmad-loop and stays on.

Enforcement: detector — scripts/canonical_names_check.py
