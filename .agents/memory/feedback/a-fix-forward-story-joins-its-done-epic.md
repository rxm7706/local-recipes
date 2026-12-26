---
name: "a-fix-forward-story-joins-its-done-epic"
description: "Add a fix-forward Story to the epic it belongs to even when that epic is done; never default to a new epic"
metadata:
  type: feedback
---

Operator ruling of 2026-10-04: a fix-forward Story goes into the epic it belongs to, even when that epic is `done` (marshal 85.4 under Epic 85, for example). Do not mint a new epic for it, and never present a new epic as the default: new epics clutter the initiative tickets.

**Why:** a new epic for every fix hides which epic the fix belongs to, and an epic's status is read from its entries, so a new Story reopens a done epic with no edit of the epic.

**How to apply:** add the Story as an entry of the done epic's `tickets/tickets.toml` through `bmad-agent-po` (the store's `tickets.py add <epic folder>`), pull its Story file (`tickets.py pull <epic folder> <n>`), and read `tickets.py status` to see it. Never write a status on the epic by hand; a Story's status sits in its plan, or in its result file where it has no plan.

Enforcement: prose — this record
