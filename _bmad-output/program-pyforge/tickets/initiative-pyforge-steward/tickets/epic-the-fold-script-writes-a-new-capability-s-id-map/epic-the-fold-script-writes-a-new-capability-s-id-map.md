---
type: epic
title: "The id-map script writes a new capability's id-map row (STEWRD-CAP-201)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-201]
sources: []
companions: []
after: []
status: done
risk: low
---

# The id-map script writes a new capability's id-map row (STEWRD-CAP-201)

## Description

Minted 2026-12-19 from the station Dream's entry of that day ("A capability minted after the fold gets its id-map row from a sanctioned writer"), on operator ruling (ej) of that day: 'Build a row writer (Recommended)'. Every station's Specs are folded, so without that writer the id-map script writes no row for a capability minted since, `--repair` writes none, and `pyforge steward cutover plan` writes the capability ledger, never the id map; steward's cutover check then reports the new capability `unmapped-capability`, and the session hook refuses a hand edit of the map. This Epic gives the id-map script a mode that appends such a capability's row, read from its line on its initiative ticket. Epics 159 to 166 are done, and this is a new capability, not a fix to a capability of one of them, so it has an Epic of its own (a fix-forward Story joins its done Epic, as `.claude/memory/feedback/a-fix-forward-story-joins-its-done-epic.md` has it).

**HARD boundaries:**
- The writer appends rows and changes no other byte of the map: no row it did not write moves, and the prefix table, `dated_forms` and the head stay as they are.
- The map is written by the id-map script only; the session hook's `id_map` reason stays as it reads while its text is true.
- No capability number is minted, changed or renumbered by the writer: it writes the id the ticket's line holds.
- No `blocked` key of the capability ledger flips.

## Outcome

A capability minted after the fold gets its id-map row from the id-map script, so its id resolves and steward's cutover check passes on it.

## Requirements

- STEWRD-CAP-201: A newly minted capability shall have an id that resolves, `scripts/capability_id_map.py --append-row` writing its id-map row from its initiative's capability line.

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-201 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements
- Dream — docs/dreams/pyforge-steward.md, entry "2026-12-19 — A capability minted after the fold gets its id-map row from a sanctioned writer"

## Notes

- Minted 2026-12-19 with Story 167.1, which builds the writer; doctor's two capabilities minted after the fold (chain-completeness reading `Parked:` and `Dropped:` lines, and the folded-text exemption of status-body-consistency) needed it, and it has run for both: their rows, DOCTOR-CAP-108 and DOCTOR-CAP-109, were appended with `--append-row` (`3d9f1d5542`).
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
