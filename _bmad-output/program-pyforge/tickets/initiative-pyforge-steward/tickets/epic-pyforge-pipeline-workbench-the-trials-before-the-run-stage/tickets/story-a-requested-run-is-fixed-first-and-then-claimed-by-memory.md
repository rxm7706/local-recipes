---
id: 17
type: story
title: "A requested run is fixed first, and then claimed by memory"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R15, TRIAL-R15.2]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [7, 15, 16]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A requested run is fixed first, and then claimed by memory

## Description

A requested run is fixed under one digest before it waits, so nothing that it depends on moves between the request and the start. The supervisor then claims queued runs by the memory that is free, and starts no job without room for every quota.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the fixed request, of the claim by memory and by room on the disk, and of the fields that a request may not set pass (this Story's part of `P0-025`, `P1-010` and `P1-015`); the stored request holds to `fixed-request.schema.json`, which requires each field that `pyforge-pipeline-workbench:AD-15` names: the commit with its repository address and branch, the archive, lock and image digests, the pipeline, the Kedro configuration, the effective parameters without the values of sensitive ones, the owner-set variables, the names and change times of secrets, the limits, the listed hosts, the parts, the trigger, whether it keeps data and a version id for each pinned input, and its SHA-256 is the request digest; a branch that moves and an owner-set variable that changes after the request do not reach the run, which gets the commit and the value that were fixed; a request without a commit, without a package lock or without a version of a pinned input is refused, and the refusal says which is missing; a request that carries parameter values is refused; a carried dataset and a cache get their version when the run is claimed, and it stands beside the request, whose digest stays the same; on a machine of 16 GB a fourth run with the default limits stays queued and says that it waits for memory, and no smaller run behind it is claimed before it; a request that asks for more than the whole memory budget is refused and names the budget; the stored request holds the project's limits, and a run whose disk limit an administrator has raised gets the user id whose quota is the ceiling; while the free space on the disk of the runs cannot hold the quotas and the log limits of all live jobs and of the next one, the supervisor starts no job, a run, a fetch, a build or a check alike, and a queued run says that it waits for space (`pyforge-pipeline-workbench:AD-9`); a request that sets requester, state, time or result is refused, one case for each field (INV-9, `P1-015`); at the claim the supervisor checks the requester's grant, the branch and the listed hosts again: a grant or a branch that the test suite has taken away ends the run as `cancelled`, and a host that has left the list is dropped and named in the record (`pyforge-pipeline-workbench:AD-15`); a test that fills a real disk runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (ruling 77); on the disposable machine, `pixi run test-machine 174.17`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E01: Run a pipeline from a page, lines 2, 13, 15 and 21; and section Invariants, INV-2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-9`, `pyforge-pipeline-workbench:AD-15`, `pyforge-pipeline-workbench:AD-22`, `pyforge-pipeline-workbench:AD-24`, section Design paradigm and boundaries, *Run states*, and section Contract index
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios `P0-025`, `P1-010` and `P1-015`

## Notes

- The disk row of the containment trial leans on that rule. The floor of the service's own disk, and the words on the page, are 176.12, *No run starts when a disk has no room for it*.
- Check beyond the criteria: a run that waits for the count of its person, project or install is passed over, and one that waits for memory is not (source: `pyforge-pipeline-workbench:AD-22`).
