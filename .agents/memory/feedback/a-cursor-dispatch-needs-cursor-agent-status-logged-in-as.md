---
name: "a-cursor-dispatch-needs-cursor-agent-status-logged-in-as"
description: "On MRS-DISP-027 for cursor, run cursor-agent status; only 'Logged in as <account>' passes marshal's authcheck"
metadata:
  type: feedback
---

Marshal's cursor authcheck runs `cursor-agent status` and passes only when the output matches `Logged in as` (`authcheck_ok_pattern` in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/cursor.toml`). "Logged in (unable to fetch user details)" fails it: the profile is skipped with MRS-DISP-027, and when no other harness is allowed the dispatch stops at MRS-DISP-003 (nothing dispatchable).

**Why:** on 2026-10-31 a second launch of steward 118.1 was refused this way. It looked like a Cursor outage; it was the authcheck reading a half-working login.

**How to apply:** when MRS-DISP-027 names the cursor profile, run `cursor-agent status` and expect `Logged in as <account>`. Anything else is the operator's to fix with `cursor-agent login` until status names the account. Do not route around it with `--harness claude` on a station whose tier map pins Cursor models.
