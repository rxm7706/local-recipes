---
name: "operator-only-acts-open-on-2026-12-02"
description: "Five operator-only acts of the 2026-11-10 ranked list are still open; each has a ledger row only the operator closes"
metadata:
  type: project
---

Five acts from the ranked list of the 2026-11-10 session close are still open on 2026-12-02. Only the operator can close them; an agent names them and stops.

- Merge python-foundry commit 157e5e7 on B, the Frame ruling for Mason's station skill: `DW-mason-egm-2026-11-1`, status open.
- The credential a live warden fleet scan and an approved fix PR use: `DW-warden-egm-2026-11-1`, status open (verified 2026-11-11).
- The scheduled routine that republishes the claude.ai dossier artifact, and the `ci-status.json` refresh at each CI pause and resume: `DW-herald-egm-2026-11-01-1`, status open.
- The first real `start_loop` dispatch with `pyforge.steward.start_loop_dispatch` turned on: `DW-steward-119-4`, status open.
- The Story 118.3 Hetzner inputs (API token, DNS, the gitops deploy key and its inventory row, the live ruleset apply, an attended `deploy nic up --yes`): steward ledger key `118-3-...` at `backlog`.

**Why:** no hub listed these acts, so they were findable only in one operator's notes.

**How to apply:** before acting on one of these, read its ledger row's current status; never close one for the operator, and never flip a ledger `blocked` key.
