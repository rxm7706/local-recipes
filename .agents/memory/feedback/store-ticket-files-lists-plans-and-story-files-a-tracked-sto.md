---
name: "store-ticket-files-lists-plans-and-story-files-a-tracked-sto"
description: "store.ticket_files leaves story-<slug>-bookkeeping.md out of the ticket listing"
metadata:
  type: feedback
---

store.ticket_files lists plans and story files. A tracked story-<slug>-bookkeeping.md has no frontmatter. If ticket_files lists it, flag_gate_check judges it as a loose spec and detectors-ci fails flag-missing. Skip bookkeeping files in ticket_files.

Enforcement: detector — flag_gate_check
