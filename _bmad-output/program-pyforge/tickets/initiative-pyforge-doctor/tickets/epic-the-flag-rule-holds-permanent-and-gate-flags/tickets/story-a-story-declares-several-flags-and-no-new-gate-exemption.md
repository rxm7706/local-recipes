---
id: 2
type: story
title: "a story declares several flags and no new exemption"
parent: epic-the-flag-rule-holds-permanent-and-gate-flags
covers: [DOCTOR-CAP-124]
after: [1]
refined: true
hitl: false
risk: high
flag:
  key: pyforge.doctor.multi_key_flags
  provider: openfeature-file
  default: {production: on, staging: on, dev: on}
  scope: global
  fallback: "a Story declares one flag key"
  cleanup: permanent, no cleanup clock (decision 1 of 2026-12-29)
context: ["docs/dreams/pyforge-doctor.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-flag-rule-holds-permanent-and-gate-flags/epic-the-flag-rule-holds-permanent-and-gate-flags.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md"]
surface: ["scripts/flag_rule.py", "scripts/flag_gate_check.py", "tests/scripts/**", "docs/reference/story-spec-flag-block.md", "src/platform/config/flags.json", "src/platform/config/flag-overlays.json", "src/shared/packages/pyforge-core/**", "src/shared/packages/pyforge-doctor/**", "src/shared/packages/pyforge-marshal/**", "src/platform/tests/test_openfeature_file_flags.py", "docs/governance/guild-roster.json", "docs/governance/flag-rule-baseline.json", "scripts/flag_rule_baseline.py", "scripts/flag_inventory.py", "_bmad/custom/bmad-agent-po.toml", "_bmad/custom/bmad-agent-dev.toml", "_bmad/custom/bmad-tea.toml", ".agents/skills/bmad-agent-po/**", "docs/governance/bmad-override-dispositions.toml", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/.memlog.md", "scripts/.spec-surface-baseline.json", "_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/test-architecture.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-herald/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md"]
---

# a story declares several flags and no new exemption

## Description

One Story may declare several flag keys, and new Stories can no longer take a retired exemption.

A wrong grandfathering rule reds hundreds of existing Stories, so this is high risk.

## Requirements

- **DOCTOR-CAP-124 — several:** The flag rule shall accept several flag keys on one Story.
- **DOCTOR-CAP-124 — each:** The flag gate shall judge each key a Story declares.
- **DOCTOR-CAP-124 — retired:** IF a new Story carries `flag-exempt: detector-or-gate`, `no-new-user-surface`, `docs-only` or `standalone-product`, THEN the flag gate shall fail.
- **DOCTOR-CAP-124 — kept:** The flag gate shall accept a retired exemption on a Story that carried it before this Story landed.
- **DOCTOR-CAP-124 — mandate:** The Product Owner's flag mandate shall ask for a gate flag on a Story that adds a gate.
- **DOCTOR-CAP-124 — dispatch:** Marshal's dispatch shall consult every flag key a Story declares.

## Invariants & Boundaries

- Must not change: `_bmad/method/scripts/tickets.py`.
- Not in this Story: the later phases of the parallel-work effort.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| DOCTOR-CAP-124 several | a Story with two keys | the block is valid | unit test |
| DOCTOR-CAP-124 each | a landed Story whose second key is missing from the tree | the gate names that key | unit test |
| DOCTOR-CAP-124 retired | a new Story with each of the four retired exemptions | the gate fails | unit test |
| DOCTOR-CAP-124 kept | an existing Story with a retired exemption | the gate passes | unit test |
| DOCTOR-CAP-124 mandate | the rendered Product Owner skill | it asks for a gate flag | meta-test |
| DOCTOR-CAP-124 dispatch | a Story whose second key is invalid | dispatch refuses it | unit test |
| DOCTOR-CAP-124 flag states | `pyforge.doctor.multi_key_flags` in each of its states | each state behaves as declared | `src/shared/packages/pyforge-doctor/tests/unit/test_multi_key_flags_flag.py` |

Verify:

- DOCTOR-CAP-124 several: given a Story with two keys, the block is valid (unit test).
- DOCTOR-CAP-124 each: given a landed Story whose second key is missing from the tree, the gate names that key (unit test).
- DOCTOR-CAP-124 retired: given a new Story with each of the four retired exemptions, the gate fails (unit test).
- DOCTOR-CAP-124 kept: given an existing Story with a retired exemption, the gate passes (unit test).
- DOCTOR-CAP-124 mandate: given the rendered Product Owner skill, it asks for a gate flag (meta-test).
- DOCTOR-CAP-124 dispatch: given a Story whose second key is invalid, dispatch refuses it (unit test).
- DOCTOR-CAP-124 flag states: `src/shared/packages/pyforge-doctor/tests/unit/test_multi_key_flags_flag.py` runs `pyforge.doctor.multi_key_flags` in each of its states.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/tickets/epic-the-flag-rule-holds-permanent-and-gate-flags/epic-the-flag-rule-holds-permanent-and-gate-flags.md, Requirements
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/capabilities-pyforge-doctor/capabilities-pyforge-doctor.md, DOCTOR-CAP-124
- dream — docs/dreams/pyforge-doctor.md, 2026-12-29
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/architecture-pyforge-doctor-2026-07-25/architecture-pyforge-doctor-2026-07-25.md, Currency reconciliation — 2026-12-30 (parallel-work amendments)

## Notes

- The roster's session_denials rows stay unchanged.
- Beyond the criteria: count the existing Stories that carry a retired exemption before and after, and confirm none reds.
- Decision: 2026-12-29, operator: 'Retire no-new-user-surface, docs-only and standalone-product as flag exemptions for new stories.'
