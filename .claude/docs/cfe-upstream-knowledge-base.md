---
verified-against:
  # Read by .agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py (scribe Story 48.2).
  # Move a value only after the snapshot and the card say what changed between the two versions.
  rattler-build: "0.82.0"
  conda-smithy: "2026.12.22"
  pixi: "0.87.0"
  conda-forge-pinning: "2026.12.27.17.47.02"
  python-min: "3.11"
---

# conda-forge upstream knowledge base (rattler-build, pixi, conda-smithy, the conda-forge docs)

Captured 2026-12-23 from upstream's primary sources (section 0.1 lists each), on the operator's request of that day
(scribe Story 48.1). Agents: open the short card first, `docs/reference/cfe-upstream-agent-card.md`, then the section
you need here. Recipe rules are not here: they are the conda-forge-expert skill's
(`.agents/skills/conda-forge-expert/SKILL.md`), which this page never replaces.

Two sets of versions matter:

- **What the estate runs, and what claims were run against**: the `verified-against:` record above.
- **What upstream source was read**: rattler-build `v0.82.0` (a9902fc, 2026-12-21), pixi `v0.87.0` (058c381,
  2026-12-14), the recipe-format repository's `main` (36d9413) and the conda-forge docs' `main` (05ede6e), each the
  newest on 2026-12-23. rattler-build 0.82.0 itself was read, never run.

This is a dated snapshot. When upstream moves, add a dated addendum (section 10); do not rewrite the body. The status
column of section 6 is the one part that changes in place.

A fact marked **[run]** was also observed by running the estate's tool on 2026-12-23. A fact marked **[corrected]** is
one the audit's draft had wrong or incomplete; the sentence here is the corrected one. A fact with neither mark is a
reading of upstream source or documentation.

## 0. Sources, coverage and verification

### 0.1 What was read

Paths below are relative to the upstream repository named, at the tag or commit above, so each opens on the forge.
`CFE` means a file of the conda-forge-expert skill, and `R` this repository.

#### rattler-build recipe format

Short names used below:

- `UP/` = the rattler-build repository
- `PARSER/` = `UP/crates/rattler_build_recipe/src/stage0/parser/`
- `RF` = `UP/docs/reference/recipe_file.md`
- `SCHEMA` = `schema.json` of the recipe-format repository
- CFE paths are relative to the skill's folder

