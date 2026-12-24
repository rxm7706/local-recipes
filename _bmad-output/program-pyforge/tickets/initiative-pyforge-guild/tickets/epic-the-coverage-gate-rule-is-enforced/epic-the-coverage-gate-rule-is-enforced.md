---
type: epic
title: "The coverage-gate independence rule is enforced by the stations' work"
parent: initiative-pyforge-guild
covers: ["GATCOV-CAP-1", "GATCOV-CAP-2", "GATCOV-CAP-3", "GATCOV-CAP-4"]
sources: []
companions: []
after: []
status: done
refined: true
risk: low
---

# The coverage-gate independence rule is enforced by the stations' work

## Description

Minted 2026-12-19 on operator ruling (dx), 'Guild epics per Spec (Recommended)', for the guild's Spec `coverage-gate-independence` (owner Dream `docs/dreams/coverage-gate-independence.md`). The guild has no station, package or code of its own: the stations built each mechanism that enforces its rules. Each entry of this epic is a ticket that names the station Story that built one mechanism and cites that Story's plan as its evidence, so that `tickets.py trace` can show each capability covered by the work that enforces it. No guild Story builds anything here.

## Outcome

No station evaluates the CI gate that judges it or holds the floor that binds it, and the gate's base names the remote-tracking ref.

## Requirements

- GATCOV-CAP-1: `coverage_gate.py` shall live outside every `pyforge.<station>` package, so no station governs the gate that judges it.
- GATCOV-CAP-2: A station shall not lower the thresholds `coverage_thresholds.toml` sets for it without the judging station's verdict.
- GATCOV-CAP-3: An import-linter contract shall forbid any `pyforge.<station>` module from evaluating that station's own CI gate.
- GATCOV-CAP-4: The base normalizer of `scripts/coverage_gates_ci.py` shall name `refs/remotes/origin/<name>` for a bare branch name and for `origin/<name>`, never a local branch or tag.

## Done when

- Each id this epic declares is covered by an entry that names the station Story that built the work and cites its done plan.
- The steward test `test_guild_covers_name_enforcing_work.py` finds no cover whose ticket names no enforcing work.

## Boundaries

- Non-goal: A guild Story that builds a mechanism; the stations built each one.
- Non-goal: A change to a guild requirement line, an id, a station ticket's status or a station plan.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md, section Requirements
- owner Dream — docs/dreams/coverage-gate-independence.md

## Notes

- Decision: 2026-12-19 — operator ruling (dx), 'Guild epics per Spec (Recommended)': one epic for each guild Spec, each entry naming the station Story that built the mechanism, each entry's plan citing that Story's plan as evidence and moved to done through `tickets.py mark`.
- Evidence: the 4 entries read the stations' archived `epics.md` `FR/AD:` lines (each names the guild capability its Story realizes) and the stations' done plans.
