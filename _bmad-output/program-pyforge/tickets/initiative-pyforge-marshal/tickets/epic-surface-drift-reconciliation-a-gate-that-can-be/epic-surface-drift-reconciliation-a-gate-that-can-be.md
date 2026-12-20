---
type: epic
title: "Surface drift reconciliation — a gate that can be cleared, a signal that can be trusted"
parent: initiative-pyforge-marshal
covers: [MARSHL-REQ-186, MARSHL-REQ-189, MARSHL-REQ-187, MARSHL-REQ-188, MARSHL-REQ-190, MARSHL-REQ-191, MARSHL-REQ-24, MARSHL-CAP-235, MARSHL-CAP-238, MARSHL-CAP-236, MARSHL-CAP-237, MARSHL-CAP-239, MARSHL-CAP-240, MARSHL-CAP-241]
sources: []
companions: []
after: []
status: done
risk: low
---

# Surface drift reconciliation — a gate that can be cleared, a signal that can be trusted

## Description

**Goal:** Repair the instrument Marshal already owns. `scripts/spec_surface_check.py` has
carried **61 findings on `main`** for weeks, and the repo is not 61 kinds of broken — the
detector makes its reconciliation claim at the wrong granularity, twice, so its verdict is
unactionable in one direction and untrustworthy in the other. Decomposes
`spec-surface-drift-reconciliation` (FR-164..FR-169).

**Reopened twice on 2026-08-09** — S-13.5, then S-13.6. S-13.1..S-13.4 took the gate to 0 findings; two days of
*using* it exposed a third instance of the same granularity error — a Spec that declares a
surface with no `.memlog.md` has an empty contract hash, so its contract can never move and
nothing reports it. Same instrument, same disease, same Spec: it belongs in this epic.

**Why the two fixes are one epic.** They are the same disease at two levels: baselines stamp
all-or-nothing when they should be per-spec; drift clears per-spec when it should be per-file.
Fixing one without the other leaves the gate either unclearable or untrustworthy, and the
finding-clearing stories need both levers.

**Sequenced, not parallel.** S-13.3 and S-13.4 exist to *use* the levers S-13.1/S-13.2 build;
running them first would mean clearing findings with the blanket tools this epic exists to
replace. S-13.5 needs both levers too — it disposes of seven drift-blind specs, which takes
the scoped stamp (S-13.1) to avoid blessing anyone else's drift, and the per-file rule
(S-13.2) to prove no `[drift]` was downgraded on the way. Every dependency is within-epic and
earlier — no forward-epic reference.

## Outcome

Goal: Repair the instrument Marshal already owns.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 13` (ledger key `epic-13`: done).
- Decision: 2026-12-19 (marshal Story 140.2, `tickets.py status` `order_conflict`): no Epic waits on this Epic and it declares no `after`; its place in the initiative's `tickets.toml` moves one later only because Epic 14, which Epic 7 waits on, now stands before Epic 7.
