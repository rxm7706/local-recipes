---
type: epic
title: "Learn the product from a public site (pyforge-pipeline-workbench E33; PPLWKB-CAP-39)"
parent: initiative-pyforge-steward
covers: [PPLWKB-CAP-39]
okrs: [OKR-2]
invariants: [INV-18, INV-19, INV-21, INV-23]
sources: [docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md]
after: []
refined: true
risk: medium
---

# Learn the product from a public site (pyforge-pipeline-workbench E33; PPLWKB-CAP-39)

## Description

A person or an agent who has never seen PyForge Pipeline Workbench reads, at one public address, what it does and does not do, how to install it and make a first run, what its main words mean, how to operate it, what isolation does not protect against, and what each release changed. The site is static pages, built from the product's folder. It is the PRD's `E33`, on the operator's ask of 2026-12-24 that documentation be part of the plan, in release Show. These Stories are drafts, and the release is revisited before any of them is built.

## Outcome

Somebody who was not there when the work was done can learn the product, install it and finish a sample run from the site alone.

## OKRs

The PRD's rows as written, without their links. Each band stays a proposal until its figure has been measured (ruling 35).

| Id | Measure | Today | Passable | Good | Excellent | Measured by, and when | Epics |
|---|---|---|---|---|---|---|---|
| **OKR-2** Outside teams | Teams outside the maintainers that ran their own project for 30 days and said so in public | 0 | 3 | 10 | 40 | Adopters file and issue tracker, six months after the product is first offered outside | E05, E06, E11, E12, E13, E14, E15, E24, E32, E33 |

## Requirements

Each line below, but the copies of the parent's `PPLWKB-CAP` lines and a line marked as this epic's own, binds the epic to what its brackets name in the PRD, the spine, the design, the test design or a ruling, as it is stated there. Those words govern, except where a Note of this epic decides a `Source conflict:`, or marks a part as parked or not carried here. The line here names the part, and states none of its figures or conditions.

A Story that covers a line owes all of what governs for that line or named part, whether or not its checks name each condition. Where several Stories cover the same line, they owe it together, and the one that comes last in the order of the store owes whatever the others' checks do not show. For conditions, the review of the last covering Story is the check.

- PPLWKB-CAP-39: WHEN a person who has never seen the product opens its public site, the site shall lead them to a finished sample run. (E33)
- E33-L01 (PRD `E33` line 1): This epic shall meet the line on how the site is built and what stands behind it as the PRD states it. ← PPLWKB-CAP-39
- E33-L02 (PRD `E33` line 2): This epic shall meet the line on the pages that the site has as the PRD states it. ← PPLWKB-CAP-39
- E33-L03 (PRD `E33` line 3): This epic shall meet the line on what the landing page says as the PRD states it. ← PPLWKB-CAP-39
- E33-L04 (PRD `E33` line 4): This epic shall meet the line on the sentence on the Kedro mark as the PRD states it. ← PPLWKB-CAP-39
- E33-L05 (PRD `E33` line 5): This epic shall meet the line on the notes of each release as the PRD states it. ← PPLWKB-CAP-39
- E33-L06 (PRD `E33` line 6): This epic shall meet the line on the index and the full text for agents as the PRD states it. ← PPLWKB-CAP-39
- E33-L07 (PRD `E33` line 7): This epic shall meet the line on a link that leads nowhere as the PRD states it. ← PPLWKB-CAP-39
- E33-L08 (PRD `E33` line 8): This epic shall meet the line on what the site loads and sets in a browser as the PRD states it. ← PPLWKB-CAP-39
- E33-L09 (PRD `E33` line 9): This epic shall meet the line on the accessibility of the site as the PRD states it. ← PPLWKB-CAP-39

## Invariants

The rules whose check comes due here. Rule and check stand in the PRD, section Invariants, and every other rule there holds too.

- INV-18 — Everything is open: This epic shall keep the rule as the PRD states it.
- INV-19 — Usable by keyboard and screen reader: This epic shall keep the rule as the PRD states it.
- INV-21 — A clean name: This epic shall keep the rule as the PRD states it.
- INV-23 — Nothing of the concept: This epic shall keep the rule as the PRD states it.

