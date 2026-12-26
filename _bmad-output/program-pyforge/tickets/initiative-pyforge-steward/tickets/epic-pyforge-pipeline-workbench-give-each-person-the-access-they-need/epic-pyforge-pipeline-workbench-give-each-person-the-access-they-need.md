---
type: epic
title: "Give each person the access they need (pyforge-pipeline-workbench E05; PPLWKB-CAP-3, PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-19, PPLWKB-CAP-40)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-3, PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-19, PPLWKB-CAP-40]
okrs: [OKR-2]
invariants: [INV-7, INV-8, INV-14, INV-16, INV-19, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Give each person the access they need (pyforge-pipeline-workbench E05; PPLWKB-CAP-3, PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-19, PPLWKB-CAP-40)

## Description

An administrator connects the team's identity provider, and grants the right to register projects to named people or groups. A project owner decides who may see a project, run it, or manage it, and which other projects may read its datasets. Scripts and orchestrators use the API with a token. It is the PRD's `E05`; the one local account is in `E22` (ruling 29). It belongs to release Repeat, and its Stories are drafts, revisited before anything of the release is built (187.1).

## Outcome

A person who leaves a group at the provider loses the matching access with no act in the product, and an owner decides who may see, run and manage a project.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-2** Outside teams | Teams outside the maintainers that ran their own project for 30 days and said so in public | 0 | 3 | 10 | 40 | Adopters file and issue tracker, six months after the product is first offered outside | E05, E06, E11, E12, E13, E14, E15, E24, E32, E33 |

## Invariants

The rules whose check comes due here, for what this epic builds. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-8 — One set of rules: This epic shall keep the rule as the PRD states it.
- INV-14 — Projects stay apart: This epic shall keep the rule as the PRD states it.
- INV-16 — Append-only audit: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. Story 190.7 counts the numbered PRD lines of release Repeat against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-19: WHEN a person leaves a group at the identity provider, the service shall withdraw the matching access with no act in the product. (E05)
- PPLWKB-CAP-3: IF a caller holds no grant on a project, THEN the service shall refuse every act by every way in. (E22, INV-7, INV-8)
- PPLWKB-CAP-4: The service shall record each act as an audit event that no role changes or deletes before its retention ends. (E22, INV-16)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- PPLWKB-CAP-40: WHILE an owner's block stands on a commit, the service shall refuse every new run of it, a replay and a timer's run included. (E05)
- E05-L01 (PRD `E05` line 1): This epic shall meet the line on sign-in through a configured identity provider as the PRD states it. ← PPLWKB-CAP-19
- E05-L04 (PRD `E05` line 4): This epic shall meet the line on the roles on a project as the PRD states it. ← PPLWKB-CAP-3
- E05-L05 (PRD `E05` line 5): This epic shall meet the line on reading a person's groups again as the PRD states it. ← PPLWKB-CAP-19
- E05-L06 (PRD `E05` line 6): This epic shall meet the line on the limits of a project's token as the PRD states it. ← PPLWKB-CAP-3
- E05-L07 (PRD `E05` line 7): This epic shall meet the line on a person whom the provider does not confirm as the PRD states it. ← PPLWKB-CAP-19
- E05-L08 (PRD `E05` line 8): This epic shall meet the line on open live pages after a lost grant as the PRD states it. ← PPLWKB-CAP-19
- E05-L09 (PRD `E05` line 9): This epic shall meet the line on answers for absent and unseen things as the PRD states it. ← PPLWKB-CAP-3
- E05-L10 (PRD `E05` line 10): This epic shall meet the line on who may register a project as the PRD states it. ← PPLWKB-CAP-3
- E05-L11 (PRD `E05` line 11): This epic shall meet the line on which commits may run as the PRD states it. ← PPLWKB-CAP-40
- E05-L12 (PRD `E05` line 12): This epic shall meet the line on the limit on run requests as the PRD states it. ← PPLWKB-CAP-3
- E05-L13 (PRD `E05` line 13): This epic shall meet the line on the audit events of grants as the PRD states it. ← PPLWKB-CAP-4
- E05-L14 (PRD `E05` line 14): This epic shall meet the line on the block of a commit as the PRD states it. ← PPLWKB-CAP-40
- E03-L09.2 (PRD `E03` line 9): This epic shall meet the part on a second person as the PRD states it. ← PPLWKB-CAP-3
- E18-L03.2 (PRD `E18` line 3): This epic shall meet the part on a timer of a provider's user as the PRD states it. ← PPLWKB-CAP-19
- E21-L04.2 (PRD `E21` line 4): This epic shall meet the part on an identity provider that does not answer as the PRD states it. ← PPLWKB-CAP-19
- REPEAT-R04 (test design, *Other proofs that come before a stage*): This epic shall meet the part on offline access from the estate's provider as the test design states it. ← PPLWKB-CAP-19
- REPEAT-R05 (test design, *Interworking & Regression*): This epic shall meet the part on a manual pass against the estate's own identity provider as the test design states it. ← PPLWKB-CAP-19

## Done when

- A person moved out of a group at the provider loses the matching access within the time in line 5, with no act in the product.
- Every act on a project is tried in each role by every way in, and each refusal says why (INV-7, INV-8, INV-30).
- No new run of a blocked commit starts from the page, the API or a timer; the refusal of a replay of one comes with `E07`.
- Each of the PRD's 12 numbered lines under `E05` that did not move has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: invitations and further local accounts, held until a team without an identity provider asks (ruling 29); the approver's role (`E09`); the export of a dataset (`E08`, `E27`); replay (`E07`).
- Non-goal: a design against a part of the service that somebody has taken over (ruling 41).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-3, PPLWKB-CAP-4, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-19, PPLWKB-CAP-40
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E05: Give each person the access they need
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E05
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections People and Agents and State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states `signin`, `setup`, `access` and `psettings`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Repeat: E04, E05, E07, E17

## Notes

- Decision: 2026-12-25 — this epic is cut into draft Stories with the rest of release Repeat (ruling 69). Nothing of it is built before 187.1 and, the PRD's Releases table asking it, before the store trial has been read (187.4); the proof of 188.1 builds nothing and may run beside the trial.
- Parked: OKR-2 — it waits for outside teams (PRD, *What counts while the estate is the only user*), so no Story takes its figure here.
- Not carried here: lines 2 and 3 moved to `E22`, lines 5 and 6; the part of line 6 on a person's tokens moved to `E22`, line 14. The export part of line 4 comes with the first export, in release Prove.
- Decision: 2026-12-25 — Story 188.3 keeps the three roles that PRD line 4 proposes and adds none. The spine leaves role names to this slicing; this is the product owner's reading of the PRD, not a ruling.
- Source conflict: the test design asks a manual pass against the estate's own identity provider before Repeat, and the sign-in that such a pass needs is built in Repeat. Story 188.15 makes the pass before the release is called done.
- Source conflict: the test design runs its destructive and outside-reaching cases on a machine with no route to a real network, and the proofs against the estate's provider need one.
- Waits on release Watch for the live pages (line 8), the timers and the secrets that the roles govern (line 4) and the timer of lines 11 and 14.
- Open question: `pyforge-pipeline-workbench`, steward, before release Repeat is revisited: does the estate's identity provider give this service offline access, and on which host is that proved (spine, open questions)?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Repeat is revisited: can a person or a group of the provider hold the administrator role on the install?
- Open question: `pyforge-pipeline-workbench`, this epic's owner, before release Repeat is revisited: is a role beyond viewer, runner and owner needed (spine, *Explicitly deferred decisions*)?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Repeat is revisited: who makes a project's token with more than the right to report, with which rights and where?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Repeat is revisited: does a timer's request, or a refused request, count against the limit of line 12?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Repeat is revisited: which claim names a person's groups, and how does a group lost at the provider close an open live page?
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
