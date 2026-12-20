---
title: '164.12: The conda-forge-expert skill works from the real tree, with one data directory'
type: chore
ticket: 12
created: '2026-12-12'
status: done
story: 164-12-the-conda-forge-expert-skill-works-from-the-real-tree-with-one-data-directory
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface: [".agents/skills/conda-forge-expert/scripts/", ".agents/skills/conda-forge-expert/install.py", ".agents/skills/conda-forge-expert/tests/", ".agents/skills/conda-forge-expert/config/failure-catalog.yaml", ".agents/skills/conda-forge-expert/CHANGELOG.md", ".agents/skills/conda-forge-expert/MANIFEST.yaml", ".agents/skills/conda-forge-expert/SKILL.md", ".agents/skills/conda-forge-expert/config/skill-config.yaml", ".claude/scripts/conda-forge-expert/", "scripts/sync_pypi_mappings.py", ".github/workflows/sync-pypi-mappings.yml", "scripts/failure_catalog_check.py", "tests/scripts/test_failure_catalog_check.py", "pixi.toml", "src/shared/packages/pyforge-atlas/conf/base/globals.yml", "docs/foundry/capability-ledger.yaml"]
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-installs-bmad-v7-from-a-lock-and-its/tickets/story-every-skill-is-a-real-folder-under-agents-skills-plan.md
  - .agents/skills/conda-forge-expert/SKILL.md
