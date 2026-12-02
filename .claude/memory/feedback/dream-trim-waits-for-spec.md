---
name: "dream-trim-waits-for-spec"
description: "Before trimming a planning doc flagged too long, read its own Realization log; trim a Dream only after its Spec exists"
metadata:
  type: feedback
---

Trim an oversized Dream only after its Spec exists to take the mechanism detail (tables, schemas, invariant lists land in Spec companions), and before restructuring any Dream, Spec or PRD flagged as too long, read the document's own tail (Realization log, changelog, latest decisions) for an ordering constraint and follow it over a task list's order.

**Why:** on 2026-08-01 a session plan put "trim the Dream" ahead of "derive its Spec" for a 652-line Dream (now `archive/docs/dreams/fidelity-enforcement.md`). The Dream's last Realization-log entry already said the trim waits for `bmad-spec` to give that detail a home, so nothing is dropped before it lands. Trimming first would have meant judging alone which dense sections were safe to cut, the call the author had deferred.

**How to apply:** read the artifact's tail before acting on a handoff note's "too long" flag, and re-sequence the task list to match what the artifact says. A folded section of a station Dream is never trimmed at all: it must stay a verbatim mirror of its archived Dream (doctor's fold-complete).
