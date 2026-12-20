---
name: "dispatch-claude-with-the-print-bg-wait-ceiling-off"
description: "Launch a Claude Code dispatch with CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0; the claude harness profile does not set it"
metadata:
  type: feedback
---

Export `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` in the shell that runs `marshal factory dispatch` (or a drain) whenever a session can land on the Claude Code harness. In print mode Claude Code terminates a session whose background tasks are still running after 600 s, mid-implementation.

**Why:** on 2026-09-19 marshal 51.3's session was terminated at that ceiling before its implementation subagent committed anything; the branch held only the spec's status flip, verification was green on an unchanged tree, and PR #1501 landed a story with no code (re-minted as 51.9). Story 51.4 (CAP-252) now judges a spec-only diff as no progress, so the same cut ends as a failed run instead of a hollow landing, which still wastes the run. The durable fix belongs in `src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/claude.toml`, which still sets no such key (`docs/dreams/pyforge-marshal.md`, 2026-09-19 entry); the harness launch copies the caller's environment.

**How to apply:** `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 pixi run -e pyforge-guild marshal factory dispatch <slug> <key>`. A station that dispatches only on Cursor does not need it.
