---
name: "compare-path-prefixes-directly-in-python-314-hot-loops"
description: "In Python 3.14 hot loops compare a with_segments prefix instead of PurePath.relative_to or is_relative_to"
metadata:
  type: feedback
---

On Python 3.14, `PurePath.relative_to` and `is_relative_to` test `other in self.parents`, building every parent of a deep path. In a hot loop (105,354 calls) compare once: `path.with_segments(*path.parts[:len(base.parts)]) == base`, as `flag_rule.lexical_tail` does. First return None when one path is absolute and the other relative: a zero-part base otherwise matches every path.

**Why:** PR #2440 (2026-11-27, doctor Story 70.1).

**How to apply:** Profile before replacing; keep a test for the absolute/relative case.

**Source:** archive/.claude/memory/feedback/traps-met-speeding-the-flag-scripts-2026-11-27-pr-2440-docto.md item (2)
