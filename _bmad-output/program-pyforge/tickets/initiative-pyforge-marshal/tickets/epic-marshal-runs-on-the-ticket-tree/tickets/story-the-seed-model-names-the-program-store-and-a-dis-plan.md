---
title: "139.17: the seed model names the program store, and a dispatch writes no marker and no top-level link"
type: chore
ticket: 17
created: '2026-12-12'
status: done
story: 139-17-the-seed-model-names-the-program-store-and-a-dispatch-writes-no-marker-and-no-top-level-link
spec: spec-pyforge-marshal
difficulty: 'high'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: ["src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/bmad-multiproject.md.j2", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/dream-first-workflow.md.j2", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/tiers.md.j2", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/portability-contract.md.j2", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/model-ignores.gitignore.j2", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/derive/projects_index.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/seed.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/policy.py", "src/shared/packages/pyforge-marshal/tests/unit/test_seed_derive_projects_index.py", "src/shared/packages/pyforge-marshal/tests/unit/", ".marshal/seed-state.yml", ".gitignore", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/detect/inventory.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/fs.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/model/artifact.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/init.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/adopt.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/files/model-badge.md.j2", "README.md", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py", "src/shared/packages/pyforge-marshal/src/pyforge/marshal/", "src/shared/packages/pyforge-marshal/tests/", "src/shared/packages/pyforge-marshal/README.md", "scripts/bmad-loop-worktree", "tests/scripts/test_local_branch_full_ref_scripts.py", "tests/durations/pyforge-marshal.json", ".github/workflows/marshal-local-recipes-seed-oracle.yml", "docs/how-to/adopt-the-operating-model-with-marshal-seed.md", "docs/reference/marshal-seed-findings.md", "docs/reference/marshal-seed-managed-regions.md", "docs/reference/github-workflows.md", "docs/map.yaml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/extraction-manifest.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-the-station-policy-lives-in-the-initiative-folde-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-marshal-runs-on-the-ticket-tree/tickets/story-factory-dispatch-and-drain-run-one-ticket-on-the-plan.md
  - docs/governance/bmad-module-set.toml
  - docs/dreams/pyforge-marshal.md
  - docs/dreams/pyforge-steward.md
  - .claude/docs/bmad-v7-knowledge-base.md
warnings: []
deferred:
  - summary: "Docs pages still tell a reader to run the retired switch launcher, and two list it under sources:; after the operator's removal docs-currency reads each as a dead reference"
    evidence: "`docs/how-to/manage-worktrees-with-bmad.md` lists the launcher under sources: and instructs on it; so do `docs/reference/agent-instruction-notes.md`, `docs/reference/agents-md-on-trigger.md`, `docs/how-to/driving-a-pyforge-station-backlog.md`, `docs/how-to/one-chain-station-ops.md` and `docs/how-to/upgrade-bmad-core.md`"
    location: "docs/how-to/manage-worktrees-with-bmad.md:6"
    severity: medium
  - summary: "Two instruction files and atlas's package guide still name the launcher; instruction files are bmad-project-context's and scribe's (CAP-27), not marshal's"
    evidence: "`GEMINI.md` line 13, `.cursor/rules/trunk-worktree-pr.mdc` line 18, `src/shared/packages/pyforge-atlas/AGENTS.md` line 96"
    location: "GEMINI.md:13"
    severity: low
  - summary: "The compiled marshal skill says a seed verb's slug falls back to the active-project marker, which this Story stops reading; the skill needs a recompile (skf-update-skill), not a re-anchor"
    evidence: "`.agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md` line 150"
    location: ".agents/skills/pyforge-marshal/0.1.4/pyforge-marshal/SKILL.md:150"
    severity: medium
  - summary: "seed update and adopt never prune a managed record whose manifest entry retired, and rung 6 still checks its hash, so an edit to a retired file makes every update refuse (the launcher's edit in 3ce74e3899 did, until this Story dropped its record through the state store)"
    evidence: "`src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/plan/build.py` says an orphan record is one nothing prunes; `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/update.py` hands it to rung 6"
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/verbs/update.py:1467"
    severity: medium
  - summary: "The Projects table reads this estate's program only (planning_store.store_root names program-pyforge), so a repository seeded with another program gets a header-only table"
    evidence: "`src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py` store_root; `src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/derive/projects_index.py` calls it"
    location: "src/shared/packages/pyforge-core/src/pyforge/core/planning_store.py:52"
    severity: low
  - summary: "Comments, docstrings and one hint string outside marshal still name the launcher (steward, core, scripts, CI, Containerfile)"
    evidence: "`src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py` lines 14 and 2150, `src/shared/packages/pyforge-core/tests/meta/test_process_sole_ownership.py` line 151, `scripts/governance_currency_check.py` line 152, `scripts/memlog_fidelity_check.py` line 178, `.github/workflows/detectors.yml` line 89, `Containerfile` line 194"
    location: "scripts/memlog_fidelity_check.py:178"
    severity: low
  - summary: "Governance and Frame pages still name the launcher; the flag inventory's CAP-278 row names it as CAP-278's module"
    evidence: "`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md` lines 200 and 298, `docs/foundry/frames/pyforge.frame.md` line 24, `docs/foundry/frames/stations/marshal.frame.md` line 24, `docs/governance/flag-inventory/pyforge-marshal.md` lines 112-114, 238 and 315"
    location: "docs/governance/flag-inventory/pyforge-marshal.md:315"
    severity: low
  - summary: "Durations keys of tests this Story renamed or removed stay in the durations file; the runner rewrites them on its next timing pass"
    evidence: "`tests/durations/pyforge-marshal.json` (the two renamed parameter keys moved; the keys of removed symlink and marker tests remain)"
    location: "tests/durations/pyforge-marshal.json:1"
    severity: low
  - summary: "The findings of `cmd_verify` in `scripts/bmad-loop-worktree` have no test."
    evidence: "2026-12-12, the separate review of Story 139.17, DEFER 2, low: a home off `loop/<slug>`, a Tier-3 link that does not resolve to the canonical folder and a changed branch of the main checkout are each reported at `scripts/bmad-loop-worktree:196-205`, and the mutant m21 survives. Owner: marshal (the review's word; no Story is named)."
    location: "scripts/bmad-loop-worktree:196"
    severity: low
  - summary: "`_declared_policy_paths` has no test for a folder of the initiative tree that is not a station."
    evidence: "2026-12-12, the separate review of Story 139.17, DEFER 3, low: the branch at `cli/adapters.py:2199-2208` is untouched by any test, and the mutant m28 survives. Owner: marshal (the review's word; no Story is named)."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py:2199"
    severity: low
  - summary: "`resolve_loop_home_station_slug` still reads the active-project marker, which a loop home that `scripts/bmad-loop-worktree` provisions does not hold, so the recall of that home is skipped."
    evidence: "2026-12-12, the separate review of Story 139.17, DEFER 4, low: the review reads the skip at `adapters/harness_bmadloop.py:1489` and asks for the slug to come from `BMAD_ACTIVE_PROJECT`. Owner: the wave 2 integration change (the lead session's decision of 2026-12-12, fix-now: a recall that stops silently)."
    location: "src/shared/packages/pyforge-marshal/src/pyforge/marshal/adapters/harness_bmadloop.py:1369"
    severity: low
  - summary: "The architecture text states AD-11's rule at line 165 and restates it in a dated note at line 1952."
    evidence: "2026-12-12, the separate review of Story 139.17, DEFER 5, low: the lead session's AD-11 amendment (handed back for line 165) reaches the first statement alone, so the dated note keeps the old rule that the marker and the planning symlinks are per-home and must always agree. Owner: the lead session's spec-text pass."
    location: "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-pyforge-marshal-2026-07-25/architecture-pyforge-marshal-2026-07-25.md:1952"
    severity: low
  - summary: "The `marshal_live_paths` list of the station-tests workflow still names the switch launcher."
    evidence: "2026-12-12, the separate review of Story 139.17 and the build's hand-back, decision 4: the lane restored this file to its start content, so the launcher's entry goes in the wave 2 integration change; the notes name line 417 and the line reads 418 in this tree. Owner: the wave 2 integration change."
    location: ".github/workflows/pyforge-station-tests.yml:418"
    severity: low
---

# 139.17: the seed model names the program store, and a dispatch writes no marker and no top-level link

## Intent

A station is selected by `BMAD_ACTIVE_PROJECT` alone, and the planning store is the program tree,
`_bmad-output/program-pyforge/`, with one initiative for each station. The seed model, its templates and a dispatch
name that store and Tier 3, `_bmad-output/projects/<slug>/implementation-artifacts/`, and nothing beside them: a
dispatch writes no active-project marker and no top-level artifact link into its worktree, and the tree holds no
project switch script.

Ledger key: `139-17-the-seed-model-names-the-program-store-and-a-dispatch-writes-no-marker-and-no-top-level-link`. Type / Effort /
Deps: chore / L / S-139.1, S-139.10, steward:S-164.1. Flag: none (a chore).

## What holds

- **A dispatch worktree.** A dispatch writes no top-level artifact link into its worktree
  (`src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py:4176`, `test_a_dispatch_worktree_holds_no_top_level_artifact_link`), and
  `cli/dispatch.py` names no active-project marker: `git grep -n -e active-project -- src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/dispatch.py` prints
  nothing.
- **The manifest.** The packaged manifest's never-write set (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/templates/manifest.yaml:63`) names the
  program store, `_bmad-output/program-*/**`, `_bmad-output/initiative-*/**` and `_bmad-output/backlog/**`, and
  Tier 3, `**/implementation-artifacts/**`; its referenced set is the module set the estate installs
  (`src/shared/packages/pyforge-marshal/tests/unit/test_seed_model_follows_the_v7_store.py:57` and `:73`).
- **The Projects table.** `_initiative_rows` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/seed/derive/projects_index.py:90`) gives one row for each
  `[[initiative]]` table of the program's `tickets.toml`, found through `pyforge.core.planning_store.store_root`:
  the slug, the status of the initiative's ticket and the entry's description.
- **The station policy and the slug.** `cli/seed.py` (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/seed.py:280`) and `_declared_policy_paths`
  (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/adapters.py:2375`) read a station's policy where `dispatch_verify.dispatch_policy_path` finds it, in
  the station's initiative folder. A seed verb resolves its slug from `--project`, then `BMAD_ACTIVE_PROJECT`
  (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/seed.py:219`).
