---
type: epic
title: "Use a project's secrets (pyforge-pipeline-workbench E20; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-15)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-15]
okrs: [OKR-10, OKR-12]
invariants: [INV-4, INV-7, INV-12, INV-16, INV-19, INV-20, INV-30, INV-31]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Use a project's secrets (pyforge-pipeline-workbench E20; PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-15)

## Description

A project owner saves the credential that fetches a private repository, and those that its pipelines need. A run gets them as Kedro credentials, with no file in the checkout. Nobody can read one back. It is the PRD's `E20`, split from `E01`.

## Outcome

A pipeline that needs a private repository or a token runs, and the token stands in no image, log or page.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-10** Estate pipelines | Pipelines of the reference project, out of 12, that run here with no change to their nodes and write the same outputs as on the host | 0 | 3 | 8 | 12 | Each pipeline run in both places against the same recorded answers of its outside sources, each release | E01, E19, E20 |
| **OKR-12** Started here | Share of the reference project's runs in a month that start from the page, a timer or the API, and not from a terminal or another job | 0% | 30% | 60% | 85% | The record, monthly from release Watch | E03, E18, E20, E21, E23, E31 |

## Invariants

The rules whose check first comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-7 — Refuse by default: This epic shall keep the rule as the PRD states it.
- INV-12 — Masked secrets: This epic shall keep the rule as the PRD states it.
- INV-16 — Append-only audit: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-20 — Behind a flag: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-31 — One look: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

Story 186.12 counts the numbered PRD lines of release Watch against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition.

- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- PPLWKB-CAP-11: The console shall let a person finish every step by keyboard or screen reader, in one look from the design's tokens. (INV-19, INV-31)
- PPLWKB-CAP-15: WHERE a project owner has saved a secret, the run engine shall give it to that project's runs alone, masked in every log. (E20, INV-12)
- E20-L01 (PRD `E20` line 1): This epic shall meet the line on the fetch of a private repository as the PRD states it. ← PPLWKB-CAP-15
- E20-L02 (PRD `E20` line 2): This epic shall meet the line on whose runs get a secret as the PRD states it. ← PPLWKB-CAP-15
- E20-L03 (PRD `E20` line 3): This epic shall meet the line on the name under which Kedro gets a secret as the PRD states it. ← PPLWKB-CAP-15
- E20-L04 (PRD `E20` line 4): This epic shall meet the line on a credential that nobody has set as the PRD states it. ← PPLWKB-CAP-15
- E20-L05 (PRD `E20` line 5): This epic shall meet the line on the encryption of stored secrets as the PRD states it. ← PPLWKB-CAP-15
- E20-L06 (PRD `E20` line 6): This epic shall meet the line on a secret that is too short as the PRD states it. ← PPLWKB-CAP-15
- E20-L07 (PRD `E20` line 7): This epic shall meet the line on containers that only read, build or draw as the PRD states it. ← PPLWKB-CAP-15
- E20-L08 (PRD `E20` line 8): This epic shall meet the line on secrets after a new repository address as the PRD states it. ← PPLWKB-CAP-15
- E20-M1 (OKR-10): This epic shall take the figure of OKR-10 as the PRD states it. ← PPLWKB-CAP-15

## Done when

- A private repository registers with a key made for it alone, and a pipeline that needs a token runs while the token stands in no image, log or page.
- No stored secret is readable in log text, an error, an image, the database or a page (INV-12).
- The scan, the keyboard walk and the signed screen-reader walks pass for every page this epic ships (INV-19; gate `QG-006`).
- Each of the PRD's 8 numbered lines under `E20` has a passing check (gate `QG-003`).

## Boundaries

- Non-goal: the refusal of a sensitive parameter in a request (`E03`); the block of a single commit, and roles (`E05`).
- Non-goal: a project secret that is a file, and a credential for a private package index in a build, which the spine defers until a project needs one.
- Until `E05` nobody can block a single commit: a commit that was fetched before a force-push took it off its branch can still run with the project's secrets while that branch is listed, and the one account can only take the whole branch off the list (rulings 29 and 42).
- The first release has no design that keeps secrets from whoever has taken over a part of the service (ruling 41).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-11, PPLWKB-CAP-15
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E20: Use a project's secrets
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E20, with the decisions that every epic keeps
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Threat model, and What this design does not protect against
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section State Patterns
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/wireframes/the-rest-of-the-map.html, the states psettings and register
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Watch: E02, E03, E20, E18, E21

## Notes

- Decision: 2026-12-25 — release Watch is cut into Stories at draft level; Story 182.1 revisits this epic before anything of it is built.
- Open question (product manager; before release Watch is revisited): whether an owner can remove a saved secret. The PRD says that an owner saves one.
- Open question (architect; before release Watch is revisited): how a run gets the value of a sensitive parameter that an owner keeps as a secret (`E03`, line 10; `pyforge-pipeline-workbench:AD-12`). Stories 183.7 and 184.3 rest on it.
- Deferred by the spine, *Explicitly deferred decisions*, owner `E20`: a credential for a private package index in a build, at the first project whose lock names one; and a secret that is a file, at the first catalog credential that needs one.
- Decision: 2026-12-25 — where a source is silent or two disagree, the entries follow the PRD, and a ruling where one speaks. This is the product owner's reading; whoever keeps the other document brings it into line, or says why not.
- Decision: 2026-12-25 — the sketches that the References name are redrawn when this epic is taken up (ruling 46). Until then the text of `EXPERIENCE.md` wins.
- Parked: OKR-12 — no Story of this epic takes its figure; Stories 185.7 and 185.8 count it.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
