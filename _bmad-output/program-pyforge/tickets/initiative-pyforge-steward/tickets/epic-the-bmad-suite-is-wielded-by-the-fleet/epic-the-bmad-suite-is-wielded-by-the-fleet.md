---
type: epic
title: "The bmad-suite is wielded by the fleet (spec-bmad-suite-lifecycle CAP-1..8)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-15, STEWRD-CAP-21, STEWRD-CAP-30, STEWRD-CAP-31, STEWRD-CAP-32, STEWRD-CAP-33, STEWRD-CAP-34, STEWRD-CAP-35, STEWRD-CAP-37]
sources: []
companions: []
after: []
status: done
risk: low
---

# The bmad-suite is wielded by the fleet (spec-bmad-suite-lifecycle CAP-1..8)

## Description

**Spec binding.** Decomposes `spec-bmad-suite-lifecycle` CAP-1..8 (Spec landed 2026-09-06 from
`docs/dreams/bmad-suite-lifecycle.md`; companions `adoption-register.md`, `release-cadence.md`;
PRD `prd-bmad-suite-lifecycle-2026-09-06` suite:FR-1..suite:FR-8; spine
`architecture-bmad-suite-lifecycle-2026-09-06` AD-1..AD-7). Operator decisions 2026-09-06: adopt
utility-skills, manticore (Herald), labs skill-by-skill, the eval-quality pilot; BMB beside skf;
TEA full adoption. **HARD boundaries:** provision by install class only — no hand copies, never
`cleanup-legacy.py`, never `bmad-module-skill-forge uninstall` (AD-1); one wielding station per
skill, routing in the persona skill + AGENTS block, never CLAUDE.md (AD-2); advisory lenses never
gate (AD-4); a repo mechanism is deleted only behind a recorded equivalence check (AD-5); kin
chains keep their mechanisms — this epic relays, never absorbs (AD-7). Station-side halves are
their own stories (marshal 31.x, doctor 20.x, warden 11.x, herald 18.x, scribe 7.1, atlas 24.1,
mason 14.1) and are named in each story's acceptance, never restated here.

## Outcome

Spec binding.

## Requirements

- STEWRD-CAP-15: Custom-module awareness
- STEWRD-CAP-21: Pipeline-truth report
- STEWRD-CAP-30: Adoption register governs wiring
- STEWRD-CAP-31: Module wave lands by install class
- STEWRD-CAP-32: Station routing
- STEWRD-CAP-33: TEA full adoption
- STEWRD-CAP-34: Manticore studio for Herald
- STEWRD-CAP-35: labs-skills by consent
- STEWRD-CAP-37: Release cadence is one runbook

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-15, STEWRD-CAP-21, STEWRD-CAP-30, STEWRD-CAP-31, STEWRD-CAP-32, STEWRD-CAP-33, STEWRD-CAP-34, STEWRD-CAP-35, STEWRD-CAP-37 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 46` (ledger key `epic-46`: done).
