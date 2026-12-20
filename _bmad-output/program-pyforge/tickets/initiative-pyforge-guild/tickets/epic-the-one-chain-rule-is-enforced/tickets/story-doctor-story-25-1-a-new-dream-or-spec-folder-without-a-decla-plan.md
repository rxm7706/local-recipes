---
title: "doctor Story 25.1: A new Dream or Spec folder without a declared exemption is a finding"
ticket: 1
status: done
created: '2026-12-19'
---

# Plan: doctor Story 25.1: A new Dream or Spec folder without a declared exemption is a finding

## Intent

**Problem:** the guild capability CHNSTN-CAP-1, CHNSTN-CAP-2, CHNSTN-CAP-10 must show covered, under `tickets.py trace`, by the work that enforces it. The guild initiative builds nothing itself.

**Approach:** none is built here. The work was built by doctor Story 25.1, not by a guild Story; this entry records it. Operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', is why the record is an entry of a guild epic.

## Evidence

- Built by: doctor Story 25.1, "A new Dream or Spec folder without a declared exemption is a finding".
- That Story's plan: `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-one-chain-per-station-the-sprawl-gate-the-fr-che/tickets/story-a-new-dream-or-spec-folder-without-a-declared-ex-plan.md` (its status reads `done`).
- The work that enforces the rule: `gather_chain_sprawl` in `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py` (the `chain-sprawl-check` task, run in `detectors-ci`) fails a new Dream or Spec folder without a valid `fold-exemption:`, judged against `docs/governance/chain-sprawl-baseline.json`. The `lock` and `exemption` verbs of CHNSTN-CAP-10 are this check; its `mop` verb is section 7 of `CHAIN-STANDARD.md`.

## Covers (v7 ids)

- CHNSTN-CAP-1: Each station chain shall take new work as a dated Dream section, memlog append, `CAP-n` and Story, and a new folder only with `fold-exemption:`.
- CHNSTN-CAP-2: A doctor source shall fail, in `detectors-ci`, any new Dream or Spec folder that lacks a valid `fold-exemption:`, judged against a dated baseline.
- CHNSTN-CAP-10: Any agent shall keep one chain per station by three verbs: lock, exemption and mop.

## Result

No `baseline_revision` is written or inferred in this plan. The work stands as the station Story's plan records it; this plan adds only the cover.
