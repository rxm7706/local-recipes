---
name: "make-byte-comparison-tests-report-the-difference"
description: "Make a byte-comparison test report what differs, not only which path, so a one-off failure can be traced"
metadata:
  type: feedback
---

A byte-comparison test that names only a path cannot be traced after the fact. Herald's two-builds test failed once with only `pagefind/pagefind-entry.json` differing; its assertion now carries `pages_astro.differences_report`, which diffs the first few files, and that report later found the real cause (a Pagefind race).

**Why:** PR #2432 (2026-11-27, herald Story 62.1).

**How to apply:** Put a bounded diff in the assertion message of every equality test over files.

**Source:** archive/.claude/memory/feedback/traps-met-cutting-ci-s-checkout-and-pixi-setup-and-a-herald.md item (10)
