---
id: 13
type: story
title: "The guide of release Run says how to install it, use it and what it does not do"
parent: epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes
covers: [DJKDRO-CAP-9, RUN-R06]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [10, '175.13', '176.22', '177.9']
refined: true
hitl: false
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The guide of release Run says how to install it, use it and what it does not do

## Description

A person who built none of it installs the service, sets it up and uses it from one guide. The guide also says what the service does not protect against, what its words do not promise, and what release Run lacks, such as a backup of its own.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the guide pass: one compares it with what the two packages define, and a planted command, setting, limit or exit code that the guide does not name makes the lane fail, and so does one that the guide names and the packages do not have; the guide is the one that 175.9 began, stands in the product's folder and comes with the release archive; in this order it gives the prerequisites, the install with the root step and the one with `--trial`, the first sign-in, the first project with its hosts, its limits and its input files, the first run and its receipt, a reporting token and the hook, and a prune; it names each setting and each limit with its default and says who can change it, and each exit code with what to do next; it says for each state of a run what it means, that "Checked" means the service saw a fact itself, and that neither a run that succeeded nor a "Checked" says that the result is right (INV-24); it says what the isolation does not protect against, in the words of the spine's list, that a secret which a project prints in another form is not caught, that whoever runs the database as its superuser can rewrite the audit (INV-16), and that no personal data may be put in until its removal is decided (ruling 112); it says that release Run has neither a backup nor an upgrade of its own, which come with release Watch (`E21`), and how a person puts a newer build of release Run over an install all the same: the service is stopped, the database and the kept files are copied, and the root step runs again with the newer build and keeps the data (174.23); it says how an install that was broken off is finished (175.9), and that the release carries digests and no signature before release Prove (`pyforge-pipeline-workbench:AD-54`); each command that the guide shows is run by a test, on the machine that it is meant for, and ends as the guide says; the notes of the release stand in a file of the folder, which the release's workflow (178.14) puts on the draft: they say that no personal data may be put in, because its removal beside a lasting record is not decided (ruling 112), name each field of the API that the build showed as changed (176.7), the two screen-reader walks that are waived (ruling 109) and what the isolation does not protect against, and say that the files carry digests and no signature before release Prove (`pyforge-pipeline-workbench:AD-54`); the guide says how to join and check an archive that comes in parts; the guide and the product's `README.md` say how the operator takes back a release that turns out bad (proposed): its notes say first that it is withdrawn, why, and which version to take, its files come off, its tag stays, and an install gets the fixed build as the guide says; on the disposable machine, `pixi run test-machine 178.13`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E06, line 8, section E21, and section Invariants, INV-16, INV-24 and INV-30
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, section What this design does not protect against, and `pyforge-pipeline-workbench:AD-54`
- guide — docs/how-to/plan-and-build-a-pyforge-product.md, section Design rules, *Claim nothing the product did not check*
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 85, 86, 99, 110 and 112

## Notes

- The three guides of a release, to install, to run and to use it, with a person who installs from them alone, are line 8 of `E06`, in release Prove. This is the one guide that release Run needs so that 178.15 can be done, and it covers no line of `E06`.
- 175.9, *One command installs the service, or names what the machine lacks*, begins the guide; 176.5, *A finished run reads as a receipt of all that it was given*, and 178.8, *An owner prunes versions after seeing what will go*, add to it.
- If `E19` moves to Watch, this Story moves to Epic 176 with its line.
