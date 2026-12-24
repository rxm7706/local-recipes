---
type: epic
title: "Build 1 of bmad-method, and three install ids (STEWRD-CAP-213)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-213, STEWRD-REQ-80, STEWRD-REQ-81, STEWRD-CAP-167]
sources: [docs/dreams/pyforge-steward.md]
companions: []
after: []
status: in-progress
risk: low
refined: true
---

# Build 1 of bmad-method, and three install ids (STEWRD-CAP-213)

## Description

Minted 2026-12-23 from the station Dream's entry of that date, "conda-forge's build 1 of bmad-method 7.3.0, and the operator rules how the estate installs". Build 1 adds a command, `bmad-install-all`, that run as shipped installs branch heads and brings back the two build skills the operator dropped. The operator ruled that the pinned path stays the only writer of the skill tree, that the lock moves to build 1, that three ids go to the Skills CLI while seven harnesses stay named, and that bmad-loop waits for its upstream.

## Outcome

Every environment that carries `bmad-method` locks 7.3.0 at build 1, and a test holds the module set's Skills CLI table to the lock. Where steward names agents to the Skills CLI (the BMAD apply's add form with its remove step, its restore form, module provisioning, and the command steward prints for a paste), it names `claude-code`, `devin` and `universal`; a restore from the lock with those ids leaves the tracked tree as it was. The upstream to-do list says what bmad-loop has to release before the estate takes its module record.

## Requirements

- STEWRD-CAP-213: Steward shall install the BMAD module set through the ids `claude-code`, `devin` and `universal`, the module set still naming each served harness.
- STEWRD-REQ-80 (FR-81): `pixi.lock` shall hold `bmad-method` at 7.3.0 build 1 or later, each record named in the module set's Skills CLI table. ← STEWRD-CAP-196
- STEWRD-REQ-81 (FR-82): WHEN Steward names agents to the Skills CLI, Steward shall name the module set's install ids and no other id. ← STEWRD-CAP-213
- STEWRD-CAP-167: `docs/governance/pin-policy.yaml` shall declare every held package once, so the estate's library and BMAD pins move on one policy-driven, measured, repeatable path.

## Done when

- Stories 172.1 to 172.3 are done.
- `pixi.lock` holds no `bmad-method` record below 7.3.0 build 1, and the module set's Skills CLI table names each record the lock holds; the test that says so fails on the lock as it stood.
- Each Skills CLI call that names agents (the BMAD apply's add, remove and restore steps, and module provisioning) carries the module set's install ids after `-a` and no other id; the add form, the restore form and module provisioning refuse a module set whose `install_ids` is missing, empty, no list, or holds an entry that is no id (an id is lower-case letters, digits and hyphens, a letter or a digit first); an entry that is no id does not stop what only lists or reports, and an `install_ids` that is no list stops every reader of the module set, as `source` and `harnesses` do; the tests that say so fail with the change reverted.
- A restore from the lock on a scratch clone, with the three ids, changes no tracked file.
- `upstream-todos-check` exits 0 with the bmad-loop item in the list.

## Boundaries

- Non-goal: running `bmad-install-all`, or `bmad-method install` with a module code that carries no ref, against the estate's tree (STEWRD-CAP-196); `recipes/bmad-method`; the suite members' pins; the adoption register.
- The three ids change what the Skills CLI is given, not the folders it lays: `.agents/skills/` stays the one real tree, with links in `.claude/skills/` and `.devin/skills/`.
- bmad-loop stays three skills at the tag `v0.13.2` with no module record; nothing here files or drafts an upstream issue.
- The apply's update form names no agent and reads no id: the Skills CLI's `update` takes no `-a` and picks its targets itself, as it did before this epic. DW-steward-172-2-1 holds what that leaves unchecked.
- Two of the seven harness names, `claude-code` and `devin`, are install ids too, so they do reach the CLI; the other five never do.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
- dream — docs/dreams/pyforge-steward.md, the entry of 2026-12-23, "conda-forge's build 1 of bmad-method 7.3.0, and the operator rules how the estate installs"
