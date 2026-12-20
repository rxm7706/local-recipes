---
type: epic
title: "Nothing the estate runs needs the recipe factory's environment, and the estate's environments solve as one (spec-pyforge-steward CAP-187, CAP-188, CAP-189 and CAP-190)"
parent: initiative-pyforge-steward
covers: [STEWRD-CAP-5, STEWRD-CAP-151, STEWRD-CAP-152, STEWRD-CAP-165, STEWRD-CAP-167, STEWRD-CAP-175, STEWRD-CAP-187, STEWRD-CAP-188, STEWRD-CAP-189, STEWRD-CAP-190, STEWRD-REQ-56, STEWRD-REQ-60, STEWRD-REQ-61, STEWRD-REQ-63, STEWRD-REQ-62]
sources: []
companions: []
after: []
status: done
risk: low
---

# Nothing the estate runs needs the recipe factory's environment, and the estate's environments solve as one (spec-pyforge-steward STEWRD-CAP-187, STEWRD-CAP-188, STEWRD-CAP-189 and STEWRD-CAP-190)

## Description

Minted 2026-12-03 from the station Dream's entry of the same date, "Nothing runs in `local-recipes`, and the estate's environments solve as one", on the operator's thirteen rulings of that day (recorded in the Dream) and the Spec pass that minted `spec-pyforge-steward` STEWRD-CAP-187 to STEWRD-CAP-190 (`ready`, no Story until now), registered as FR-61 to FR-64. The `local-recipes` environment is 1,157 packages on linux-64, 2,295 MB to download and 9.3 GB on disk, and the conda-forge-expert scripts, their regression net, the recipe builds and the recipe MCP server import none of `dagster`, `transformers`, `llama.cpp` or `wagtail`. The Epic moves the factory to `cfe`, a slim environment composed by feature name (462 packages, 533 MB in the 2026-12-03 trial, the full CFE net passing in it), re-points every caller, and then solves the estate's environments in one solve-group so a shared library is one version on every platform. `local-recipes` stays defined in `pixi.toml` and nothing calls it. The trial results of that day are evidence for the design, not the merge bar. Two landings of one Epic (ruling 10): Stories 159.1 to 159.4 decouple the factory, Stories 159.5 and 159.6 group the environments and close the rollback window, because the second rewrites the lock for every environment. Every Story is minted `blocked` and no story spec is minted yet (the operator's rule for solutioning that precedes implementation; precedent `fnd:AD-9`, which holds its blocked Stories without a spec); the operator releases a Story and an agent never flips the key.