- **A loop home.** `ensure_tier3_backlink` (`scripts/bmad-loop-worktree:107`) lays the loop home's nested Tier-3
  backlink to the main checkout's folder.
- **The templates and the managed regions.** The six packaged templates state the tiers and the one-store rule as
  the tree holds them; the `model-ignores` region of `.gitignore` and the `model-badge` region of `README.md` equal
  their templates, and `.marshal/seed-state.yml` records no artifact the manifest does not list
  (`src/shared/packages/pyforge-marshal/tests/unit/test_seed_state_follows_the_v7_store_live_tree.py:54` and `:63`).
- **No switch script.** `scripts/` holds no project switch script and `tests/scripts/` no test module of one.

## Boundaries & Constraints

- The store is reached through `pyforge.core.planning_store` only.
- The seed writes into neither the planning store nor Tier 3: both are in the never-write set.

## Acceptance Criteria

As the entry's `verify` (`tickets.toml`, entry 17).

## Verification

**Commands:**

- `pixi run --frozen -e pyforge-marshal python -m pytest -q src/shared/packages/pyforge-marshal/tests/unit/test_seed_model_follows_the_v7_store.py src/shared/packages/pyforge-marshal/tests/unit/test_seed_state_follows_the_v7_store_live_tree.py src/shared/packages/pyforge-marshal/tests/unit/test_seed_derive_projects_index.py` -- expected: exit 0.
- `pixi run --frozen -e pyforge-marshal python -m pytest -q "src/shared/packages/pyforge-marshal/tests/unit/test_dispatch.py::test_a_dispatch_worktree_holds_no_top_level_artifact_link"` -- expected: exit 0.
- `git ls-files scripts tests/scripts` -- expected: no project switch script and no test module of one.

## Result

Closed `done` on 2026-12-12 after one separate review, which passed it with deferrals (`review_loop_iteration: 1`).
The thirteen `deferred:` items of this plan are rows of the station's deferred-work ledger: `DW-marshal-139-17`,
`DW-marshal-139-17-2`, `DW-marshal-139-17-3`, `DW-marshal-139-17-4`, `DW-marshal-139-17-6`, `DW-marshal-139-17-7`,
`DW-marshal-139-17-8`, `DW-marshal-139-17-9`, `DW-marshal-139-17-11`, `DW-marshal-139-17-12`, `DW-marshal-139-17-13`,
`DW-marshal-139-17-14` and `DW-marshal-139-17-15`.

## Covers

`MARSHL-CAP-10`, `MARSHL-CAP-13`, `MARSHL-CAP-201`, `MARSHL-CAP-202`, `MARSHL-CAP-273`, `MARSHL-CAP-278` and
`MARSHL-REQ-224`. `MARSHL-CAP-278` and `MARSHL-REQ-224` name the project switch script, which the tree does not hold.
