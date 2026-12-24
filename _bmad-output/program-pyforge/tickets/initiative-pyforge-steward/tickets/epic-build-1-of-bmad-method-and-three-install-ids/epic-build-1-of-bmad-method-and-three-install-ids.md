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

Every environment that carries `bmad-method` locks 7.3.0 at build 1, and a test holds the module set's Skills CLI table to the lock. Steward's two writers of the skill tree, the BMAD apply and module provisioning, give the Skills CLI the ids `claude-code`, `devin` and `universal`; a restore from the lock with those ids leaves the tracked tree as it was. The upstream to-do list says what bmad-loop has to release before the estate takes its module record.

## Requirements

- STEWRD-CAP-213: Steward shall install the BMAD module set through the ids `claude-code`, `devin` and `universal`, the module set still naming each served harness.
- STEWRD-REQ-80 (FR-81): `pixi.lock` shall hold `bmad-method` at 7.3.0 build 1 or later, each record named in the module set's Skills CLI table. ← STEWRD-CAP-196
- STEWRD-REQ-81 (FR-82): WHEN Steward runs the Skills CLI, Steward shall pass the module set's install ids, never its harness names. ← STEWRD-CAP-213
- STEWRD-CAP-167: `docs/governance/pin-policy.yaml` shall declare every held package once, so the estate's library and BMAD pins move on one policy-driven, measured, repeatable path.

## Done when

- Stories 172.1 to 172.3 are done.
- `pixi.lock` holds no `bmad-method` record below 7.3.0 build 1, and the module set's Skills CLI table names each record the lock holds; the test that says so fails on the lock as it stood.
- Each Skills CLI call of the BMAD apply and of module provisioning carries the module set's install ids and no harness name; the tests that say so fail with the change reverted.
- A restore from the lock on a scratch clone, with the three ids, changes no tracked file.
- `upstream-todos-check` exits 0 with the bmad-loop item in the list.

## Boundaries

- Non-goal: running `bmad-install-all`, or `bmad-method install` with a module code that carries no ref, against the estate's tree (STEWRD-CAP-196); `recipes/bmad-method`; the suite members' pins; the adoption register.
- The three ids change what the Skills CLI is given, not the folders it lays: `.agents/skills/` stays the one real tree, with links in `.claude/skills/` and `.devin/skills/`.
- bmad-loop stays three skills at the tag `v0.13.2` with no module record; nothing here files or drafts an upstream issue.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
- dream — docs/dreams/pyforge-steward.md, the entry of 2026-12-23, "conda-forge's build 1 of bmad-method 7.3.0, and the operator rules how the estate installs"
