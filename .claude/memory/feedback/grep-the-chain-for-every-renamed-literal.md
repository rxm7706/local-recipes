---
name: "grep-the-chain-for-every-renamed-literal"
description: "Before claiming no capability text moves, grep SPEC.md, the PRD and the spine for every renamed literal"
metadata:
  type: feedback
---

A rename (entry point, command, module) can be named in capability text. Grep the station's `SPEC.md`, PRD and architecture spine for each old literal before saying the chain is unaffected; a hit needs a memlog decision and a render.

**Why:** PR #2399 (2026-11-26): mason CAP-37 named the old entry points and needed a render.

**How to apply:** `git grep -n '<old literal>' -- _bmad-output/projects/<station>/planning-artifacts` for each renamed name.

**Source:** archive/.claude/memory/feedback/traps-met-renaming-registration-names-across-four-packages-2.md item (3)
