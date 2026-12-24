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

The module set gains `install_ids`, the three ids the Skills CLI is given (`claude-code`, `devin`, `universal`), beside `harnesses`, the seven names the estate serves. The BMAD apply's add form with its remove step, its restore form, module provisioning and the command steward prints for a paste read `install_ids` and name no other id; the add form, the restore form and module provisioning refuse a module set with no usable `install_ids`. The apply's update form names no agent and is as it was.

## Requirements

Verify: tests of the apply's add, remove and restore steps and of module provisioning fail with the change reverted and pass with it: each of those Skills CLI calls carries the install ids after `-a` and no other id, and the add form, the restore form and module provisioning refuse, before anything runs, a module set whose `install_ids` is missing, empty, no list, or holds an entry that is no id (lower-case letters, digits and hyphens, a letter or a digit first); an entry that is no id does not stop `steward provision --list-modules`, the hint for a module or the command steward prints; a test holds the live module set's ids to the folders the locked installer lays for them, which are the estate's three skill folders; a restore from the lock on a scratch clone, with the three ids, changes no tracked file; both steward suites and `skill-lock-check` exit 0

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-build-1-of-bmad-method-and-three-install-ids/epic-build-1-of-bmad-method-and-three-install-ids.md
