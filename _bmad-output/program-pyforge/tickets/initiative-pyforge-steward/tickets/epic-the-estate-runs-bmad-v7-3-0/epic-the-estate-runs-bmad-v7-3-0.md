---
type: epic
title: "The estate runs BMAD v7.3.0 (STEWRD-CAP-196, STEWRD-CAP-209, STEWRD-CAP-210, STEWRD-CAP-211)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-196, STEWRD-CAP-209, STEWRD-CAP-210, STEWRD-CAP-211, STEWRD-REQ-76, STEWRD-REQ-77, STEWRD-REQ-78]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
status: done
risk: medium
refined: true
---

# The estate runs BMAD v7.3.0 (STEWRD-CAP-196, STEWRD-CAP-209, STEWRD-CAP-210, STEWRD-CAP-211)

## Description

Minted 2026-12-22 from the station Dream's entry of that date, "BMAD v7.3.0 is out, and the operator rules the full move: the install, the retired skills and the build settings". BMAD-METHOD released v7.3.0 on 2026-12-22 and the operator ruled the full move that day. This epic makes the upgrade duty remove what a target retires, installs the five modules at v7.3.0 with `bmad-distill` listed, and moves the team's build settings to `bmad-agent-dev`.

## Outcome

The module set, the lock and the installed skills name v7.3.0, and the skill that builds reads the team's settings.

## Requirements

- STEWRD-CAP-196: The estate shall move BMAD by changing the module set's refs and `bmad-method` >=7.3.0,<8 in one reviewed change, never by an installer choosing versions.
- STEWRD-CAP-209: WHEN a target release retires a skill, Steward's BMAD upgrade shall remove the skill's folder, its harness links and its lock row.
- STEWRD-CAP-210: Steward shall hold BMAD-METHOD's five modules at v7.3.0, with `bmad-distill` listed and the team's build settings under `bmad-agent-dev`.
- STEWRD-REQ-76 (FR-77): Steward's BMAD upgrade shall remove a retired skill's folder, harness links and lock row before its lock check. ← STEWRD-CAP-209
- STEWRD-REQ-77 (FR-78): The module set, the lock and the installed skills shall name v7.3.0, with the team's build settings in `bmad-agent-dev.toml`. ← STEWRD-CAP-210
- STEWRD-CAP-211: Steward's estate shall carry one build skill, `bmad-agent-dev`, and none of the deprecated build skills that v7.3.0 still ships.
- STEWRD-REQ-78 (FR-79): The module set, the lock and each harness shall list `bmad-agent-dev` and no other build skill. ← STEWRD-CAP-211

## Done when

- Stories 170.1 to 170.4 are done and STEWRD-CAP-196, STEWRD-CAP-209 and STEWRD-CAP-210 hold.
- Story 170.5 is done and STEWRD-CAP-211 holds: the estate carries neither deprecated build skill, and no live caller reads a file of either.

## Boundaries

- Non-goal: TEA, bmad-loop and Skill Forge, none of which moves here. Story 170.4 moves the `bmad-method` conda package to 7.3.0 after conda-forge published it (Dream, 2026-12-23).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
- dream — docs/dreams/pyforge-steward.md, 2026-12-22 and both entries of 2026-12-23

## Notes

- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
