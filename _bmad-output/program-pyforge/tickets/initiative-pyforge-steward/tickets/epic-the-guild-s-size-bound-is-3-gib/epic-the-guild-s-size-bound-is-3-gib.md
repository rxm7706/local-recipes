---
type: epic
title: "The Guild's size bound is 3 GiB (spec-pyforge-steward CAP-5 amended)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5]
sources: []
companions: []
after: []
status: done
risk: low
---

# The Guild's size bound is 3 GiB (spec-pyforge-steward STEWRD-CAP-5 amended)

## Description

Minted 2026-12-04 from the station Dream's entry of the same date ("The Guild's bound is 3 GiB, pytest stays current, and headroom-ai waits for filelock"), on the operator's ruling of that day ("increase limit to 3 gb"). The 2026-12-04 refresh left the Guild at 2,750 MiB against STEWRD-CAP-5's 2,560 MiB; 240 MiB of that is litellm, which headroom-ai pulls in from 0.40.0 on.
**HARD boundaries:**
- Only the Guild's bound moves; `cfe`'s 2.5 GiB bound (STEWRD-CAP-188) stays.
- No pin moves: pytest stays at its latest (ruling 2), and headroom-ai's floor waits for ibis-framework-core to accept filelock 4 (ruling 3).
- No flag (a chore).

## Outcome

Minted 2026-12-04 from the station Dream's entry of the same date ("The Guild's bound is 3 GiB, pytest stays current, and headroom-ai waits for filelock"), on the operator's ruling of that day ("increase limit to 3 gb").

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 163` (ledger key `epic-163`: done).
