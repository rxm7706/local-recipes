---
type: epic
title: "The Charter's constants have one home, and doctor reads it from there"
parent: initiative-pyforge-guild
covers: ["GLDCHR-CAP-3"]
sources: []
companions: []
after: []
refined: true
status: done
risk: low
---

# The Charter's constants have one home, and doctor reads it from there

## Description

Minted 2026-12-19 on operator ruling (dx), 'Guild epics per Spec (Recommended)', for the guild's Spec `pyforge-charter` (owner Dream `docs/dreams/pyforge-charter.md`). The guild has no station, package or code of its own: the stations built each mechanism that enforces its rules. Each entry of this epic is a ticket that names the station Story that built one mechanism and cites that Story's plan as its evidence, so that `tickets.py trace` can show each capability covered by the work that enforces it. No guild Story builds anything here.

## Outcome

Every value the Charter fixes is declared once, in the guild roster, and doctor reads it from there.

## Requirements

- GLDCHR-CAP-3: Every reader of a value the Charter fixes (stations, `guild` Dreams, Dream statuses, types) shall take it from `docs/governance/guild-roster.json`.

## Done when

- Each id this epic declares is covered by an entry that names the station Story that built the work and cites its done plan.
- The steward test `test_guild_covers_name_enforcing_work.py` finds no cover whose ticket names no enforcing work.

## Boundaries

- Non-goal: A guild Story that builds a mechanism; the stations built each one.
- Non-goal: A change to a guild requirement line, an id, a station ticket's status or a station plan.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md, section Requirements
- owner Dream — docs/dreams/pyforge-charter.md

## Notes

- Decision: 2026-12-19 — operator ruling (dx), 'Guild epics per Spec (Recommended)': one epic for each guild Spec, each entry naming the station Story that built the mechanism, each entry's plan citing that Story's plan as evidence and moved to done through `tickets.py mark`.
- Evidence: the 1 entries read the stations' archived `epics.md` `FR/AD:` lines (each names the guild capability its Story realizes) and the stations' done plans.
