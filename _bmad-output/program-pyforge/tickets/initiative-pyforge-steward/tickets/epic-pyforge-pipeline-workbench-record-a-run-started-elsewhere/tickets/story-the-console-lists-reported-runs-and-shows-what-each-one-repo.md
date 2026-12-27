---
id: 5
type: story
title: "The console lists reported runs and shows what each one reported"
parent: epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere
covers: [PPLWKB-CAP-8, PPLWKB-CAP-10, PPLWKB-CAP-11, E16-L07]
invariants: [INV-19, INV-24, INV-31]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html]
after: [3, '174.33', '175.6']
refined: true
hitl: true
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The console lists reported runs and shows what each one reported

## Description

A person sees the runs that reported themselves in one list, and reads on the page of a run what it reported, what the service checked and what it cannot offer. The operator then looks at this first real page of `E16` a second time, before more pages follow.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the list of runs and of the page of a reported run, its marks among them, pass (this Story's part of `P0-004`, `P1-002` and `P1-023`); each reported run stands once in the list of runs, marked as reported; the page of a run shows what was reported of its commit, package lock, parameters, inputs, nodes, datasets and end, each fact marked, with `Checked` for observed and `Reported` for the rest, and of a failed run the node and the type of its error (INV-24); a result that a hook sends falsely reads as reported on the page and in the API's answer, and no page says that a run is going without the time it was last heard; the page of a reported run says that it offers no cancel, no log and no isolation, and while the run goes on that it is cancelled where it was started; a person is shown no run of a project that they may not see (`pyforge-pipeline-workbench:AD-44`); a person can read the list of runs and one run with every flag off, because reading carries none (ruling 82); the scan of each page, in both themes, finds nothing and the keyboard walk ends (INV-19); each page works with scripts off, live updates excepted, and no request leaves for another origin; the build check on the tokens passes (INV-31); the top bar gains the place Runs (ruling 89); a project's name in *Projects* leads to `/p/churn/`, the small page that a project has in release Run (`EXPERIENCE.md`, *Every place*; proposed), whose row of tabs holds only what works: at first Runs, with the runs of that project alone, and each later place of a project from the Story that builds it on; as the closing act of this Story the operator looks at this first real page of `E16` a second time, in both themes, before more pages follow (rulings 47 and 91), and says in a signed record in `evidence/<commit>/reviews/` of the product's folder whether the look stands or what changes; `pixi run check-record`, the command of 174.33, exits 0 on it; one reported run, opened by readers in two zones, shows each of its times as the reader's own clock time with its day, and the page names the zone (PRD `E22` line 11); `pixi run test 177.5`, the task of 174.1 in the product's folder, exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere/epic-pyforge-pipeline-workbench-record-a-run-started-elsewhere.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E16: Record a run started elsewhere, line 7, and section OKRs, The bar for the interface
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-18`, `pyforge-pipeline-workbench:AD-44` and `pyforge-pipeline-workbench:AD-51`
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios P0-004, P1-002 and P1-023
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/EXPERIENCE.md, sections State Patterns and Information Architecture
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/DESIGN.md, section Components
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/receipt.html, its state reported
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/mockups/watch.html, its state reported
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/ux-system-pyforge-pipeline-workbench-2026-12-23/ux-system-pyforge-pipeline-workbench.md, the table Sketches that are behind
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings, rulings 46 and 47

## Notes

- Unknown: The operator looks at the finished page, in both themes, before more pages follow (rulings 47 and 91).
- Operator, ruling 47: "Yes for now, look again".
- The first real page of `E16`. The designer redraws the sketches that the epic names when the epic is taken up (ruling 46), and until then the text of EXPERIENCE.md wins. The list of runs comes without the filters of `E03`.
- Its closing act also takes the question on this look off Stories 175.10, 175.12 and 175.13.
