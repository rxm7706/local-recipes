---
type: epic
title: "Install on a cluster (pyforge-pipeline-workbench E11; PPLWKB-CAP-10, PPLWKB-CAP-36)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-10, PPLWKB-CAP-36]
okrs: [OKR-1, OKR-2, OKR-5]
invariants: [INV-2, INV-4, INV-5, INV-6, INV-9, INV-11, INV-17, INV-25, INV-26, INV-30]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Install on a cluster (pyforge-pipeline-workbench E11; PPLWKB-CAP-10, PPLWKB-CAP-36)

## Description

A platform engineer installs the service on Kubernetes from one chart, and runs spread over the cluster's machines. It is the PRD's `E11`. The spine leaves the way a job runs on a cluster to this epic, so its first Story decides it.

## Outcome

A team that has outgrown one machine runs on several, and a lost machine ends no other run.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-1** Time to first run | Minutes from the install command to a finished sample run on a clean reference machine, downloads included | No shared install exists | 60 | 30 | 10 | Timed script on a clean machine, each release | E01, E06, E11, E22 |
| **OKR-2** Outside teams | Teams outside the maintainers that ran their own project for 30 days and said so in public | 0 | 3 | 10 | 40 | Adopters file and issue tracker, six months after the product is first offered outside | E05, E06, E11, E12, E13, E14, E15, E24, E32, E33 |
| **OKR-5** Time to a true state | Longest time a run in the product's own container still shows `running` after its process is gone, counted while the service is up | No shared state exists | 5 min | 60 s | 15 s | Nightly test that kills processes; the administrator page | E01, E11 |

## Invariants

The rules whose check this epic runs on something new. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-2 — Fixed before start: This epic shall keep the rule as the PRD states it.
- INV-4 — Isolated runs: This epic shall keep the rule as the PRD states it.
- INV-5 — Limited runs: This epic shall keep the rule as the PRD states it.
- INV-6 — True end states: This epic shall keep the rule as the PRD states it.
- INV-9 — Facts come from the service: This epic shall keep the rule as the PRD states it.
- INV-11 — No shared defaults: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-25 — A plug-in admits what it weakens: This epic shall keep the rule as the PRD states it.
- INV-26 — No silent fallback: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-36: WHERE a team outgrows one machine, one chart shall install the service on a cluster and spread its runs. (E11)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- E11-L01 (PRD `E11` line 1): This epic shall meet the line on an existing database and identity provider as the PRD states it. ← PPLWKB-CAP-36
- E11-L02 (PRD `E11` line 2): This epic shall meet the line on a cluster without internet as the PRD states it. ← PPLWKB-CAP-36
- E11-M1 (OKR-5): This epic shall take the figure of OKR-5 as the PRD states it. ← PPLWKB-CAP-36
- E11-M2 (OKR-1): This epic shall take the figure of OKR-1 as the PRD states it. ← PPLWKB-CAP-36

## Done when

- A machine is taken away during a run, the run reaches a true end state, and other runs go on.
- The chart installs with an existing PostgreSQL server and an existing identity provider, and from a registry inside a network with no way out.
- The spine holds the decision on how a job runs on a cluster, and each run record names what the cluster weakens (INV-25).
- The times of OKR-1 and OKR-5 on a cluster stand on record beside their bands (proposed).
- Each of the PRD's 2 numbered lines under `E11` has a passing check.

## Boundaries

- Non-goal: a hosted service (PRD, *Never*); handing a run to Dagster or Airflow (`E23`, `E24`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-10, PPLWKB-CAP-36
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E11: Install on a cluster, and section Scope and non-goals, the table of the later releases
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E11, and section Explicitly deferred decisions, the row on a door without a shared host, with `pyforge-pipeline-workbench:AD-26` and the decisions that every epic keeps
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Optional Parts, the slot *Where a run executes*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Not in Scope

## Notes

- Decision: 2026-12-25 — this epic is cut into Stories as drafts, because the operator asked for all releases to be planned now. Story 204.1 reads each of them again, and no Story of release Grow is built before it.
- Decision: 2026-12-25 — the PRD gives this epic a trigger of its own, *a team that outgrows one machine*. Story 204.1 reads whether it has happened.
- Waits on `E06` (release Prove) and `E17` (release Repeat) because: the release archive and the offline install, and the seam for where a run executes, come from them.
- Source conflict: the spine has jobs run in rootless Podman in numbered slots, each part under an account of its own on one machine (`pyforge-pipeline-workbench:AD-8`, `pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-59`), and PRD `E11` has runs spread over a cluster from a chart. The spine puts the design off to `E11`.
- Decision: 2026-12-25 — the entries follow the PRD, and Story 207.1 decides the way before anything is built. This is the product owner's reading; whoever keeps the spine brings it into line.
- Open question: `pyforge-pipeline-workbench`, the operator, before release Grow is revisited: must a run on a cluster keep every guarantee of a run in the product's own container (INV-2, INV-4, INV-5, INV-6, INV-9, INV-17), or may it name a weakening? The PRD counts a cluster among the plug-ins of *Where a run executes*, and its *How far they reach* speaks of the product's own runner.
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: does the chart bring a database and a sign-in when none is given, and which PostgreSQL versions may a team's own server have (`pyforge-pipeline-workbench:AD-58`)?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: how is an install on a cluster upgraded, backed up and restored, and what holds its disk floor? No line of `E11` asks, and `E21` speaks of one machine.
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: may the machine that is taken away be one that runs the service or its database?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Grow is revisited: on which clean cluster is OKR-1 measured? The PRD names one reference machine and no reference cluster.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Grow is revisited: how do a release's images reach a registry inside a network, and how is their signature checked there (`pyforge-pipeline-workbench:AD-54`)?
- Open question: `pyforge-pipeline-workbench`, the designer, before release Grow is revisited: how does a cluster stand among the places where a run executes? The sketch of the parts page shows this machine, Dagster and Airflow.
- Open question: `pyforge-pipeline-workbench`, the test architect, before release Grow is revisited: which scenarios and which gates cover this epic? The test design of 2026-12-24 covers the first release alone (`test-design-qa.md`, *Not in Scope*), so no Story here names a scenario or a gate of it.
- Decision: 2026-12-25 — no Story of this epic records OKR-2, which the PRD reads from an adopters file and an issue tracker, six months after the product is first offered outside.
- Parked: OKR-2 — no Story of this epic takes its figure; the release's revisit decides where it is counted.
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
