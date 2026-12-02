---
name: "deferred-work-promote-verbatim-id-needs-rename"
description: "Hand-promote a Tier-3 entry with a generic DW-<n> id under a station-scoped id; deferred_work_promote keeps it as is"
metadata:
  type: feedback
---

When `tier3-only-deferral` names a Tier-3 entry that carries a generic `DW-<n>` id (bmad-loop's own damping output, e.g. `DW-7`), do not promote it with `scripts/deferred_work_promote.py --fix`: its Story 8.7 path copies an already-identified entry into the tracked ledger with its id verbatim, so a generic id reaches the tracked ledger.

**Why:** bmad-loop numbers `DW-<n>` per ledger file (`next_seq`), so every station's Tier-3 file has its own `DW-7`; the vocabulary ruling the minter cites says bare `DW-1`...`DW-10` collide across ledgers by construction and every new id carries the station token. The detector's hint says to rename on promotion (the `tier3-only-deferral` message in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py`, for an id matching `^DW-\d+$`), but the promoter never renames (`_promote_project`). Done by hand on 2026-09-12 for mason's `DW-7` and scribe's `DW-5`/`DW-6`; the verbatim path was re-read on 2026-12-02.

**How to apply:** write the row into the station's `deferred-work-ledger.md` by hand under `DW-<station>-<story>[-n]`, the story derived from the entry's `source_spec:`. Copy `origin`, `location`, `source_spec`, `severity`, `summary`, `reason` and `status` verbatim; the matching summary is what lets the detector and the promoter treat the Tier-3 entry as already promoted.