**HARD boundaries:**
- `local-recipes` is never deleted from `pixi.toml`, and `[feature.local-recipes.dependencies]` keeps its name, because `scripts/sbom_gap_derive.py`, `tests/packaging/test_bmad_suite_full_feature.py`, doctor's bmad-method source and `src/shared/packages/pyforge-steward/tests/meta/test_marp_in_guild_env_story_63_8.py` read it as data.
- Two failures occurred on this checkout alone, and on the old lock too: herald's `test_herald_has_no_design_transport_left_to_construct` (a stale untracked `pyforge/herald/transport/__pycache__`) and the drift check's `test_bmad_artifacts_integrity` (an untracked Tier-3 file it cannot classify). CI's clean checkout is green and no workflow's path rules select either test for this Epic's diff. They were herald's and doctor's, and the operator had them fixed on 2026-12-03 through their own chains (herald Epic 71, doctor Epic 82; PR #2473), so this Epic names no precondition on them.
- No pin is lowered and no hold is added to make a solve pass; the lock moves by `pixi lock` alone, in the same change as the manifest, with `environment.yaml` regenerated. No `pixi add`, no `pixi update`.
- Every member of the solve-group declares `pyarrow` at `>=25.0.0` or not at all (ruling 5); atlas's package manifest and its `pyproject.toml` move together, which dates atlas's chain forward.
- `conda-smithy` and the `crm` feature stay outside the group until `sbom-conda-smithy-co-solve` and `sbom-crm-click-cap` close; nothing is opened upstream without the operator's ask. `conda-smithy` is reached through `pixi exec` at one exact pin kept in one place and is not installed in `cfe`.
- A change to the conda-forge-expert surface lands as a `retro(cfe):` commit that also moves its `CHANGELOG.md`, under conda-forge-expert and `spec-pyforge-mason`; a commit subject never opens with `Story N.M:`.
- The session hook denies an outward `submit-pr` or `prepare-pr` whatever environment runs the task, before `cfe` has either task (Story 159.1 precedes Story 159.2).
- The rollback window runs from Story 159.2, where the factory's tasks leave `local-recipes`' table, to the merge of Story 159.6, which stops the environment composing task features. Until then `local-recipes` still composes them, and from Story 159.2 on the hook refuses, through it, any task another environment provides (the `guild-task-via-local-recipes` rule generalised). The operator confirmed the window's end on 2026-12-03.
- The guard of Story 159.1 reads executable and configuration text: argv elements, command lines, path literals, `environments:` values, tracked tool configs and governance data. It never reads prose, comments or docstrings (Story 159.4 sweeps those for accuracy), and until Story 159.6 it exempts by name the window refusal's own hook rule, its roster entry, its tests and the guard's planted fixtures.
- Named gaps: `cfe` carries no `appthreat-vulnerability-db`, so the scan and inventory tools that import it run in `vuln-db`, where their tasks already are; and retiring `wiki-test`, the one task that runs `src/sentinel/tests`, leaves those four tests collected nowhere until scribe rules on `src/sentinel`.
- The operator's `~/.claude.json` is theirs to change; no agent writes it, and no Story edits it.
- Done is the repository's own bar on the real change: a full-scope `pr-preflight` and `detectors-ci` both at exit 0. `lint-types`, the Platform CI suite, the coverage gates and the docs-site and Pages build were not run in the trial and each passes on the real change.
- Epic 159's number is re-checked against origin/main's highest steward Epic before this block merges and before each merge of main into its branch; renumber only the lines the branch added.
- Only the operator flips a `blocked` key, decides a ledger row's mode, installs a CLI or changes repository settings. No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.
- The operator released all six Stories on 2026-12-03 ("Release all six"): each is `backlog`. The `**Deps:**` chain 159.1, 159.2, 159.3, 159.4, 159.5, 159.6 is strict. `backlog` makes the six drain-queueable, and none can launch until its story spec exists (`MRS-DISP-005`: no `spec-159-*` is tracked on 2026-12-03). Steward drains serially (`max_parallel = 1`); serial mode only orders by Deps and never gates on them. Until marshal Story 138.1 (2026-12-03) the queue's Deps parser read only `S-`-prefixed ids and so read none of this Epic's; it now reads the chain, so a serial drain orders 159.1 to 159.6 by it and still never holds one back. Author the story specs in Deps order and start each run only after its predecessor is `done`; only a parallel wave holds a Story whose declared Deps are not all done.
- Ledger modes (operator ruling "Follow the rules", 2026-12-03, `modes.md` rules 6 and 7, first match wins): the rows of STEWRD-CAP-187 and STEWRD-CAP-189 are `B-only` while their Stories are live (`blocked` or `backlog`, `modes.md` rule 7), and those of STEWRD-CAP-188 and STEWRD-CAP-190 are `A-only` with expiry `"mason:39.2"` because they run through conda-forge-expert (doctor fails the row when that Story is done, which forces its re-decision). The check never revisits a `B-only` row, so the Story that ships its capability last re-modes it to `rebuild` (state `planned`, rule 10) in the same change: Story 159.6 for STEWRD-CAP-187, Story 159.5 for STEWRD-CAP-189.

