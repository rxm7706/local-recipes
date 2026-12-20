---
type: epic
title: "The feedstock refresh campaign is Mason's: every feedstock rxm7706 can modify has a local recipe at its published version (spec-pyforge-mason CAP-35)"
parent: initiative-pyforge-mason
covers: [MASON-CAP-35, MASON-REQ-57, MASON-CAP-20]
sources: []
companions: []
after: []
status: done
risk: low
---

# The feedstock refresh campaign is Mason's: every feedstock rxm7706 can modify has a local recipe at its published version (spec-pyforge-mason MASON-CAP-35)

## Description

Minted 2026-09-29 (evening) from the station Dream's entry of the same name and the operator's ruling of that day.
`docs/specs/` retires (`spec-one-chain-per-station:CHNSTN-CAP-11`), and its one unfinished effort, the two-track feedstock
refresh in `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md`, joins this chain as one story per track. The two stories are independent.
Their scope counts date from 2026-06-19, so each story re-counts live first. **HARD boundaries:**
- Every recipe judgement goes through `conda-forge-expert` (Rule 1), including G53 (re-merge co-maintainers) and G96 (a
  bump's dependency authority is the feedstock).
- A green local build (or a recorded G95 test block) ends each recipe. No feedstock or staged-recipes PR is opened
  without an explicit ask (Rule 3: submission is a separate story).
- `meta.yaml` stays beside a recipe whose feedstock is still v0 (the local-mirror rule).
- Each story closes with its own `retro(cfe):` commit carrying a CFE `CHANGELOG.md` semver entry (Rule 2).
- No story touches `src/shared/packages/pyforge-mason/`, `pixi.toml` or `pixi.lock`.
- Both stories are `flag-exempt: recipe-build`.

Story 25.3 was added 2026-10-09, on the operator's ruling of that day: mint a driver story so Story 25.2 can continue.
Story 25.1 drove its refresh with scripts that were never committed. Story 25.2 stopped `blocked` after Wave A because
the repo has no batch driver. Story 25.3 adds that driver to conda-forge-expert, and Story 25.2 now depends on it.
Story 25.3 carries two dated exceptions to the boundaries above:
- It adds one task table to `pixi.toml` (the CFE three-place rule) and changes nothing else there. No dependency
  moves, so `pixi.lock` stays put and `environment.yaml` regenerates byte-identical.
- It edits no `recipes/**` file: the driver runs only on fixture trees in this story.

It is `flag-exempt: recipe-build`. Everything the driver does with recipes stays local (operator requirement,
2026-10-09): no `git push`, `gh pr create`, `gh repo fork` or `gh api` write, no `mason recipe submit` or
`mason package ship`, and no CFE `submit_pr` or `prepare_submission_branch`. It reads feedstocks only, and writes only
under `recipes/` and its own report directory.

A second operator ruling the same day: Story 25.2's first wave runs the new driver over the recipes Story 25.1's
landing damaged, to repair them. So Story 25.3 also gains a `--repair` mode, and Story 25.2 gains a Wave 0 that runs it
before any Track B wave. Wave 0 is the one place Story 25.2 touches Track A's sole-maintainer recipes.

A third operator ruling, 2026-10-09 (night), the option "Land 25.2 now, split rest": "Re-scope 25.2 to Wave 0 + the
pilots (14 leftovers recorded needs-review with reasons) and land it, so the repairs reach main. Mint 25.4+ for
Track B in batch stories, each small enough for one dispatch." Story 25.2 is re-scoped (the note under it), and nine
stories are added:
- Story 25.4 takes Wave 0's 14 leftovers. It is a fix and carries no flag.
- Stories 25.5 to 25.12 split the 92 v1-refresh recipes 25.2 did not refresh into eight batches of 11 or 12, each
  recipe named. Each batch is one Track B wave through Story 25.3's driver and one dispatch. They are
  `flag-exempt: recipe-build`.

All nine depend on S-25.3 only and touch disjoint recipe directories, so they can run in any order. The HARD
boundaries above hold for each. Each closes with its own `retro(cfe):` commit. Those commits all move the CFE version
carriers, so a story that lands after another one's retro takes the next version when it merges `main`, as Stories
21.1 to 21.5 did (v8.93.1 to v8.93.5). The 20 co-maintained feedstocks with no local mirror (Wave F) stay a recorded
deferral, not a story, until the operator answers `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/feedstock-refresh.md` Track B Q2 (`<create_missing>`).

A fourth operator ruling, 2026-10-09 (night, later), answers Q2 for Wave F: "create them". Wave A's 20
no-local-recipe names turn out to come from four feedstocks, not 20. That is what the atlas's `packages.feedstock_name`
and conda-forge's `feedstock-outputs` registry say, and `conda-forge/<name>-feedstock` returns 404 for each of the 18:
- `dbt-snowflake` and `zxing-cpp-python` are feedstocks with no local recipe. **Story 25.13** mirrors them.
- The 16 `dbgpt-*` are outputs of `db-gpt-feedstock`, and `langflow-base` and `langflow-sdk` of `langflow-feedstock`.
  Both feedstocks already have their local mirror, `recipes/db-gpt` and `recipes/langflow`. Wave A matched packages to
  directories by name, so it missed them (Track B landmine 11).
- A standalone `recipes/<output>/` for one of the 18 would mirror no feedstock, and could never be submitted. It
  would also shadow the multi-output build in the shared local channel. No repo check refuses such a duplicate.
  `main` already carries six directories that declare `langflow-suite`'s eight outputs, at two versions.
- So **Story 25.14** creates no directory. It brings each of the 18 to its published version in its feedstock's own
  mirror. With them come the four `lfx-*` bundles, which Wave A misread as ahead from those duplicate directories.

Story 25.13 has no dependency. Story 25.14 depends on S-25.7, which refreshes `recipes/langflow`, and on S-25.13,
because it closes Wave F's deferral. Both are `flag-exempt: recipe-build`, keep the HARD boundaries above, and close
with their own `retro(cfe):` commit. The same read found Story 25.9's `zxing-cpp` row stale. conda-forge repurposed
`zxing-cpp-feedstock` from the Python bindings to the C++ library on 2026-09-08, so Story 25.9 re-mirrors it rather
than bumping the bindings (the note under Story 25.9). Two choices go back to the operator, as open questions on Story
25.14's spec:
- whether "create them" meant 20 standalone directories (recommended: no);
- whether to retire the duplicate directories `recipes/lfx`, `recipes/lfx-arxiv`, `recipes/lfx-docling`,
  `recipes/lfx-duckduckgo`, `recipes/lfx-ibm` and `recipes/dbt` (recommended: yes, in a fix story of their own).

Two more operator rulings, 2026-10-09 (night, latest), answer both questions:
- On Wave F's 18 output packages, "Yes, inside the mirrors". Stories 25.13 and 25.14 stand, and no standalone
  directory is created.
- On the duplicate directories, "Retire in a fix story": "Mint a mason fix story that removes the six duplicate dirs
  (folded into recipes/langflow and recipes/dbt-core) and drops recipes/lfx from 25.7's batch."

**Story 25.15** is that fix. Before scoping it, the mint read conda-forge's `feedstock-outputs` registry, the atlas
and the feedstock repos:
- The five `lfx*` copies mirror no feedstock. The registry gives every name they declare to `langflow`, and
  `conda-forge/<dir>-feedstock` is a 404 for all five.
- `recipes/dbt` is different. `conda-forge/dbt-feedstock` exists and publishes `dbt-core`, and `recipes/dbt` is its
  `recipes/<feedstock>/` mirror; its CFE block names that feedstock.

So Story 25.15 retires five directories and keeps `recipes/dbt`. It sends the `recipes/dbt`/`recipes/dbt-core` pair
back to the operator as its open question 1. The same read found three dbt adapter recipes whose `recipe.yaml` is
`dbt-core`'s (its open question 2).

The rulings move two other stories:
- Story 25.7's batch drops `recipes/lfx`, so it holds 10 recipes, and the eight batches hold 91 of the 92.
  `recipes/langflow` still builds `lfx`, so Story 25.7's refresh of the suite still moves it.
- Story 25.14 gains S-25.15 as a dependency. Its bundle moves and its duplicate inventory then read a tree in which
  `recipes/langflow` alone declares each `langflow-suite` output.

Story 25.15 depends on no batch. It is a fix and carries no flag. It keeps the HARD boundaries above, and closes with
its own `retro(cfe):` commit.

Two more operator rulings of 2026-10-09 answer Story 25.15's open questions (recorded 2026-10-10):
- On which directory mirrors `dbt-feedstock`, "Retire recipes/dbt-core": "Keep recipes/dbt as the dbt-feedstock
  mirror, retire recipes/dbt-core, and re-point batch 25.5's dbt-core row to recipes/dbt. Added to Story 25.15."
- On the three dbt adapter recipes, "Fix in a story": "Mint a mason fix story that re-mirrors the three adapter
  recipes from dbt-bigquery/postgres/redshift-feedstock (dbt-bigquery-feedstock is now v1 at 1.12.1), and correct
  batch 25.5's table."

So Story 25.15 now retires six directories, `recipes/dbt-core` into `recipes/dbt` among them. It also restores the
feedstock patch file that `recipes/dbt` lists and lacks, so the survivor builds. Its title changes. Its ledger key keeps
the mint slug, because `sprint-ledger-sync` restores a key the feed drops and only a fold's re-key map moves one.

**Story 25.16** is the new fix. A live read of the three adapters' own feedstocks found `dbt-bigquery` v1 at 1.12.1
(since 2026-09-19), `dbt-postgres` v0 at 1.11.0 and `dbt-redshift` v0 at 1.11.1. Each local `recipe.yaml` holds
`dbt-core`'s recipe instead, so Story 25.16 re-mirrors all three, keeping the two v0 feedstocks' `meta.yaml`. It has no
dependency: each adapter's build resolves `dbt-core` from conda-forge into an isolated output directory, so retiring
`recipes/dbt-core` changes none of its inputs. Story 25.15's one-declarer check allows the three until 25.16 lands.

The rulings move two other stories, and the same live read corrects a third:
- Story 25.5 drops `dbt-bigquery` and refreshes `recipes/dbt` where it named `dbt-core`. It holds 11 recipes, and the
  eight batches hold 90 of the 92: `recipes/lfx` retires, and `recipes/dbt-bigquery` is Story 25.16's. Story 25.5 gains
  S-25.15 as a dependency, because Story 25.15 writes `recipes/dbt` first.
- Story 25.13's boundary line names the new owners of the dbt directories.
- Story 25.7 kept "three patches" for `recipes/langflow`. `langflow-feedstock` replaced its five patches with
  `patch_deps.py` on 2026-09-25 (PR #21), so Story 25.7 re-mirrors the suite with that script (mirror first).

Story 25.16 is a fix and carries no flag. It keeps the HARD boundaries above, and closes with its own `retro(cfe):`
commit.

## Outcome

Minted 2026-09-29 (evening) from the station Dream's entry of the same name and the operator's ruling of that day.

## Requirements

- MASON-CAP-35: The feedstock refresh campaign is Mason's: every feedstock `rxm7706` can modify has a local recipe at its published version
- MASON-REQ-57 (FR-57): Every feedstock `rxm7706` can modify shall have a local recipe at its published version, refreshed by one story per track against a live-counted scope. ← MASON-CAP-35
- MASON-CAP-20: Refresh, platform expansion and failure remediation shall run as parameterized waves.

## Done when

- Every story of this epic is done and requirements MASON-CAP-35 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/initiative-pyforge-mason.md, section Requirements

## Notes

- Converted from v6 `## Epic 25` (ledger key `epic-25`: done).
