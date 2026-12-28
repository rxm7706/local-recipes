---
type: epic
title: "The front door names the environment a roster station runs in (spec-pyforge-core CAP-11)"
parent: initiative-pyforge-marshal
covers: [CORE-CAP-11, MARSHL-REQ-226, CORE-CAP-18, MARSHL-REQ-272]
sources: []
companions: []
after: []
status: done
risk: low
---

# The front door names the environment a roster station runs in (spec-pyforge-core CORE-CAP-11)

## Description

Minted 2026-09-28 (evening) from the marshal Dream's entry of the same name (`spec-pyforge-core` is hosted here, as Epics 14, 52
and 63 were; its own Dream is archived into the marshal Dream). `pixi run -e pyforge-guild pyforge warden --help` answers
`unknown station 'warden'; known: doctor, herald, marshal, scribe, steward`, and atlas and mason answer the same: all three are
on the roster (`pyforge.core.roster.STATIONS`) and not installed in the Guild environment (warden on purpose, for its
`osv-scanner` range pin). A new epic because Epic 63 is `done`. **HARD boundaries:** `pyforge-core` stays a stdlib leaf and reads
no `pixi.toml` (the environment is the roster's long form); exit codes and the off-roster message are unchanged; no station is
installed or removed here (mason is `spec-pyforge-steward:STEWRD-CAP-161`, steward Story 72.1; atlas stays out of the Guild by steward's
2026-09-28 decision, like warden).

## Outcome

Minted 2026-09-28 (evening) from the marshal Dream's entry of the same name (`spec-pyforge-core` is hosted here, as Epics 14, 52 and 63 were; its own Dream is archived into the marshal Dream).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 71` (ledger key `epic-71`: done).