| Source | What | Extent |
|---|---|---|
| UP/docs/reference/recipe_file.md | recipe reference | whole |
| UP/docs/reference/{jinja,multi_output,glob_syntax}.md | Jinja, outputs, globs | whole |
| UP/docs/{selectors,variants,testing,build_script,build_options,experimental_features,multiple_output_cache,converting_from_conda_build,v3,special_files,compilers,conda_forge,automatic_linting,create_patch,recipe_generation,tips_and_tricks,windows_quirks,getting_started,highlevel,system_integration,sandbox,rebuild,bump_recipe,package_spec}.md | authoring pages | whole (highlevel: as printed) |
| UP/docs/tutorials/{cpp,go,javascript,perl,python,r,repackaging,rust}.md, UP/docs/snippets/recipes/* | language pages and example recipes | whole |
| UP/docs/reference/cli/rattler-build/{generate-recipe/*,migrate-recipe,debug/index}.md | only commands that shape recipes | whole |
| UP/docs/sigstore.md | headings only | part |
| SCHEMA | every top-level key and `$defs` entry, via a summary script | whole |
| PARSER/*, stage1/build.rs, rattler_build_jinja/{jinja,env,variable}.rs, rattler_build_script/execution.rs, core script.rs, content_test.rs, resolved_dependencies.rs, metadata.rs | field names, defaults, accepted values | part |
| minijinja 3.1.0 value/mod.rs, vm/mod.rs, CHANGELOG (public raw fetch) | method-call dispatch | part |
| GitHub release notes v0.59.0 to v0.82.0 | dating of features | whole or head of each |
| the conda-forge docs' news (python 3.10, gcc 15, v1 command), CUDA how-to, Go pages | cross-checks | part |
| CFE reference/{recipe-yaml-reference, recipe-yaml-reference-full, jinja-functions, selectors-reference, pinning-reference, abi3-matrix-collapse}.md | judged | whole |
| CFE templates/**/*recipe.yaml, examples/**, templates/README.md, examples/README.md | judged | whole |
| CFE guides/{migration,testing-recipes}.md | judged | whole |
| CFE SKILL.md | heading list, authoring sections, gotchas by line range and grep | part |
| CFE scripts/recipe_optimizer.py, validate_recipe.py, recipe_editor.py | rules | whole or nearly whole |
| CFE scripts/recipe-generator.py, gen_yml_reference.py | emitted shapes, schema walk | part |

Not covered: UP/docs/py-rattler-build/*; CLI pages other than those above; publish, authentication, rattler_index, config, debugging_builds, understanding_terminal_output, internals, index pages; sigstore.md body; recipe-format `examples/` and `tests/`; CFE `*-meta.yaml` templates (v0, not judged); CFE guides outside my two; MCP server code.

#### rattler-build command line and build behaviour

`U` is the rattler-build repository at v0.82.0 and `S` the skill's folder.

| Source | What was read | Whole or part |
|---|---|---|
| `U/src/opt.rs` | every clap struct, subcommand, flag, default, env var | whole |
| `U/src/main.rs`, `U/src/config.rs` | dispatch, config discovery | whole |
| `U/src/lib.rs` | build loop, test failure, variant discovery, channel rules | part |
| `U/crates/rattler_build_core/src` | env_vars, build (checks, symlinks), script, macos/link, system_tools, error enums | part |
| `U/crates/rattler_build_script/src` | environment resolver, script resolution, shell dialect, sandbox args | part |
| `U/crates/rattler_build_recipe_generator/src` | lib, pypi, cran, cpan, luarocks (CLI and write paths) | part |
| `U/crates/rattler_build_source_cache/src` | error strings, checksum kind | part |
| `U/docs` | build_script (part), build_options, config, debugging_builds, testing, sandbox, recipe_generation, bump_recipe, create_patch, rebuild, publish, tips_and_tricks, authentication_and_upload, system_integration, automatic_linting, experimental_features, variants (part), compilers (part), highlevel (part), multiple_output_cache (grep), reference/cli (build, test, rebuild, generate-recipe/*; debug, inspect flag lists) | whole unless marked |
| `gh release view` | v0.82.0, v0.81.0, v0.80.2, v0.80.1, v0.80.0, v0.79.0, v0.78.0, v0.61.0 to v0.77.0 (highlights and change lists) | part for older ones |
| raw.githubusercontent.com at tag v0.81.0 | `src/opt.rs`, `src/lib.rs`, `luarocks/mod.rs`, `script.rs`, `macos/link.rs` | used to compare 0.81.0 with 0.82.0 |
| `schema.json` of the recipe-format repository | `Build` and script objects | part |
| `S` and CFE call sites | `local_builder.py`, `failure_analyzer.py`, `recipe-generator.py` (generate-recipe path), `refresh_wave.py` (argv and log parsing), `native-build.sh`, `cross-build.sh`, MCP `trigger_build`, `build_bmad_suite.py` (layout), `pr_artifacts.py` (repodata stub), guides, quickref, the named SKILL.md sections, cfe tasks in `pixi.toml` | part |

Not covered: `docs/reference/recipe_file.md`, `jinja.md`, `selectors.md`, `v3.md` (recipe format lane); `docs/py-rattler-build/`; `docs/reference/cli/rattler-build/{auth,upload,publish.md,completion.md,migrate-recipe.md}` (read from clap structs only); `server`-side upload behaviour; `docs/windows_quirks.md`, `internals.md`, `package_spec.md`, `rattler_index.md`, `converting_from_conda_build.md`, `conda_forge.md`, `tutorials/`; `rattler-build-conda-compat` and conda-smithy; solver error strings (they come from the `rattler_solve` crate); release notes older than v0.61.0.

#### pixi

Upstream `path:line` values are relative to the pixi repository.
`rl:` marks a public page of `conda/rattler` at tag `rattler_config-v0.16.0` (the version `Cargo.lock` pins), under `crates/rattler_config/src/`.
`skill/` means the skill's folder.

| Source | What was read | Whole or part |
|---|---|---|
| `CHANGELOG.md` | 0.87.0 back to 0.80.0; keyword searches further back | whole for that range |
| `docs/` tree | listed (all `.md`) | list only, pages below were read |
| `docs/reference/pixi_configuration.md` | locations, shared config, every option, mirrors | most of it |
| `docs/source_files/pixi_config_tomls/` | main, mirror-prefix, OCI examples | whole |
| `docs/reference/pixi_manifest.md` | headings; workspace, channels, platforms, requires-pixi, exclude-newer, system-requirements | part |
| `docs/reference/cli/pixi/` | `exec`, `list`, `run`, `publish`, `upload`, `config list`, `upload anaconda` (grep), `exec_extender` | part |
| `docs/deployment/authentication.md`, `artifactory.md`, `prefix.md`, `pixi_pack.md` | auth, Artifactory; grep of the last two | part |
| `docs/workspace/lock_file.md`, `advanced_tasks.md`, `docs/build/getting_started.md`, `backends/pixi-build-rattler-build.md` | format, `--`, preview status | part |
| `docs/reference/environment_variables.md` | grep | part |
| `schema/schema.json` | workspace keys, `preview`, every deprecation | part (dumped by script) |
| `crates/pixi_config/src/lib.rs` | paths, load order, merge, `from_toml`, env variables, cache | part |
| `crates/pixi_cli/src/{exec,build,publish/mod,cli_interface}.rs`, `pixi_task_resolve/src/{search,graph}.rs`, `pixi_api/.../list`, `.../run`, `pixi_utils/src/reqwest.rs`, `pixi_uv_context`, `pixi_build_discovery` | the behaviour cited below | part |
| `rl:locations.rs` | config locations | whole |
| `rl:config.rs`, `rl:config/{repodata_config,concurrency,proxy,build,run_post_link_scripts}.rs` | shared keys and merge rules | part |
| `skill/scripts/_http.py`, `scan_project.py`, `validate_recipe.py`, `env_inspect.py`, `detail_conda_forge_atlas.py`, `bootstrap_data.py` | pixi-related parts | part |
| `skill/SKILL.md` | the pixi passages found by grep, G65, G117 to G122 | part |
| `R/docs/reference/pixi-config-jfrog.example.toml`, `R/.pixi/config.toml` | | whole |
| `R/docs/explanation/enterprise-deployment.md`, `R/pixi.toml`, `R/pixi.lock` | sections 2 to 6; features and tables of interest; lock layout | part |

Not covered: global-tool pages, tutorials, editor and CI integration pages, `advanced/*`, S3 and container deployment, backend pages other than rattler-build; CFE tests, templates and examples (grep only); G117 (`pixi upgrade` dropping caps) and G119 (lock keeps the old channel) were not re-verified at 0.87.0.

#### conda-forge documentation and policy

Path keys used below:

- `CFE:` = the skill's folder
- `U:` = the conda-forge docs repository (05ede6e)
- `L:` = public files fetched on 2026-12-23 and not kept here: `dl-smithy` is conda-smithy's data and linter at `main`
  and v2026.12.2, `dl-pinning` the conda-forge pinning and the staged-recipes template, `dl-staged` its pipelines,
  `dl-web` conda-forge-webservices' command table

| Source | What was read | Whole or part |
|---|---|---|
| `U:docs/maintainer/` adding_pkgs, knowledge_base, infrastructure, maintainer_faq, guidelines, pinning_deps, updating_pkgs, conda_forge_yml, linter, security | policy pages | whole |
| `U:docs/maintainer/understanding_conda_forge/` 7 pages; `example_recipes/` pure-python, rust, go, abi3 | concept and example pages | whole |
| `U:docs/how-to/` basics (6), advanced (noarch, cross-compilation, CUDA x4, archs, bots, versions, runners, NumPy, fork, off-CI, autotools, Windows x3), emergencies (4) | how-tos | whole |
| `U:docs/` reference/runners, user/ pages, tutorials (3), glossary, index | rest of docs | whole |
| `U:news/` 2025-10-15, 2025-12-18, 2025-12-22, all eight 2026 entries | announcements | whole |
| `U:blog/` 11 posts 2025-10-09 to 2026-10-19 | announcements | whole |
| `U:community/cfep-index.md.tmpl`; github.com/conda-forge/cfep (cfep-26, cfep-27) | CFEP list | file names; 30-line headers of 26 and 27 |
| conda-smithy releases v2026.10.21 to v2026.12.22 | release notes | whole bodies (first 60 lines each) |
| conda-smithy `data/conda-forge.json`, `linter-messages.json` (main and v2026.12.2) | what the docs schema and linter pages render | whole (parsed) |
| conda-smithy `configure_feedstock.py`, `linter/{hints,lints}.py`, `lint_recipe.py` | rules cited below | part |
| conda-forge-pinning `recipe/conda_build_config.yaml` | global pins | part |
| conda-forge-webservices `commands.py` | bot command regexes | part |
| staged-recipes pipelines, `build_all.py`, PR template | submission process | part (template whole) |
| `api.anaconda.org/package/conda-forge/{dotnet,dotnet-sdk,dotnet-runtime}` | existence | name and version |
| the rattler-build v1 parser; `schema.json` of the recipe-format repository | two v1 key checks | part |
| `CFE:` SKILL.md (constraints, workflow, policy, CI, gotchas by grep), reference/{pinning, conda-forge-yml, ecosystem, python-min, abi3}, guides/{getting-started, sdist-missing-license}, quickref/bot-commands, templates/conda-forge-yml | the skill | whole for reference and quickref files named; part for SKILL.md |
| `CFE:` recipe-yaml, meta-yaml, selectors, jinja references; feedstock-maintenance, platform-expansion, migration, cross-compilation, ci-troubleshooting, testing-recipes | the skill | part (headings, grep, targeted ranges) |

Not covered: `U:community/` governance and minutes, `vote-results/`, news and blog before 2025-10, stub `index.mdx` pages, CFEP bodies, conda-forge-bot README, admin-requests README, `bot.inspection` (excluded by brief), `quickref/commands-cheatsheet.md`, atlas docs.

### 0.2 How the findings were checked

The audit named 145 findings, the skill's text or scripts against these sources. Five verification lanes then took
every one of them, the same day, and checked it by a run or by reading both sides. The runs used rattler-build 0.81.0,
pixi 0.87.0 (network probes with the network cut off and a scratch home folder) and conda-smithy at 2026.12.2 and
2026.12.22, on scratch recipes. Nothing ran on Windows or macOS.

The lanes gave 139 verdicts: 129 findings hold, 2 do not, 7 were already fixed on the branch, and 1 is an operator's
choice. They left 6 to the lead, who was applying the operator's decisions of that day. Read on that branch at
`d18cf922`, 3 of the 6 are fixed (G-cli-22, G-pixi-6, G-cf-49) and 3 still hold (G-cf-1 and G-cf-2, whose prose is
unchanged, and G-cf-21, whose pin moved while its sentence stayed). Section 6 gives those verdicts; all three were
corrected later that day, and its Status column says so.

The audit's working record, one `verdicts.md` a lane with the evidence, the fix and the test for each finding, is the
folder `~/.cache/cfe-upstream-audit-2026-12-23/verify/`. It is outside the repository and may not exist on another
machine; nothing here depends on it.

### 0.3 What was not checked

- rattler-build 0.82.0 was not run. Statements about it are readings of its source and notes.
- macOS and Windows behaviour is a reading, with one exception: win-64 and osx-arm64 recipes were rendered on Linux.
- No built package was uploaded, and `pixi publish` was not trialled on an estate package.
- Several findings are reported by two lanes (G-recipe-13 and G-cli-2, G-recipe-16 and G-cli-3, G-recipe-19 and
  G-cf-11, G-recipe-20 and G-cf-13, G-recipe-26 and G-cli-8, among others), so there are fewer than 145 distinct ones.
- Each `Not covered` line in section 0.1 names the upstream pages nobody read.

## 1. Executive summary

On 2026-12-23 the skill's knowledge of the v1 recipe format was behind the tool the estate already ran. Twenty of its
29 v1 templates and examples did not render with rattler-build 0.81.0. They were fixed that day, and a render test in
the skill now holds every one of them. The verification then showed that nearly everything else the audit named is
real too.

| Lane | S1 | S2 | S3 | S4 | Total |
|---|---|---|---|---|---|
| rattler-build recipe format | 16 | 16 | 8 | 2 | 42 |
| rattler-build command line | 10 | 7 | 9 | 5 | 31 |
| pixi | 4 | 9 | 4 | 4 | 21 |
| conda-forge docs and policy | 13 | 22 | 11 | 5 | 51 |
| All | 43 | 54 | 32 | 16 | 145 |

S1 means the skill produces a recipe or command that fails or lints red, or one of its scripts breaks. S2 means its
guidance misleads. S3 is an upstream feature or rule it does not know. S4 is wording. Verification raised G-cli-16
from S2 to S1.

What an agent most needs from the rest of this page:

1. **An unknown key or an undefined variable is an error in v1, not a silent no-op** (F-recipe-1, F-recipe-8). The v0
   names `run_constrained`, `build.run_exports` and `about.home` stop the parse. A `skip` entry is the exception: an
   unknown name there means "do not skip", so a wrong skip is silent (F-recipe-12).
2. **How a variant file is passed decides its rank.** Among `-m` files the last wins. A variant file beside the
   recipe is read without being asked for, and loses to every `-m` file (F-cli-13).
3. **conda-smithy moves faster than the tools.** R1-004, the two-Python test of a `noarch: python` recipe, went from a
   hint at 2026.12.2 to a lint error at 2026.12.22 (F-cf-1).
4. **rattler-build and pixi do not read the same configuration.** They share the `rattler` files; pixi's own files
   reach pixi only (F-cli-15, F-pixi-1).
5. **Upstream's own text is wrong in places**: the schema's default for `overlinking_behavior` (F-recipe-26), the
   0.81.0 `--help` on configuration files (F-cli-15), and the docs' ban on `depth` with a tag (F-recipe-20). A run
   decides.

Why the drift went unseen: the skill's tests compared its output with vendored copies and with its own prose, and the
tests that compare a vendored copy with upstream are marked `network` and do not run in the offline lanes. Section 10
names what holds this page.

## 2. rattler-build recipe format

### 2.1 Facts

#### Strictness (most different from older assumptions)

- F-recipe-1. Unknown keys are hard parse errors, not ignored: top level (PARSER/mod.rs:273), `build` (PARSER/build.rs:730), `about` (PARSER/about.rs:68-79), `source` (PARSER/source.rs:564), tests (PARSER/test_parser.rs:202,479). The message is `unknown field '…'`, and `unknown top-level field '…'` at the top level **[run]**.
- F-recipe-2. `build` accepts only: number, string, script, steps, noarch, flags, python, skip, always_copy_files, always_include_files, merge_build_and_host_envs, files, dynamic_linking, variant, prefix_detection, post_process (PARSER/build.rs:730). `run_exports` and `rpaths` are not build keys.
- F-recipe-3. `about` accepts 8 keys: homepage, license, license_file, license_family, summary, description, documentation, repository (PARSER/about.rs:68-79).
- F-recipe-4. `requirements` accepts build, host, run, run_constraints, extras, run_exports, ignore_run_exports (PARSER/requirements.rs:83-92). v0 `run_constrained` is renamed (UP/docs/converting_from_conda_build.md:140) **[run]**.
- F-recipe-5. A recipe with `outputs:` allows only recipe, version, build, about, extra, source, tests, outputs, schema_version, context at top (PARSER/output_parser.rs:124-139). `package`, `requirements`, `cache` are rejected.
- F-recipe-6. A top-level `cache:` is refused **[run]**; a `staging:` output plus `inherit:` replaces it. `rattler-build migrate-recipe` converts it (UP/docs/reference/cli/rattler-build/migrate-recipe.md).
- F-recipe-7. rattler-build treats `recipe:` and its `name`/`version` as optional (PARSER/output_parser.rs:63-75; SCHEMA ComplexPackage has no required key). conda-forge does not: conda-smithy 2026.12.22 fails a recipe with no `recipe.version` (`Package version is missing.`) and wants a top-level `about` with a license. A multi-output recipe names itself under `recipe:`. **[run] [corrected]**

#### Jinja and selectors

- F-recipe-8. Undefined variables are errors by default (UP/crates/rattler_build_jinja/src/jinja.rs:81). The shared-library suffix is `${{ SHLIB_EXT }}`, uppercase (jinja.rs:190). `shlib_ext` and `executable_ext` are both `undefined value` **[run]**. No variable holds an executable suffix: name a program without one under `package_contents.bin`.
- F-recipe-9. `build.string` adds `hash` and `build_number` to the context (stage1/build.rs:112-121); `${{ number }}` is undefined there **[run]**. The result must be CEP 26: at most 64 characters of `[A-Za-z0-9_.+]` (RF:434-439).
- F-recipe-10. `env.get("X")` errors when unset. A default is keyword-only, `env.get("X", default="..")` (UP/docs/reference/jinja.md:261-265); a positional one fails with `too many arguments`. `env.exists("X")` tests presence. **[run]**
- F-recipe-11. `aarch64` is linux/android only. `arm64` is osx-arm64, win-arm64 and iOS (UP/docs/selectors.md:79-80). They are not aliases: `win and aarch64` never fires. **[run]**
- F-recipe-12. A `skip` entry naming an unknown variable means "do not skip"; a malformed entry is an error (RF:689-692). So `skip: py < 39` skips nothing and says nothing; write `match(python, "<3.9")`. **[run]**
- F-recipe-13. Pin defaults: `lower_bound="x.x.x.x.x.x"`, `upper_bound="x"`, upper bound gets `.0a0`; `exact=True` includes the build string; `min_pin`/`max_pin` are errors (UP/docs/reference/jinja.md:108-140; jinja.rs:422-440). For 1.2.3 the default gives `>=1.2.3,<2.0a0` and `upper_bound="x.x"` gives `>=1.2.3,<1.3.0a0`. **[run]**
- F-recipe-14. `cmp` is removed (use `match`). Filters such as `map`, `select`, `title`, `round`, `indent`, `items`, `float` are removed (jinja.md:334-354). String methods do not exist either: `version.split('.')` and `version.replace(...)` fail with `unknown method`. Write the filter form, `(version | split('.'))[0]`. **[run] [corrected]**
- F-recipe-15. Also available: `is_linux/is_osx/is_windows/is_unix/is_ios/is_android(platform)`, `now()`, `datetimeformat/dateformat/timeformat`, `tojson`, `split`, `version_to_buildstring`, tests such as `is startingwith`. The date filters take a keyword, `now() | datetimeformat(format="%Y")`; a positional format fails **[run]**. `load_from_file` and `git.*` need `--experimental`.
- F-recipe-16. `variants.yaml` or `conda_build_config.yaml` next to the recipe is auto-loaded (UP/docs/variants.md:60-70). F-cli-13 gives its rank. A variant file has no `skip` key: one there skips nothing **[run]**.
- F-recipe-36. A `context.python_min` wins over the variant file when rattler-build renders, in both directions: a context 3.12 over a variant 3.11 renders `python 3.12.*`, and a context 3.9 renders `python 3.9.*`. With no context value the variant supplies it. **[run] [corrected]**
- F-recipe-37. `match(value, spec)` takes a version spec, not a substring: `match(p, "3.1")` fails with `missing range specifier`. **[run]**

#### Sources

- F-recipe-17. `sha256` and/or `md5`; `sha1` is an unknown field (RF:73) **[run]**. An empty `sha256: ""` is a placeholder that makes the build report the real sum (RF:79-83).
- F-recipe-18. `file_name` disables archive extraction (RF:117-120) **[run]**. `url` may be a list of mirrors (SCHEMA UrlSource).
- F-recipe-19. `attestations` (renamed from `attestation`, old name is an error, no `--experimental`) verifies Sigstore publishers (PARSER/source.rs:541-549; v0.81.0).
- F-recipe-20. `filter` works on path, url and git sources (RF:392-397). `submodules` defaults true, `lfs` false, `use_gitignore` true. `expected_commit` needs `--experimental`. `depth: 1` with a `tag` or a `rev` builds at 0.81.0, for a tag and a rev two commits behind HEAD, though the docs call it invalid (RF:181-189). `tag` and `rev` in one mapping is the error. **[run] [corrected]**
- F-recipe-21. `patches` may use `${{ SRC_DIR }}`, `RECIPE_DIR`, `BUILD_DIR`; `license_file` also `PREFIX`, `BUILD_PREFIX`, with globs (RF:260-284, 1815-1836).

#### Build

- F-recipe-22. `script` may be an object: `content` or `file`, plus `env`, `secrets`, `interpreter`, `cwd` (RF:540-566). Interpreters: bash, cmd, powershell, nu, brush, python, perl, rscript, ruby, node. A non-default interpreter belongs in `requirements.build`.
- F-recipe-23. A script path resolves against the recipe directory, adding `.sh`/`.bat` when it has no extension. A single-line string that matches no file runs as a command (UP/crates/rattler_build_script/src/execution.rs:254-330). No `scripts/` folder is searched. Multi-output recipes never auto-discover `build.sh` (UP/docs/build_script.md:25-28). **[run]**
- F-recipe-24. `build.steps` is experimental and exclusive with `script` (RF:639-666).
- F-recipe-25. `files: []` packages nothing (RF:773-793). `post_process`, `prefix_detection`, `always_include_files`, `always_copy_files`, `merge_build_and_host_envs`, `variant.{use_keys,ignore_keys,down_prioritize_variant}` are build keys.
- F-recipe-26. `overlinking_behavior` and `overdepending_behavior` default to `ignore` in source (stage1/build.rs:677-682) and docs (build_options.md:290-293). SCHEMA:1471 says `error`. The source wins. `ignore` and `error` are the only values; `warn` fails the parse **[run]**.
- F-recipe-27. `python.version_independent` makes the output `noarch: python` per subdir and drops run exports from `python`; `cpython >=X` comes from the run export of `python-abi3` in host, so an abi3 recipe with no `python-abi3` gets no Python floor (resolved_dependencies.rs:853-865). `python-abi3 ${{ python_min }}.*` belongs in host (snippets/recipes/py-rattler.yaml:28).
- F-recipe-28. `build.flags` no longer needs `--v3` (v0.78.0; v3.md:46). RF:485-488 still says it does and is stale. `requirements.extras` is accepted without `--v3` **[run]**; consuming `pkg[extras=[x]]`, `flags=[..]` or `when=".."` needs `--v3`, which is beta and not for shared channels (v3.md:3-23).
- F-recipe-29. SCHEMA:395-411 allows only literal `generic`/`python` for `noarch`; the parser also accepts `${{ "python" if x }}` (PARSER/build.rs:156-160). Editors may red a valid recipe.
- F-recipe-30. `$schema` is an accepted top-level key in single-output recipes (PARSER/mod.rs:258-270). The multi-output key list (output_parser.rs:124-139) does not include it, though SCHEMA ComplexRecipe does.

#### Tests and outputs

- F-recipe-31. Test kinds: script, python, perl (`uses`), r (`libraries`), ruby (`requires`), downstream (one string; a list fails **[run]**), package_contents. A test item with none of these errors (PARSER/test_parser.rs:167).
- F-recipe-32. `python.pip_check` defaults true; `python_version` is a string or a list (RF:1388-1405). Script tests take `requirements.{build,run}` and `files.{source,recipe}`.
- F-recipe-33. `package_contents` keys: files, site_packages, bin, lib, include, strict. Sections also take `exists`/`not_exists`. There is no `share` key.
- F-recipe-34. Staging outputs allow `staging.name`, `source`, `requirements.{build,host,ignore_run_exports}`, `build.{script,steps}`; no `about`/`tests`. `inherit:` takes a name or `{from, run_exports}`; `inherit: null` takes the top-level build. Top-level tests are inherited only then (multiple_output_cache.md:169-174).
- F-recipe-35. `generate-recipe` has pypi, cran, cpan, luarocks. There is no `convert`. CRAN `--tree` now covers only dependencies missing from conda-forge (`--all` for the old way); `--staged-recipes` and `--maintainer` exist. **[run]**
- F-recipe-38. Run exports: `strong` reaches `run` from a build or a host dependency, `weak` from a host dependency only; `weak_constraints` and `strong_constraints` do the same into `run_constraints`; `noarch` reaches only a downstream `noarch` package (RF:1217-1232).

### 2.2 Version-sensitive facts

| Fact | Changed in | Source |
|---|---|---|
| `--env-isolation strict` default | 0.62.0 | release notes |
| Staging outputs out of experimental; no `build.sh` auto-discovery in multi-output | 0.63.0 | release notes |
| Default Windows compiler `vs2022` | 0.66.2 | release notes |
| Late-bound dir variables in patches and license_file | 0.67.0 | release notes |
| `SHLIB_EXT` in Jinja; `filter` on url/archive sources; empty sha256 placeholder | 0.68.0 | release notes |
| `build.steps`; top-level `$schema` | 0.72.0 | release notes |
| `files: []` packages nothing; bad `skip` errors; `PATHS_JSON`/`INDEX_JSON` | 0.76.0 | release notes |
| CRAN `--tree` only missing deps | 0.77.0 | release notes |
| `build.flags` without `--v3` | 0.78.0 | release notes |
| CRAN `--staged-recipes`; generators emit `schema_version: 1` | 0.79.0 | release notes |
| minijinja 3; date filters, `now()` | 0.80.0 | release notes |
| `attestation` renamed `attestations`, GA | 0.81.0 | release notes |
| strict `package_contents` ignores `etc/conda/test-files/` | 0.82.0 | release notes |
| conda-forge dropped Python 3.10 | 2026-08-31 | conda-forge.github.io/news/2026-08-31-python-3-10.md |
| conda-forge default GCC 15 / Clang 21 | announced 2026-08-06 | news/2026-08-06-moving-to-gcc-15-clang-21.md |

## 3. rattler-build command line and build behaviour

### 3.1 Facts

#### Command line

- **F-cli-1.** The subcommands are `build`, `publish`, `test`, `rebuild`, `upload`, `completion`, `generate-recipe`, `auth`, `debug`, `package`, `bump-recipe`, `migrate-recipe`. There is no `lint`, `render` or `convert` (`U/src/opt.rs:58-116`). **[run]**
- **F-cli-2.** `debug` requires a subcommand: `setup`, `shell`, `host-add`, `build-add`, `workdir`, `run`, `create-patch` (`U/src/opt.rs:125`). The old `--debug` flag was removed in 0.61.0, and `debug -r <file>` is an error: `debug setup --recipe <file>` prepares the build, `debug run` runs it. `create-patch` works on url and git sources, not on `path:` ones. **[run]**
- **F-cli-3.** `migrate-recipe` converts the deprecated top-level `cache:` key to `staging` outputs. It does not convert `meta.yaml`; `conda-recipe-manager convert` does **[run]**. A recipe that still has `cache:` now stops the build with an error that names this command (`U/src/lib.rs:293-300`).
- **F-cli-4.** `--no-test` is hidden and deprecated in favour of `--test skip|native|native-and-emulated`; the default is `native-and-emulated`. 0.81.0 still accepts `--no-test` and prints no warning **[run]** (`U/src/opt.rs:747-749`, `U/crates/rattler_build_core/src/tool_configuration.rs:55-63`).
- **F-cli-5.** `generate-recipe pypi|cran|cpan` print to stdout unless `-w` is given (`pypi.rs:1104`, `cran.rs:1191`, `cpan.rs:678`). `luarocks` prints when `--write-to` equals `.`; any other value writes `<name>/recipe.yaml` in the current directory, and the value is not used as a path (`luarocks/mod.rs:225`). A PyPI version is `--version`, never `name==x`, which ends in a 404; `cran` takes no version **[run]**.
- **F-cli-6.** `generate-recipe cran --tree` generates only dependencies missing from conda-forge since 0.77.0 (`--all` restores the old behaviour); `--staged-recipes` and `--maintainer` shape a conda-forge submission. A recipe made with `--staged-recipes` names `${{ cran_mirror }}`, so it renders only with the pinning. `cpan --tree` prints "not yet implemented". **[run]**
- **F-cli-7.** `test` takes exactly one `-p/--package-file` (`U/src/opt.rs:1259`), and the package sits in `<out>/<subdir>/`, not in `<out>/` **[run]**. `rebuild` takes `-p` with a path or URL.
- **F-cli-8.** `--output-dir` defaults to `./output` and also reads `CONDA_BLD_PATH` (`U/src/opt.rs:438`).

#### Build behaviour

- **F-cli-9.** The default `--env-isolation strict` isolates environment variables only. It passes `SSL_CERT_*`, `REQUESTS_CA_BUNDLE`, `SSH_AUTH_SOCK`, `DISPLAY`, proxy variables and a few platform variables, sets `HOME` to the work directory, `USER=rattler`, `LANG=C.UTF-8` (`U/crates/rattler_build_script/src/runner/environment.rs:8-33`, `U/crates/rattler_build_core/src/env_vars.rs:348,434`). It does not block the network: a strict build fetched a page from the internet **[run]**.
- **F-cli-10.** Network blocking is only the experimental `--sandbox`, off by default, Linux and macOS only (`U/docs/sandbox.md:10-13`).
- **F-cli-11.** The build host, not the target platform, picks the script file (`.sh` on Unix, `.bat`/`.ps1` on Windows) and the wrapper shell (`U/crates/rattler_build_script/src/script.rs:250`, `shell_dialect/mod.rs:87-90`). A win-64 build on Linux runs `build.sh`; with only a `build.bat` it exits 0 and packages no file. **[run]**
- **F-cli-12.** A script name resolves against the recipe directory, with the extension added. There is no implicit `scripts/` folder. A bare name that matches no file is run as an inline command (`U/crates/rattler_build_script/src/execution.rs:254-330`).
- **F-cli-13.** `variants.yaml`, or else `conda_build_config.yaml`, next to the recipe is always loaded unless `--ignore-recipe-variants` is given, including when `-m` is passed, and it ranks below every `-m` file (`U/src/lib.rs:307-334`, `U/docs/variants.md:60-70`). Among `-m` files the last wins, so a recipe's own file counts only when it is passed again as the last one. `--variant key=value` overrides a key; over the pinning a single `python` value fails on the zip key `is_python_min`. **[run]**
- **F-cli-14.** `channel_sources` entries are split on commas. Passing `-c` as well is an error **[run]**; `default-channels` from a config file yields silently (`U/src/lib.rs:498-531`).
- **F-cli-15.** Unless `--no-config` or `--config-file` is given, 0.81.0 loads, lowest rank first: `/etc/rattler/config.toml`, `/etc/rattler-build/config.toml`, `~/.config/rattler/config.toml`, `$RATTLER_HOME/config.toml`, `~/.config/rattler-build/config.toml` and `~/.rattler-build/config.toml` (`$XDG_CONFIG_HOME` stands for `~/.config` when it is set). It never loads pixi's `~/.pixi/config.toml`, whatever its `--help` says (`U/src/config.rs:50-72`; dropped in 0.74.0). **[run] [corrected]** In 0.82.0 proxy, TLS, package cache, repodata, concurrency and multichannel settings are read from them.
- **F-cli-16.** From 0.82.0 the bash build script runs with the build environment's `bash` when it has one (`U/crates/rattler_build_script/src/shell_dialect/bash.rs:44-50`).
- **F-cli-17.** On macOS targets the builtin relinker runs first and `install_name_tool` is only the fallback; `codesign` runs as a subprocess unless `RATTLER_BUILD_BUILTIN_CODESIGN` is set (`U/crates/rattler_build_core/src/macos/link.rs:348-356`).
- **F-cli-18.** `script:` environment variables are `build.script.env` / `secrets`. The v1 `Build` object has no `env` key.

#### Outputs, failures, exit status

- **F-cli-19.** Layout: `<out>/<subdir>/`, `bld/rattler-build_<name>_<ts>/{work,build_env,host_env_placehold…}`, `work/conda_build.log`, `src_cache/`, `build_cache/`, `test/`, `broken/`, `rattler-build-log.txt` whose last line is JSON (`U/docs/debugging_builds.md:200-224,345`).
- **F-cli-20.** A package whose test fails is moved to `<out>/broken/` and the channel is reindexed (`U/src/lib.rs:682-703`). A test environment that cannot solve goes the same way. The run exits 1 **[run]**.
- **F-cli-21.** With `--continue-on-failure`, build and test failures are logged as warnings and the run exits 0: a failed script and a failed test both did **[run]** (`U/src/lib.rs:783-794, 705-708, 874-894`). Read the log and `broken/`, not the exit code.
- **F-cli-22.** When every variant is skipped the log reads `Starting build of 0 outputs (1 at a time)` and the run succeeds (`U/src/lib.rs:756`).
- **F-cli-23.** Real failure strings include `sha256 checksum validation failed`, `No license files were copied`, `The following license files were not found: …`, `Overlinking against: …`, `contains symlinks which are not supported`, `Script failed to execute`, `Template rendering failed: …`, `unknown field '…'`, `No candidates were found for …`.
- **F-cli-24.** `build --render-only --with-solve` solves the build and host requirements without building. It does not solve `run:` or test requirements, and an output that hosts a sibling output fails until the sibling is on a channel. **[run] [corrected]**
- **F-cli-25.** `.ci_support/<platform>.yaml` carries no `python_min` and no compiler version, so a build with that file alone fails on `${{ python_min }}` and leaves the compiler unpinned; the pinning file supplies both. **[run]**
- **F-cli-26.** `package inspect --paths` lists a `.conda`; `tar -t` fails on one, since it is a zip of two archives. `bump-recipe` moves version, sha256 and build number, never dependencies. **[run]**

### 3.2 Version-sensitive facts

| Fact | Version | Source |
|---|---|---|
| `--debug` flag removed | 0.61.0 | release notes |
| `--env-isolation`, default `strict` | 0.62.0 | release notes |
| Multi-output no longer picks up `build.sh`/`build.bat`; `staging` outputs stable | 0.63.0 | release notes |
| V3 packages behind `--v3` | 0.64.0 | release notes |
| Default config discovery | 0.69.0 | release notes |
| pixi config files no longer read; shared rattler config | 0.74.0 | release notes, `config.rs:71` |
| `files: []` packages nothing; malformed `skip` errors; `PATHS_JSON`/`INDEX_JSON` at test time | 0.76.0 (breaking) | release notes |
| `--parallel-builds`, `--continue-on-failure=skip-dependents`, `cran --tree` behaviour change | 0.77.0 (behaviour change) | release notes |
| `build.flags` no longer needs `--v3` | 0.78.0 | `U/CHANGELOG.md:230` |
| `cran --staged-recipes`; generators emit `schema_version: 1` | 0.79.0 | release notes |
| `--render-only` honours `--skip-existing`; `package attest` | 0.80.2 | release notes |
| Source key `attestation` renamed `attestations`; no `--experimental` needed | 0.81.0 (breaking for experimental users) | release notes, `parser/source.rs:547` |
| Multichannels; more settings read from config | 0.82.0 | release notes |
| `py-rattler-build` needs Python >= 3.11 | 0.82.0 (breaking) | release notes |
| Build-env `bash` runs the script; recipe errors in `build.script` reported; SONAME symlinks counted in linking checks; strict `package_contents` ignores rattler-build test files; dashed variant versions accepted in `match`; more Windows system variables | 0.82.0 | release notes, `U/CHANGELOG.md:29-54` |
| Substituted `$PREFIX` shown magenta in terminal; log files plain | 0.82.0 | release notes |

No command-line flag or subcommand was added or removed between 0.81.0 and 0.82.0 (`src/opt.rs` diffed at both tags: only channel types and help text differ).

## 4. pixi

### 4.1 Facts

#### The skill's five statements about pixi configuration, as it read on 2026-12-23

| Statement (skill/SKILL.md, § its pixi configuration; skill/scripts/_http.py, `read_pixi_config`) | Verdict at v0.87.0 |
|---|---|
| Reads `/etc/pixi`, `~/.pixi`, `./.pixi` in that order, later wins | Relative order holds. The list is incomplete (F-pixi-1). |
| A top-level key is replaced whole | Does not hold in general. True for scalars and for a non-empty `default-channels` (F-pixi-4). |
| `mirrors` is a union over source URLs | Holds. |
| `pypi-config` merges per key; `extra-index-urls` concatenates, earlier first | Holds (`allow-insecure-host` concatenates too). |
| `$PIXI_HOME` and `$XDG_CONFIG_HOME/pixi` are not read | True of CFE's own reader. pixi reads both, and `$PIXI_HOME` replaces `~/.pixi`. |

#### Configuration

- **F-pixi-1** Load order, lowest first (Linux traced **[run]**; macOS and Windows read) **[corrected]**:
  1. the shared system file, `/etc/rattler/config.toml` (Windows `C:\ProgramData\rattler\config.toml`);
  2. pixi's system file, `/etc/pixi/config.toml` (Windows `C:\ProgramData\pixi\config.toml`);
  3. the shared user file: Linux `<cfg>/rattler/config.toml`; macOS `$XDG_CONFIG_HOME/rattler/` if set, then `~/Library/Application Support/rattler/`; Windows `%APPDATA%\rattler\`; then `$RATTLER_HOME/config.toml` if set;
  4. pixi's user file: the same three places under `pixi/`, then `$PIXI_HOME/config.toml`, else `~/.pixi/config.toml`;
  5. `<workspace>/.pixi/config.toml`, then the command line.

  `<cfg>` is `$XDG_CONFIG_HOME` when it is an absolute path, else `~/.config`. `$PIXI_HOME` replaces `~/.pixi`, and XDG replaces `~/.config`; neither adds a layer. `crates/pixi_config/src/lib.rs:3720`, `lib.rs:3665`, `rl:locations.rs:193-260`.
- **F-pixi-2** The docs table lists `$PIXI_HOME` beside `~/.pixi`, and `$XDG_CONFIG_HOME` beside `~/.config`, as separate layers (`docs/reference/pixi_configuration.md:7-25`). The source reads one of each pair (`lib.rs:702-707`, `lib.rs:3675`). Trust the source.
- **F-pixi-3** The `rattler` files are read by every rattler-based tool, `rattler-build` included. They accept only shared keys; `pypi-config` is not one, and pixi-only keys there are ignored with a warning (`pixi_configuration.md:61-68`, `rl:config.rs:149`) **[run]**. `pixi config set --shared` writes the user one.
- **F-pixi-4** Merge rules: `mirrors` per source URL (`lib.rs:2789`); `default-channels` replaced only when non-empty, so an empty list keeps the lower one **[run]** (`lib.rs:2793`); `repodata-config`, `concurrency`, `proxy-config`, `s3-options`, `shell`, `cache` and the other tables merge field by field; `pypi-config` as in the table above (`lib.rs:1545`). One exception to "later wins": `tool-platform` keeps the lower layer (`lib.rs:2859`). `default_channels` is still accepted as an alias (`lib.rs:1715`) **[run]**.
- **F-pixi-5** `PIXI_NO_CONFIG` skips all system and user files; `PIXI_CONFIG_FILE` loads only that file. The project file is read in both cases (`lib.rs:655-680`). `PIXI_NO_CONFIG` is on for y, yes, t, true, on or 1 and off for n, no, f, false, off or 0; any other value, the empty one included, is an error, and so are both variables at once. **[run]**
- **F-pixi-6** Since 0.84.0 a config file that fails to parse is a hard error; unknown keys still only warn (`CHANGELOG.md:302-309`).
- **F-pixi-7** `pypi-config.index-url` and `extra-index-urls` are written into new manifests by `pixi init` and never applied to an existing workspace: `pixi lock` still went to `pypi.org` **[run]** (`pixi_configuration.md:449-451`, `crates/pixi_api/src/workspace/init/mod.rs:159-160`). `keyring-provider` and `allow-insecure-host` do act globally.
- **F-pixi-8** `default-channels` applies only to commands that take no channels from a workspace or environment (`pixi exec`, `init`, `global install`, `search` outside a workspace); a workspace install never reads it **[run]**. Entries may be names or URLs (`pixi_configuration.md:117-126`).
- **F-pixi-9** A mirror key matches by longest URL prefix, so a whole host can be mirrored **[run]** (`pixi_configuration.md:752-761`, `crates/pixi_utils/src/reqwest.rs:43-70`). Targets may be `oci://` or `s3://`. Mirrors also apply to PyPI, which needs one entry for `https://pypi.org/simple` and one for `https://files.pythonhosted.org/packages` (`pixi_configuration.md:781-785`).
- **F-pixi-10** pixi's source and docs never mention `UV_INDEX_URL`, `UV_DEFAULT_INDEX`, `UV_NATIVE_TLS` or `UV_KEYRING_PROVIDER` (0 hits over `crates` and `docs`, and none in the 0.87.0 binary **[run]**). `UV_CONCURRENT_*` are honoured.
- **F-pixi-11** `tls-root-certs` defaults to `webpki` on release binaries (rustls) and to `system` on conda-forge builds (native-tls). `SSL_CERT_FILE` and `SSL_CERT_DIR` override it (`pixi_configuration.md:194-204`). `REQUESTS_CA_BUNDLE` appears in neither pixi's source nor its binary **[run]**.
- **F-pixi-12** A config `exclude-newer` applies to `pixi exec` and seeds new manifests; it never applies to an existing workspace (`pixi_configuration.md:127-145`, `crates/pixi_cli/src/exec.rs:216-225`).
- **F-pixi-13** Authentication: `pixi auth login` (OAuth, `--token`, `--username/--password`, `--conda-token`), stored in the OS keyring, else `~/.rattler/credentials.json`; `RATTLER_AUTH_FILE` replaces both; `.netrc` also works (`docs/deployment/authentication.md:47,158,207`).

#### Commands

- **F-pixi-14** `pixi exec` caches its environment under a hash of specs, channels, platform, offline flag and `exclude-newer`, and reuses it until `--force-reinstall` or `pixi clean cache --exec`. A version floor is not re-solved: after a newer build was published, the same command still ran the old one **[run]** (`exec.rs:233-276`).
- **F-pixi-15** A bare `pixi run <task>` whose task exists in several environments, none of them `default`, prompts on a terminal and errors otherwise (`the task '…' is ambiguous` **[run]**), unless an activated shell already names the environment (`crates/pixi_task_resolve/src/search.rs:439-452`, `crates/pixi_cli/src/cli_interface.rs:41`, `crates/pixi_manifest/src/environment.rs:88-91`). A task `default-environment` key settles it.
- **F-pixi-16** For a task without typed `args`, a leading `--` is stripped (`graph.rs:338`).
- **F-pixi-17** `pixi build` is hidden and deprecated; use `pixi publish`, where `--output-dir` becomes `--target-dir` (the warning prints the equivalent command **[run]**) (`crates/pixi_cli/src/build.rs:69-97`, `lib.rs:180`).
- **F-pixi-18** `pixi publish --path` accepts `recipe.yaml`, and `--to` takes prefix.dev, anaconda.org, Cloudsmith, S3, Quetz, Artifactory or a local channel (`publish/mod.rs:113-127`). `pixi upload` uploads prebuilt files to the same kinds of server. Whether a bare `--path recipe.yaml` publish needs the `pixi-build` preview flag was not verified.

#### Manifest, lock, ecosystem

- **F-pixi-19** Deprecated: `platform` in a platform entry (now `subdir`), `[system-requirements]`, top-level `[exclude-newer]` and `[pypi-exclude-newer]`, `package.build.channels` and `additional-dependencies`, `depends_on`. `[project]` is a deprecated alias of `[workspace]`. `pixi-build` is still a preview flag.
- **F-pixi-20** Lock v7 has one top-level `packages` list shared by all environments and platforms, with `conda`, `pypi` and `conda_source` records (`docs/workspace/lock_file.md:105-140`; `R/pixi.lock` holds 36 `conda_source` records).
- **F-pixi-21** `PIXI_WORKSPACE_*` are the preferred activation variables; `PIXI_PROJECT_*` are legacy aliases, still set (`docs/reference/environment_variables.md:88-104`).
- **F-pixi-22** The build backends moved into the pixi repository; `prefix-dev/pixi-build-backends` is archived (GitHub API, 2026-12-23). They are `crates/pixi_build_*`: cmake, python, rattler-build, rust, mojo, r, ros. pixi-pack lives at `quantco/pixi-pack` (`docs/deployment/pixi_pack.md:3`).

### 4.2 Version-sensitive facts

| Fact | Changed in | Source |
|---|---|---|
| `pixi build` merged into `pixi publish`; lock format v7 | 0.68.0 | CHANGELOG |
| `--no-config`, `--config-file` | 0.70.0 | CHANGELOG |
| `--offline` / `offline` (restricted solves 0.75.0) | 0.74.0 | CHANGELOG |
| Shared `rattler` config layer read | 0.78.0 | `CHANGELOG.md:727` |
| `PIXI_WORKSPACE_*` variables | 0.82.0 | CHANGELOG |
| Config parse failure is an error; config `exclude-newer`; top-level `exclude-newer` tables deprecated | 0.84.0 | CHANGELOG |
| `subdir` replaces `platform`; `pixi tree --json` | 0.85.0 | CHANGELOG |
| Windows system config must be admin-owned (security fix) | 0.86.0 | `CHANGELOG.md:68-73` |
| Backend `extra-args` entries are single quoted arguments (breaking); `pixi lock --with-constraint` | 0.86.0 | `CHANGELOG.md:84-97` |
| `package-cache` layers; `config list --describe`; v7 lock forward-compatibility fix; relative cache directory overrides rejected | 0.87.0 | `CHANGELOG.md:8-45` |

## 5. conda-forge documentation and policy

### 5.1 Facts

#### Linter and submission (the skill had these wrong, or did not know them, on 2026-12-23)

- **F-cf-1** `R1-004`: a `noarch: python` python test must cover two Pythons. It is a hint at conda-smithy 2026.12.2 and a lint error at 2026.12.22: the single-version form exits 0 on the first and 1 on the second. `[${{ python_min }}.*, "*"]` passes, and so does `${{ python_check_max }}.*` as the second entry for the lint; the installed pinning (2026.09.25) does not define `python_check_max`, so a local render of that form fails: write `"*"`. **[run] [corrected]** A single version is allowed only when `run:` python has a `<` bound, else skip with `linter.skip: [NoarchPythonTestLatest]`. A python test with no `python_version` fails too. `L:dl-smithy/lints.py:463-482`; `L:dl-smithy/linter-messages.json:1123`.
- **F-cf-2** `R-051`: a recipe folder with both `meta.yaml` and `recipe.yaml` lints red, and the linter returns at once, hiding every other lint. Present in 2026.12.2 and 2026.12.22 **[run]**. `L:dl-smithy/lint_recipe.py:181-184`.
- **F-cf-3** `R-028`: a compiled wheel as `source.url` is a lint **[run]** (skippable); guidelines require explicit approval for any binary. `L:dl-smithy/lints-v2026.12.2.py:667-668`; `U:docs/maintainer/guidelines.md:240-242`.
- **F-cf-4** `R-035`: any `__osx >...` in `run` or run constraints is a lint **[run]**; use `stdlib` plus `c_stdlib_version`. `L:dl-smithy/lints-v2026.12.2.py:903`.
- **F-cf-5** `c_stdlib_version` on macOS below 11.0 is a lint (`MacosStdlibBelowPinning`) **[run]**. `L:dl-smithy/lints-v2026.12.2.py:787-791`; `U:news/2026-02-06-macOS-11.md:29-38`.
- **F-cf-6** `conda-forge.yml` is validated with `additionalProperties: false`; an unknown key lints **[run]**. `channel_sources` and `channel_targets` are keys of `conda_build_config.yaml`, not of this file. `L:dl-smithy/conda-forge.json:2292`.
- **F-cf-7** `R-050 LegacyPypiUrl` is a hint and matches only `https://pypi.io/`. `pypi.org` is not flagged, at either version **[run]**. `L:dl-smithy/hints-v2026.12.2.py:53`.
- **F-cf-8** `R-052`: a `python_min` equal to or below the global floor draws a hint, never an error **[run]**. `L:dl-smithy/hints.py` (`_hint_redundant_python_min`); `U:docs/how-to/basics/noarch.mdx:162`.
- **F-cf-9** `linter.skip` takes class names since 2026.12.19; legacy `lint_*` values are deprecated and hinted (`FC-003`) **[run]**. Release note v2026.12.19.
- **F-cf-10** New rules: `RC-004/005/006` compiler overrides, `R-053` abi3audit, `R-054` empty-file hash, `R1-006/007/008/009`, `R0-007/008`, `CF-005` custom workflows, `CF-013` feedstock name. `L:dl-smithy/messages.txt`.
- **F-cf-11** staged-recipes checklist: "Recipe uses the v1 `recipe.yaml` format, or this PR explains" why deprecated v0. `L:dl-pinning/staged_pr_template.md`.
- **F-cf-12** Docs generate with `grayskull pypi --use-v1-format --strict-conda-forge`; without the first flag grayskull writes a `meta.yaml` **[run]**. `U:docs/maintainer/adding_pkgs.mdx:63`.
- **F-cf-13** staged-recipes builds x86_64 only pre-merge (linux-64, CUDA 12.9 and 13.0, osx-64, win-64). `L:dl-staged/azure-pipelines-osx.yml`.

#### CI, platforms, configuration

- **F-cf-14** `os_version` picks the build container, not glibc. glibc comes from `c_stdlib_version` plus `stdlib('c')`. `U:docs/maintainer/knowledge_base.mdx:1531-1582`; `L:dl-smithy/conda-forge.json:2481`.
- **F-cf-15** The default Linux image is AlmaLinux, not cos7. Pinning selects `alma10` and the schema text of 2026.12.22 says `alma9` (upstream disagrees with itself). The default glibc floor stays 2.17, from `c_stdlib_version`. `L:dl-pinning/conda_build_config.yaml:194`; `L:dl-smithy/conda-forge.json:2481`.
- **F-cf-16** Default platforms: `linux_64`, `osx_64`, `win_64`. Default providers: GitHub Actions for all linux and Windows legs; Azure for `osx_64`; `osx_arm64` is Azure at 2026.12.2 and GitHub Actions since 2026.12.19, once enabled (it is off by default). ppc64le and s390x are emulated on GitHub Actions. `L:dl-pinning/sm.py:140-167`, `sm-v2026.12.2.py:147-157`.
- **F-cf-17** `provider` maps the **build** platform, not the target. With `build_platform: {linux_aarch64: linux_64}`, `provider.linux_aarch64` is not read for that leg: with and without the line, conda-smithy builds the same matrix **[run]**. `L:dl-pinning/sm.py:1521-1534`; schema `provider` description.
- **F-cf-18** `noarch_platforms` builds on each listed platform and may give distinct `__unix`/`__win` artifacts; guards are mandatory: without them two hosts give one build string with different run dependencies **[run]**. `U:docs/how-to/advanced/noarch.mdx:34-39,126-137`.
- **F-cf-19** Unset `test` becomes `all`, and unset `conda_install_tool` is `micromamba`. `L:dl-pinning/sm.py:2581`.
- **F-cf-20** New `conda-forge.yml` key `trusted_publishers`: named CI jobs may request a version update with no stored secret. `L:dl-smithy/conda-forge.json:2616`.
- **F-cf-21** A feedstock may run at most 50 concurrent GHA jobs; only smithy-generated workflows are allowed. `U:news/2026-03-08-move-to-github-actions.md:9-12`.
- **F-cf-22** New output names on an existing feedstock are not auto-registered; request them through admin-requests. `U:docs/maintainer/infrastructure.mdx:833-839`.
- **F-cf-23** Broken packages are marked through a PR to `admin-requests`. `U:docs/how-to/emergencies/remove-broken-packages.md:11`.
- **F-cf-24** Admin commands are: rerender, add noarch: python, lint, update team, restart ci, ping team, rerun bot, add/remove bot automerge, add/remove user, update version, convert to v1. None archives, closes, marks broken or regenerates workflows. `U:docs/maintainer/infrastructure.mdx:302-416`; `L:dl-web/commands.py:35-56`.

#### Toolchain, Python, variants

- **F-cf-25** Global pins today: GCC 15, Clang 22, gfortran 15, CUDA 12.9 and 13.4, VS 2022, Arrow 23 to 26, PyTorch 2.14, Qt6 6.11. `L:dl-pinning/conda_build_config.yaml:6-9,87-88,553,1105,1123`. The estate's installed pinning of 2026-09 still reads Clang 21, and the 2026-08-06 news says 21 too: read the installed file, never a number from here.
- **F-cf-26** `python_min` is 3.11 (3.14 on win-arm64 and linux-riscv64); `python_check_max` is 3.14 on upstream `main` and smithy accepts `${{ python_check_max }}.*` in place of `"*"` **[run]**; the installed pinning (2026.09.25) does not define it, and a local render of that form fails. `L:dl-pinning/conda_build_config.yaml:1084-1096`.
- **F-cf-27** Python 3.15 rc: noarch and abi3 work now; Windows moves to `lib\python\site-packages`; `libpython` is its own package and embedders must depend on it. `U:blog/2026-09-03-python-315.md:25-28,48-82`.
- **F-cf-28** v1 skips use `match(python, "<3.12")`; `aarch64` is Linux only, win/mac ARM is `arm64` **[run]**. `U:docs/maintainer/adding_pkgs.mdx:396`; `U:docs/maintainer/understanding_conda_forge/jinja-templating.mdx:253-254`.
- **F-cf-29** v1 uses `host_platform` for cross-compile conditions; `target_platform` is called technically incorrect. Both still work, so this is form **[run]**. `U:docs/how-to/advanced/cross-compilation.mdx:54-68`.
- **F-cf-30** v1 keys are `requirements.run_constraints` and `requirements.run_exports`; rattler-build rejects `run_constrained` and `build.run_exports` as unknown fields, 0.81.0 already **[run]**. `U:docs/maintainer/adding_pkgs.mdx:570`; rattler-build's `crates/rattler_build_recipe/src/stage0/parser/requirements.rs:82-93`.
- **F-cf-31** Adding `numpy` to `host` is enough; its run-export supplies bounds. `pin_compatible("numpy")` in `run` raises the runtime floor to the build's own numpy (from 1.25 to 2.5.5 in the probe) **[run]**. `U:docs/how-to/advanced/numpy.mdx:11`.
- **F-cf-32** Default `pin_subpackage` bounds are a range, not an exact build **[run]**. `U:docs/maintainer/understanding_conda_forge/jinja-templating.mdx:448`.
- **F-cf-33** libGL users depend on `libgl-devel`, not CDTs; upstream's own `cdt()` example still shows the mesa one. `U:docs/maintainer/knowledge_base.mdx:284`.
- **F-cf-34** conda-forge publishes `dotnet-sdk` 11.0.101 and `dotnet-runtime` 11.0.1 (from the `dotnet` family). anaconda.org API, and `pixi search` **[run]**.
- **F-cf-35** `go`, `nodejs`, `dotnet`, `zig`, Qt and others need macOS newer than the 11.0 floor (go: 12.0). `U:news/2026-02-06-macOS-11.md:23-27`.
- **F-cf-36** `cuda-arch` / `__cuda_arch` select builds by GPU compute capability; opt in with `cuda_arch_version`. `U:blog/2026-10-19-cuda-arch.md:62-67`.
- **F-cf-37** `linux-riscv64` is live (cross-built, glibc 2.39); `win-arm64` is experimental. Feedstocks ask for an architecture through a file under the pinning's `migration_support/`: `osx_arm64.txt`, `arch_rebuild.txt` (aarch64 and ppc64le) and `win_arm64.txt`. The page names no riscv64 file. **[corrected]** `U:blog/2026-09-15-riscv64.md`; `U:docs/how-to/advanced/enable-archs.md:25-68`.
- **F-cf-38** `@conda-forge-admin, please convert to v1` converts with conda-recipe-manager (2026-08-28). `U:news/2026-08-28-admin-recipe-v1-conversion-command.md:4`.
- **F-cf-39** A version-less upstream uses `0.0.0.YYYY.MM.DD`; the bot stops after three open version PRs; LTS branches need `bot.abi_migration_branches` on `main`. `U:docs/maintainer/knowledge_base.mdx:1867`; `updating_pkgs.md:90`; `how-to/advanced/several-versions.md:71`.
- **F-cf-40** The docs ask that a license be identified and allow redistribution, not that it be OSI-approved (`U:docs/maintainer/guidelines.md:201`). conda-forge ships `mongodb` under SSPL-1.0 and `terraform` under BUSL-1.1 (anaconda.org API, 2026-12-23).
- **F-cf-41** `skip_render` lists files that conda-smithy does not render. A platform name there does nothing; a platform is skipped in the recipe.

### 5.2 Version-sensitive facts

| Fact | Changed in | Source |
|---|---|---|
| macOS floor 11.0 | 2026-02 | `U:news/2026-02-06-macOS-11.md` |
| External MPI moved to `mpi-external` label | 2026-01-29 | news |
| GitHub Actions builds available | smithy 3.57.1, 2026-03 | news 2026-03-08 |
| GCC 15 / Clang 21 default (pin now Clang 22) | 2026-08-13 approx | news 2026-08-06; pinning |
| `please convert to v1` | 2026-08-28 | news |
| Python 3.10 dropped | 2026-08-31 | news |
| Python 3.15 rc, `libpython`, Windows layout | 2026-09-03 | blog; CFEP-27 |
| `linux-riscv64` early platform | 2026-09-15 | blog |
| `cuda-arch` | 2026-10-19 | blog |
| `workflow_settings.vm_image`; `azure.settings_*.pool` deprecated | smithy 2026.11.6 | release notes |
| travis/circle/appveyor/drone/woodpecker/idle_timeout keys deprecated | smithy 2026.12.2 | release notes |
| `osx-arm64` on GHA by default; `linter.skip` class names; `RC-004..006`; `channel_priority` reaches rattler-build | smithy 2026.12.19 | release notes |
| Linux build mount moves to `/opt/conda-bld` | smithy 2026.12.20 | release notes |
| Schema validation is a lint (`FC-004`) | smithy 2026.12.21 | release notes |
| `R1-004` hint becomes lint | smithy 2026.12.22 | release notes; F-cf-1 |

## 6. Cross-reference: the 145 findings against the conda-forge-expert skill

One row a finding. The verdict is what the check of 2026-12-23 said: `HOLDS` (the finding is true), `DOES-NOT-HOLD`
(it is not), `FIXED` (it was true, and the skill was corrected that day before this page landed) or
`OPERATOR-DECISION` (true, and the choice is the operator's). The status is what has happened since: `open` until the
fix is on the branch that lands it. Each status was read against the tree later on 2026-12-23 by a check that was
not the fix: five checkers, one for each lane of findings, searched the whole skill for the wrong form and found 28
findings corrected in the place the audit named and still wrong in another; those places were then corrected too.
A row names no line of the skill, because those lines move; the skill's `CHANGELOG.md` says what each retro changed.

| Verdict | Findings |
|---|---|
| `HOLDS` | 132 |
| `FIXED` | 10 |
| `DOES-NOT-HOLD` | 2 |
| `OPERATOR-DECISION` | 1 |

| Status | Findings |
|---|---|
| fixed 2026-12-23 | 140 |
| open | 2 |
| operator's | 1 |
| nothing to fix | 2 |

| Finding | Severity | Claim | Verdict | Checked by | Status |
|---|---|---|---|---|---|
| G-recipe-1 | S1 | Templates, examples and references put `run_exports` under `build`. | FIXED | run | fixed 2026-12-23 |
| G-recipe-2 | S1 | Multi-output text used the refused top-level `cache:` and a top-level `package:`. | FIXED | run and read | fixed 2026-12-23 |
| G-recipe-3 | S1 | Templates and references used the undefined `shlib_ext` and `executable_ext`. | FIXED | run | fixed 2026-12-23 |
| G-recipe-4 | S1 | The Python templates used `${{ name }}` with no `name` defined. | FIXED | run | fixed 2026-12-23 |
| G-recipe-5 | S1 | `run_constrained` is taught and suggested for v1. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-6 | S1 | The R templates put `rpaths` under `build`. | FIXED | run | fixed 2026-12-23 |
| G-recipe-7 | S1 | The Java templates used `package_contents.share`, which is not a key. | FIXED | run | fixed 2026-12-23 |
| G-recipe-8 | S1 | `env.get` is shown with a positional default, and an unset variable is said to be empty. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-9 | S1 | `${{ number }}` is used in `build.string`, where only `build_number` exists. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-10 | S1 | `downstream:` is written as a list, which fails. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-11 | S1 | `sha1` is offered in the reference and accepted by `validate_recipe`. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-12 | S1 | `about.prelink_message` is documented and does not exist. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-13 | S1 | `rattler-build generate-recipe convert` is documented and does not exist. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-14 | S1 | `validate_recipe` was said to fail valid multi-output recipes; conda-forge's linter raises the same errors. | DOES-NOT-HOLD | run | nothing to fix |
| G-recipe-15 | S1 | The maturin generator emits abi3 with no collapse to one build and no Python floor. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-16 | S1 | `rattler-build debug -r recipe.yaml` is documented and fails. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-17 | S2 | Unknown `about` keys are said to be ignored; they stop the parse. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-18 | S2 | `license_family` is called a v0 field that v1 ignores; v1 accepts it. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-19 | S2 | `py < N` is still shown as a v1 skip. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-20 | S2 | `arm64` is called an alias of `aarch64`. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-21 | S2 | The default pin and the bound tables are wrong. | HOLDS | run and read | fixed 2026-12-23 |
| G-recipe-22 | S2 | The table of run-export strengths is wrong. | HOLDS | read | fixed 2026-12-23 |
| G-recipe-23 | S2 | The values and the default of `overlinking_behavior` are wrong. | HOLDS | run and read | fixed 2026-12-23 |
| G-recipe-24 | S2 | Nothing says that `file_name` turns extraction off. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-25 | S2 | `tag` or `rev` with `depth: 1` was said to fail; it builds. | DOES-NOT-HOLD | run | nothing to fix |
| G-recipe-26 | S2 | `script: build_lib` is said to run `scripts/build_lib.*`. | HOLDS | run and read | fixed 2026-12-23 |
| G-recipe-27 | S2 | The noarch generator writes platform selectors into `run` with no virtual-package guard. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-28 | S2 | `calculate_hash` breaks on a list of mirrors and on rattler-build's own filters. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-29 | S2 | Generated full reference has no top-level keys. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-30 | S2 | Committed full reference is stale. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-31 | S2 | The Python floor 3.10 and old compiler versions are written as fixed numbers. | HOLDS | run and read | fixed 2026-12-23 |
| G-recipe-32 | S2 | The maturin and meta.yaml generators keep only the first ten run dependencies. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-33 | S3 | Several build keys are undocumented (`post_process`, `prefix_detection`, `always_include_files` and others). | HOLDS | run | fixed 2026-12-23 |
| G-recipe-34 | S3 | The perl, r and ruby tests, `not_exists` and `files.recipe` are undocumented. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-35 | S3 | `attestations`, `filter`, `expected_commit` and `lfs` of a source are undocumented. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-36 | S3 | Several Jinja functions and platforms, and the list of removed filters, are missing. | HOLDS | run and read | fixed 2026-12-23 |
| G-recipe-37 | S3 | `variants.yaml` is never mentioned, and a variant-file example carries a `skip:` key that does nothing. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-38 | S3 | "Conda has no extras mechanism" is stale; `requirements.extras` exists. | HOLDS | run and read | fixed 2026-12-23 |
| G-recipe-39 | S3 | The CRAN wrapper's `--tree` help is stale, and `--all`, `--maintainer` and `--staged-recipes` are not reachable. | HOLDS | run and read | fixed 2026-12-23 |
| G-recipe-40 | S3 | The optimizer and `validate_recipe` skip a source inside an `if:` block. | HOLDS | run | fixed 2026-12-23 |
| G-recipe-41 | S4 | The abi3 page explains `match` and the source of the Python floor wrongly. | HOLDS | run and read | fixed 2026-12-23 |
| G-recipe-42 | S4 | Small text errors: dead upstream links, `build.env`, `flags` said to need `--v3`. | HOLDS | run and read | fixed 2026-12-23 |
| G-cli-1 | S1 | LuaRocks generation overwrote an unrelated recipe's `conda-forge.yml`. | FIXED | read | fixed 2026-12-23 |
| G-cli-2 | S1 | `rattler-build generate-recipe convert` does not exist. | HOLDS | run | fixed 2026-12-23 |
| G-cli-3 | S1 | `rattler-build debug -r recipe.yaml` is invalid. | HOLDS | run | fixed 2026-12-23 |
| G-cli-4 | S1 | A PyPI version is written as `name==x`, which ends in a 404. | HOLDS | run | fixed 2026-12-23 |
| G-cli-5 | S1 | The documented `test` command globs the wrong folder. | HOLDS | run | fixed 2026-12-23 |
| G-cli-6 | S1 | `build-local` passes no pinning file, so `python_min` does not render. | HOLDS | run and read | fixed 2026-12-23 |
| G-cli-7 | S1 | The failure analyzer misses rattler-build's real checksum error. | HOLDS | run | fixed 2026-12-23 |
| G-cli-8 | S1 | A bare script name is said to resolve under `scripts/`; that folder is not searched. | HOLDS | run | fixed 2026-12-23 |
| G-cli-9 | S1 | `build.env` is named as a recipe key; the key is `build.script.env`. | HOLDS | run | fixed 2026-12-23 |
| G-cli-10 | S2 | Strict isolation is said to block the network; only `--sandbox` does. | HOLDS | run | fixed 2026-12-23 |
| G-cli-11 | S2 | The analyzer says a virtual package in `run` crashes rattler-build; it is supported. | HOLDS | run | fixed 2026-12-23 |
| G-cli-12 | S2 | The analyzer matches almost none of rattler-build's real errors. | HOLDS | run | fixed 2026-12-23 |
| G-cli-13 | S2 | `rattler-build lint` is named and does not exist. | HOLDS | run | fixed 2026-12-23 |
| G-cli-14 | S2 | The pinning outranks the recipe's own variant file in `trigger_build` and the documented commands. | HOLDS | run and read | fixed 2026-12-23 |
| G-cli-15 | S2 | The skill does not know `variants.yaml`. Do not pass one last by script: 29 of the 32 here would break win-64 and osx. | HOLDS | run and read | fixed 2026-12-23 |
| G-cli-16 | S1 | The build host picks the script, so a win-64 build on Linux never runs `build.bat`, and `cross-build.sh`'s override fails. | HOLDS | run | fixed 2026-12-23 |
| G-cli-17 | S2 | `--tree` help on the CRAN and CPAN wrappers is wrong. | HOLDS | run | fixed 2026-12-23 |
| G-cli-18 | S3 | The CRAN wrapper omits `--staged-recipes` and `--maintainer`. | HOLDS | run | fixed 2026-12-23 |
| G-cli-19 | S3 | The `debug setup`, `debug run` and `debug create-patch` loop is not used. | HOLDS | run | fixed 2026-12-23 |
| G-cli-20 | S3 | `--render-only --with-solve` is not used; it checks build and host requirements only. | HOLDS | run | fixed 2026-12-23 |
| G-cli-21 | S3 | The "Build Tooling" list stops at rattler-build 0.64.1, and its `flags` sentence is stale. | HOLDS | run and read | fixed 2026-12-23 |
| G-cli-22 | S3 | Config discovery and `--no-config` were unknown to the skill. | FIXED | run | fixed 2026-12-23 |
| G-cli-23 | S3 | Built-in codesigning is not used for macOS cross builds. | HOLDS | read | fixed 2026-12-23 |
| G-cli-24 | S3 | Package inspection is by hand and wrong for `.conda`. | HOLDS | run | fixed 2026-12-23 |
| G-cli-25 | S3 | `bump-recipe` is unknown to the skill. | HOLDS | run | fixed 2026-12-23 |
| G-cli-26 | S3 | `--recipe-dir`, `--continue-on-failure` and `--parallel-builds` are unknown to the skill. | HOLDS | run | fixed 2026-12-23 |
| G-cli-27 | S4 | `local_builder` uses the deprecated `--no-test`. | HOLDS | run and read | fixed 2026-12-23 |
| G-cli-28 | S4 | `generate-recipe pypi` without `-w` is said to write a file; it prints. | HOLDS | run | fixed 2026-12-23 |
| G-cli-29 | S4 | Build step 8 and G85 do not use the `broken/` folder to tell a failed test. | HOLDS | run | fixed 2026-12-23 |
| G-cli-30 | S4 | A comment in `native-build.sh` gives the wrong reason for passing the recipe's variant file last. | HOLDS | run | fixed 2026-12-23 |
| G-cli-31 | S4 | Variant tests use process substitution where `--variant` does it; both work. | HOLDS | run | fixed 2026-12-23 |
| G-pixi-1 | S1 | The documented PyPI remedy (`pypi-config.index-url` or `UV_INDEX_URL`) does not reach `pixi install`. | HOLDS | run | fixed 2026-12-23 |
| G-pixi-2 | S1 | A bare channel name in `default-channels` makes `detail_conda_forge_atlas` raise. | HOLDS | run | fixed 2026-12-23 |
| G-pixi-3 | S1 | Documented commands use `-e local-recipes`, which has neither `submit-pr` nor `detail-conda-forge-atlas`. | HOLDS | read | fixed 2026-12-23 |
| G-pixi-4 | S1 | Script hints with a bare `pixi run <task>` are ambiguous from a plain shell. | HOLDS | run | fixed 2026-12-23 |
| G-pixi-5 | S2 | The skill's reader of pixi configuration reads three files; pixi reads more and honours overrides. | HOLDS | run and read | fixed 2026-12-23 |
| G-pixi-6 | S2 | On Windows the skill read `\etc\pixi\config.toml`, a path a standard user may be able to create. | FIXED | read | fixed 2026-12-23 |
| G-pixi-7 | S2 | The resolver ignores host-wide and prefix mirrors. | HOLDS | run | fixed 2026-12-23 |
| G-pixi-8 | S2 | `pixi exec` with a floor reuses the first solve, so it is not "the current conda-smithy". | HOLDS | run | fixed 2026-12-23 |
| G-pixi-9 | S2 | G65 still says `validate_recipe` runs the environment's conda-smithy 3.62.0. | HOLDS | read | fixed 2026-12-23 |
| G-pixi-10 | S2 | `parse_pixi_lock` drops the lock's `conda_source` records and misstates its scope. | HOLDS | run | fixed 2026-12-23 |
| G-pixi-11 | S2 | The `pixi.toml` fallback mangles table specs and skips tables. | HOLDS | run | fixed 2026-12-23 |
| G-pixi-12 | S2 | `default-channels` does not route a workspace install. | HOLDS | run | fixed 2026-12-23 |
| G-pixi-13 | S2 | The pixi TLS advice names `REQUESTS_CA_BUNDLE`, which pixi does not read. | HOLDS | run | fixed 2026-12-23 |
| G-pixi-14 | S3 | Ten station tasks call the deprecated `pixi build`. | HOLDS | run | open (ten tasks still call `pixi build`) |
| G-pixi-15 | S3 | The enterprise guidance never mentions `pixi auth`, offline mode or config isolation. | HOLDS | read | fixed 2026-12-23 |
| G-pixi-16 | S3 | The skill and doc never mention `pixi publish` or `pixi upload`. | HOLDS | run and read | fixed 2026-12-23 |
| G-pixi-17 | S3 | The floor `requires-pixi >=0.85.0` admits a Windows system-config vulnerability fixed in 0.86.0. | OPERATOR-DECISION | read | operator's |
| G-pixi-18 | S4 | "A top-level key is replaced whole" is wrong for tables and for an empty `default-channels`. | HOLDS | run | fixed 2026-12-23 |
| G-pixi-19 | S4 | One dead link, two archived ones and a short list of build backends. | HOLDS | run | fixed 2026-12-23 |
| G-pixi-20 | S4 | Legacy `PIXI_PROJECT_*` names are used. | HOLDS | read | open (`PIXI_PROJECT_ROOT` still read) |
| G-pixi-21 | S4 | Version stamps and the TLS default statement are out of date. | HOLDS | run and read | fixed 2026-12-23 |
| G-cf-1 | S1 | noarch:python examples in the guides and references test one Python, which fails R1-004. | HOLDS | read | fixed 2026-12-23 |
| G-cf-2 | S1 | The documented exceptions to the two-version test ("say why in a comment") lint red without a `<` cap or a skip. | HOLDS | read | fixed 2026-12-23 |
| G-cf-3 | S1 | The optimizer's SEL-002 advises a recipe that fails lint. | HOLDS | run | fixed 2026-12-23 |
| G-cf-4 | S1 | `validate_recipe` fails every folder that holds both `meta.yaml` and `recipe.yaml`. | HOLDS | run | fixed 2026-12-23 |
| G-cf-5 | S1 | Sourcing a compiled wheel is taught with no word on the lint or the approval it needs. | HOLDS | run | fixed 2026-12-23 |
| G-cf-6 | S1 | `conda-forge.yml` examples in the guides fail the schema. | HOLDS | run | fixed 2026-12-23 |
| G-cf-7 | S1 | The `conda-forge.yml` reference lists keys that do not exist. | HOLDS | run | fixed 2026-12-23 |
| G-cf-8 | S1 | `os_version` is taught as the glibc switch, with cos7 as its default. | HOLDS | read | fixed 2026-12-23 |
| G-cf-9 | S1 | A guide pins the macOS `c_stdlib_version` to 10.15. | HOLDS | run | fixed 2026-12-23 |
| G-cf-10 | S1 | Examples put a version on `__osx`, which lints red. | HOLDS | run | fixed 2026-12-23 |
| G-cf-11 | S1 | v1 `py < N` skips are taught in the migration guide and the templates' README; they do nothing. | HOLDS | run | fixed 2026-12-23 |
| G-cf-12 | S1 | `run_constrained`, the v0 name, stays in v1 examples. | HOLDS | run | fixed 2026-12-23 |
| G-cf-13 | S1 | The win-arm64 skip `win and aarch64` never fires. | HOLDS | run | fixed 2026-12-23 |
| G-cf-14 | S2 | G44 says conda-forge has no .NET SDK or runtime; it has both. | HOLDS | run | fixed 2026-12-23 |
| G-cf-15 | S2 | Platform and CI provider defaults are stale. | HOLDS | run | fixed 2026-12-23 |
| G-cf-16 | S2 | `provider` is keyed by build platform, so the generator's ARM provider lines are dead. | HOLDS | run | fixed 2026-12-23 |
| G-cf-17 | S2 | `noarch_platforms` is said to add test legs only; each platform builds. | HOLDS | run and read | fixed 2026-12-23 |
| G-cf-18 | S2 | G12's fix omits the virtual-package guards. | HOLDS | run and read | fixed 2026-12-23 |
| G-cf-19 | S2 | The Python floor is still stated as 3.10. | HOLDS | run and read | fixed 2026-12-23 |
| G-cf-20 | S2 | A reference still says recipes declare `python_min` at the floor. | HOLDS | read | fixed 2026-12-23 |
| G-cf-21 | S2 | The two-version rule is still called a web-service-only check. The lint pin that lagged has moved. | HOLDS | read | fixed 2026-12-23 |
| G-cf-22 | S2 | The skill says conda-smithy lints `pypi.org` URLs; it hints on `pypi.io` only. | HOLDS | run | fixed 2026-12-23 |
| G-cf-23 | S2 | Two meta.yaml templates and one example still use `pypi.org` as the source host. | HOLDS | run | fixed 2026-12-23 |
| G-cf-24 | S2 | Compiler, CUDA and library versions are written as fixed, stale numbers. | HOLDS | read | fixed 2026-12-23 |
| G-cf-25 | S2 | The pinning hierarchy is stated backwards. | HOLDS | run and read | fixed 2026-12-23 |
| G-cf-26 | S2 | The reference says a bare `pin_subpackage` pins to the exact build. | HOLDS | run | fixed 2026-12-23 |
| G-cf-27 | S2 | The skill adds `pin_compatible("numpy")` to `run` beside `host: numpy`. | HOLDS | run | fixed 2026-12-23 |
| G-cf-28 | S2 | The CDT examples use `mesa-libgl-devel`. | HOLDS | read | fixed 2026-12-23 |
| G-cf-29 | S2 | Three admin commands are listed that do not exist: archive, regenerate workflows, close. | HOLDS | read | fixed 2026-12-23 |
| G-cf-30 | S2 | A bot command is named for marking a package broken; the route is a pull request to admin-requests. | HOLDS | read | fixed 2026-12-23 |
| G-cf-31 | S2 | The guide says to reset the build number after major migrations. | HOLDS | read | fixed 2026-12-23 |
| G-cf-32 | S2 | The skill never says a new output name must be registered. | HOLDS | read | fixed 2026-12-23 |
| G-cf-33 | S2 | The missing-LICENSE guide and G4 teach only the secondary-source fix. | HOLDS | run and read | fixed 2026-12-23 |
| G-cf-34 | S2 | Getting-started generates a v0 recipe and carries an old hand-written checklist. | HOLDS | run | fixed 2026-12-23 |
| G-cf-35 | S2 | `skip_render` is offered as a way to skip a platform build. | HOLDS | read | fixed 2026-12-23 |
| G-cf-36 | S3 | The bot command `please convert to v1` is absent. | HOLDS | read | fixed 2026-12-23 |
| G-cf-37 | S3 | Nothing covers Python 3.15's Windows layout or the `libpython` package. | HOLDS | read | fixed 2026-12-23 |
| G-cf-38 | S3 | `linter.skip` is taught as lint codes; it takes message class names. | HOLDS | run | fixed 2026-12-23 |
| G-cf-39 | S3 | The full `conda-forge.yml` reference lacks `trusted_publishers` and is out of date. | HOLDS | run | fixed 2026-12-23 |
| G-cf-40 | S3 | `cuda-arch`, the choice of build by GPU architecture, is absent. | HOLDS | read | fixed 2026-12-23 |
| G-cf-41 | S3 | The cap of 50 concurrent GitHub Actions jobs and the ban on custom workflows are absent. | HOLDS | read | fixed 2026-12-23 |
| G-cf-42 | S3 | Toolchains that need a macOS floor above 11.0 are not named. | HOLDS | read | fixed 2026-12-23 |
| G-cf-43 | S3 | The platform-expansion guide never names the migration-file route. | HOLDS | read | fixed 2026-12-23 |
| G-cf-44 | S3 | The no-version format, the three-open-PR stop and `abi_migration_branches` are absent. | HOLDS | read | fixed 2026-12-23 |
| G-cf-45 | S3 | V1 files use `target_platform` for cross-compile conditions; `host_platform` is absent. | HOLDS | run | fixed 2026-12-23 |
| G-cf-46 | S3 | The rule against shipping static libraries (CFEP-18) is absent. | HOLDS | read | fixed 2026-12-23 |
| G-cf-47 | S4 | The ecosystem reference uses old repo names and an old governance URL. | HOLDS | run | fixed 2026-12-23 |
| G-cf-48 | S4 | v0 examples write `python {{ python_min }}` without `.*`; no lint catches it. | HOLDS | run | fixed 2026-12-23 |
| G-cf-49 | S4 | A `python_min` below the floor was kept with no word on what conda-forge asks. | FIXED | run and read | fixed 2026-12-23 |
| G-cf-50 | S4 | The curated yml reference states wrong defaults for `test` and `conda_install_tool`. | HOLDS | read | fixed 2026-12-23 |
| G-cf-51 | S4 | The quickref omits six review teams. | HOLDS | read | fixed 2026-12-23 |

## 7. Checked and current

What the skill said on 2026-12-23 that upstream confirms. Line numbers are those of the skill at that day's `main`.

### rattler-build recipe format

- Schema header URL: SKILL.md:511 = UP/docs/automatic_linting.md:10.
- `schema_version` only 1: optimizer SCHEMA-001 (stricter, fine) vs RF:11-13.
- `pip_check` default true: SKILL.md G105 vs RF:1403.
- `python_version` list form: SKILL.md canonical test block vs RF:1404 and PARSER/test_parser.rs:214-222 (conditional entries parse).
- `match(python, ...)` skip: SKILL.md G3/G50 vs jinja.md:196-200.
- Multi-output without top-level `requirements`, `inherit` takes `from`/`run_exports`: SKILL.md:4548 area vs PARSER/output_parser.rs:563-566.
- `requirements.run_exports` and `ignore_run_exports` shapes: recipe-yaml-reference.md:364-383 vs RF:1232-1280.
- `build.files` include/exclude: recipe-yaml-reference.md:243-253 vs RF:764-771.
- Compiler and stdlib functions, `vs2022`: recipe-yaml-reference.md:804-806 vs compilers.md:41 (Windows row only).
- `go-nocgo` as default Go compiler: SKILL.md:104 vs repo `conda_build_config.yaml:110-111`.
- `cuda_compiler_version_min` in the CUDA template: a pinning key (`conda_build_config.yaml:93`), so not a gap.
- No `build.sh` auto-discovery in multi-output: recipe-yaml-reference.md:869 vs build_script.md:25-28.
- `site_packages` path form (`pkg/__init__.py`): recipe-yaml-reference.md:432 vs content_test.rs:320-322.

### rattler-build command line and build behaviour

- Flags used by scripts (`-r/--recipe`, `-m/--variant-config`, `-c`, `--target-platform`, `--output-dir`, `--env-isolation none`, `--allow-symlinks-on-windows`, `--test skip`, `--render-only`, `--keep-build`, `--version`): all exist at v0.82.0 (`opt.rs`; `local_builder.py:308-350`, `refresh_wave.py:1241`, `conda_forge_server.py:983-990`).
- `generate-recipe cran|cpan` with `-w`, `--universe`, `--version`: `recipe-generator.py:2968-2986` and `opt` structs agree.
- Generators emit no yaml-language-server header: `recipe-generator.py:2732-2736`; `serialize.rs` has none.
- `Starting build of 0 outputs` detection: `refresh_wave.py:1258-1259`; `lib.rs:756`.
- Render-error parsing of `Error:   ×` / `├─▶`: `refresh_wave.py:101-104`; miette output unchanged. Not exercised.
- `.conda` search including `broken/` for `build-clean-test-blocked`: `refresh_wave.py:1266-1272`; `lib.rs:686`.
- Skip-existing excluding `broken/`, `bld`, `src_cache`, `test`: `build_bmad_suite.py:78-80`; upstream layout.
- `failed to setup test environment` in `_TEST_BLOCK_RE`: `refresh_wave.py:1254`; `run_test.rs:144`.
- `channel_sources` comma-joined and not mixable with `-c`: `native-build.sh:104-117`, `local_builder.py:327-338`; `lib.rs:498-531`.
- `--env-isolation none` needed for SDKROOT on cross builds: `local_builder.py:345-355`; `environment.rs:8-21`.
- Windows symlink error text and flag: `SKILL.md` G6; `build.rs:409-410`.
- Per-build log path `bld/rattler-build_<name>_<id>/work/conda_build.log`: `SKILL.md:893`; `debugging_builds.md:213`.
- `--debug` removed, `--env-isolation` three modes, multi-output script discovery: `SKILL.md:1592-1594`; `build_script.md:25-26`.
- Verbosity `-vvv`: testing and CI guides; `opt.rs` `Verbosity<InfoLevel>`.
- Upgrade 0.81.0 → 0.82.0: no CFE call site uses a changed flag. Watch F-cli-15 and F-cli-16.

### pixi

- `pixi exec --spec <pin> conda-smithy recipe-lint`: `validate_recipe.py:115`, `pixi.toml:146` vs `docs/reference/cli/pixi/exec.md`. Flags valid; exact pin makes the env cache harmless.
- `pixi info --json` `environments_info[].name/prefix`: `env_inspect.py:103-110`, `:722-735` vs `pixi_cli/src/info.rs:184-199`.
- `pixi list --explicit --json --environment --manifest-path`, `name`/`version`/`requested_spec`: `env_inspect.py:154-172` vs `pixi_api/src/workspace/list/package.rs:15-45`.
- `pixi run -e <env>` in scripts and the MCP server: `conda_forge_server.py:757,983`, `bootstrap_data.py:662-1061`; every referenced environment exists; `--` handling holds (`graph.rs:338`).
- `pixi exec` uses in `guides/migration.md:175`, `feedstock-platform-expansion.md:347`, `dependency-input-formats.md:140-145`, `SKILL.md:4588`: syntax valid (cache note F-pixi-14 applies to unpinned ones).
- `pixi global install`, `init`, `add --pypi`, `shell`, `lock`: `commands-cheatsheet.md:20-29`, `getting-started.md:13-15` vs the CLI reference tree.
- Template keys `tls-root-certs = "system"`, `run-post-link-scripts = "insecure"` (boolean still does not parse, `rl:run_post_link_scripts.rs`), `repodata-config.disable-*`, `mirrors`, `proxy-config`, `authentication-override-file`: all still accepted.
- `R/.pixi/config.toml`: valid.
- `R/pixi.toml`: `preview = ["pixi-build"]` still required; platform entry uses `subdir`; no `[system-requirements]`, `[project]`, `depends_on`, top-level `exclude-newer` or backend `extra-args`.
- G131 lock through a localhost mirror with `PIXI_HOME` (`SKILL.md:4734`): still works, because mirrors union across layers.

### conda-forge documentation and policy

- Python 3.10 drop in Critical Constraints and Version Policy: `SKILL.md:133,1282` = `news/2026-08-31`.
- Predictable `files.pythonhosted.org/packages/source/` URL: `SKILL.md:151` = `example_recipes/pure-python.md:103`.
- `stdlib` with compilers; `go-nocgo` vs `go-cgo`: `SKILL.md:100-128` = `infrastructure.mdx:529-534`, `example_recipes/go.md:78`.
- Never mix formats: `SKILL.md:97` = R-051.
- In-recipe LICENSE order and THIRDPARTY for Rust/Go: `SKILL.md:731-741` = `adding_pkgs.mdx:660-806`.
- Rust CLI pattern: `SKILL.md:778-822` = `example_recipes/rust.md:29-55`.
- macOS 11 floor and `OSX_SDK_DIR`: `SKILL.md:1597-1598` = news 2025-12-18, 2026-02-06.
- MPI external label: `pinning-reference.md:534` = news 2026-01-29.
- Tegra only at CUDA 12.9: `pinning-reference.md:530` = `cuda/tegra.mdx:249`.
- osx-arm64 not built pre-merge (G82): `SKILL.md:3778` = `L:dl-staged/azure-pipelines-osx.yml`.
- abi3 test list and abi3audit: `abi3-matrix-collapse.md:93-126` = `jinja-templating.mdx:355-369`, R-053.
- `store_build_artifacts` under `workflow_settings`: `conda-forge-yml-reference.md:108-112` = schema.
- Discourse read-only, Zulip primary: `SKILL.md:1572-1579` = news 2025-10-15.
- Autotick exclude syntax: `bot-commands.md:158-165` = `updating_pkgs.md:332-337`.

## 8. Open questions

The operator settled four on 2026-12-23, and the skill's `CHANGELOG.md` entry of that date records each: the
conda-smithy lint pin moved to 2026.12.22; a `python_min` below the floor stays on the local mirror and is dropped in
a pull request to conda-forge, unless `run` caps Python below the floor; `CFE_RATTLER_NO_CONFIG=1` makes a build pass
`--no-config`; the reader of pixi's system file uses pixi's own path on Windows. Verification settled two more: string
methods do not render (F-recipe-14), and a `context.python_min` wins (F-recipe-36).

Still open, the operator's to decide:

1. The pixi floor (G-pixi-17): raise `requires-pixi` to 0.86.0 or newer, or keep 0.85.0.
2. The 32 `recipes/*/variants.yaml` files (G-cli-15). 29 set a Linux `c_stdlib` with no selector, and 3 are stand-ins
   for `python_min`. While they stand, a wrapper that passed a recipe's `variants.yaml` last would pin the Linux
   sysroot on win-64 and osx-arm64 too.
3. Whether this estate keeps "we submit no non-OSI package" as its own rule. conda-forge's docs do not ask for OSI
   approval (F-cf-40), and the skill no longer says they do.

Still open, facts nobody has established:

4. Thirty-five tracked v1 recipes use a string method in `${{ }}`. Two were rendered and both failed; the rest were not
   tried.
5. Whether `conda-smithy rerender` leaves `.ci_support` at the floor when `context.python_min` is higher (the narrower
   half of the skill's G31). Which value the build renders does not depend on it.
6. How a NuGet restore behaves in conda-forge's CI (G-cf-14), and the exact JFrog layout behind a mirror of
   `files.pythonhosted.org` (G-pixi-1).
7. Whether the v1 .NET template (`templates/dotnet/nuget-recipe.yaml`) builds: it declares no build script, and the
   `dotnet publish` lines of the v0 template were never built here.

## 9. The operating card's source

`docs/reference/cfe-upstream-agent-card.md` is the short card every harness opens. Its facts come from here:

| The card says | Source |
|---|---|
| Unknown keys and undefined variables stop the parse; a wrong `skip` does not | F-recipe-1, F-recipe-8, F-recipe-12 |
| The v0 names that fail in v1 | F-recipe-2, F-recipe-4, F-cf-30 |
| `SHLIB_EXT`, and the filter form instead of string methods | F-recipe-8, F-recipe-14 |
| `aarch64` and `arm64` are different names | F-recipe-11 |
| A multi-output recipe names itself under `recipe:` and shares a build through `staging:` | F-recipe-5, F-recipe-6, F-recipe-7 |
| Which variant file wins, and what `context.python_min` does | F-cli-13, F-recipe-36 |
| Which configuration each tool loads | F-cli-15, F-pixi-1 |
| R1-004 and the two-version test | F-cf-1 |
| The build host picks the script; `--continue-on-failure` exits 0 | F-cli-11, F-cli-21 |
| Commands that do not exist | F-cli-1, F-cli-2, F-recipe-35 |

Source ranking: the installed tool (`--help`, a render, a lint) beats upstream's docs at the audited tag, and a render
or a lint beats `--help`. Those beat this snapshot. This snapshot beats a model's memory. For a rule about recipes,
the skill decides.

## 10. Where this snapshot is wired

- `docs/reference/cfe-upstream-agent-card.md`: the card, for every harness.
- `docs/reference/agents-md-on-trigger.md` § Known pitfalls, *conda-forge upstream facts have a dated snapshot and a
  card*: the pointer an agent follows from `AGENTS.md`.
- Team memory: one reference record under the `skills-tooling` hub.
- `.agents/skills/conda-forge-expert/tests/meta/test_upstream_snapshot_currency.py`: red when `pixi.lock` (rattler-build, and the conda-forge-pinning
  a build reads), `pixi.toml` or the repository's `conda_build_config.yaml` moves past the `verified-against:` record.

Not wired, on purpose: no session imports this page, and nothing re-fetches upstream. The skill's one `network` test
that compares a vendored schema with upstream (`test_vendored_bot_schema_matches_upstream`) still runs in no offline lane.

When the currency test goes red, or a release changes a fact here:

1. Read what changed upstream between the two versions (the release notes, then the source for the facts named here).
2. Add a dated addendum below this section, and mark in it each fact of sections 2 to 5 it replaces.
3. Correct the card.
4. Move the value under `verified-against:` last.

## 11. Addendum 2026-12-27: the estate lock takes rattler-build 0.82.0

The estate refresh of 2026-12-27 moved the highest `rattler-build` in `pixi.lock` from 0.81.0 to 0.82.0. The snapshot of 2026-12-23 already read the 0.82.0 source and release notes (section 0.1) and recorded the 0.81.0 → 0.82.0 facts in sections 2 to 5, including F-cli-15 and F-cli-16. No fact of those sections is replaced by this addendum. The `verified-against:` record now names 0.82.0, the version the lock holds. The card still tells a reader to take the live version from `pixi.lock`.

## 12. Addendum 2026-12-27: the estate lock takes conda-forge-pinning 2026.12.27.17.47.02

The estate re-lock of 2026-12-27 (pull request 60: nodejs 26 and a macOS 26.0 minimum) moved the highest
`conda-forge-pinning` in `pixi.lock` from 2026.09.25.23.22.04 to 2026.12.27.17.47.02. Its `conda_build_config.yaml`
was compared key by key with the earlier one: 181 keys differ.

- The global pins F-cf-25 and F-cf-26 recorded from upstream `main` on 2026-12-23 are now the installed pinning's:
  Clang 22 on osx (`c_compiler_version`, `cxx_compiler_version`, `llvm_openmp` 21 → 22), GCC 15, gfortran 15,
  CUDA 12.9 and 13.4, Arrow 23 to 26, PyTorch 2.14, Qt6 6.11, and `python_check_max` 3.14 (new key). No fact of
  sections 2 to 5 is replaced.
- The Windows compiler keys change form: `c_compiler` and `cxx_compiler` read `vs` where they read `vs2022`, and
  `c_compiler_version` and `cxx_compiler_version` gain `2022` for win. A recipe's `${{ compiler('c') }}` keeps
  resolving through the pinning; a recipe that names `vs2022` by package keeps building.
- Unchanged: `python`, `python_min` (3.11; 3.14 on win-arm64 and linux-riscv64), `numpy`, `c_stdlib_version`,
  `cuda_compiler_version`, `fortran_compiler_version`, and the default Linux image `alma10` (F-cf-15).
- New compiler keys: `hip_compiler` (`hip-rocm-clang`, ROCm 7.2), `ocaml_compiler` 5.5.1 and `zig_compiler` 0.17.0.
  `pin_run_as_build` keeps only `netcdf-cxx4` (now `x.x.x`).
- The rest are library minor and major moves (aws-c-* to 1.x, google-cloud-cpp 3.14, libthrift 0.25, msgpack-cxx 9,
  giflib 6, libffi 3.7, gpgme 2.3) and new keys for packages conda-forge now pins.

The card names no value this move changed. The `verified-against:` record now names 2026.12.27.17.47.02.
