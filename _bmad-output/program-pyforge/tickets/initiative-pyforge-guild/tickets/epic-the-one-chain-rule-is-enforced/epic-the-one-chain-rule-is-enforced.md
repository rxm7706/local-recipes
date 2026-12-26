---
type: epic
title: "The one-chain-per-station rule is enforced by the stations' work"
parent: initiative-pyforge-guild
covers: ["CHNSTN-CAP-1", "CHNSTN-CAP-2", "CHNSTN-CAP-3", "CHNSTN-CAP-5", "CHNSTN-CAP-6", "CHNSTN-CAP-7", "CHNSTN-CAP-8", "CHNSTN-CAP-9", "CHNSTN-CAP-10", "CHNSTN-CAP-11"]
sources: []
companions: []
after: []
refined: true
status: done
risk: low
---

# The one-chain-per-station rule is enforced by the stations' work

## Description

Minted 2026-12-19 on operator ruling (dx), 'Guild epics per Spec (Recommended)', for the guild's Spec `one-chain-per-station` (owner Dream `docs/dreams/one-chain-per-station.md`). The guild has no station, package or code of its own: the stations built each mechanism that enforces its rules. Each entry of this epic is a ticket that names the station Story that built one mechanism and cites that Story's plan as its evidence, so that `tickets.py trace` can show each capability covered by the work that enforces it. No guild Story builds anything here.

## Outcome

Each station keeps one chain: a new folder needs an exemption, a requirement cites a defined capability, a fold is proven complete before its file moves, and the chain standard says what is true.

## Requirements

- CHNSTN-CAP-1: Each station chain shall take new work as a dated Dream section, memlog append, `CAP-n` and Story, and a new folder only with `fold-exemption:`.
- CHNSTN-CAP-2: A doctor source shall fail, in `detectors-ci`, any new Dream or Spec unit that lacks a valid `fold-exemption:`, judged against a dated baseline.
- CHNSTN-CAP-3: Each station fold shall rebase its chain to one current state across the four BMAD phases, numbered from 1 with no gaps.
- CHNSTN-CAP-5: Every PRD requirement shall cite one or more defined capabilities, never a Constraint, a Charter clause, an AD or a decision id.
- CHNSTN-CAP-6: Each of the eight station initiatives shall stay `in-progress`, `done` belonging to its epics, its Stories and its capabilities.
- CHNSTN-CAP-7: The steward initiative's memlog shall name the eight folded station Specs and this standard as B's starting five-fields and discipline.
- CHNSTN-CAP-8: The marshal fold shall execute CHNSTN-CAP-3 on `pyforge-marshal`: 58 Spec folders to 1, 55 Dreams to 1, PRD re-derived.
- CHNSTN-CAP-9: `CHAIN-STANDARD.md` shall hold the fleet's terms, each defined once, with their hierarchy, relations, sequence and the fold-PR checklist.
- CHNSTN-CAP-10: Any agent shall keep one chain per station by three verbs: lock, exemption and mop.
- CHNSTN-CAP-11: Each fold shall move what the fleet retires to `archive/<original path>`, preserving structure and deleting nothing (retired 2026-12-26: the folds are complete, no archive is kept).

## Done when

- Each id this epic declares is covered by an entry that names the station Story that built the work and cites its done plan.
- The steward test `test_guild_covers_name_enforcing_work.py` finds no cover whose ticket names no enforcing work.

## Boundaries

- Non-goal: A guild Story that builds a mechanism; the stations built each one.
- Non-goal: A change to a guild requirement line, an id, a station ticket's status or a station plan.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md, section Requirements
- owner Dream — docs/dreams/one-chain-per-station.md

## Notes

- Decision: 2026-12-19 — operator ruling (dx), 'Guild epics per Spec (Recommended)': one epic for each guild Spec, each entry naming the station Story that built the mechanism, each entry's plan citing that Story's plan as evidence and moved to done through `tickets.py mark`.
- Evidence: the 14 entries read the stations' `tickets.toml` `FR/AD:` lines (each names the guild capability its Story realizes) and the stations' done plans.
- Decision: 2026-12-26 — canonical alignment: the requirement lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
