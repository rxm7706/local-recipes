---
type: epic
title: "The console's specs and archived pages follow the retired tier and the archive (spec-one-chain-per-station CAP-11)"
parent: initiative-pyforge-steward
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The console's specs and archived pages follow the retired tier and the archive (spec-one-chain-per-station CHNSTN-CAP-11)

## Description

Minted 2026-09-29 from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` STEWRD-CAP-11 (owner Dream
`docs/dreams/one-chain-per-station.md`, `owner: guild`). The CAP moves archived Dreams to `archive/docs/dreams/` and retires
`docs/specs/`. CHAIN-STANDARD §11 requires every reader to follow before the PR that moves its files. The host's front door
reads both: `/console/specs/` lists `docs/specs/*.md` stems, and `/console/archived/` lists every stem in `docs/dreams/`,
live or archived, which is wrong today and stays wrong after the move. Steward mints no CAP and registers no FR for this
story: the CAP is the Guild Spec's, enumerated here and in that Spec's `.memlog.md`, as doctor's relay epics do. This
reader was missed by the first reader set (doctor Epic 36, marshal Epic 75, herald Epic 33), so it gates the first station
fold PR as well as doctor Story 37.1. **HARD boundaries:**
- The surface IDs, URLs and page templates are unchanged.
- No file moves in this story.
- No station package is imported from `src/platform/` (`pap:AD-2`; the catalog reads tracked files only).

The story is a `fix`.

## Outcome

Minted 2026-09-29 from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` STEWRD-CAP-11 (owner Dream `docs/dreams/one-chain-per-station.md`, `owner: guild`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 77` (ledger key `epic-77`: done).
