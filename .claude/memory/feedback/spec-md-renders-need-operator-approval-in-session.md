---
name: "spec-md-renders-need-operator-approval-in-session"
description: "Prepare a SPEC.md render with a --check mode and ask the operator once; the classifier denies unapproved renders"
metadata:
  type: feedback
---

The permission classifier refuses every write to a `SPEC.md` until the operator approves it in the session, and it refuses a subagent's write even on the anchor-asserting render route. Write the memlog decision first, prepare a render script that asserts its anchors and has a `--check` mode, run the check, then ask the operator once for every Spec the change renders; the lead session runs the write.

**Why:** 2026-11-25 (eleven defect stories) and 2026-11-26 (PR #2398): renders stalled on denials until the operator allowed them.

**How to apply:** Batch all renders a change needs into one ask; never retry a denied render by another route.

**Source:** archive/.claude/memory/feedback/traps-met-adding-one-option-spelling-across-six-station-clis.md item (5), archive/.claude/memory/feedback/traps-met-closing-eleven-defect-stories-across-eight-station.md item (1)