## Done when

- A person who did not build the product starts at the landing page and finishes a sample run with the site alone (PRD `E33`, *Done when*).
- An agent that gets only the address of `llms.txt` says what isolation does not protect against, and names the page that says so.
- Each of the PRD's 9 numbered lines under `E33` has a passing check or a signed record.

## Boundaries

- Non-goal: the page that an install makes about one project (`E28`); the estate's own pages, deck and poster, which are herald's; the guides inside each release, which `E06` ships and this site publishes.
- Non-goal: a hosted service, an account, a search service or any code that runs behind the pages.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements, PPLWKB-CAP-39
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E33: Learn the product from a public site
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section Capability map, the row E33, with `pyforge-pipeline-workbench:AD-56`
- stress test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prfaq-pyforge-pipeline-workbench-2026-12-23/prfaq-pyforge-pipeline-workbench.md
- workflow — .github/workflows/pages.yml, the estate's Pages workflow, read and not changed

## Notes

- Decision: 2026-12-25 — this epic is cut into draft Stories. Story 195.1 revisits the release before anything of it is built.
- Needs (PRD): `E06`, of release Prove, and two decisions: the name and the road to the public. The name is chosen (rulings 65 to 68) and its trademark search is owed; the public source is this repository until the cutover (rulings 60 and 63). The wait on the release before stands on Story 195.1.
- A designer draws, before release Show is revisited: the landing page, the frame of a documentation page with its way around, the reference page, the release notes, both themes if the site has them, and the narrow width. The design covers the console alone and has no sketch of the site; whether the site takes the console's tokens is the designer's to propose, since INV-31 binds the console. No screen is decided here.
- Parked: OKR-2 — it counts outside teams six months after the product is first offered, so no Story of this release can take it.
- Check for the host: `.github/workflows/pages.yml` of this repository says that it is the sole caller that deploys its Pages site.
- The estate's own pages about this product are herald's work, from the entry of 2026-12-24 in herald's Dream; this epic waits for none of it.
- Open question: `pyforge-pipeline-workbench`, the operator, with the owner of herald's publishing workflow, before release Show is revisited: where is the site published? The PRD proposes GitHub Pages or any other static host, and the one Pages site of this repository is already published by one workflow that is herald's. Does the product's site stand under it, on another host, or somewhere else, and at which address?
- Open question: `pyforge-pipeline-workbench`, the operator, before release Show is revisited: what is settled of the road to the public before the site is published: where outside changes are taken, and where the public source stands after the cutover (the PRD's decision table)? Where people report a security problem, and in what time a report is answered, is ruled (72).
- Open question: `pyforge-pipeline-workbench`, the operator, before release Show is revisited: is publishing the site the first offer of the product outside the estate? The PRD puts a second maintainer, outside evidence, a second decision on a taken-over component and the bar of OKR-10, OKR-11 and OKR-12 before that offer.
- Open question: `pyforge-pipeline-workbench`, the operator, before release Show is revisited: has a trademark search cleared the product's name? INV-21 wants a written name review before the first public package, and no register had been searched.
- Open question: `pyforge-pipeline-workbench`, the architect, before release Show is revisited: which program builds the static pages, held by the product's own lock, given that nothing in the folder reads a path outside it (`pyforge-pipeline-workbench:AD-56`)?
- Open question: `pyforge-pipeline-workbench`, the product manager, before release Show is revisited: does PRD `E33` line 7 bind a link to another site, and if so how is it checked when the test lane reaches no other host?
- Open question: `pyforge-pipeline-workbench`, the designer, before release Show is revisited: what does the public site look like, as the designer's list in these Notes names it?
- Decision: 2026-12-26 — canonical alignment: the requirement and constraint lines take the canonical names and the present tense on the operator's rulings (docs/governance/canonical-names.toml § rulings); every id is kept, and the memlog holds the decision for each line.
