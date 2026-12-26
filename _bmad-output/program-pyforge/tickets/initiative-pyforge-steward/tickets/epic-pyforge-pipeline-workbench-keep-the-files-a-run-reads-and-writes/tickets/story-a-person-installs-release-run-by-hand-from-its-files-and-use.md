---
id: 15
type: story
title: "A person installs release Run by hand from its files and uses it"
parent: epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes
covers: [PPLWKB-CAP-9, RUN-R04]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, docs/dreams/pyforge-pipeline-workbench.md]
after: [14]
refined: true
hitl: true
risk: medium
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A person installs release Run by hand from its files and uses it

## Description

The operator, or a person the operator names, takes the files that passed the gates, installs them on a clean machine by the guide alone, and does the work of release Run once by hand. What goes wrong is mended before anything is published.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. This Story adds no test of its own unless the rehearsal finds a fault; each fix comes with a test, after which the gates of 178.14 pass again at the new commit and the rehearsal is done again from its first step; the person takes the files that `pixi run build-release` (175.9) wrote at the commit of the gates, whose digests `gates.json` holds, on the disposable machine restored to a snapshot that holds the prerequisites alone, follows the guide of 178.13 and nothing else, and sets nothing by hand that the guide does not name; the person installs the service with one command, makes the one account, registers the reference project, reads beside the upload that no personal data may be put in (ruling 112), uploads the four input files, runs `seed_gaps` to `succeeded` and reads its receipt, starts and cancels a second run, sees a run that reported itself in the same list, prunes one version after its preview, and runs the installer again, which changes nothing (ruling 86); the person breaks a second install off halfway and finishes it by the same command, and puts a build with a higher version over the first install as the guide says, after which the account, the project, the runs and the versions are still there; a signed record in `evidence/<commit>/reviews/` gives the commit, the date, the digest of each file, and each step with what the guide said and what happened, and it names no person and no machine; `pixi run check-record`, the command of 174.33, exits 0 on that record; `pixi run test`, the task of 174.1 in the product's folder, exits 0 at the commit that the record names; once a fault has given this Story a test, `pixi run test 178.15` exits 0 too, and a run that then collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes/epic-pyforge-pipeline-workbench-keep-the-files-a-run-reads-and-writes.md
- guide — docs/how-to/plan-and-build-a-pyforge-product.md, section When building may start, level 1, line 3
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E22, section E19, and section Scope and non-goals, the row Run
- dream — docs/dreams/pyforge-pipeline-workbench.md, section Operator rulings (2026-12-23), rulings 86, 112 and 113

## Notes

- Unknown: The operator says who installs and uses the release by hand, and signs the record.
- Releases Run and Prove each have a rehearsal: 192.9 is that of Prove.
