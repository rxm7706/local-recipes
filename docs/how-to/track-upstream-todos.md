---
sources:
  - docs/foundry/upstream-todos.yaml
  - scripts/upstream_todos_check.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-consolidates-one-laptop-sbom-one-cont/tickets/story-upstream-to-dos-are-tracked-in-the-repo-and-only-plan.md
verified: 2026-12-27
---

# How to Track Upstream To-Dos

PyForge records upstream work **in this repository only**. Agents may propose items and write paste-ready drafts; **only the operator** files issues, marks them tracking, resolves them, or retires them (Story 85.8 outward-write denials).

## Read the registry

- **Registry:** `docs/foundry/upstream-todos.yaml` — one `items[]` entry per upstream gap or session finding.
- **Drafts:** `docs/foundry/upstream-drafts/<id>.md` — five sections (`## Title` … `## What resolution unblocks here`) ready to paste into GitHub.

Every item says who has to act, in `fix_kind`:

| `fix_kind` | What clears the item |
|---|---|
| `source` | The project itself releases a change; conda-forge then packages it |
| `feedstock` | conda-forge rebuilds or corrects its package, or packages it for the first time; the project needs no change |
| `ours` | Our own act, such as closing a pull request the operator opened |

When a change in the project and a change to a recipe would both work, name the one that has to come first.

The operator's ruling of 2026-12-24 covers three cases:

- A cap that conda-forge copies from the project is `source`.
- A dependency or a cap that a recipe adds on its own is `feedstock`.
- `ours` is for an item that no release and no recipe change would clear.

This page reads the ruling one step further, in words that are not the operator's. Where a recipe adds a dependency or a
cap on its own, the item stays `feedstock` even when a release of another project would clear it too, because the project
that the recipe packages needs no change. `refresh-langchainhub-packaging` is such an item.

For a fault in a project's code that a recipe could patch round, where neither change has to come first, this page gives
no rule.

A `feedstock` item's `target.repo` is the conda-forge feedstock whose change would clear the item. A package that
conda-forge does not hold yet has no feedstock, so a `feedstock` item about it names conda-forge's staged-recipes
repository instead. A `target` of kind `pr-close`, which closes a pull request of ours, goes with `ours`.

The check holds two of these things, and reports an item that breaks one:

- the `target.repo` of a `feedstock` item is the staged-recipes repository, or is named like a feedstock: it begins
  `conda-forge/` and ends `-feedstock`;
- a `pr-close` target goes with `ours`.

It does not hold that the target is the right recipe: an item aimed at another package's feedstock passes. Nor does it
hold that `fix_kind` follows the ruling: an item can pass with the wrong kind. The item's author and its reviewer hold
both.

Run the check:

```bash
pixi run -e pyforge-guild upstream-todos-check
```

It also runs under `detectors-ci` as repo-scope detector `upstream_todos_check`.

## Never link to conda-forge

GitHub shows a link back to this repository on every issue or pull request that one of ours mentions. The operator does
not want those on conda-forge (ruling of 2026-12-21), so name a feedstock or staged-recipes item in plain words, such as
"marp-cli feedstock, pull request 23". Never write its URL or the `owner/repo` form with a number, in the registry, a
draft, a commit message, or a pull request or issue here. `filed` and `tracking` need an `issue_url`, so a conda-forge
item stays `proposed` or `drafted` and its `evidence` carries its progress.

## File an item (operator)

1. Open the draft for the item id.
2. Create the upstream issue or PR using your account (not an agent session).
3. Tell an agent in chat, for example: `mark sbom-crm-click-cap filed at https://github.com/…/issues/N`.
4. The agent sets `state: filed`, `decided_by: operator`, today's `date`, `issue_url`, and appends the prior state to `history`.

## Track, resolve, retire (operator)

- **Tracking:** operator sets `state: tracking` with a valid `issue_url`. Agents may refresh `observed` with read-only `gh issue view` / `gh pr view` GETs only.
- **Resolved:** operator sets `state: resolved` with `local_follow_up` (`done: …` or a story key) after upstream fixed the problem and local follow-up landed.
- **Retire:** operator sets `state: retired` with a `reason` when the item no longer applies.

## The nodejs 26 blocker list

The estate moved to nodejs 26 on 2026-12-27; `local-recipes` stays on its lab pin. Each package that held the estate
is one registry item with `source: finding:nodejs-26-lts`; its `evidence` says what held it and its `target` names who
can clear it, and it stays proposed until the operator resolves or retires it. List them:

```bash
grep -B2 'source: finding:nodejs-26-lts' docs/foundry/upstream-todos.yaml
```

Re-check the list at each [estate refresh](refresh-the-estate.md), and when an item's upstream moves:

1. Copy `pixi.toml`, `pixi.lock` and the path packages under `src/` to a scratch folder outside the repository.
2. There, set `nodejs = "26.*"` under `[feature.node.dependencies]` and run `pixi lock --dry-run` with the pixi version
   `requires-pixi` names. Nothing is written. `local-recipes` lists `lab-node`, not `node`, so this trial asks the estate only.
   A lab trial sets `nodejs` under `[feature.lab-node.dependencies]` instead.
3. The solver stops at the first conflict. Match it to an item, remove that package from the scratch `pixi.toml` and
   solve again, until it solves. What you removed is the current list. An item that no longer blocks stays in the
   registry until the operator resolves or retires it.
4. Add an item for a new blocker as `state: proposed`. When a listed one no longer blocks, tell the operator, who
   resolves or retires it.

When no item is open, move the `nodejs` line in `pixi.toml` and the exact row in `docs/governance/pin-policy.yaml`
together, then re-lock; `target-version-check` names every other place that carries the version.

## When the check names an uncovered upstream row

`upstream-todos-check` prints a **proposed** YAML stub for any `upstream` row in `docs/foundry/sbom-gaps.md` with no matching `source: sbom-gaps:<id>`. Add that stub to `upstream-todos.yaml`, write the draft file, and land both in the same PR as the new SBOM row.

## SBOM gap list gate (separate from this registry)

The gate keeping `docs/foundry/sbom-gaps.md` aligned with `pixi.toml` is `tests/scripts/test_sbom_gap_derive.py::test_live_document_matches_derivation`, run on every PR by the `scripts-suite` job of `.github/workflows/detectors.yml` and locally by `pr-preflight`'s `pyforge-doctor-scripts-test` leg; run the same derivation by hand with pixi task `sbom-gaps-check`.
