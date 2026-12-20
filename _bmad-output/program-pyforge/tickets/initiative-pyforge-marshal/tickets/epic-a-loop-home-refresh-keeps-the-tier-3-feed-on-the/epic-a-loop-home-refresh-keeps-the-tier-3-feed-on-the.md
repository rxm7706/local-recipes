---
type: epic
title: "A loop-home refresh keeps the Tier-3 feed on the tracked ledger's keys"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-265, MARSHL-CAP-132, MARSHL-REQ-155, MARSHL-REQ-156, MARSHL-REQ-157]
sources: []
companions: []
after: []
status: done
risk: low
---

# A loop-home refresh keeps the Tier-3 feed on the tracked ledger's keys

## Description

Minted 2026-10-25 from the station Dream's entry of the same date (the refresh writes keys the ledger does not carry),
at the operator's direction "Do this task here: Find what writes truncated slugs into Tier-3 feeds". `marshal refresh`
regenerates every station's shared Tier-3 feed from `epics.md` through `sprint_plan.py generate`, whose slugs are cut at
60 characters and keep `_` and non-ASCII letters, so each long or unusual title gets a second key at `backlog` beside
the tracked ledger's `done` one. The 2026-10-25 refresh wrote 550 of them, and a bare `sprint-ledger-sync` copies them
into the tracked ledgers. A fix under MARSHL-CAP-265 and MARSHL-CAP-132 / MARSHL-CAP-134, so no CAP is minted and no flag is added. It is a
new epic because Epics 15 and 54 are done.
**HARD boundaries:**
- `sprint_plan.py` is installer-owned and is not changed.
- The feed sync never writes a tracked ledger; only `sprint-ledger-sync`'s promotion does.
- A key whose story number the tracked ledger lacks is never dropped; a re-key still goes through `--rekey`.

## Outcome

Minted 2026-10-25 from the station Dream's entry of the same date (the refresh writes keys the ledger does not carry), at the operator's direction "Do this task here: Find what writes truncated slugs into Tier-3 feeds".

## Requirements

- MARSHL-CAP-265: the hand ledger sync repairs unrelated feed drift itself and names every key it repaired
- MARSHL-CAP-132: Marshal shall report, for every discovered loop home, the commits it is behind `origin/main` on its `loop/pyforge-<slug>` root checkout
- MARSHL-REQ-155 (FR-133): Marshal shall report every loop home's distance from `main` with one command ← MARSHL-CAP-132
- MARSHL-REQ-156 (FR-134): `refresh` shall fast-forward only and refuse on a dirty worktree ← MARSHL-CAP-133
- MARSHL-REQ-157 (FR-135): `refresh` shall re-render the harness policy with `marshal config --write-harness-policy` as a checked step ← MARSHL-CAP-134

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-265 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 107` (ledger key `epic-107`: done).
