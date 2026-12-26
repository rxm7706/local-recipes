---
name: "a-memlog-event-line-that-begins-surface-reconcile-or-story-n"
description: "Word bookkeeping memlog lines 'Surface reconcile'; any other line is a decision the ticket must carry"
metadata:
  type: feedback
---

A memlog `(event)` line that begins `Surface reconcile` (or `Story N.M landed`) is bookkeeping: scribe's `test_live_tree_no_initiative_ticket_is_behind_its_memlog` ignores it (`_memlog_entry_is_bookkeeping` in `scripts/fleet_scan.py`). Any other line is a decision: an entry added since the commit that last changed the initiative ticket's requirement or invariant lines (those under `## Requirements` or `## Capabilities`, and under `## Invariants` or `## Constraints`) puts the ticket behind its memlog and reds that test until the lines carry the decision. The lines change only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first.

**Why:** hit eight times between 2026-09-27 and 2026-11-27: a bookkeeping entry worded as a decision reds the test and asks for a change of the ticket that nothing needs. A trailing `Surface reconcile` line trips neither that test nor chain-currency's spec-to-PRD edge. A deferred-work row is only for a correction blocked on a named thing, never a way around the test.

**How to apply:** 1. Word reconcile and bookkeeping lines 'Surface reconcile <date>: <paths> ...' (`docs/reference/agents-md-on-trigger.md:461` gives the append command). 2. For a decision, change the ticket's requirement or invariant lines through `bmad-agent-po` in the same change. 3. Before pushing, run scribe's `test_spec_not_behind_memlog.py` and read `pixi run -e pyforge-guild python scripts/chain_currency_sweep_check.py --project <slug> --json`: the sweep still judges a feeds edge whose two ends are files of their own.

