---
id: 16
type: story
title: "Release Run is published on GitHub, and the estate installs it"
parent: epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes
covers: [PPLWKB-CAP-9, RUN-R05]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, docs/dreams/pyforge-steward.md]
after: [15]
refined: true
hitl: true
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json", ".github/workflows/pyforge-pipeline-workbench*.yml", "docs/governance/ci-surfaces.yaml", "docs/reference/github-workflows.md"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# Release Run is published on GitHub, and the estate installs it

## Description

The operator sees that the search for the product's name is done, sets the release's tag, and the product's own workflow publishes the files that were rehearsed as a release on GitHub. The estate then installs what was published. Nobody outside the estate is offered it.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless a run finds a fault, and each fix made here comes with a test, after which 178.14 and 178.15 are done again; before anything is published two signed records stand in `evidence/<commit>/reviews/`, the trademark search for the product's name and the written name review of INV-21, and `pixi run check-record`, the command of 174.33, exits 0 on both (rulings 70, 100, 111 and 113); a search that finds another party's mark stops this Story, and the operator decides what follows; the tag `pyforge-pipeline-workbench-YYYY.M.D` stands on the commit that `gates.json` names (rulings 62 and 66); before the tag is set, the workflow of 178.14 is run once by hand, from a branch that stands at that commit, publishes nothing and ends with exit code 0; the run that the tag starts ends with exit code 0; that run makes a draft, which only who can write to the repository sees, with the notes that 178.13 wrote; the operator compares the digests in the draft with those of 178.15 and publishes it; a draft that is wrong is deleted, and the next try has a new version and a new tag, because a tag is never moved; before the tag is pushed the operator has put a ruleset named `product-release-tags` on this repository, which refuses to move or delete a tag `pyforge-pipeline-workbench-*` and lets nobody pass it, and the signed record of this Story says what the repository's own list of rulesets shows for it; the release stands on GitHub and in no package index (ruling 110), and is not marked as the repository's latest; it lists its files, each with its digest: the release archive, the packages of the service and of the client, and the guide; each has the digest of the one that 178.15 installed; no file is larger than GitHub takes for one file of a release, and where the archive is larger it comes in parts that the guide says how to join and check (proposed); the client's package, taken from the release, installs into a clean environment, and `pyforge-pipeline-workbench --version` exits 0 there and prints the version of the tag; somebody whom the operator names installs the published release on a machine of the estate, as root, with the one command of 175.9, and a signed record gives the address of the release, that of the run by hand, the date and the result, and names no person and no machine; `pixi run check-record` exits 0 on each record that this Story leaves

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes.md
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 62, 66, 70, 100 and 110 to 113
- dream — docs/dreams/pyforge-steward.md, *A product is built here, stands alone and moves as it is*
- guide — docs/how-to/plan-and-build-a-pyforge-product.md, section Release rules
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-21, and section E01, line 17
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-54`, and section What this design does not protect against

## Notes

- Unknown: The operator: has the trademark search cleared the name, does the written name review stand, do you set the tag, and who installs the release on which machine of the estate?
- Operator, ruling 110: "GitHub release only (Recommended)", line: "A tag pyforge-pipeline-workbench-YYYY.M.D with notes and built files on GitHub. Package indexes come with a later release, after the name search."
- Operator, ruling 111, on the trademark search: "Release Run (Recommended)", line: "The search is due before Run publishes anything." The search and the review are the operator's. They stop this Story alone, and no Story before it.
- 182.1, *Revisit release Watch before any of it is built*, waits for this Story.
