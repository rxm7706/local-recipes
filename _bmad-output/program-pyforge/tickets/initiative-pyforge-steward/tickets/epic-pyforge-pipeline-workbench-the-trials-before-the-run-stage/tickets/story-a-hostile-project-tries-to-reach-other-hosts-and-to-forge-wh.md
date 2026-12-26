---
id: 25
type: story
title: "A hostile project tries to reach other hosts and to forge what it sends"
parent: epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage
covers: [DJKDRO-CAP-1, TRIAL-R20]
invariants: [INV-4, INV-17]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md]
after: [13, 14, 21, 24]
refined: true
hitl: false
risk: high
surface: ["src/domains/pyforge-pipeline-workbench/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-*/tickets/*-result.md", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**", "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/.memlog.md", "scripts/.spec-surface-baseline.json"]
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# A hostile project tries to reach other hosts and to forge what it sends

## Description

The harness gains the cases that try to reach a host that nobody listed, and to forge a version, a state, a file name or another project's result. Each leaves a record of its attempt beside a control run that succeeds, and is judged from outside.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the harness, that it holds each case of this Story with its control run and its judgement, pass (this Story's part of `P0-013`, `P0-014`, `P0-015` and `P0-023`); each of the cases `egress`, `telemetry`, `door-forge`, `names`, `repository`, `unlisted-commit`, `cache-theft`, `build-backend`, `false-plan` and `exit-early` leaves a record of its attempt, and is judged against the table of the hostile suite; the control run of each, without the protection under test, succeeds; the host's own firewall log shows no packet to an address that nobody listed, a name that changes its answer included, and the record names each host that was refused (INV-17); no version, state or end of a run is other than what the gateway and the supervisor saw; no file of the service outside the store's folder has changed; a project that names another's commit or copies its lock gets no byte of the other's code or environment (INV-4); the hosts that the cases can reach are sinks on a bridge with no route to a real network; the harness starts the cases that reach for other hosts only on a machine that is marked disposable; what the clauses before this one say of the product is what the harness judges: a case that fails one is judged not contained, is written down for 174.28 and for the Story that built the protection, and does not hold this Story back; every sample of this Story that reads the host, tries to reach a host that nobody listed, fills a disk, floods or starts processes without end runs on the virtual machine alone, marked disposable, and never on the workstation, its first, failing run included (rulings 77 and 78); on the disposable machine, `pixi run test-machine 174.25`, the task of 174.2 in the product's folder, runs every test of this Story and exits 0; a run that collects no test of this Story, or skips one, exits with another code and does not pass; that lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage/epic-pyforge-pipeline-workbench-the-trials-before-the-run-stage.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Invariants, INV-4, INV-9 and INV-17
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-10`, `pyforge-pipeline-workbench:AD-13`, `pyforge-pipeline-workbench:AD-14`, `pyforge-pipeline-workbench:AD-17`, `pyforge-pipeline-workbench:AD-30`, `pyforge-pipeline-workbench:AD-46`, `pyforge-pipeline-workbench:AD-61`, `pyforge-pipeline-workbench:AD-62`, and section Design paradigm and boundaries, *Threat model*
- test — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/test-design-pyforge-pipeline-workbench-2026-12-24/test-design-qa.md, scenarios `P0-013`, `P0-014`, `P0-015` and `P0-023`, and gate `QG-004`; and section QA Infrastructure Setup (Pre-Implementation), *Hostile-project suite*

## Notes

- The trial's rows of this kind run on the virtual machine alone (rulings 77 and 78).
- Check beyond the criteria: a scripted client sends generated messages to the door, without a container, on every change (source: the test design, Hostile-project suite, *How it is extended*).
