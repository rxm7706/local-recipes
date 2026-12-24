---
id: 2
type: story
title: "the Skills CLI is given the module set's install ids"
parent: epic-build-1-of-bmad-method-and-three-install-ids
covers: [STEWRD-CAP-213, STEWRD-REQ-81]
after: []
refined: false
hitl: false
risk: low
---

# the Skills CLI is given the module set's install ids

## Description

The module set gains `install_ids`, the three ids the Skills CLI is given (`claude-code`, `devin`, `universal`), beside `harnesses`, the seven names the estate serves. The BMAD apply's add, remove and restore forms, module provisioning and the command steward prints for a paste read `install_ids`; none of them passes a harness name, and a module set with no `install_ids` is refused.

## Requirements

Verify: tests of the apply's three forms and of module provisioning fail with the change reverted and pass with it: each Skills CLI call carries the install ids after `-a` and no harness name, and a module set that names no install id is refused before anything runs; a test holds the live module set's ids to the folders the locked installer lays for them, which are the estate's three skill folders; a restore from the lock on a scratch clone, with the three ids, changes no tracked file; both steward suites and `skill-lock-check` exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-build-1-of-bmad-method-and-three-install-ids/epic-build-1-of-bmad-method-and-three-install-ids.md
