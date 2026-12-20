---
name: "never-use-a-flag-that-may-ship-as-a-test-s-invalid-input"
description: "Never use a plausible future option as a test's invalid input; when it ships the test breaks for an unrelated reason"
metadata:
  type: feedback
---

A test that proves a command refuses a malformed or unknown form must not use an option someone may add later as that form. When the option ships, the test goes red for a reason unrelated to what it guards, often in another station's suite.

**Why:** on 2026-10-08 marshal 87.1 added `scripts/worktree_sweep.py --retire`; steward 85.7's session-denial tests had used `--retire` as the broken form and went red. The fixtures in `tests/scripts/test_session_denial_forms.py` now use `--retire-all`.

**How to apply:** pick a form no one will add (an obviously invalid token, a wrong type, a reserved name), and assert the refusal's reason, not only that something refused. When you add a flag, grep the tests of every station for it first (`git grep -n -- '--<flag>' -- '*/tests/*' tests/`).
