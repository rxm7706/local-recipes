---
type: epic
title: "The drift script's legacy --specs report retires with its tier (spec-one-chain-per-station CAP-11)"
parent: initiative-pyforge-marshal
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The drift script's legacy --specs report retires with its tier (spec-one-chain-per-station CHNSTN-CAP-11)

## Description

Minted 2026-09-29 from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` MARSHL-CAP-11 (owner Dream
`docs/dreams/one-chain-per-station.md`, `owner: guild`). `docs/specs/` retires, and CHAIN-STANDARD §11 requires its readers
to follow before the PR that empties it (doctor Story 37.1). `scripts/bmad_drift_check.py --specs` reports each
`docs/specs/*.md` status and whether `CLAUDE.md` indexes it, and spec-surface puts the script on Marshal
(`spec-dream-to-code-model-self-verification`). Marshal mints no CAP and registers no FR for this story: the CAP is the Guild
Spec's, enumerated here and in that Spec's `.memlog.md`, as Epics 74 and 75 do. A new epic because Epic 75 carries a
different reader. **HARD boundaries:**
- The script's other modes (`--groundtruth`, `--fix`, `--json`, `--write-baseline`) are unchanged.
- The seed templates (`seed/templates/manifest.yaml`, `tiers.md.j2`, `dream-first-workflow.md.j2`) are unchanged: they teach
  Tier 1 to other repositories, and this ruling is this repository's.
- No file moves in this story. The `AGENTS.md` sentence that names `--specs` leaves in doctor Story 37.1.

Atlas Epic 26, steward Epic 77 and herald Epic 34 carry the other readers. The story is a `chore`.

## Outcome

Minted 2026-09-29 from `_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md` MARSHL-CAP-11 (owner Dream `docs/dreams/one-chain-per-station.md`, `owner: guild`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 76` (ledger key `epic-76`: done).
