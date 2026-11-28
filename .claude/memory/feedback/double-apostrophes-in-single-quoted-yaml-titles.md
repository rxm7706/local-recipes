---
name: "double-apostrophes-in-single-quoted-yaml-titles"
description: "Double an apostrophe inside a single-quoted story-spec YAML title; flag-gate misreports the invalid YAML"
metadata:
  type: feedback
---

An apostrophe inside a single-quoted `title:` in a story spec's frontmatter makes the YAML invalid. flag-gate-check then reports it as `flag-missing` or 'not valid YAML', which reads like a missing `flag:` block. Write `'the station''s title'`.

**Why:** PR #2405 (2026-11-26) chased a flag-missing finding that was a quoting error; PR #2400 met it again the same day.

**How to apply:** When flag-gate reports a story spec, parse its frontmatter with a YAML reader before adding a flag block.

**Source:** archive/.claude/memory/feedback/traps-met-cutting-the-preflight-and-ci-time-2026-11-26-branc.md item (8), archive/.claude/memory/feedback/traps-met-renaming-and-then-removing-a-cli-spelling-2026-11.md item (6)
