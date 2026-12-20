---
title: "doctor Story 34.1: The flag rule has a closed exemption list, a rule-date baseline and one block shape"
ticket: 1
status: done
created: '2026-12-19'
---

# Plan: doctor Story 34.1: The flag rule has a closed exemption list, a rule-date baseline and one block shape

## Intent

**Problem:** the guild capability FTFLAG-CAP-1 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by doctor Story 34.1, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: doctor Story 34.1, "The flag rule has a closed exemption list, a rule-date baseline and one block shape".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-every-capability-ships-behind-a-flag-the-rule-th/tickets/story-the-flag-rule-has-a-closed-exemption-list-a-rule-plan.md` (its status reads `done`).
- The work that enforces the rule: `docs/governance/guild-roster.json` holds the closed `flag_exemptions` list, `docs/governance/flag-rule-baseline.json` the pre-rule population, and `scripts/flag_rule.py` the one flag-block shape.

## Covers (v7 ids)

- FTFLAG-CAP-1: Every story spec of `type: feature` minted on or after 2026-09-28 shall carry a `flag:` block or a `flag-exempt:` value from the roster's closed list.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.