**Amendment 2026-12-03 (implementation; Dream rulings 17 to 22).** Where this block and a Story below disagree, this block wins.
- **One landing (ruling 17).** All six Stories land in one PR, so "two landings" above no longer holds. The rollback window opens and closes on the branch: no window refusal is built in Story 159.2, the guard of Story 159.1 carries no window exemption (its exemption list names only files that cite the environment on purpose), and the hook's `guild-task-via-local-recipes` rule and its roster entry retire, because `local-recipes` composes no task feature. Story 159.6's hook and exemption deletions are therefore empty. Both ledger rows are re-moded in the one change.
- **`local-recipes` is the operator's personal lab (ruling 18).** It composes `interpreter`, `node`, `python`, `spec-kit`, `build`, `conda-smithy`, `shellcheck` and `local-recipes` and sits outside every solve-group. Story 159.6's "the operator rules on its purpose first" is answered; its dependency table stays the operator's.
- **`src/sentinel` is archived (ruling 19)** to `archive/src/sentinel/`, with `conf/base/knowledge.yml`; the named gap of its four uncollected tests closes.
- **The `conda-smithy` environment retires (ruling 21)**; its features stay defined and the lab composes them. The `lint` task moves to `cfe-tasks` and runs the linter through `pixi exec` at the one pin.
- **The edge list is five, not eleven (rulings 4 and 22).** `local-recipes`, `grayskull`, `dbgpt-sidecar`, and `platform-dev` with `python-agent-platform` in solve-group `platform`; 31 environments are in `estate`. The parity check reads both groups.

## Outcome

Minted 2026-12-03 from the station Dream's entry of the same date, "Nothing runs in `local-recipes`, and the estate's environments solve as one", on the operator's thirteen rulings of that day (recorded in the Dream) and the Spec pass that minted `spec-pyforge-steward` STEWRD-CAP-187 to STEWRD-CAP-190 (`ready`, no Story until now), registered as FR-61 to FR-64.

## Requirements

- STEWRD-CAP-5: `pyforge-guild`: one minimal environment is the default for every agent and harness
- STEWRD-CAP-151: `pyforge-foundry-full`: the fleet's whole dependency closure is one locked artifact
- STEWRD-CAP-152: no station code assumes the `local-recipes` environment at runtime
- STEWRD-CAP-165: the protected refs are declared once, the live rulesets are proven to match, and no session deletes what would orphan commits
- STEWRD-CAP-167: the estate's library and BMAD pins move on one policy-driven, measured, repeatable path
- STEWRD-CAP-175: the preflight and a PR's CI answer within a measured budget, and a station suite runs once, as its package-local and live-tree halves
- STEWRD-CAP-187: nothing the estate runs invokes the `local-recipes` environment
- STEWRD-CAP-188: the recipe factory runs in one slim environment, `cfe`
- STEWRD-CAP-189: the environments that can share a solve do, and none of them drifts
- STEWRD-CAP-190: a recipe build finds the conda-forge pinning in the environment that runs it
- STEWRD-REQ-56 (FR-57): `steward init` shall say, read-only, whether this machine can do desktop, container or pod work, from a tracked list of checks. ← STEWRD-CAP-183
- STEWRD-REQ-60 (FR-61): Steward shall keep every workflow, pixi task, script, tracked config and code path off the `local-recipes` environment. ← STEWRD-CAP-187
- STEWRD-REQ-61 (FR-62): The recipe factory shall run the conda-forge-expert scripts, recipe builds and recipe MCP server in `cfe`, one slim environment. ← STEWRD-CAP-188
- STEWRD-REQ-63 (FR-64): A recipe build shall find the conda-forge pinning overlay in the prefix of the environment that runs it. ← STEWRD-CAP-190
- STEWRD-REQ-62 (FR-63): Steward shall solve every environment that can share a solve in one group, with each shared library at one version and build. ← STEWRD-CAP-189

## Done when

- Every story of this epic is done and requirements STEWRD-CAP-5, STEWRD-CAP-151, STEWRD-CAP-152, STEWRD-CAP-165, STEWRD-CAP-167, STEWRD-CAP-175, STEWRD-CAP-187, STEWRD-CAP-188, STEWRD-CAP-189, STEWRD-CAP-190 hold.

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md, section Requirements

## Notes

- Converted from v6 `## Epic 159` (ledger key `epic-159`: done).
