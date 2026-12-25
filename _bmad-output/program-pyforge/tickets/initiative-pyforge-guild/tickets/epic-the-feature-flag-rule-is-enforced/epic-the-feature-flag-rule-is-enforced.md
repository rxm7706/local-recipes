---
type: epic
title: "The feature-flag rule is enforced by the stations' work"
parent: initiative-pyforge-guild
covers: ["FTFLAG-CAP-1", "FTFLAG-CAP-2", "FTFLAG-CAP-3", "FTFLAG-CAP-4", "FTFLAG-CAP-5", "FTFLAG-CAP-6", "FTFLAG-CAP-7"]
sources: []
companions: []
after: []
refined: true
status: done
risk: low
---

# The feature-flag rule is enforced by the stations' work

## Description

Minted 2026-12-19 on operator ruling (dx), 'Guild epics per Spec (Recommended)', for the guild's Spec `feature-flag-governance` (owner Dream `docs/dreams/feature-flag-governance.md`). The guild has no station, package or code of its own: the stations built each mechanism that enforces its rules. Each entry of this epic is a ticket that names the station Story that built one mechanism and cites that Story's plan as its evidence, so that `tickets.py trace` can show each capability covered by the work that enforces it. No guild Story builds anything here.

## Outcome

A feature story carries a flag block or an exemption, a gate reds each violation, dispatch refuses a story the gate would red, and the one flag tree holds the overlays and metadata the rule reads.

## Requirements

- FTFLAG-CAP-1: Every `type: feature` story spec, and every v7 Story of `type: story` minted from 2026-12-24, shall carry a `flag:` block or a `flag-exempt:` value the roster lists.
- FTFLAG-CAP-2: A check in `scripts/` shall red each flag-rule violation: no block or exemption, an unlisted exemption, a stray or unread key, a stale flag.
- FTFLAG-CAP-3: Marshal shall consult the FTFLAG-CAP-2 gate in dispatch preflight and refuse a story the gate would red before any session starts.
- FTFLAG-CAP-4: `pyforge-testing-kit` shall ship a flag fixture and an ON/OFF parametrize helper for unit, integration and Playwright tests.
- FTFLAG-CAP-5: The one flag tree shall hold per-environment overlays and, in flagd `metadata`, each flag's owner, story key and lifecycle dates.
- FTFLAG-CAP-6: The `_bmad/custom/` overrides `bmad-agent-po.toml`, `bmad-agent-dev.toml` and `bmad-tea.toml` shall carry the author's, the builder's and TEA's flag mandates.
- FTFLAG-CAP-7: Doctor shall inventory each station's runtime-reachable capabilities against the flag tree, so each Smith can retrofit one flag per capability.

## Done when

- Each id this epic declares is covered by an entry that names the station Story that built the work and cites its done plan.
- The steward test `test_guild_covers_name_enforcing_work.py` finds no cover whose ticket names no enforcing work.

## Boundaries

- Non-goal: A guild Story that builds a mechanism; the stations built each one.
- Non-goal: A change to a guild requirement line, an id, a station ticket's status or a station plan.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md, section Requirements
- owner Dream — docs/dreams/feature-flag-governance.md

## Notes

- Decision: 2026-12-19 — operator ruling (dx), 'Guild epics per Spec (Recommended)': one epic for each guild Spec, each entry naming the station Story that built the mechanism, each entry's plan citing that Story's plan as evidence and moved to done through `tickets.py mark`.
- Evidence: the 13 entries read the stations' archived `epics.md` `FR/AD:` lines (each names the guild capability its Story realizes) and the stations' done plans.
