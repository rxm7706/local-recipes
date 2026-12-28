---
name: "ticket-trace-check-fails-order-conflict-when-a-story-of-an-e"
description: "Keep a later-epic wait out of an earlier epic tickets.toml after list; ticket-trace reads it as order_conflict"
metadata:
  type: feedback
---

ticket-trace-check fails order_conflict when a Story of an earlier epic lists a wait on a Story of a later epic, because the earlier epic would then wait on the later epic. Keep that later-epic wait in the Story description, Notes and ready-to-build, and list the later epic as waiting on the earlier epic instead. Seen 2026-12-28: Story 227.6 tickets after stays [5]; Epic 236 after includes 227 because Story 236.2 waits on 227.6.

Enforcement: detector — ticket-trace-check
