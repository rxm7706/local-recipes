---
type: epic
title: "Install on one machine, with or without the internet (pyforge-pipeline-workbench E06; PPLWKB-CAP-7, PPLWKB-CAP-10, PPLWKB-CAP-23)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-7, PPLWKB-CAP-10, PPLWKB-CAP-23]
okrs: [OKR-1]
invariants: [INV-2, INV-12, INV-16, INV-17, INV-18, INV-21, INV-30]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: high
---

# Install on one machine, with or without the internet (pyforge-pipeline-workbench E06; PPLWKB-CAP-7, PPLWKB-CAP-10, PPLWKB-CAP-23)

## Description

A release is one signed archive that a stranger can check, install and run, with the documentation that goes with it, on a machine with or without the internet. It is the PRD's `E06`, narrower than first drafted: `E22` brings the service up and `E21` keeps it up.

## Outcome

A team installs the product on a clean machine whose network is blocked, from one archive that it has checked, and reaches a finished sample run.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-1** Time to first run | Minutes from the install command to a finished sample run on a clean reference machine, downloads included | No shared install exists | 60 | 30 | 10 | Timed script on a clean machine, each release | E01, E06, E11, E22 |

## Invariants

The rules whose check first comes due here, or that this epic extends to a new act or way in. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-12 — Masked secrets: This epic shall keep the rule as the PRD states it.
- INV-16 — Append-only audit: This epic shall keep the rule as the PRD states it.
- INV-17 — No silent calls: This epic shall keep the rule as the PRD states it.
- INV-18 — Everything is open: This epic shall keep the rule as the PRD states it.
- INV-21 — A clean name: This epic shall keep the rule as the PRD states it.
- INV-30 — Every refusal explains itself: This epic shall keep the rule as the PRD states it.
- INV-2 — Fixed before start: This epic shall keep the rule as the PRD states it.

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. Story 192.11 counts the numbered PRD lines of release Prove against the tests and signed reviews at the end of that release. That count finds a line with nothing behind it, not a missed condition. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-23: WHERE a machine has no internet, the installer shall bring the service up from one signed archive. (E06)
- PPLWKB-CAP-7: IF a run's commit, package lock, parameters or pinned input is not fixed, THEN the run engine shall refuse it. (E01, INV-2)
- PPLWKB-CAP-10: WHEN the service refuses or ends something, the service shall name the reason and one next act. (INV-30)
- E06-L03 (PRD `E06` line 3): This epic shall meet the line on a loaded environment as the PRD states it. ← PPLWKB-CAP-23
- E06-L06 (PRD `E06` line 6): This epic shall meet the line on a signature that does not match as the PRD states it. ← PPLWKB-CAP-23
- E06-L07 (PRD `E06` line 7): This epic shall meet the line on the software bill of materials as the PRD states it. ← PPLWKB-CAP-23
- E06-L08 (PRD `E06` line 8): This epic shall meet the line on the guides of a release as the PRD states it. ← PPLWKB-CAP-23
- E06-L09 (PRD `E06` line 9): This epic shall meet the line on the tested Kedro releases as the PRD states it. ← PPLWKB-CAP-23
- E06-L10 (PRD `E06` line 10): This epic shall meet the line on what the archive carries as the PRD states it. ← PPLWKB-CAP-23
- E06-L11 (PRD `E06` line 11): This epic shall meet the line on the release key as the PRD states it. ← PPLWKB-CAP-23
- E06-L12 (PRD `E06` line 12): This epic shall meet the line on packing a project's environment as the PRD states it. ← PPLWKB-CAP-23
- E06-R01 (ruling 33; PRD, *Supported versions*): This epic shall meet the part on a `uv.lock` as the PRD states it. ← PPLWKB-CAP-7
- E06-M1 (OKR-1): This epic shall take the figure of OKR-1 as the PRD states it. ← PPLWKB-CAP-23
- PROVE-R01 (test design, gate `QG-003`): This epic shall meet the gate on the coverage of the release's lines and invariants as the test design states it. ← PPLWKB-CAP-23
- PROVE-R02 (test design, gate `QG-012`): This epic shall meet the gate on the proofs of release Prove as the test design states it. ← PPLWKB-CAP-23

