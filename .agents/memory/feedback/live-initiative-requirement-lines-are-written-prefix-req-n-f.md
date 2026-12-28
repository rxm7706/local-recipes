---
name: "live-initiative-requirement-lines-are-written-prefix-req-n-f"
description: "A cover check treats a live requirement line as declared only when its pattern accepts the parenthetical FR tag"
metadata:
  type: feedback
---

Live initiative requirement lines are written `- PREFIX-REQ-n (FR-n):`. A cover check whose declared-id pattern requires the colon immediately after the number never treats those lines as declared, so a Story cover of a REQ id the epic lacks exits 0. The pattern must accept an optional parenthetical before the colon, and the suite must plant that live form. Measured 2026-12-28 on doctor Story 92.1: HEAD fd8a85b62 declared 0 REQ ids on every initiative; after the pattern accepted the parenthetical, atlas declared its live REQ id.

Enforcement: detector — scripts/story_covers_check.py
