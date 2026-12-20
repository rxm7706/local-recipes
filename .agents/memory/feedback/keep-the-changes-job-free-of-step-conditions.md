---
name: "keep-the-changes-job-free-of-step-conditions"
description: "Keep the changes job free of step if: and non-github expressions; compute matrix outputs in its filter step"
metadata:
  type: feedback
---

A matrix read from the changes job (`fromJSON(needs.changes.outputs.<x>_groups)`) works with the local preflight's CI selection, which runs the changes job's filter step to expand it. So keep that job free of a step `if:` and of expressions other than `github.*`: compute in the same filter step by reading back `$GITHUB_OUTPUT`. A dispatch diffs against the empty tree, so every output is true.

**Why:** PR #2448 (2026-11-28).

**How to apply:** After editing the changes job, run the preflight's selection and confirm the matrix expands.

**Source:** archive/.claude/memory/feedback/traps-met-fitting-the-station-tests-under-the-account-s-job.md item (3)