## Done when

- A clean machine with its network blocked reaches a finished sample run from one archive, in the Passable band of Time to first run (OKR-1).
- A changed byte or another key stops the install before anything is changed (INV-30).
- The full test suite passes on a network that blocks and logs every host that nobody listed (INV-17).
- A project with a `uv.lock` runs (ruling 33).
- Each of the PRD's numbered lines under `E06`, the moved ones left out, has a passing check, and gate `QG-012` has its records.

## Boundaries

- Non-goal: the first install (`E22`) and upgrade, backup and restore (`E21`), which other epics carry.
- Non-goal: a cluster (`E11`); a server host other than Linux on x86-64; the public site (`E33`).
- Non-goal: publishing a release, which is the operator's act.
- Needs: `E08`, and `E21` of release Watch (PRD, `E06`).

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-7, PPLWKB-CAP-10, PPLWKB-CAP-23
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, rulings 33, 35, 41 and 62
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E06: Install on one machine, with or without the internet
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E06, and `pyforge-pipeline-workbench:AD-13`, `pyforge-pipeline-workbench:AD-54`, `pyforge-pipeline-workbench:AD-61`
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, section Key Flows, Flow 2
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/pyforge-pipeline-workbench-handoff.md, section Prove: E08, E06
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, section Exit Criteria, gate QG-012

## Notes

- Decision: 2026-12-25 — the operator asked for every release to be planned now, and to be checked and refined with each one ("All of it - I want to reach a point where the entire product and all releases and planning complete - we can always edit and enhance as we progress and check / refine with every release - e.g revisit at run ready"). These Stories are drafts: release Prove is revisited, in Story 191.1, before anything of it is built, and a Story may then be changed or dropped.
- Not carried here: PRD `E06` lines 1 and 2, which moved to `E22`, lines 3 and 4, and lines 4 and 5, which moved to `E21`, lines 1 and 6.
- Parked: OKR-2 — the PRD has it wait for outside teams; it is read six months after the product is first offered.
- Decision: 2026-12-25 — the Story for `uv.lock` (192.6), the load test at the reference load (192.10) and the close of the release (192.11) stand in this epic because it is the last of release Prove. No numbered line of the PRD holds them.
- Source conflict: the PRD has `uv.lock` before release Prove ends and gives it to no numbered line, and the spine leaves the epic that reads it to the product owner (*Explicitly deferred decisions*).
- Open question: `pyforge-pipeline-workbench`, the operator, before release Prove is revisited: who holds the release key and where it is kept, and where is its fingerprint published apart from the archive?
- Open question: `pyforge-pipeline-workbench`, the operator, before release Prove is revisited: where are the product's packages published (ruling 62)?
- Open question: `pyforge-pipeline-workbench`, the product owner, with the product manager, before release Prove is revisited: which epic reads `uv.lock` (ruling 33)?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Prove is revisited: by which way does an administrator pack and load an environment, and what does the service check of a packed file before it loads it?
- Open question: `pyforge-pipeline-workbench`, the architect, before release Prove is revisited: which run caps let the reference load start (`pyforge-pipeline-workbench:AD-22`)?
- Open question: `pyforge-pipeline-workbench`, steward and the operator, before release Prove is revisited: who runs the second machine of the load test?
- Open question: `pyforge-pipeline-workbench`, the product manager, with the test architect, before release Prove is revisited: which line holds the load test of gate `QG-012`? Story 178.12 builds its load seeder (ruling 76).
- Open question: `pyforge-pipeline-workbench`, the operator, before release Prove is revisited: who, that did not build the product, installs it from the guide?
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
