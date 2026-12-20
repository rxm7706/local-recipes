---
type: epic
title: "Marshal reads a Deps field through one grammar (spec-pyforge-marshal CAP-187 and CAP-152; no capability text moves)"
parent: initiative-pyforge-marshal
covers: [MARSHL-CAP-152, MARSHL-CAP-187]
sources: []
companions: []
after: []
status: done
risk: low
---

# Marshal reads a Deps field through one grammar (spec-pyforge-marshal MARSHL-CAP-187 and MARSHL-CAP-152; no capability text moves)

## Description

Minted 2026-12-03 from the station Dream's entry of the same date, "marshal reads a story's Deps field through one grammar", on the operator's instruction of the same day ("Do this task here"). The independent review of the steward Epic 159 release found the gate and a serial queue's order reading a Deps field through two regexes: the fleet parser required the `S-` prefix, so the 207 Deps fields that write bare ids and no `S-` id read as no dependency in the queue's order, and 190 Stories gain edges. No capability text moves.

**HARD boundaries:**
- No capability text moves: MARSHL-CAP-187 (the drain's order never violates a declared Deps edge) and MARSHL-CAP-152 (fan-out reuses the shared dependency-graph helper, never a second topo-sort) are realized with no text change.
- One grammar, in `spec_deps`. `dispatch_fleet` keeps no Deps regex of its own; both parsers read a field through `parse_deps_field`.
- A live-tree test holds that the two parsers read every Story of every station's epics files alike, one holds the grammar to a floor of edges and pins steward Epic 159's chain, and two unit tests fail if either call site in `cli/dispatch.py` stops passing the station.
- Behaviour that changes, named: a bare id orders a serial queue as a prefixed one does, so a station's serial order can change where a Deps field names another backlog Story, and more edges can make a cycle among Stories that are all `backlog` (a serial queue falls back to ledger order for a cycle and its plan warns `MRS-DRAINPLAN-004`); the gate no longer counts a `station:`-qualified id as an id of its own station; with the owning station known, another station's name in front of an id makes it that station's id. A parse with no station reads such an id as the file's own, as the gate always did.
- Left as it was, and named: only the id directly after another station's name is skipped, so a list tail (`steward 157.3, 157.4`) and a version-like number in prose (`Python 3.14`) still read as own ids in both parsers (about 40 such ids across the fleet, 78 before), because a comma list after a station name is as often own ids as foreign ones; steward's restated `parse_deps_text` in `sprint_ledger_query.py` is another station's module with its own parity test and is not changed here.
- No flag: Story 138.1 is a fix (`spec-feature-flag-governance` Q1).
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

## Outcome

Minted 2026-12-03 from the station Dream's entry of the same date, "marshal reads a story's Deps field through one grammar", on the operator's instruction of the same day ("Do this task here").

## Requirements

- MARSHL-CAP-152: fan-out reuses the shared dependency-graph helper, never a second topo-sort
- MARSHL-CAP-187: `factory drain` dispatches in declared-dependency order, not raw ledger order

## Done when

- Every story of this epic is done and requirements MARSHL-CAP-152, MARSHL-CAP-187 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md, section Requirements

## Notes

- Converted from v6 `## Epic 138` (ledger key `epic-138`: done).
