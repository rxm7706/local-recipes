---
type: epic
title: "The flag rule holds permanent flags and gate flags (DOCTOR-CAP-124)"
parent: initiative-pyforge-doctor
covers: [DOCTOR-CAP-124]
sources: [docs/dreams/pyforge-doctor.md, docs/dreams/pyforge-steward.md, docs/dreams/feature-flag-governance.md]
companions: []
after: []
risk: high
refined: true
surface: ["scripts/flag_rule.py", "scripts/flag_gate_check.py", "tests/scripts/**", "docs/reference/story-spec-flag-block.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-core/**", "src/shared/packages/pyforge-testing-kit/**", "src/shared/packages/pyforge-doctor/**", "src/shared/packages/pyforge-marshal/**", "src/platform/tests/test_openfeature_file_flags.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "docs/governance/guild-roster.json", "docs/governance/flag-rule-baseline.json", "scripts/flag_rule_baseline.py", "scripts/flag_inventory.py", "_bmad/custom/bmad-agent-po.toml", "_bmad/custom/bmad-agent-dev.toml", "_bmad/custom/bmad-tea.toml", ".agents/skills/bmad-agent-po/**", "docs/governance/bmad-override-dispositions.toml", "scripts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/.memlog.md"]
updated: 2026-12-30
---

# The flag rule holds permanent flags and gate flags (DOCTOR-CAP-124)

## Description

Minted 2026-12-29 from the station Dream's entry of that date, "Doctor lays the flag groundwork and drops its stamping and sweep checks". Amended 2026-12-30: each gate reads a binary on/off switch from main. The flag rule gives every flag a 90-day clock, exempts gates, allows one key per Story and pins each key in hand-kept tables. This epic lays the groundwork that every later gate switch needs.

## Outcome

A Story can declare several permanent flags, and any runner can read a gate's on-or-off switch from main.

## Requirements

- DOCTOR-CAP-124: Doctor shall let the flag rule hold permanent flags, several keys per Story and one on-or-off switch per gate.

## Story Coverage Matrix

| Story | Slice | Requirements covered |
| --- | --- | --- |
| 96.1 | a permanent flag has no cleanup clock | DOCTOR-CAP-124 |
| 96.2 | a story declares several flags and no new exemption | DOCTOR-CAP-124 |
| 96.3 | flag registry checks derive from the registry | DOCTOR-CAP-124 |
| 96.4 | each gate reads one on-or-off switch from main | DOCTOR-CAP-124 |

## Done when

- Stories 96.1 to 96.4 are done, and DOCTOR-CAP-124 holds.
- flag-gate-check exits 0 on the finished tree.

## Boundaries

- Non-goal: Wiring every existing gate to its switch, which steward Epic 245 carries.
- Non-goal: Editing the session hook or the roster's denial rows.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/initiative-pyforge-doctor.md, DOCTOR-CAP-124
- dream — docs/dreams/pyforge-doctor.md, 2026-12-30
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-124
- dream — docs/dreams/pyforge-steward.md, 2026-12-30
- dream — docs/dreams/feature-flag-governance.md, 2026-12-30
- guild — _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/initiative-pyforge-guild.md, FTFLAG-CAP-1

## Notes

- Decision: 2026-12-29 — DOCTOR-CAP-124 declares the permanent flag `pyforge.doctor.permanent_flags`.
- Decision: 2026-12-29 — the flag groundwork lands before Phase 1. The permanent class comes first; the several-keys change and the derived checks build on it; the gate-flag reader needs both.
- Decision: 2026-12-29 — doctor builds this for the guild's flag rule, since the guild builds nothing itself. A guild entry records each Story once it is done.
- Decision: 2026-12-29 — the operator approved the wording of each Story, and each Story reads refined: true.
- Decision: 2026-12-30 — Story 96.1 stays as built. Stories 96.2 and 96.3 stay. Epic 96 is not skipped. Story 96.4 is rewritten so each gate reads one binary on/off switch from origin/main.
