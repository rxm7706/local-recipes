---
type: epic
title: "The bmad-suite's lag is as visible as the core's"
parent: initiative-pyforge-doctor
covers: []
sources: []
companions: []
after: []
status: done
risk: low
---

# The bmad-suite's lag is as visible as the core's

## Description

Decomposes `spec-bmad-method-version-drift` **CAP-4** (added 2026-08-21, superseding the
former "core only" non-goal). Motivating evidence, from the live 6.10.0→6.11.0 upgrade
session: `bmad-loop` sat at 0.9.0 against upstream 0.11.0 — 0.9.0 hardcodes
`/bmad-dev-auto` and stalls every unattended session on BMAD ≥ 6.11 (upstream's 0.9.1 was
an emergency hotfix for exactly this) — while TEA lagged 1.19.1 vs 1.23.2 (1.19.1's
`tea-test-review` bin was published empty). None of it produced any ambient signal; Epic
10's detector watched only the core, and the suite's coordinated ecosystem waves (skill
rename, uv-run conversion, `persistent_facts`/AGENTS.md) went by invisibly until a human
checked. Steward's `spec-bmad-method-core-upgrade` (Epic 14 there, same day) owns acting on
the signal; this epic owns the signal.

## Outcome

Decomposes `spec-bmad-method-version-drift` CAP-4 (added 2026-08-21, superseding the former "core only" non-goal).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, section Requirements

## Notes

- Converted from v6 `## Epic 14` (ledger key `epic-14`: done).
