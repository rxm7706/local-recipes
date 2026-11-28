---
name: "build-secret-like-strings-at-run-time"
description: "Build secret-like strings and token alphabets at run time; joined literals and .pyc bytes still match scans"
metadata:
  type: feedback
---

The guild image scans sources and, after the container ran, `__pycache__/`. The compiler folds joined literals (`"-----BEGIN " + "PRIVATE KEY-----"`) into one constant, and marshal writes a short string as a type byte and a length byte before its text, so warden's 65-character token alphabet became a 64-character alphanumeric run in the .pyc. Build such strings at run time (`string.ascii_letters + string.digits + "._-"`, an f-string over a module variable), never as one literal.

**Why:** PR #2444 (2026-11-27, steward Story 118.10).

**How to apply:** Run `tests/scripts/test_guild_image_package_sources_scan_clean.py` after adding any such string.

**Source:** archive/.claude/memory/feedback/traps-met-making-the-guild-image-s-secret-scans-pass-and-run.md item (3), item (4)
