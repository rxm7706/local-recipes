---
id: 4
type: story
title: "The new project arrives as a pull request opened with the person's own rights"
parent: epic-pyforge-pipeline-workbench-start-a-project-from-a-template
covers: [DJKDRO-CAP-38, DJKDRO-CAP-10, E12-L01, E12-L02]
invariants: [INV-12, INV-17, INV-30]
context: [_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md]
after: [3]
refined: false
hitl: false
risk: high
flag-exempt: standalone-product   # its capability is switched by a flag of the product's own
---

# The new project arrives as a pull request opened with the person's own rights

## Description

The product delivers the new project as a pull request that the requesting person's own rights open. It never pushes to a shared branch.

## Requirements

Verify: Red first: each test that this Story adds is run and shown failing before the change that makes it pass, and a test that passes before that change is no proof of this Story. The tests of the delivery pass, against a git host that the test lane provides. The product puts the generated project on a new branch of its own and opens a pull request; it pushes to no shared branch, and in a repository whose default branch anyone may push to, that branch is unchanged (E12-L01); the pull request is opened with the requesting person's own rights, and a person without them is refused by the host, with the reason and one next act shown (E12-L02, INV-30); a host that is not listed is refused (INV-17); the service has no identity of its own on a git host, and no credential of the person stands in the record or in a log (INV-12); a sample that reaches a real git host runs on the virtual machine, marked disposable, and never on the workstation, against repositories made for the test; the test lane built the product's packages, installed them into a clean environment and ran from there

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-pyforge-pipeline-workbench-start-a-project-from-a-template/epic-pyforge-pipeline-workbench-start-a-project-from-a-template.md
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section E12: Start a project from a template, lines 1 and 2
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/arch-spine-pyforge-pipeline-workbench-2026-12-23/arch-spine-pyforge-pipeline-workbench-2026-12-23.md, `pyforge-pipeline-workbench:AD-46`
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-pipeline-workbench/prd-pyforge-pipeline-workbench-2026-12-23/prd-pyforge-pipeline-workbench-2026-12-23.md, section Deferred decisions and risks, Git hosts for pull requests

## Notes

- Unknown: the architect says how a person's own rights on a git host reach the service and are kept: `pyforge-pipeline-workbench:AD-46` gives each project a key or a token and the service no identity of its own, and neither is a person's; the product manager says into which repository and directory a new project goes, since a pull request needs a base branch; the owner of `E12` says which git hosts open pull requests (PRD recommends GitHub first, GitLab next); steward says which git host the tests use
- Needs the private repositories and secrets of `E20`, which the wait on Story 192.11 holds.
