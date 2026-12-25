---
name: "a-fix-forward-story-joins-its-done-epic"
description: "Add a fix-forward Story to the epic it belongs to even when that epic is done; never default to a new epic"
metadata:
  type: feedback
---

Operator ruling of 2026-10-04: a fix-forward Story goes into the epic it belongs to, even when that epic is `done` (marshal 85.4 under Epic 85, for example). Do not mint a new epic for it, and never present a new epic as the default: new epics clutter the Specs, sprints and ledger.

**Why:** before doctor Story 41.5, `sprint-ledger-sync` rolled the done epic up to `in-progress` for the new story and `ledger-regression` failed it as `done-key-regressed`, so fixes were pushed into new epics. Story 41.5, merged 2026-10-04 as "Merge pyforge-doctor/41-5 into main", added `epic_reopened_by_new_story` (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ledger.py`): an `epic-N` roll-up may move from `done` to `in-progress` when a new, not-done story of that epic arrives in the same change. Every other way out of `done`, and every story key, stays guarded.

**How to apply:** add the Story as an entry of the done epic's `tickets/tickets.toml` through `bmad-agent-po` (the store's `tickets.py add <epic folder>`), pull its Story file (`tickets.py pull <epic folder> <n>`), and read `tickets.py status` to see it. Never write a status on the epic by hand; a Story's status sits in its plan, or in its result file where it has no plan.

Enforcement: prose — this record
