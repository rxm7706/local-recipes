---
name: "regenerate-preflight-budgets-keeping-red-lane-rows"
description: "Regenerating preflight-budgets.toml: keep a red lane's old rows and carry only the header's comment lines"
metadata:
  type: feedback
---

When regenerating `docs/governance/preflight-budgets.toml` from journals, a red lane has no median: keep its old `[lanes]` and `[work]` rows. Carry only the comment lines of the old header, or `[defaults]` is declared twice.

**Why:** PR #2407 (2026-11-26).

**How to apply:** Parse the regenerated TOML before committing it.

**Source:** archive/.claude/memory/feedback/traps-met-in-the-second-pass-on-the-preflight-and-ci-time-20.md item (11)
