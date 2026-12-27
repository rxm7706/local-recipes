---
title: "Naming study: pyforge-machine-setup"
template: naming
version: 1.1.0
status: draft
created: "2026-12-27"
updated: "2026-12-27"
sources:
  - docs/dreams/pyforge-machine-setup.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/naming-pyforge-knowledge-packs-2026-12-25/naming-pyforge-knowledge-packs.md
---

# Naming study: pyforge-machine-setup

## What the name must carry

1. That it is about a **computer**, not a project or a server.
2. That it **sets up and checks**. Neither word may promise more: not "sync", not "secure".
3. That it is one of the estate's products. The two before it have plain words with the brand's prefix, `pyforge-knowledge-packs` and
   `pyforge-pipeline-workbench`. For the first of them the operator set aside a list of forge words (2026-12-25).
4. One name for the package, the command, the folder, the tag and the Spec unit.

## Territories looked at

| Territory | Names | Judgment |
|---|---|---|
| The thing | `machine-setup`, `computer-setup`, `workstation-setup`, `dev-setup` | Plain. Each says what a person looks for |
| The state | `machine-ready`, `ready` | Shorter. Promises a state that the product only checks against a list |
| The journey | `onboard`, `first-day` | About people as much as computers; `onboard` is steward's word already |
| The forge | `anvil`, `bench`, `kit` | Set aside by the operator for the product before |
| The tool below | a name with `mise` or `pixi` | Another project's name, and it would be wrong when the layer below changes |

## Shortlist, looked up on 2026-12-27

Asked each registry for the exact name. 404 means that no project of that name exists there today. Nothing is reserved.

| Name | PyPI | conda-forge | npm | crates.io |
|---|---|---|---|---|
| **`pyforge-machine-setup`** | free | free | free | free |
| `pyforge-computer-setup` | free | free | free | free |
| `pyforge-workstation-setup` | free | free | free | free |
| `pyforge-machine-ready` | free | free | free | free |
| `pyforge-ready` | free | free | free | free |
| `machine-setup`, without the prefix | free | free | free | **taken** |

## First choice

**`pyforge-machine-setup`.** The operator used the words first: "setting up each
machine and operating system" (word 1 of the Dream). It fits the pattern of the two names before it. The command has the same name, and the import name is `pyforge_machine_setup`.

**What speaks against it.** It is long to type; a repository can give it a short task. "Machine" also means a virtual machine; the first line of the
README says "your computer". The estate has other words close to it: `machine-readiness.yaml` and `machine-baseline.toml` are steward's data. The folder and the prefix keep them apart.

**Second choice:** `pyforge-computer-setup`, if "machine" is read as a virtual machine by the first two people who try it.

## What not to call it

- "Sync": it keeps nothing in step by itself.
- "Vault" or "safe": it is no password manager.
- "Dotfiles": it is more than settings, and it is no general manager of them.

## Still to check

- A trademark search. The operator's rule of 2026-12-25: a search does not hold up building, and the name can change later.
- The names once more on the day of a publication (E09). Nothing is reserved until then.

## The operator's choice

Open. The plan is written on the first choice. A change before the first Story costs an edit of the plan. After release Match it also costs each computer a move of its state and copies, a new first line
for archives, and the skill's folder. The start-up lines do not carry the name (pyforge-machine-setup:AD-9). After release Share it costs each repository an edit too.