warnings: []
deferred:
  - summary: >-
      The composite action that runs the mapping sync keeps `.claude/skills/conda-forge-expert/pypi_conda_mappings`,
      a path through the link, as its `output-dir` default.
    evidence: |-
      2026-12-12, found by the build of Story 164.12. `.github/workflows/sync-pypi-mappings.yml` always passes
      `output-dir` (now the real folder), and `.github/actions/sync-pypi-mappings/action.yml` only writes files, which a
      link allows, so nothing fails today; a caller that leaves the default writes through the link, and a later
      `git add` of those paths fails with git's "beyond a symbolic link". The action is outside the Story's Surface.
      Closes when the default names `.agents/skills/conda-forge-expert/pypi_conda_mappings`.
    location: .github/actions/sync-pypi-mappings/action.yml:13
    severity: low
  - summary: >-
      Three `pixi.toml` task descriptions (mason's live half, `fetch-cwe-catalog`, `generate-failure-catalog`) still
      name the skill through the `.claude/skills/` link, while their commands and scripts name the real folder.
    evidence: |-
      2026-12-12, found by the build of Story 164.12, which changed only the seven task lines it names
      (`pixi.toml` lines 583, 1526, 1998, 2002, 2017, 2022, 2147). The descriptions at 582, 1953 and 1961 stay true
      through the link, and `docs/how-to/pixi-tasks.md` renders them; 1776 lists the CFE surface globs, which are
      Story 164.11's. Closes when the three name `.agents/skills/conda-forge-expert/` and the page is regenerated.
    location: pixi.toml:1961
    severity: low
  - summary: >-
      The MCP server finds the skill's scripts through the `.claude/skills/` link, by counting from its own file.
    evidence: |-
      2026-12-12, found by the build of Story 164.12. `.claude/tools/conda_forge_server.py` sets `SCRIPTS_DIR` to
      `Path(__file__).resolve().parent.parent / "skills" / "conda-forge-expert" / "scripts"`, which reaches the real
      folder only while the link exists; the scripts it loads then take every path from `_paths.py`. The server is
      outside the Story's Surface. Closes when it names `.agents/skills/conda-forge-expert/scripts` from the repository
      root.
    location: .claude/tools/conda_forge_server.py:21
    severity: low
  - summary: >-
      The conda-forge-expert network test that compares the vendored regro bot schema with upstream fails: upstream
      changed the `automerge` property.
    evidence: |-
      2026-12-12, found by the build of Story 164.12 and red on the start tree `57b8643cb3` as well.
      `.agents/skills/conda-forge-expert/tests/unit/test_stub_smithy_maintainer_lookups.py`
      (`test_vendored_bot_schema_matches_upstream`, `@pytest.mark.network`) fails in `pixi run -e cfe test-skill` and
      `test-all` with a differing `properties.automerge`; the lanes that deselect network tests do not run it. Re-copying
      the file needs a network fetch this build may not make, and no Story of the move names it. Closes when the vendored
      copy and its LICENSE note are refreshed from upstream in a `retro(cfe):` commit.
    location: .agents/skills/conda-forge-expert/tests/fixtures/conda_smithy/cf_tick_schema.json:1
    severity: low
  - summary: >-
      The skill's local audit script finds the repository root by counting four folders up from its own place, so
      it is right only while the link and the real folder sit at the same depth.
    evidence: |-
      2026-12-12, the separate review of Story 164.12. Line 17 reads
      `REPO_ROOT="$(cd "$SCRIPT_DIR/../../../.." && pwd)"`. It gives the same root by both routes today because
      `.claude/skills/<name>` and `.agents/skills/<name>` are equally deep; the Story's new test reads Python only
      and does not see a shell script. Closes when the script finds the root by a marker, or a test holds the
      shell scripts of the skill, in a `retro(cfe):` commit.
    location: .agents/skills/conda-forge-expert/automation/run-audit-local.sh:17
    severity: low
  - summary: >-
      Two scripts of the skill keep their own walk for the repository root, so `_paths` is not literally the one
      source of it.
    evidence: |-
      2026-12-12, the separate review of Story 164.12. `build_bmad_suite.py` (line 93) and
      `bmad_suite_metapackage.py` (line 107) each resolve their own file and walk its parents for a marker file.
      Run through the link and by the real path from a subfolder, both return the same root, and neither counts
      parents, so no verdict is wrong today. Closes when both call `_paths` in a `retro(cfe):` commit.
    location: .agents/skills/conda-forge-expert/scripts/build_bmad_suite.py:93
    severity: low
  - summary: >-
      Two texts of the skill still describe the old state: the header the reference generator writes names the
      link, and the SKILL.md section on resolving the data directory says the other copies were not moved.
    evidence: |-
      2026-12-12, the separate review of Story 164.12. `gen_yml_reference.py` line 222 writes "Auto-generated by
      `.claude/skills/conda-forge-expert/scripts/gen_yml_reference.py`", and line 3 of each tracked
      `reference/*-reference-full.md` carries that text. `SKILL.md`'s section "New Scripts Resolve the Data Dir /
      Repo Root Through `_paths`, Never a Hand-Rolled Walk" (line 250) still says about 26 other copies were not
      moved and shows `get_data_dir` alone, with no word of `data_dir_or_cwd`. Closes when both read as the tree
      is, in a `retro(cfe):` commit that regenerates the reference files.
    location: .agents/skills/conda-forge-expert/scripts/gen_yml_reference.py:222
    severity: low
  - summary: >-
      The new test of the one data directory does not pin its own threshold, and two shapes of a wrong path that
      no script uses today would pass it.
    evidence: |-
      2026-12-12, the separate review of Story 164.12, by changes on a scratch clone. The count of parents that
      makes a finding is `>= 2` (line 167); changed to `>= 3` the test stays green, since the planted script
      climbs four. `names_the_data_dir` misses the directory written as one string in `joinpath`, and
      `counted_parents` misses `os.path.join(..., "..")`. No script in the tree has either shape. Closes when a
      planted case holds the threshold and each of the two shapes.
    location: .agents/skills/conda-forge-expert/tests/meta/test_one_data_directory.py:167
    severity: low
  - summary: >-
      Atlas's README and one test comment still name the skill's seed folder through the `.claude/skills/` link,
      while `globals.yml` names the real folder.
    evidence: |-
      2026-12-12, the separate review of Story 164.12. `src/shared/packages/pyforge-atlas/README.md` lines 100 and
      166, and `src/shared/packages/pyforge-atlas/tests/unit/catalog/conftest.py` line 276, read
      `.claude/skills/conda-forge-expert/data`. The Story changed atlas's `seed_root` default and nothing else of
      atlas. Closes with steward Story 165.6, which repairs atlas's readers.
    location: src/shared/packages/pyforge-atlas/README.md:100
    severity: low
  - summary: >-
      No test in the repository holds the mapping sync's stage step, so a later change that stages through the
      link, or that hides a failure, would go unseen.
    evidence: |-
      2026-12-12, the separate review of Story 164.12. The step's `run:` begins at line 68. Taken from the
      workflow and run on scratch repositories, the old step staged nothing and exited 0 with three files changed,
      the new step stages the three tracked files, and a planted path through the link exits 128 ("beyond a
      symbolic link"). Nothing tracked repeats that proof. Closes with steward Story 164.11, whose new test of the
      path filters is the nearest owner.
    location: .github/workflows/sync-pypi-mappings.yml:68
    severity: low
---

<intent-contract>

## Intent

**Problem:** since Story 164.9 the conda-forge-expert skill is a real folder under `.agents/skills/conda-forge-expert` and `.claude/skills/conda-forge-expert` is a link to it. Its scripts found the data directory by counting four folders up from their own file, some from the resolved path and some not, so a script reached through the link names `.claude/data/conda-forge-expert` and the same script reached by its real path names `.agents/data/conda-forge-expert`; the skill's tests that count folders to `.claude/tools/` and to the wrapper folder now land under `.agents/`, so the skill's suite is red; and the wrappers, the mapping sync, its workflow's stage step, the two generators, the catalog check and seven task lines name the skill through the link, where git matches no path.

**Approach:** `scripts/_paths.py` becomes the one source: it resolves its own file, finds the repository root by its marker walk, and names the data directory from that root (`.claude/data/conda-forge-expert`, which does not move: it is not a skill); the skill root is the nearest resolved ancestor that holds `SKILL.md`. Every script takes the repository root, the skill root and the data directory from it and counts no parents. A new meta-test imports every resolver through the link and through the real path and holds that each names the one data directory, holds that no script counts parents and that every wrapper runs its script by the real path, and fails on a planted script that counts parents. The wrappers, the sync script, the workflow, the generators, the catalog check, the task lines, atlas's `seed_root` and the capability ledger's `cells:` line name `.agents/skills/conda-forge-expert/`. Tests first, red.

Ledger key: `164-12-the-conda-forge-expert-skill-works-from-the-real-tree-with-one-data-directory`. Type / Effort / Deps: chore / M / S-164.9 (done). Flag: none (a chore).

### Readings this Story makes

1. **The resolvers at build (start tree `57b8643cb3`) differ from the Story's Given.** Each resolver of the data directory was imported in a fresh interpreter from `.claude/skills/conda-forge-expert/scripts/` (the link, the file name left unresolved) and from `.agents/skills/conda-forge-expert/scripts/` (the real folder), every way of making a folder replaced by a no-op. There are 39 resolvers, not 31: the 33 four-parent walkers, `_paths.py`, and five that take `_paths` (`bootstrap_data.py`, `feedstock_context.py`, `feedstock_lookup.py`) or build the path from a root of four counted parents (`env_inspect.py`, `my_feedstocks.py`). Through the link 29 name `.claude/data/conda-forge-expert` and 10 `.agents/data/conda-forge-expert`; through the real path 10 name `.claude/data/conda-forge-expert` and 29 `.agents/data/conda-forge-expert`. The Given's 13 of 31 and 18 of 31 is neither route; the 12 resolved and 21 unresolved walkers are as the Given says. The table is below and in the build's scratch folder.
2. **More than the data directory counted parents.** A search of the skill's Python for `parents[N]`, `.parent.parent` and nested `dirname` found 46 files with a line that climbs two or more folders from its own file: the 33 walkers, five that count to the repository root (`env_inspect.py`, `my_feedstocks.py`, `mcp_parity.py`, `mcp_tools.py`, `export_purls.py`), four whose fallback does (`_path_guard.py`, `gen_yml_reference.py`, `local_builder.py`, `refresh_wave.py`), six that count to the skill's own folder for `config/`, `data/`, `templates/` or `pypi_conda_mappings/` (`recipe-generator.py`, `dependency-checker.py`, `name_resolver.py`, `_sbom.py`, `cwe_catalog_fetcher.py`, `library_futures.py`; three of the six and `export_purls.py` are walkers too), and `install.py`, whose `MCP_SOURCE` named `.agents/tools/conda_forge_server.py`. The skill root counts as a root the When names, so each of them takes it from `_paths.get_skill_root()`.
3. **The skill's suite was red for the same reason in its tests.** Five unit tests load `.claude/tools/conda_forge_server.py` or `gemini_server.py` by `parents[4] / "tools"` from their resolved file, which lands in `.agents/` (73 errors and 33 failures of `pixi run -e cfe test` on the start tree), and `test_skill_md_consistency.py` finds the wrappers by `SKILL_DIR.parent.parent`. Each states a path the move made false; each is restated to `parents[5] / ".claude"` or the repository root, and the start-tree run is its failure on the wrong path.
4. **`_paths.py` keeps its `None` contract and adds total forms.** `get_repo_root()` and `get_data_dir()` still return `None` outside a checkout (their callers and tests hold that). A path bound at module scope takes `repo_root_or_cwd()` or `data_dir_or_cwd()`: outside a checkout the working directory stands for the root, where the old fallbacks counted parents from the script's own file. `get_skill_root()` is the nearest resolved ancestor that holds `SKILL.md` and raises outside the skill. `DATA_DIR_REL` and `SKILL_REL` name the two folders once.
5. **The wrappers.** 64 entries: 61 Python wrappers, `README.md`, `cross-build.sh` and `native-build.sh` (the Story counted 59 and a README). Each Python wrapper resolves its own file and names `.agents/skills/conda-forge-expert/scripts/<name>.py` from the third resolved parent, the repository root; the folder is real and fixed, and the wrappers stand outside the skill, so they cannot reach `_paths` before they have found the skill. The test imports each wrapper and holds its `_SKILL_SCRIPT` to a real file of the skill's `scripts/`. `install.py` writes the same line, and the test runs it.
6. **The seven task lines.** `pixi.toml` names the skill through the link on seven `cmd` lines (583, 1526, 1998, 2002, 2017, 2022 with `--cov=`, 2147); the brief listed six, the seventh is mason's live half (583). Four `description` lines name the path in prose (582, 1776, 1953, 1961); they are not task lines, they stay true through the link, and 1776 lists the CFE surface globs that are Story 164.11's, so none changes here.
7. **The mapping sync's stage step.** On a scratch repository laid out as this one, the old step's own text, run as Actions runs it (`bash -e`), stages nothing on a path beyond the link, exits 0 and writes `has_changes=false` with three files changed. The new step names `.agents/skills/conda-forge-expert/pypi_conda_mappings`, runs under `shell: bash` (`-eo pipefail`) and has no `|| true`: on the real folder it stages the three files, and on a planted path beyond the link it exits 128 with git's `beyond a symbolic link`. The composite action `.github/actions/sync-pypi-mappings/action.yml` keeps a default through the link; the workflow always passes `output-dir`, and the action writes files, which a link allows, and stages nothing.
8. **A stray `.agents/data/` after the start tree's suite.** After `pixi run -e cfe test-all` on the start tree, `.agents/data/conda-forge-expert/cve/` held an 83 MB CVE download (`cve_manager.py`'s unresolved walk from the resolved path the test fixture loads). It was removed before the build; the Then holds that no `.agents/data/` is made again.

### The resolvers on the start tree

| script | read as | through `.claude/skills/` | through `.agents/skills/` |
|---|---|---|---|
| `_cf_graph_versions.py` | `_data_dir()` | `.claude/data/conda-forge-expert` | `.claude/data/conda-forge-expert` |
| `_parquet_cache.py` | `cache_dir()/../..` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `_paths.py` | `get_data_dir()` | `.claude/data/conda-forge-expert` | `.claude/data/conda-forge-expert` |
| `add_handoff.py` | `_get_data_dir()` | `.agents/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `adoption_stage.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `behind_upstream.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `bootstrap_data.py` | `DATA_DIR` | `.claude/data/conda-forge-expert` | `.claude/data/conda-forge-expert` |
| `channel_split.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `conda_forge_atlas.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.claude/data/conda-forge-expert` |
| `cve_manager.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `cve_watcher.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `detail_cf_atlas.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `env_inspect.py` | `_ATLAS_DB.parent` | `.claude/data/conda-forge-expert` | `.claude/data/conda-forge-expert` |
| `export_purls.py` | `_get_data_dir()` | `.agents/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `feedstock_context.py` | `_DATA_DIR` | `.claude/data/conda-forge-expert` | `.claude/data/conda-forge-expert` |
| `feedstock_health.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `feedstock_lookup.py` | `_DATA_DIR` | `.claude/data/conda-forge-expert` | `.claude/data/conda-forge-expert` |
| `find_alternative.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `inventory_channel.py` | `_get_data_dir()` | `.agents/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `inventory_match.py` | `_get_data_dir()` | `.agents/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `library_futures.py` | `_get_data_dir()` | `.agents/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `lts_registry_gap.py` | `_get_data_dir()` | `.agents/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `mapping_gap.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `mapping_manager.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.claude/data/conda-forge-expert` |
| `my_feedstocks.py` | `_ATLAS_DB.parent` | `.claude/data/conda-forge-expert` | `.claude/data/conda-forge-expert` |
| `name_resolver.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `platform_breakdown.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `pypi_intelligence.py` | `DATA_DIR` | `.agents/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `pypi_only_candidates.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `pyver_breakdown.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `recommend_2027.py` | `_get_data_dir()` | `.agents/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `release_cadence.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `scan_project.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `spdx_schema_gap.py` | `_get_data_dir()` | `.agents/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `staleness_report.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `universe_sbom.py` | `_get_data_dir()` | `.agents/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `version_downloads.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |
| `vulnerability_scanner.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.claude/data/conda-forge-expert` |
| `whodepends.py` | `_get_data_dir()` | `.claude/data/conda-forge-expert` | `.agents/data/conda-forge-expert` |

resolvers: 39
through .claude/skills/: .agents/data/conda-forge-expert: 10, .claude/data/conda-forge-expert: 29
through .agents/skills/: .agents/data/conda-forge-expert: 29, .claude/data/conda-forge-expert: 10

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-191 (as amended 2026-12-07 for ruling (bd), 'One real tree for everything'): this Story makes the conda-forge-expert skill read and write from the one real tree with one data directory. FR-65. Works with spec-pyforge-mason (whose surface holds the skill and `scripts/failure_catalog_check.py`; a Surface reconcile line there) and spec-pyforge-atlas (`globals.yml`'s `seed_root`). No capability of another station's Spec is minted or amended; no AD moves.

## Boundaries & Constraints

**Always:**
- Write each test first and show it red on the untouched tree or on a planted input.
- Land the skill's surface as `retro(cfe):` commits that move the skill's `CHANGELOG.md` and hold nothing else; run the not-replaced guard after each.
- Keep the data directory `.claude/data/conda-forge-expert`; never edit or delete its contents.
- Read every verdict from its exit code, never through a pipe.

**Never:**
- Never run setup, the upgrade duty, `steward provision`, Skill Forge, `pr-preflight` or `detectors-ci`; never change `_bmad/`.
- Never change a `SPEC.md`, a memlog, a ledger, `epics.md`, the spec-surface baseline, the roadmap, the docs map or a Dream; in `docs/foundry/capability-ledger.yaml` only the `cells:` line that names the skill's path.
- Never change marshal's `dispatch_cfe_commit.py`, `scripts/harness_projection.py` or `scripts/docs_skills_catalog.py`, and no surface glob, filter or policy line keyed on `.claude/skills` (Story 164.11's).
- Never build a recipe for upload, upload anything, or refresh the CVE database or the atlas by hand; never weaken or skip a conda-forge-expert test.

</intent-contract>

## Acceptance Criteria

**Given** the skill's 33 scripts compute their data directory from their own file's place, four folders up and then `data/conda-forge-expert` (12 from a resolved path, 21 from an unresolved one), so the 39 resolvers name two folders depending on the route (Reading 1); 61 wrappers, the mapping sync, its workflow's stage step, the two generators, the catalog check and seven task lines name the skill through the link
**When** every script takes the repository root, the skill root and the data directory from `_paths.py` alone, which resolves its own file and names the data directory from the repository root; the data directory stays `.claude/data/conda-forge-expert`; and the wrappers, the sync script, the workflow's stage step, the generators, the catalog check, the task lines, atlas's `seed_root` and the capability ledger's `cells:` line name `.agents/skills/conda-forge-expert/`
**Then** `tests/meta/test_one_data_directory.py` imports every resolver through the link and through the real path and holds that each names the one data directory, holds that no script counts parents or builds the data directory itself and that every wrapper runs its script by the real path, and fails, on its own finding lines, on a planted script that counts parents and a planted wrapper through the link; no `.agents/data/` exists after the skill's suite; `pixi run -e cfe test` and the skill's meta-tests pass; the stage step names paths git accepts and fails on an error of `git add`; the generators' check runs exit 0 and write under `.agents/skills/conda-forge-expert/`; the coverage task measures the skill's scripts and reports more than zero files
**And** the skill's surface lands as `retro(cfe):` commits that move its `CHANGELOG.md`; both halves of steward's suite pass in `pyforge-steward`; the evidence names each other lane still red and the Story that repairs it

**Commands (each verdict read from its exit code):**

- `pixi run --frozen -e pyforge-guild python -m pytest -q -p no:cacheprovider .agents/skills/conda-forge-expert/tests/meta/test_one_data_directory.py .agents/skills/conda-forge-expert/tests/unit/test_paths.py` exits 0; red first on the untouched tree.
- `pixi run --frozen -e cfe test`, `test-ci`, `test-coverage` (more than zero files measured) and `pixi run --frozen -e pyforge-guild test-ci-meta`; then `test ! -e .agents/data`.
- `pixi run --frozen -e cfe python .claude/scripts/conda-forge-expert/failure_catalog_generator.py --check` and `pixi run --frozen -e pyforge-guild failure-catalog-check` exit 0; `gen_yml_reference.py` on a local schema writes under `.agents/skills/conda-forge-expert/reference/`.
- `pixi run --frozen -e pyforge-guild python -m pytest -q tests/scripts/test_failure_catalog_check.py` exits 0; `pixi lock --check` exits 0.
- `pixi run --frozen -e pyforge-steward pyforge-steward-test` and `pyforge-steward-live-test`, `pixi run --frozen -e pyforge-guild steward-share-tree-test`, `skill-lock-check` and `lint-types` exit 0.
- The not-replaced guard, `pixi run -e pyforge-atlas python -m pytest src/shared/packages/pyforge-atlas/tests/meta/test_skf_skill_and_persona.py -k not_replaced`, exits 0 after each `retro(cfe):` commit.

</intent-contract>

## Binding

- Capability: spec-pyforge-steward STEWRD-CAP-191 (as amended 2026-12-07 for ruling (bd)); FR-65; works with spec-pyforge-mason and spec-pyforge-atlas; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the 2026-12-07 entries that record ruling (bd) and the rehearsal's one-tree report, and the 2026-12-11 entries on the waves.
- Epic: Epic 164, wave 2 of the execution branch (`bmad-v7-wave-2-2026-12-12`); this Story's branch is `v7-w2-s164-12`, cut from the wave's branch at `57b8643cb3`.
- Bar: operator ruling 2026-12-06 (p), 'One bar (Recommended)': both halves of steward's suite and the skill's suite in `cfe`, with each other lane left red named beside the Story that repairs it.
- Spec surface, ledger key, `epics.md` Status line and `done`: the lead session's, for the wave.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Result

Built 2026-12-12 on `v7-w2-s164-12` (start tree `57b8643cb3`). Each verdict below is read from its exit code, the
logs kept in the build's scratch folder. Every lane on the final tree ran one at a time with `TMPDIR` on disk.

**What changed.** `_paths.py` names the repository root, the skill root and the data directory (`get_repo_root`,
`get_data_dir`, `repo_root_or_cwd`, `data_dir_or_cwd`, `get_skill_root`; `None` contract kept). 47 other scripts take
those paths from it, and no script counts parents from its own file. The 61 Python wrappers and `install.py`'s
template run `.agents/skills/conda-forge-expert/scripts/<name>.py` from the repository root. The failure-catalog
generator, the catalog (regenerated: the header and two `enforced_by` pointers), the catalog check and its test, the
mapping sync, its workflow (stage step: `shell: bash`, the real folder, no `|| true`), seven `pixi.toml` task lines,
atlas's `seed_root` and the capability ledger's one `cells:` path line name `.agents/skills/conda-forge-expert/`. Five
unit tests that found `.claude/tools` by `parents[4]`, the wrapper path in `test_skill_md_consistency.py`, the hand-rolled
list in `test_data_dir_consistency.py` and the generator test's fixture tree are restated to the real folder. The skill
moves 8.110.0 to 8.110.1 (PATCH).

**The Story's own checks.**

- `test_one_data_directory.py` (9 tests) and `test_paths.py` (13 tests, 5 new): red first on the untouched tree (11 failed, 11
  passed, exit 1: 106 resolver findings, 63 counting lines, 36 building lines, 61 wrapper findings); green after (22
  passed, exit 0, rerun on the final tree). Five mutants of the checkers (no parents counted, real path not observed,
  wrapper folder not checked, the data-directory chain missed, the resolver search missed) each turn the planted test
  red (exit 1).
- `failure_catalog_generator.py --check`: exit 1 before the regeneration; exit 0 after, through the wrapper and by the
  real path (132 rows). `failure-catalog-check`: exit 0. `tests/scripts/test_failure_catalog_check.py`: 10 failed after
  its restatement (exit 1), 23 passed after the fix (exit 0).
- `gen_yml_reference.py --target recipe --schema-file recipe=<a local fixture schema>`: exit 0, wrote
  `.agents/skills/conda-forge-expert/reference/recipe-yaml-reference-full.md` (restored with `git checkout`).
- The stage step, on a scratch repository: the old step on the link path exits 0 and writes `has_changes=false` with
  three files changed; the new step stages the three files and writes `has_changes=true`; on a planted link path it
  exits 128 ("beyond a symbolic link").
- `pixi lock --check`, `docs_pixi_tasks.py --check`, `docs_github_workflows.py --check`, `skill-lock-check`,
  `mason-cfe-surface-check`, `bmad-drift-check` (two expected surface-changed warnings: 8.110.1 and gotcha 132): exit 0.
- The not-replaced guard: exit 0 on the start tree and after the `retro(cfe):` commit (1 passed).
- `test ! -e .agents/data` after each of `test-ci-meta`, cfe `test`, `test-ci`, `test-coverage`, `test-skill`,
  mason's live half and `test-all`: true each time. `test-skill`'s network test `test_live_update` writes its 83 MB CVE
  download, by design, into the one data directory, the worktree's ignored `.claude/data/conda-forge-expert/cve/`.

**Lanes, start tree against the final tree.**

| lane | start `57b8643cb3` | final |
|---|---|---|
| cfe `test` | exit 1: 36 failed, 73 errors | exit 1: 2 failed, 9922 passed, 0 errors |
| cfe `test-ci` | exit 1: 30 failed, 79 errors | exit 1: 2 failed, 9922 passed |
| cfe `test-coverage` | exit 1; 76 files, 51% | exit 1: 2 failed; 76 files, 51% |
| cfe `test-skill` | exit 1: 37 failed, 73 errors | exit 1: 3 failed, 9933 passed |
| cfe `test-all` | exit 1: 37 failed, 73 errors | exit 1: 3 failed, 9933 passed |
| guild `test-ci-meta` | exit 1: 3 failed | exit 1: 2 failed, 8042 passed |
| guild `failure-catalog-check` | exit 0 | exit 0 |
| `pyforge-steward-test` | exit 0 | exit 0: 2736 passed, 4 skipped; 33 passed |
| `pyforge-steward-live-test` | exit 0 | exit 0: 2137 passed, 4 skipped; 74 passed |
| guild `steward-share-tree-test`, `skill-lock-check`, `lint-types` | not run | exit 0 each (4 passed; ok; 52 ok) |
| `pyforge-mason-test` | exit 0 | exit 0: 1807 passed |
| `pyforge-mason-live-test` | exit 1: 1 failed | exit 1: the same 1 failed |
| `pyforge-atlas-test` | exit 0 | exit 0: 3050 passed, 19 skipped; 53 passed, 5 skipped |
| `pyforge-atlas-live-test` | exit 1: 2 failed | exit 1: the same 2 failed |
| guild `scripts-lib-test` | not run | exit 1: 2 failed, 1473 passed |

Steward's skips: `test_cutover.py:293` (no `bmad_loop` in the env), `test_deferral_flatten.py:49` (the CIS share is not
installed), `test_deploy_nic_packs.py:543` and `:566` (flag states); live half: `test_session.py:549` (no marshal CLI)
and three `test_lint_types_platform.py:59` (no ruff; they run in `steward-share-tree-test`, which passed).

**Each lane left red, none from this diff, with what repairs it.**

- `test_bmad_loop_skills_match_installed` (cfe lanes and `test-ci-meta`): DW-steward-164-1-6, the lock at bmad-loop
  0.13.2 against the env's 0.12.0; closes with DW-steward-100-15-2 and -3 (the suite's upload).
- `test_spec_surface_check_green` (same lanes): red on the start tree (the `.devin/skills/*` entries Story 164.9 left
  ungoverned); this diff adds drift the lead's surface reconcile takes: spec-pyforge-mason, the 62 changed files of the wrapper
  folder and `scripts/failure_catalog_check.py`; spec-pyforge-scribe, drift-presumed on the 66 changed `.agents/skills/` files.
- `test_vendored_bot_schema_matches_upstream` (`test-skill`, `test-all`, network): upstream changed; deferred below.
- mason's live half, `test_cfe_not_replaced_and_claude_agents_untouched`: names only `f1d5feaf4b` (Story 164.9's move);
  DW-steward-164-9-3, Story 164.11 and marshal Story 139.21. This Story's `retro(cfe):` commit passes it.
- atlas's live half, `test_planning_record.py` (two tests): `_bmad/custom/bmad-cis-design-thinking.toml`, removed by
  Story 164.2's cleanup; steward Story 165.6.
- `scripts-lib-test`, `test_bmad_estate_check.py` and `test_docs_bmad_estate.py`: `_bmad/_config/manifest.yaml`, absent
  at `57b8643cb3` (Story 164.2's cleanup); scribe Story 44.3.

**Not verified.** No GitHub Actions run of the mapping sync (the stage step was run on a scratch repository); the sync
script's network fetch; any MCP client against `.claude/tools/conda_forge_server.py` (its tests pass); a harness loading
the skill through each harness folder.

**Review and `done`, 2026-12-12 (the lead session).** One full review, on Sonnet and in a session separate from the
build session (operator rulings (bx) and (ce)), on the lane's head `bd0c2d4aa7`: PASS, with no finding that sends the
Story back. On that head it ran `pixi run --frozen -e cfe test` (exit 1; 2 failed, 9,922 passed, 30 skipped) and
`pixi run --frozen -e pyforge-guild test-ci-meta` (exit 1; the same 2 failed, 8,042 passed, 7 skipped), both halves of
steward's suite (exit 0 each), `pyforge-mason-test` (exit 0; 1,807 passed), `pyforge-mason-live-test` (exit 1; the 1
failure the start commit has), `lint-types`, `skill-lock-check`, `steward-share-tree-test`, `failure-catalog-check`
and `pixi lock --check` (exit 0 each). It ran the two new test files against the start commit's tree (11 failed, 11
passed) and at the head (22 passed), made twelve changes to the skill's code and tests on a scratch clone (two
survive: the eighth `deferred:` entry), ran 13 scripts by seven routes each (91 runs, each naming the one
data directory), and ran the mapping sync's stage step from the old and the new workflow on scratch repositories. It
did not run atlas's two halves or `scripts-lib-test`; the build's numbers for those stand unchecked.

The two failures left in the skill's lanes are red on the start commit with the same text, and this Story cannot
repair either: `test_repo_bmad_loop_skills_match_installed_package` (the tracked bmad-loop skills differ from the
package the environment holds; row DW-steward-164-1-6) and `test_spec_surface_check_green` (482 findings at the start
commit, 545 at the head; the 63 added are the wrappers and the catalog check this Story changed, taken by the lead's
reconcile line on mason's memlog, and the rest wait on Story 164.11). The lead session reads the Then's "pass" for
these two lanes as operator ruling (p)'s bar, no test failing that did not fail at the start and each red named with
its owner; holds the re-point of mason's three surface globs and of steward's two surface entries for Story 164.11;
and takes the review's findings as `deferred:` entries five to ten. Each is the lead session's decision under operator
ruling (cd), recorded on the Dream. The review also counted 40 resolvers on the start commit where this spec says 39
(`refresh_wave.py` is not in its table), and found that the MCP server counts parents a second time at
`.claude/tools/conda_forge_server.py` line 2162 (the third `deferred:` entry names line 21). Merged into the wave's
branch as `d8185c1fa8`.

## Spec Change Log

- 2026-12-12: written by the build session (draft, then ready-for-dev); in-progress when the build began.
- 2026-12-12: in-review. The build's Result filled with the start and final lanes; four findings outside the Surface deferred (the composite action's default, three task descriptions, the MCP server's scripts path, the vendored bot schema).
- 2026-12-12: `done`: the separate review passed on `bd0c2d4aa7`; six `deferred:` entries added from it; written `done` by the lead session after the merge into the wave's branch (`d8185c1fa8`).

## Criteria from v6 epics.md (Story 164.12)

As a maintainer of the recipe factory's skill,
I want every conda-forge-expert script, wrapper, generator and task to resolve the same skill root and the same data directory after the move,
So that the atlas data, the mapping caches and the generated references are read and written in one place.

**Type:** chore • **Effort:** M • **Deps:** S-164.9 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-191 (as amended 2026-12-07); FR-65; works with `spec-pyforge-mason` (whose surface holds the skill; a `Surface reconcile` line there when the Story is built) and `spec-pyforge-atlas`; no capability of another station's Spec is minted or amended; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** the conda-forge-expert skill's `scripts/` (the 33 scripts that compute the data directory, `_paths.py`, `failure_catalog_generator.py` and `gen_yml_reference.py`), `.claude/scripts/conda-forge-expert/` (59 wrappers, counted 2026-12-10; read again at build), `scripts/sync_pypi_mappings.py`, `.github/workflows/sync-pypi-mappings.yml`, `scripts/failure_catalog_check.py`, `pixi.toml` (the seven task lines that name a path of the skill), `src/shared/packages/pyforge-atlas/conf/base/globals.yml` (`seed_root`), `docs/foundry/capability-ledger.yaml` (the `cells:` line that names the skill's path), the skill's `CHANGELOG.md`, and a new test of the resolvers
**Given** the skill's 33 scripts compute their data directory from their own file's place, four folders up and then `data/conda-forge-expert`, 12 from a resolved path and 21 from an unresolved one; on the moved tree 13 of 31 resolvers give `.claude/data/conda-forge-expert` and 18 give `.agents/data/conda-forge-expert`, where all 31 gave the first before the move (the one-tree report; read again at build); `_paths.py` walks for a marker; 59 wrappers under `.claude/scripts/conda-forge-expert/` build the skill's path from their own place through `skills`, one line in each, and the folder's `README.md` shows the same line, 60 lines in all (counted 2026-12-10, where the one-tree report said 53; read again at build); `scripts/sync_pypi_mappings.py` writes the mapping files through the link, and `sync-pypi-mappings.yml` stages three of them by a path beyond a link, which is fatal to `git add`, swallows the error and reports no change; the failure-catalog and reference generators write through the link; `pixi.toml` has seven task lines on `.claude/skills/conda-forge-expert/…`, one with `--cov=` on that path; and the data directory `.claude/data/conda-forge-expert` is not a skill and did not move
**When** every script takes the skill root and the data directory from `_paths.py` alone, which resolves its own file and names the data directory from the repository root, never by counting parents; the data directory stays `.claude/data/conda-forge-expert` (this plan's choice: it is not a skill, so ruling (bd) does not move it); and the wrappers, the sync script, the workflow's stage step, the generators, the catalog check and the task lines name `.agents/skills/conda-forge-expert/`
**Then** a test imports every resolver through the `.claude/skills/` link and through the real path and holds that each returns the one data directory, and it fails on a planted script that counts parents; no folder `.agents/data/` exists after the skill's suite has run; `pixi run -e cfe test` and the skill's meta-tests pass; the stage step of `sync-pypi-mappings.yml` names paths git accepts and fails on an error of `git add`; the generators' check runs exit 0 and write under `.agents/skills/conda-forge-expert/`; the coverage task measures the skill's scripts and reports more than zero files
**And** the change lands as `retro(cfe):` commits that move the skill's `CHANGELOG.md`; no recipe is built for upload, and nothing is uploaded; marshal's `dispatch_cfe_commit.py` is marshal's lane; `scripts/failure_catalog_check.py` is on mason's surface, so its change is recorded there as a surface reconcile; by ruling (p) the Story is done when both halves of steward's suite pass in `pyforge-steward` and the skill's suite passes in `cfe`, and its evidence names each other lane still red and the Story named to repair it
**Status:** done (released by the operator on 2026-12-11; built and reviewed in separate sessions on 2026-12-12, and written `done` by the lead session in wave 2's pull request)

## Covers (v7 ids)

Added 2026-12-19 by steward Story 166.2 (spec-pyforge-steward:STEWRD-CAP-200): the entry covers `STEWRD-REQ-64` (FR-65). Restored on the evidence of `archive-v6/epics.md` line 11887, the archived Story 164.12's `**FR/AD:**` field: spec-pyforge-steward CAP-191 (as amended 2026-12-07); FR-65; works with `spec-pyforge-mason` (whose surface holds the skill; a `Surface rec
