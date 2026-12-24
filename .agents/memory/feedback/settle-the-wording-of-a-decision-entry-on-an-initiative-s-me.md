---
name: "settle-the-wording-of-a-decision-entry-on-an-initiative-s-me"
description: "Settle a memlog decision entry's wording before its commit; never edit a committed entry"
metadata:
  type: feedback
---

Settle the wording of a `(decision)` entry on an initiative's `.memlog.md` before the commit that carries it. A memlog is append-only, and scribe's `test_live_tree_no_initiative_ticket_is_behind_its_memlog` compares each entry's whole line: an edited entry is absent from the memlog as it stood when the ticket's requirement or invariant lines last changed, so the test reads it as a new decision that the lines have not followed, and reds.

**Why:** the rule is `behind_entries` in `src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py`: an entry of the working-tree memlog that the memlog at that commit does not hold, and that is not bookkeeping, is behind. Which lines are bookkeeping is in the record `a-memlog-event-line-that-begins-surface-reconcile-or-story-n`.

**How to apply:** 1. Before committing a decision entry, read it once more for its wording, its names and what a public page may say. 2. Never edit a committed entry, except on an operator ruling. To correct one, append a `(correction)` entry and move the ticket's requirement or invariant lines through `bmad-agent-po` in the same commit or a later one; lines committed before the entry do not count. 3. A correction of wording alone has no line to move, so the test stays red on it: that is the cost of settling the wording late, and the reason for step 1.

Enforcement: detector — src/shared/packages/pyforge-scribe/tests/meta/test_spec_not_behind_memlog.py
