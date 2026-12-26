---
name: "guard-a-derived-overwrite-on-its-payload"
description: "Before a derived value overwrites a stored one, guard on the payload count, not on the container being non-empty"
metadata:
  type: feedback
---

When derived data replaces an existing entry, check that the derivation produced content, not merely a container. An empty derivation keeps the stored entry and warns.

**Why:** on 2026-07-25/26 deriving build lines from the planning files gave pyforge-atlas nine epics with zero stories, because its story headings did not have the form the parser expected. A guard of the form "if not epics" passed, and the derived line overwrote 32 real stories.

**How to apply:** when a derived value replaces a stored one, assert on the leaf count the consumer needs (stories, rows, keys), not on the outer list. On zero, keep the stored value and say why; a derivation that finds nothing is more often a parser mismatch than an empty project.
