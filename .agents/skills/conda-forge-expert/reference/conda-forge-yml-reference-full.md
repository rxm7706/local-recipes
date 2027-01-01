# conda-forge.yml — Full Schema Reference

> **Auto-generated** by `.agents/skills/conda-forge-expert/scripts/gen_yml_reference.py`
> from the upstream JSON Schema. Do not edit by hand — re-run
> `pixi run -e cfe gen-yml-reference` after the upstream schema changes.
>
> **Schema source**: <https://raw.githubusercontent.com/conda-forge/conda-smithy/main/conda_smithy/data/conda-forge.json>
> and, for `bot`, <https://raw.githubusercontent.com/conda-forge/conda-forge-bot/refs/heads/main/conda_forge_tick/cf_tick_schema.json>
> and, for `linter-messages`, <https://raw.githubusercontent.com/conda-forge/conda-smithy/main/conda_smithy/data/linter-messages.json>
>
> **Curated companion** (opinionated subset + rationale + canonical shapes):
> [`conda-forge-yml-reference.md`](conda-forge-yml-reference.md)

## Intent

Per-feedstock + per-recipe smithy config. Consumed by `conda smithy rerender` and `conda-smithy lint`.

## Top-level keys (46)

| Key | Type | Default |
|---|---|---|
| [`appveyor`](#appveyor) | object \| `null` | — |
| [`azure`](#azure) | `AzureConfig` \| `null` | — |
| [`bot`](#bot) | object (see nested keys) | `{}` |
| [`build_platform`](#build_platform) | `build_platform` \| `null` | — |
| [`build_with_mambabuild`](#build_with_mambabuild) | `boolean` \| `null` | `true` |
| [`channel_priority`](#channel_priority) | `ChannelPriorityConfig` \| `null` | `"strict"` |
| [`choco`](#choco) | array of `string` \| `null` | — |
| [`circle`](#circle) | object \| `null` | — |
| [`clone_depth`](#clone_depth) | `integer` \| `Nullable` \| `null` | `null` |
| [`compiler_stack`](#compiler_stack) | `string` \| `null` | `"comp7"` |
| [`conda_build`](#conda_build) | `CondaBuildConfig` \| `null` | — |
| [`conda_build_tool`](#conda_build_tool) | enum: `"conda-build"`, `"conda-build+classic"`, `"conda-build+conda-libmamba-solver"`, `"mambabuild"`, `"rattler-build"` \| `null` | `"conda-build"` |
| [`conda_forge_output_validation`](#conda_forge_output_validation) | `boolean` \| `null` | `false` |
| [`conda_install_tool`](#conda_install_tool) | enum: `"conda"`, `"mamba"`, `"micromamba"`, `"pixi"` \| `null` | `"micromamba"` |
| [`conda_solver`](#conda_solver) | enum: `"libmamba"`, `"classic"` \| `Nullable` \| `null` | `"libmamba"` |
| [`config_version`](#config_version) | `string` \| `null` | `"2"` |
| [`docker`](#docker) | `CondaForgeDocker` \| `null` | — |
| [`drone`](#drone) | mapping str → `string` \| `null` | — |
| [`exclusive_config_file`](#exclusive_config_file) | `string` \| `Nullable` \| `null` | `null` |
| [`github`](#github) | `GithubConfig` \| `null` | — |
| [`github_actions`](#github_actions) | `GithubActionsConfig` \| `null` | — |
| [`idle_timeout_minutes`](#idle_timeout_minutes) | `integer` \| `Nullable` \| `null` | `null` |
| [`linter`](#linter) | `LinterConfig` \| `null` | — |
| [`matrix`](#matrix) | object \| `null` | — |
| [`max_py_ver`](#max_py_ver) | `string` \| `null` | `"37"` |
| [`max_r_ver`](#max_r_ver) | `string` \| `null` | `"34"` |
| [`min_py_ver`](#min_py_ver) | `string` \| `null` | `"27"` |
| [`min_r_ver`](#min_r_ver) | `string` \| `null` | `"34"` |
| [`noarch_platforms`](#noarch_platforms) | `Platforms` \| array of `Platforms` \| `null` | — |
| [`os_version`](#os_version) | `os_version` \| `null` | — |
| [`package`](#package) | `string` \| `Nullable` \| `null` | `null` |
| [`private_upload`](#private_upload) | `boolean` \| `null` | `false` |
| [`provider`](#provider) | `provider` \| `null` | — |
| [`recipe_dir`](#recipe_dir) | `string` \| `null` | `"recipe"` |
| [`remote_ci_setup`](#remote_ci_setup) | `string` \| array of `string` \| `null` | — |
| [`secrets`](#secrets) | array of `string` \| `null` | — |
| [`shellcheck`](#shellcheck) | `ShellCheck` \| `Nullable` \| `null` | — |
| [`skip_render`](#skip_render) | array of `string` \| `null` | — |
| [`templates`](#templates) | mapping str → `string` \| `null` | — |
| [`test`](#test) | `DefaultTestPlatforms` \| `Nullable` \| `null` | `null` |
| [`test_on_native_only`](#test_on_native_only) | `boolean` \| `null` | `false` |
| [`travis`](#travis) | object \| `null` | — |
| [`trusted_publishers`](#trusted_publishers) | array of `GitHubTrustedPublisher` *or* `GitLabTrustedPublisher` \| `null` | — |
| [`upload_on_branch`](#upload_on_branch) | `string` \| `Nullable` \| `null` | `null` |
| [`woodpecker`](#woodpecker) | mapping str → `string` \| `null` | — |
| [`workflow_settings`](#workflow_settings) | `WorkflowSettings` \| `null` | — |

---

## Detail per top-level key

### `appveyor`

> **⚠️ Deprecated.**

- **Type**: object \| `null`
- **Description**: AppVeyor settings. AppVeyor is no longer supported by conda-smithy, so this setting has no effect and can be removed.

---

### `azure`

- **Type**: `AzureConfig` \| `null`
- **Description**: Azure Pipelines CI settings. This is usually read-only and should not normally be manually modified. Tools like conda-smithy may modify this, as needed. For example: ```yaml azure: # flag for forcing the building all supported providers force: False # toggle for storing the conda build_artifacts directory (including the # built packages) as an Azure pipeline artifact that can be downloaded store_build_artifacts: False # limit the amount of CI jobs running concurrently at a given time # each OS will get its proportional share of the configured value max_parallel: 25 ``` Freeing up disk space before a build is no longer configured here. Use the top-level `workflow_settings.free_disk_space` option instead, which accepts `skip` (default), `quick` or `max`. Below is an example configuration for setting up a self-hosted Azure agent for Linux: ```yaml azure: settings_linux: pool: name: your_local_pool_name demands: - some_key -equals some_value workspace: clean: all strategy: maxParallel: 1 ``` Below is an example configuration for adding a swapfile on an Azure agent for Linux and Windows: ```yaml azure: settings_linux: swapfile_size: 10GiB settings_win: variables: SET_PAGEFILE: 'True' ``` If you need more space on Windows, you can use `C:` at the cost of IO performance: ```yaml azure: settings_win: variables: CONDA_BLD_PATH: "C:\bld" MINIFORGE_HOME: "C:\Miniforge" ```

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `build_id` | `integer` \| `null` | `null` | The build ID for the specific feedstock used for rendering the badges in the README file generated. When the value is None, conda-smithy will compute the build ID by calling the Azure API which requires a token for pr... |
| `force` | `boolean` \| `null` | `false` | Force building all supported providers |
| `free_disk_space` | `boolean` \| `Nullable` \| array of enum: `"apt"`, `"cache"`, `"docker"` \| `null` | `false` | ⚠️ Deprecated. Use `workflow_settings.free_disk_space` instead. This setting accepts a boolean or a list containing `apt`, `cache`, and `docker`. When set to `true`, only `apt` and `cache` are cleaned up. Set it to the f... |
| `max_parallel` | `integer` \| `null` | `50` | Limit the amount of CI jobs running concurrently at a given time |
| `project_id` | `string` \| `null` | `"84710dde-1620-425b-80d0-4cf5baca359d"` | The ID of the Azure Pipelines project |
| `project_name` | `string` \| `null` | `"feedstock-builds"` | The name of the Azure Pipelines project |
| `settings_linux` | `AzureRunnerSettings` | — | This is the settings for runners. |
| `settings_osx` | `AzureRunnerSettings` | — | This is the settings for runners. |
| `settings_win` | `AzureRunnerSettings` | — | This is the settings for runners. |
| `store_build_artifacts` | `boolean` \| `null` | `false` | ⚠️ Deprecated. Store the conda build_artifacts directory as an Azure pipeline artifact. Use `workflow_settings.store_build_artifacts` instead. |
| `timeout_minutes` | `integer` \| `Nullable` \| `null` | `null` | The maximum amount of time (in minutes) that a job can run before it is automatically canceled |
| `upload_packages` | `boolean` \| `null` | `true` | Whether to upload the packages to Anaconda.org. Useful for testing. |
| `user_or_org` | `string` \| `Nullable` \| `null` | `null` | The name of the Azure user or organization. Defaults to the value of github: user_or_org. |

---

### `bot`

- **Type**: object (see nested keys)
- **Default**: `{}`
- **Description**: Dictates the behavior of the conda-forge auto-tick bot which issues automatic version updates/migrations for feedstocks. A valid example is: ```yaml bot: # can the bot automerge PRs it makes on this feedstock automerge: true # only automerge on successful version PRs, migrations are not automerged automerge: 'version' # only automerge on successful migration PRs, versions are not automerged automerge: 'migration' # only open PRs if resulting environment is solvable, useful for tightly coupled packages check_solvable: true # The bot.inspection key in the conda-forge.yml can have one of seven possible values and controls # the bots behaviour for automatic dependency updates: inspection: hint # generate hints using rattler-build inspection: update # update recipe using rattler-build inspection: disabled # don't update recipe, don't generate hints # any branches listed in this section will get bot migration PRs in addition # to the default branch abi_migration_branches: - 'v1.10.x' version_updates: # use this for packages that are updated too frequently random_fraction_to_keep: 0.1 # keeps 10% of versions at random exclude: - '08.14' # even/odd version filtering for unstable versions even_odd_versions: true allowed_tag_globs: 'python-*' sources: - rawurl use_curl: true ``` The `abi_migration_branches` feature is useful to, for example, add a long-term support (LTS) branch for a package.

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `abi_migration_branches` | array of `string` \| `null` | `[]` | List of branches for additional bot migration PRs. Make sure branch names are `str` by quoting the value. |
| `automerge` | `boolean` \| `BotConfigAutoMergeChoice` \| `null` | `false` | Automatically merge PRs if possible |
| `check_solvable` | `boolean` \| `null` | `true` | Open PRs only if resulting environment is solvable. |
| `inspection` | `BotConfigInspectionChoice` \| `null` | `"hint"` | Method for generating hints or updating recipe |
| `remake_prs_with_conflicts` | `boolean` \| `null` | `true` | Automatically remake untouched bot PRs with conflicts. |
| `run_deps_from_wheel` | `boolean` \| `null` | `false` | Update run dependencies from the pip wheel |
| `update_static_libs` | `boolean` \| `null` | `false` | Update packages in `host` that are used for static linking. For bot to issue update PRs, you must have both an abstract specification of the library (e.g., `llvmdev 15.0.*`) and a concrete specification (e.g., `llvmde... |
| `version_updates` | `BotConfigVersionUpdates` \| `null` | — | Bot config for version update PRs |

---

### `build_platform`

- **Type**: `build_platform` \| `null`
- **Description**: This is a mapping from the target platform to the build platform for the package to be built. For example, the following builds a `osx-64` package on the `linux-64` build platform using cross-compiling. ```yaml build_platform: osx_64: linux_64 ``` Leaving this field empty implicitly requests to build a package natively. i.e. ```yaml build_platform: linux_64: linux_64 linux_ppc64le: linux_ppc64le linux_aarch64: linux_aarch64 osx_64: osx_64 osx_arm64: osx_arm64 win_64: win_64 win_arm64: win_arm64 ```

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `emscripten_wasm32` | `Platforms` \| `null` | `"emscripten_wasm32"` | — |
| `freebsd_64` | `Platforms` \| `null` | `"freebsd_64"` | — |
| `linux_32` | `Platforms` \| `null` | `"linux_32"` | — |
| `linux_64` | `Platforms` \| `null` | `"linux_64"` | — |
| `linux_aarch64` | `Platforms` \| `null` | `"linux_aarch64"` | — |
| `linux_armv6l` | `Platforms` \| `null` | `"linux_armv6l"` | — |
| `linux_armv7l` | `Platforms` \| `null` | `"linux_armv7l"` | — |
| `linux_ppc64` | `Platforms` \| `null` | `"linux_ppc64"` | — |
| `linux_ppc64le` | `Platforms` \| `null` | `"linux_ppc64le"` | — |
| `linux_riscv64` | `Platforms` \| `null` | `"linux_riscv64"` | — |
| `linux_s390x` | `Platforms` \| `null` | `"linux_s390x"` | — |
| `osx_64` | `Platforms` \| `null` | `"osx_64"` | — |
| `osx_arm64` | `Platforms` \| `null` | `"osx_arm64"` | — |
| `wasi_wasm32` | `Platforms` \| `null` | `"wasi_wasm32"` | — |
| `win_32` | `Platforms` \| `null` | `"win_32"` | — |
| `win_64` | `Platforms` \| `null` | `"win_64"` | — |
| `win_arm64` | `Platforms` \| `null` | `"win_arm64"` | — |
| `zos_z` | `Platforms` \| `null` | `"zos_z"` | — |

---

### `build_with_mambabuild`

> **⚠️ Deprecated.**

- **Type**: `boolean` \| `null`
- **Default**: `true`
- **Description**: build_with_mambabuild is deprecated, use `conda_build_tool` instead.

---

### `channel_priority`

- **Type**: `ChannelPriorityConfig` \| `null`
- **Default**: `"strict"`
- **Description**: The channel priority level for the conda solver during feedstock builds. For extra information, see the [Strict channel priority](https://conda.io/projects/conda/en/latest/user-guide/tasks/manage-channels.html#strict-channel-priority) section on conda documentation.

---

### `choco`

- **Type**: array of `string` \| `null`
- **Description**: This parameter allows for conda-smithy to run chocoloatey installs on Windows when additional system packages are needed. This is a list of strings that represent package names and any additional parameters. For example, ```yaml choco: # install a package - nvidia-display-driver # install a package with a specific version - cuda --version=11.0.3 ``` This is currently only implemented for Azure Pipelines. The command that is run is `choco install {entry} -fdv -y --debug`. That is, `choco install` is executed with a standard set of additional flags that are useful on CI.

---

### `circle`

> **⚠️ Deprecated.**

- **Type**: object \| `null`
- **Description**: CircleCI settings. CircleCI is no longer supported by conda-smithy, so this setting has no effect and can be removed.

---

### `clone_depth`

- **Type**: `integer` \| `Nullable` \| `null`
- **Default**: `null`
- **Description**: The depth of the git clone.

---

### `compiler_stack`

> **⚠️ Deprecated.**

- **Type**: `string` \| `null`
- **Default**: `"comp7"`
- **Description**: Compiler stack environment variable. This is used to specify the compiler stack to use for builds. Deprecated. ```yaml compiler_stack: comp7 ```

---

### `conda_build`

- **Type**: `CondaBuildConfig` \| `null`
- **Description**: Settings in this block are used to control how `conda build` runs and produces artifacts. An example of the such configuration is: ```yaml conda_build: pkg_format: 2 zstd_compression_level: 16 error_overlinking: False ```

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `error_overlinking` | `boolean` \| `null` | `false` | Enable error when shared libraries from transitive dependencies are directly linked to any executables or shared libraries in built packages. For more details, see the [conda build documentation](https://docs.conda.io... |
| `pkg_format` | enum: `"tar"`, `1`, `2`, `"1"`, `"2"` \| `null` | `2` | The package version format for conda build. |
| `zstd_compression_level` | `integer` \| `null` | `16` | The compression level for the zstd compression algorithm for .conda artifacts. conda-forge uses a default value of 16 for a good compromise of performance and compression. |

---

### `conda_build_tool`

- **Type**: enum: `"conda-build"`, `"conda-build+classic"`, `"conda-build+conda-libmamba-solver"`, `"mambabuild"`, `"rattler-build"` \| `null`
- **Default**: `"conda-build"`
- **Description**: Use this option to choose which tool is used to build your recipe.

---

### `conda_forge_output_validation`

- **Type**: `boolean` \| `null`
- **Default**: `false`
- **Description**: This field must be set to `True` for feedstocks in the `conda-forge` GitHub organization. It enables the required feedstock artifact validation as described in [Output Validation and Feedstock Tokens](https://conda-forge.org/docs/maintainer/infrastructure#output-validation-and-feedstock-tokens).

---

### `conda_install_tool`

- **Type**: enum: `"conda"`, `"mamba"`, `"micromamba"`, `"pixi"` \| `null`
- **Default**: `"micromamba"`
- **Description**: Use this option to choose which tool is used to provision the tooling in your feedstock. Defaults to micromamba. If conda or mamba are chosen, the latest Miniforge will be used to provision the base environment. If micromamba or pixi are chosen, Miniforge is not involved; the environment is created directly by micromamba or pixi.

---

### `conda_solver`

- **Type**: enum: `"libmamba"`, `"classic"` \| `Nullable` \| `null`
- **Default**: `"libmamba"`
- **Description**: Choose which `conda` solver plugin to use for feedstock builds.

---

### `config_version`

- **Type**: `string` \| `null`
- **Default**: `"2"`
- **Description**: The conda-smithy config version to be used for conda_build_config.yaml files in recipe and conda-forge-pinning. This should not be manually modified.

---

### `docker`

- **Type**: `CondaForgeDocker` \| `null`
- **Description**: This is a mapping for Docker-specific configuration options. Some options are ```yaml docker: executable: docker command: "bash" ```

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `command` | `string` \| `null` | `"bash"` | The command to run in Docker |
| `executable` | `string` \| `null` | `"docker"` | The executable for Docker |
| `fallback_image` | `string` \| `null` | `"quay.io/condaforge/linux-anvil-x86_64:alma10"` | The fallback image for Docker |
| `interactive` | `boolean` \| `Nullable` \| `null` | `null` | ⚠️ Whether to run Docker in interactive mode |
| `run_args` | `string` \| `null` | `""` | Additional arguments to pass to `docker run`. |

---

### `drone`

> **⚠️ Deprecated.**

- **Type**: mapping str → `string` \| `null`
- **Description**: Drone CI settings. Drone CI is no longer supported by conda-smithy, so this setting has no effect and can be removed.

---

### `exclusive_config_file`

- **Type**: `string` \| `Nullable` \| `null`
- **Default**: `null`
- **Description**: Exclusive conda-build config file to replace `conda-forge-pinning`. For advanced usage only.

---

### `github`

- **Type**: `GithubConfig` \| `null`
- **Description**: Mapping for GitHub-specific configuration options. The defaults are as follows: ```yaml github: user_or_org: conda-forge repo_name: "my_repo" branch_name: main tooling_branch_name: main ```

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `branch_name` | `string` \| `null` | `"main"` | The name of the branch to execute on |
| `repo_name` | `string` \| `null` | `""` | The name of the repository |
| `tooling_branch_name` | `string` \| `null` | `"main"` | The name of the branch to use for rerender+webservices github actions and conda-forge-ci-setup-feedstock references |
| `user_or_org` | `string` \| `null` | `"conda-forge"` | The name of the GitHub user or organization |

---

### `github_actions`

- **Type**: `GithubActionsConfig` \| `null`
- **Description**: GitHub Actions CI settings. This is usually read-only and should not normally be manually modified. Tools like conda-smithy may modify this, as needed.

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `artifact_retention_days` | `integer` \| `null` | `14` | The number of days to retain artifacts |
| `cancel_in_progress` | `boolean` \| `null` | `true` | Whether to cancel jobs in the same build if one fails. |
| `free_disk_space` | `boolean` \| `Nullable` \| array of enum: `"apt"`, `"cache"`, `"docker"` \| `null` | `false` | ⚠️ Deprecated. Use `workflow_settings.free_disk_space` instead. This setting accepts a boolean or a list containing `apt`, `cache`, and `docker`. When set to `true`, only `apt` and `cache` are cleaned up. Set it to the f... |
| `max_parallel` | `integer` \| `Nullable` \| `null` | `50` | The maximum number of jobs to run in parallel |
| `resize_win_partitions` | `boolean` \| `null` | `false` | ⚠️ Deprecated. Use `workflow_settings.resize_partitions` instead. Whether to resize partitions to use all space on Windows |
| `self_hosted` | `boolean` \| `null` | `false` | ⚠️ Deprecated. Whether to use self-hosted runners. Use `github_actions_labels` in `conda_build_config.yaml` instead. |
| `store_build_artifacts` | `boolean` \| `null` | `false` | ⚠️ Deprecated. Whether to store build artifacts. Use `workflow_settings.store_build_artifacts` instead. |
| `timeout_minutes` | `integer` \| `null` | `360` | The maximum amount of time (in minutes) that a job can run before it is automatically canceled |
| `triggers` | array of _(unspecified)_ \| `null` | `[]` | Triggers for Github Actions. Defaults to push, pull_request, when not self-hosted and push when self-hosted |
| `upload_packages` | `boolean` \| `null` | `true` | Whether to upload the packages to Anaconda.org. Useful for testing. |

---

### `idle_timeout_minutes`

> **⚠️ Deprecated.**

- **Type**: `integer` \| `Nullable` \| `null`
- **Default**: `null`
- **Description**: Configurable idle timeout. Used for packages that don't have chatty enough builds. It only applied to CircleCI and Travis CI, which are no longer supported by conda-smithy, so this setting has no effect and can be removed.

---

### `linter`

- **Type**: `LinterConfig` \| `null`
- **Description**: Settings in this block are used to control how `conda smithy` lints. An example of the such configuration is: ```yaml linter: skip: - lint_noarch_selectors ```

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `skip` | array of `LegacyLints` \| `Lints` \| `null` | — | List of lints to skip |

The names `skip` takes, and what each one means: [Lint messages](#lint-messages).

---

### `matrix`

> **⚠️ Deprecated.**

- **Type**: object \| `null`
- **Description**: Build matrices were used to specify a set of build configurations to run for each package pinned dependency. This has been deprecated in favor of the `provider` field. More information can be found in the [Build Matrices](https://conda-forge.org/docs/maintainer/knowledge_base/#build-matrices) section of the conda-forge docs.

---

### `max_py_ver`

> **⚠️ Deprecated.**

- **Type**: `string` \| `null`
- **Default**: `"37"`
- **Description**: Maximum Python version. This is used to specify the maximum Python version to use for builds. Deprecated. ```yaml max_py_ver: 37 ```

---

### `max_r_ver`

> **⚠️ Deprecated.**

- **Type**: `string` \| `null`
- **Default**: `"34"`
- **Description**: Maximum R version. This is used to specify the maximum R version to use for builds. Deprecated. ```yaml max_r_ver: 34 ```

---

### `min_py_ver`

> **⚠️ Deprecated.**

- **Type**: `string` \| `null`
- **Default**: `"27"`
- **Description**: Minimum Python version. This is used to specify the minimum Python version to use for builds. Deprecated. ```yaml min_py_ver: 27 ```

---

### `min_r_ver`

> **⚠️ Deprecated.**

- **Type**: `string` \| `null`
- **Default**: `"34"`
- **Description**: Minimum R version. This is used to specify the minimum R version to use for builds. Deprecated. ```yaml min_r_ver: 34 ```

---

### `noarch_platforms`

- **Type**: `Platforms` \| array of `Platforms` \| `null`
- **Description**: Platforms on which to build noarch packages. The preferred default is a single build on `linux_64`. ```yaml noarch_platforms: linux_64 ``` To build on multiple platforms, e.g. for simple packages with platform-specific dependencies, provide a list. ```yaml noarch_platforms: - linux_64 - win_64 ```

---

### `os_version`

- **Type**: `os_version` \| `null`
- **Description**: This key is used to set the OS versions for `linux_*` platforms. Valid entries map a linux platform and arch to either `alma9`, `alma8` or `cos7`. For CUDA 11.8 images, a choice equivalent to `alma8` is `ubi8`. Currently `alma9` is the default, though `alma10` is available for opt-in where necessary. `rocky10` may be added in the future. Note that the image version does not imply a matching `glibc` requirement (which can be set using `c_stdlib_version` in `recipe/conda_build_config.yaml`). If you need to opt into older images, here's an example how to do it: ```yaml os_version: linux_64: cos7 linux_aarch64: cos7 linux_ppc64le: cos7 ```

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `linux_32` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_64` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_aarch64` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_armv6l` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_armv7l` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_ppc64` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_ppc64le` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_riscv64` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_s390x` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |

---

### `package`

- **Type**: `string` \| `Nullable` \| `null`
- **Default**: `null`
- **Description**: Default location for a package feedstock directory basename.

---

### `private_upload`

- **Type**: `boolean` \| `null`
- **Default**: `false`
- **Description**: Whether to upload to a private channel. ```yaml private_upload: False ```

---

### `provider`

- **Type**: `provider` \| `null`
- **Description**: The `provider` field is a mapping from build platform (not target platform) to CI service. It determines which service handles each build platform. If a desired build platform is not available with a selected provider (either natively or with emulation), the build will be disabled. Use the `build_platform` field to manually specify cross-compilation when no providers offer a desired build platform. The following are available as supported build platforms: * `linux_64` * `osx_64` * `osx_arm64` * `win_64` * `win_arm64` * `linux_aarch64` * `linux_ppc64le` * `linux_riscv64` * `linux_s390x` * `linux_armv7l` The following CI services are recognized: * `azure` * `github_actions` * `None` or `False` to disable a build platform. * `default` to choose an appropriate CI (only if available) * `native` to choose an appropriate CI for native compiling (only if available) * `emulated` to choose an appropriate CI for compiling inside an emulation of the target platform (only if available) For example, making explicit that linux_64 and win_64 builds on github actions and switching osx_64 to Azure: ```yaml provider: linux_64: github_actions osx_64: azure win_64: github_actions ``` Currently, x86_64 platforms are enabled, but other build platforms are disabled by default. i.e. an empty provider entry is equivalent to the following: ```yaml provider: linux_64: github_actions osx_64: azure win_64: github_actions linux_ppc64le: None linux_aarch64: None osx_arm64: None win_arm64: None ``` To enable `linux_ppc64le` and `linux_aarch64` add the following: ```yaml provider: linux_ppc64le: default linux_aarch64: default ```

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `emscripten_wasm32` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `freebsd_64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_32` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `"github_actions"` | — |
| `linux_aarch64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_armv6l` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_armv7l` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_ppc64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_ppc64le` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_riscv64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_s390x` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `osx` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `osx_64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `"azure"` | — |
| `osx_arm64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `wasi_wasm32` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `win` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `win_32` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `win_64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `"github_actions"` | — |
| `win_arm64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `zos_z` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |

---

### `recipe_dir`

- **Type**: `string` \| `null`
- **Default**: `"recipe"`
- **Description**: The relative path to the recipe directory. The default is: ```yaml recipe_dir: recipe ```

---

### `remote_ci_setup`

- **Type**: `string` \| array of `string` \| `null`
- **Description**: This option can be used to override the default `conda-forge-ci-setup` package. Can be given with `${url or channel_alias}::package_name`, defaults to conda-forge channel_alias if no prefix is given. ```yaml remote_ci_setup: ["conda-forge-ci-setup=4", "conda-build>=26.3"] ```

---

### `secrets`

- **Type**: array of `string` \| `null`
- **Description**: List of secrets to be used in GitHub Actions. The default is an empty list and will not be used.

---

### `shellcheck`

- **Type**: `ShellCheck` \| `Nullable` \| `null`
- **Description**: Shell scripts used for builds or activation scripts can be linted with shellcheck. This option can be used to enable shellcheck and configure its behavior. This is not enabled by default, but can be enabled like so: ```yaml shellcheck: enabled: True ```

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `false` | Whether to use shellcheck to lint shell scripts |

---

### `skip_render`

- **Type**: array of `string` \| `null`
- **Description**: This option specifies a list of files which `conda smithy` will skip rendering. This is useful for files that are not templates, but are still in the recipe directory. The default value is an empty list `[]`, which will consider that all files can be rendered. For example, if you want to skip rendering the `.gitignore` and `LICENSE.txt` files, you can add the following: ```yaml skip_render: - .gitignore - LICENSE.txt ```

---

### `templates`

- **Type**: mapping str → `string` \| `null`
- **Description**: This is mostly an internal field for specifying where template files reside. You shouldn't need to modify it.

---

### `test`

- **Type**: `DefaultTestPlatforms` \| `Nullable` \| `null`
- **Default**: `null`
- **Description**: This is used to configure on which platforms a recipe is tested. ```yaml test: native_and_emulated ``` Will do testing only if the platform is native or if there is an emulator. ```yaml test: native ``` Will do testing only if the platform is native.

---

### `test_on_native_only`

> **⚠️ Deprecated.**

- **Type**: `boolean` \| `null`
- **Default**: `false`
- **Description**: This was used for disabling testing for cross-compiling. ```warning This has been deprecated in favor of the top-level `test` field. It is now mapped to `test: native_and_emulated`. ```

---

### `travis`

> **⚠️ Deprecated.**

- **Type**: object \| `null`
- **Description**: Travis CI settings. Travis CI is no longer supported by conda-smithy, so this setting has no effect and can be removed.

---

### `trusted_publishers`

- **Type**: array of `GitHubTrustedPublisher` *or* `GitLabTrustedPublisher` \| `null`
- **Description**: CI jobs allowed to ask conda-forge to update this feedstock's version via conda-forge's trusted publishing. A job sends the identity token its provider issued it and the claims are checked against these entries, so no secret is held by either side. Only the version is under the requester's control; the sources come from the recipe as always. ```yaml trusted_publishers: - provider: github repository: DIRACGrid/DIRAC repository_owner_id: 694842 workflow: deploy.yml - provider: gitlab url: https://gitlab.cern.ch project_path: lhcb-core/LbEnv namespace_id: 783 ref_type: tag ref_protected: true ```

---

### `upload_on_branch`

- **Type**: `string` \| `Nullable` \| `null`
- **Default**: `null`
- **Description**: This parameter restricts uploading access on work from certain branches of the same repo. Only the branch listed in `upload_on_branch` will trigger uploading of packages to the target channel. The default is to skip this check if the key `upload_on_branch` is not in `conda-forge.yml`. To restrict uploads to the main branch: ```yaml upload_on_branch: main ```

---

### `woodpecker`

> **⚠️ Deprecated.**

- **Type**: mapping str → `string` \| `null`
- **Description**: Woodpecker CI settings. Woodpecker CI is no longer supported by conda-smithy, so this setting has no effect and can be removed.

---

### `workflow_settings`

- **Type**: `WorkflowSettings` \| `null`
- **Description**: Per-workflow settings. ```yaml workflow_settings: store_build_artifacts: # there can be at most one value for each workflow - provider: github_actions platform: linux_aarch64 value: true - platform: [linux_64, win_64] # OR value: true ```

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `build_workspace_dir` | `string` \| array of `ConditionalValue__class__str__` \| `Nullable` \| `null` | `[]` | Directory to build in. On Linux, defaults to the feedstock's `build_artifacts` directory; it is mounted in the Docker container at `/conda-bld/feedstock_root/build_artifacts`, where the build happens. On macOS, defaul... |
| `free_disk_space` | enum: `"skip"`, `"quick"`, `"max"` \| array of `Literal__skip____quick____max__` \| `Nullable` \| `null` | `[]` | Free up disk space before building. Takes one of the following values: - `skip`: does not do anything (the default) - `quick`: cleans a subset of components that balances space gained against the time necessary to do ... |
| `pagefile_size` | `integer` \| array of `ConditionalValue__class__int__` \| `Nullable` \| `null` | `[]` | Override the default paging (swap) file size, in GiB. For example, 8 means 8 GiB. |
| `resize_partitions` | `boolean` \| array of `ConditionalValue__class__bool__` \| `Nullable` \| `null` | `[]` | Whether to resize partitions to use all available space. Currently only supported for certain providers on GitHub Actions for Windows. |
| `store_build_artifacts` | `boolean` \| array of `ConditionalValue__class__bool__` \| `Nullable` \| `null` | `[]` | Store the outputs of the build process as uploaded CI artifacts. Up to three artifacts in .tar.zstd format (additionally put in a .zip on Azure) are created: - Build artifacts, containing the built packages (if any). ... |
| `tools_install_dir` | `string` \| array of `ConditionalValue__class__str__` \| `Nullable` \| `null` | `[]` | Directory to install build-time tools in. |
| `vm_image` | `string` \| array of `ConditionalValue__class__str__` \| `Nullable` \| `null` | `[]` | Override the VM image used for building. The available values as well as defaults depend on the CI provider used. |

---

## Lint messages

The 97 messages `conda-smithy lint` can report. `linter.skip` takes the name, never the code,
and only where the fourth column says yes.

| Name | Code | Kind | `linter.skip` | What it says |
|---|---|---|---|---|
| `MaintainerMissing` | CF-001 | lint | no | Maintainers listed in `extra.recipe-maintainers` must be valid Github usernames or `@conda-forge/*` teams. |
| `PackageToAvoid` | CF-002 | hint | yes | Some package names may not be used in recipes directly, or under some circumstances. |
| `NoVariantConfigs` | CF-003 | lint | no | No variant config files could be found in `.ci_support/*.yaml` , which means that build matrix is empty and no packages will be built. |
| `NoEmptyVariantsFile` | CF-004 | lint | no | Variants files can't be empty. |
| `NoCustomGhaWorkflows` | CF-005 | lint | no | Due to its stature in the open-source community, conda-forge has enhanced access to certain CI services. This access is a community resource entrusted to conda-forge for use in building packages. We thus cannot suppor... |
| `PinnedDependencyOverridden` | CF-006 | hint | yes | Hint when dependency specification overrides a pin. |
| `DeprecatedEnvironmentVariable` | CF-007 | hint | no | Hint when a deprecated environment variable is used. |
| `InconclusiveMaintainerCheck` | CF-008 | lint | no | The recipe maintainer existence check could not be completed. |
| `WorkflowSettingsPlatformOsMismatch` | CF-009 | lint | no | Lint when a value in `workflow_settings` has mismatched `os` and `platforms`. |
| `WorkflowSettingsOverlappingEntries` | CF-010 | lint | no | Lint when there are overlapping entries in `workflow_settings`. |
| `WorkflowSettingsNonPlatformSpecificPath` | CF-011 | lint | no | Lint when a path variable in `workflow_settings` is not correctly platform-specific. |
| `WorkflowSettingsSpecificEntryTooLoose` | CF-012 | lint | no | Lint when a variable in `workflow_settings` is not correctly restricted to applicable os, platform or provider. |
| `MismatchedFeedstockName` | CF-013 | lint | no | Lint when the feedstock name is mismatched to recipe name. |
| `NoDuplicateKeys` | FC-001 | lint | no | `conda-forge.yml` must not contain duplicate keys. |
| `OsVersionLower` | FC-002 | hint | yes | The feedstock has been configured to use an older `os_version` value in `conda-forge.yml`. Usually this is needed for _newer_ versions of the Linux image (e.g. opt-in early for `alma10` while the default is still `alm... |
| `LegacyLinterSkip` | FC-003 | hint | no | The `linter.skip` list is using a legacy value. |
| `SchemaValidationError` | FC-004 | lint | no | The document failed validaton. |
| `SchemaDeprecatedKey` | FC-005 | hint | no | The document uses a deprecated key. |
| `UnexpectedSection` | R-000 | lint | no | Recipe files must not contain unknown top-level keys. |
| `SectionOrder` | R-001 | lint | no | The top-level sections of a recipe file must always follow the same order. |
| `MissingAboutItem` | R-002 | lint | no | The `about` section requires three fields: homepage (`home` in v1), license, and summary. |
| `NoMaintainers` | R-003 | lint | yes | All recipes must list at least one maintainer under `extra/recipe-maintainers`. |
| `MaintainersMustBeList` | R-004 | lint | no | The `extra/recipe-maintainers` only accepts a list of strings as a value. |
| `RequiredTests` | R-005 | lint | no | All recipes must have a non-empty `test` section. |
| `RecommendedTests` | R-006 | hint | yes | All recipes must have a non-empty `test` section. |
| `UnknownLicense` | R-007 | lint | no | All recipes must have a license identifier, but it can't be "unknown". |
| `BuildNumberMissing` | R-008 | lint | no | All recipes must define a `build.number` value. |
| `RequirementsOrder` | R-009 | lint | no | The different subcategories of the `requirements` section must follow a strict order: `build`, `host`, `run`, `run_constrained`. |
| `LicenseFieldMentionsLicense` | R-010 | lint | no | Licenses should omit the term 'License' in its name. |
| `TooManyEmptyLines` | R-011 | lint | no | Recipe files should end with a single empty line, not more. |
| `TooFewEmptyLines` | R-012 | lint | no | Recipe files should end with a single empty line. |
| `LicenseFamily` | R-013 | lint | no | The field `license_file` must be always present. |
| `InvalidPackageName` | R-014 | lint | no | The recipe `name` can only contain certain characters: |
| `MissingVersion` | R-015 | lint | no | The package `version` field is required. |
| `InvalidVersion` | R-016 | lint | no | The package `version` field must be a valid version string. |
| `PinnedNumpy` | R-017 | lint | no | Using pinned numpy packages is a deprecated pattern. Consider using the method outlined conda-forge.org > Docs > Maintainer Documentation > Knowledge Base > Building Against NumPy. |
| `UnexpectedSubsection` | R-018 | lint | no | This check ensures that the passed recipe conforms to the expected recipe v0 schema. |
| `SourceHash` | R-019 | lint | no | All recipe source URLs must have a hash checksum for integrity checks. |
| `NoarchValue` | R-020 | lint | no | The `build.noarch` field can only take `python` or `generic` as a value. Recipe v1 also accepts a jinja expression that renders to an empty value, none, "null" or "~" to leave `noarch` unset." |
| `RequirementJoinVersionOperator` | R-021 | lint | no | conda recipes should use the three-field matchspec syntax to express requirements: `name [version [build]]`. This means having no spaces between operator and version literals. |
| `RequirementSeparateNameVersion` | R-022 | lint | no | conda recipes should use the three-field matchspec syntax to express requirements: `name [version [build]]`. This means having a space between name and version. |
| `LanguageHostRun` | R-023 | lint | no | Packages may depend on certain languages (e.g. Python, R) that require depending on the language runtime both in `host` and `run`. |
| `LanguageHostRunUnpinned` | R-024 | lint | no | Packages may depend on certain languages (e.g. Python, R) that require depending on the language runtime both in `host` and `run`. They should not pin it to a particular version when the package is not `noarch`. |
| `JinjaExpression` | R-025 | hint | no | Jinja expressions should add a space between the double curly braces. |
| `PythonLowerBound` | R-026 | lint | no | Noarch Python recipes should always pin the lower bound on their `python` requirement. |
| `PinSubpackagePinCompatible` | R-027 | lint | no | The Jinja functions `pin_subpackage` and `pin_compatible` may be confused because both would add version constraints to a package name. However, they have different purposes. |
| `CompiledWheelsNotAllowed` | R-028 | lint | yes | Python wheels are often discouraged as package sources. This is especially the case for compiled wheels, which are forbidden. |
| `PureWheelsNotAllowed` | R-029 | lint | yes | Python wheels are often discouraged as package sources. This is also the case for pure Python wheels when building non-noarch packages. |
| `PureWheelsNotAllowedNoarch` | R-030 | hint | yes | Python wheels are often discouraged as package sources. However, pure Python wheels may be used as a source for noarch Python packages, although sdists are preferred. |
| `RustLicenses` | R-031 | lint | no | Rust packages must include the licenses of the Rust dependencies. For more info, visit: https://conda-forge.org/docs/maintainer/adding_pkgs/#rust |
| `GoLicenses` | R-032 | lint | no | Go packages must include the licenses of the Go dependencies. For more info, visit: https://conda-forge.org/docs/maintainer/adding_pkgs/#go |
| `StdlibJinja` | R-033 | lint | yes | This recipe is using a compiler, which now requires adding a build dependence on `${{ stdlib("c") }}` as well. Note that this rule applies to each output of the recipe using a compiler. For further details, please see... |
| `StdlibSysroot` | R-034 | lint | yes | You're setting a requirement on sysroot_linux-<arch> directly; this should now be done by adding a build dependence on `${{ stdlib("c") }}`, and overriding `c_stdlib_version` in `recipe/conda_build_config.yaml` for th... |
| `StdlibMacos` | R-035 | lint | yes | You're setting a constraint on the `__osx` virtual package directly; this should now be done by adding a build dependence on `${{ stdlib("c") }}`, and overriding `c_stdlib_version` in `recipe/conda_build_config.yaml` ... |
| `NotParsableLint` | R-036 | lint | yes | The conda recipe should be parsable by at least one backend. If none can parse it, this constitutes an error that needs to be remediated. |
| `NotParsableHint` | R-037 | hint | yes | The conda recipe should be parsable by at least one backend. Sometimes, only some backends fail, which is not critical, but should be looked into. |
| `PythonIsAbi3Bool` | R-038 | lint | no | The `is_abi3` variant variable is now a boolean value instead of a string (i.e., 'true' or 'false'). Please change syntax like `is_abi3 == 'true' to `is_abi3`. |
| `ExtraFeedstockNameSuffix` | R-039 | lint | no | The feedstock-name in the `extra` section must not end with '-feedstock'. The '-feedstock' suffix is automatically appended during feedstock creation. |
| `VersionParsedAsFloat` | R-040 | lint | no | ${key} has a value that is interpreted as a floating-point number. Please quote it (like `"${value}"`${v0_hint}) to ensure that it is interpreted as string and preserved exactly. |
| `SuggestNoarch` | R-041 | hint | yes | `noarch` packages are strongly preferred when possible. See https://conda-forge.org/docs/maintainer/knowledge_base.html#noarch-builds. |
| `ScriptShellcheckReport` | R-042 | hint | yes | This issue is raised when `shellcheck` is enabled and detects problems in your build `.sh` scripts. |
| `ScriptShellcheckFailure` | R-043 | hint | no | This issue is raised when `shellcheck` is enabled but could not run successfully (something went wrong). |
| `LicenseSpdx` | R-044 | hint | no | The `license` field must be a valid SPDX identifier. |
| `InvalidLicenseException` | R-045 | hint | no | The `license` field may accept some SPDX exception expressions, as controlled by the SPDX exceptions list, as shipped by the `spdx-license-list-data` conda package. |
| `PythonBuildBackendHost` | R-046 | hint | yes | Build backends in Python packages must be explictly added to `host`. |
| `PythonMinPin` | R-047 | hint | yes | Python packages should depend on certain `>={min_version}` at runtime, but build and test against `{min_version}.*`. |
| `SpaceSeparatedSpecs` | R-048 | hint | no | Prefer `name [version [build]]` match spec syntax. |
| `UsePip` | R-049 | hint | yes | Python packages should be built with `pip install ...`, not `python setup.py install`, which is deprecated. |
| `LegacyPypiUrl` | R-050 | hint | no | Grayskull and the conda-forge example recipe used to have pypi.io as a default, but the canonical URL is now files.pythonhosted.org. |
| `DuplicateRecipes` | R-051 | lint | no | If recipe folder contains both meta.yaml and recipe.yaml |
| `RedundantPythonMin` | R-052 | hint | yes | conda-forge's global pinning already provides the `python_min` variable, so recipes should not redefine it to the same (or a lower) value. Doing so is redundant and unintentionally overrides platforms where the global... |
| `Abi3MissingAbi3Audit` | R-053 | hint | yes | abi3 (Python version-independent) packages are built once against `python_min` but install on every later Python version. An extension module that accidentally links against non-abi3 CPython API therefore only fails a... |
| `SourceHashEmptyFile` | R-054 | lint | no | A source's checksum matches the checksum of an empty (zero-byte) file. This almost always indicates that the file was not actually downloaded when the checksum was computed -- for example because a redirect was not fo... |
| `FormattedSelectors` | R0-001 | lint | no | Recipe format v0 (`meta.yaml`) supports the notion of line selectors as trailing comments: |
| `OldPythonSelectorsLint` | R0-002 | lint | no | Recipe v0 selectors used to include one Python version selector per release, like `py27` for Python 2.7 and `py35` for Python 3.5. This was deprecated in favor of the `py` integer, which is preferred. |
| `OldPythonSelectorsHint` | R0-003 | hint | no | Recipe v0 selectors (see `R0-002`) used to include one Python version selector per release, like `py27` for Python 2.7 and `py35` for Python 3.5. This was deprecated in favor of the `py` integer, which is preferred. |
| `NoarchSelectorsV0` | R0-004 | lint | yes | Noarch packages are not generally compatible with v0 selectors |
| `JinjaDefinitions` | R0-005 | lint | no | In v0 recipes, Jinja definitions must follow a particular style. |
| `LegacyToolchain` | R0-006 | lint | no | The `toolchain` package is deprecated. Use compilers as outlined in <https://conda-forge.org/docs/maintainer/knowledge_base.html#compilers>. |
| `InvalidLicenseFamily` | R0-007 | lint | no | conda-build checks for valid license families in v0 recipes. |
| `SectionHasInvalidType` | R0-008 | lint | no | The given section must be a dictionary, a list, or either. |
| `NoCommentSelectors` | R1-001 | lint | no | Recipe v0 selectors (see `R0-002`) are not supported in v1 recipes. |
| `NoarchSelectorsV1` | R1-002 | lint | yes | Noarch packages are not generally compatible with v1 conditional blocks. |
| `RattlerBldBat` | R1-003 | hint | no | `rattler-build` does not use `bld.bat` scripts, but `build.bat`. |
| `NoarchPythonTestLatest` | R1-004 | lint | yes | `noarch: python` packages install on every Python version at or above `python_min`, so every `python` test must cover both ends of that range. A single version is fine when `python` in `run` has an upper bound, since ... |
| `PythonVersionIndependentTestLatest` | R1-005 | hint | yes | Python version-independent packages (e.g. `abi3`) are built once against `python_min` but should install on every Python version at or above it, so tests should cover both ends of that range. |
| `RattlerSpdir` | R1-006 | hint | yes | rattler-build defines `$SP_DIR` (the environment's site-packages directory, `%SP_DIR%` on Windows), so recipes no longer need to set it themselves or hardcode the path. Older abi3 recipes exported it manually as a wor... |
| `Abi3CrossPythonRunExports` | R1-007 | hint | yes | abi3 (Python version-independent) recipes used to carry a manual workaround for a rattler-build limitation: they ignored the `python` run-export coming from the `cross-python_<target_platform>` build dependency, which... |
| `UnsupportedSchemaVersion` | R1-008 | lint | no | Recipe v1 (`recipe.yaml`) has a `schema_version` field that must be an integer. The recipe must use a supported schema version. |
| `MalformedSectionV1` | R1-009 | lint | no | A section has a shape the linter cannot read, so it was skipped. |
| `MacosDeploymentTargetRename` | RC-000 | lint | no | The `MACOSX_DEPLOYMENT_TARGET` key in ${recipe_config_file} needs to be removed or replaced by `c_stdlib_version`, appropriately restricted to macOS. |
| `MacosStdlibBelowPinning` | RC-001 | lint | no | You are setting `c_stdlib_version` on macOS below the current global baseline in conda-forge (${baseline}). |
| `MacosSdkBelowStdlib` | RC-002 | lint | no | You are setting `MACOSX_SDK_VERSION` below `c_stdlib_version`, in conda_build_config.yaml which is not possible! Please ensure `MACOSX_SDK_VERSION` is at least `c_stdlib_version` (you can leave it out if it is equal).... |
| `MoreThanOneConfigFile` | RC-003 | lint | no | Only one recipe variants file must be used in a feedstock. |
| `CompilerOverrideWithoutVersion` | RC-004 | lint | no | The compiler package is built from two variant keys, e.g. `cxx_compiler` (the name) and `cxx_compiler_version`. If a recipe overrides only the name, the version still comes from conda-forge's global pinning, where it ... |
| `RedundantCompilerOverride` | RC-005 | hint | yes | The recipe sets a compiler (and possibly its version) to what conda-forge's global pinning already provides. Such overrides are redundant, and keep the feedstock on that compiler when the global pinning moves on. Remo... |
| `VersionInCompilerName` | RC-006 | lint | no | Visual Studio compilers are now selected with the `vs` compiler and the year as the compiler version. Names with the year in them, like `vs2019`, refer to the old `vs2019_win-64` packages, whose versions are `19.x`. C... |

---

## Schema definitions / `$defs` (31)

Named definitions referenced by `$ref` from keys above.

### `AzureConfig`

- **Type**: object (see nested keys)
- **Description**: This dictates the behavior of the Azure Pipelines CI service. It is a sub-mapping for Azure-specific configuration options. For more information and some variables specifications, see the [Azure Pipelines schema reference documentation]( https://learn.microsoft.com/en-us/azure/devops/pipelines/yaml-schema/?view=azure-pipelines).

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `build_id` | `integer` \| `null` | `null` | The build ID for the specific feedstock used for rendering the badges in the README file generated. When the value is None, conda-smithy will compute the build ID by calling the Azure API which requires a token for pr... |
| `force` | `boolean` \| `null` | `false` | Force building all supported providers |
| `free_disk_space` | `boolean` \| `Nullable` \| array of enum: `"apt"`, `"cache"`, `"docker"` \| `null` | `false` | ⚠️ Deprecated. Use `workflow_settings.free_disk_space` instead. This setting accepts a boolean or a list containing `apt`, `cache`, and `docker`. When set to `true`, only `apt` and `cache` are cleaned up. Set it to the f... |
| `max_parallel` | `integer` \| `null` | `50` | Limit the amount of CI jobs running concurrently at a given time |
| `project_id` | `string` \| `null` | `"84710dde-1620-425b-80d0-4cf5baca359d"` | The ID of the Azure Pipelines project |
| `project_name` | `string` \| `null` | `"feedstock-builds"` | The name of the Azure Pipelines project |
| `settings_linux` | `AzureRunnerSettings` | — | This is the settings for runners. |
| `settings_osx` | `AzureRunnerSettings` | — | This is the settings for runners. |
| `settings_win` | `AzureRunnerSettings` | — | This is the settings for runners. |
| `store_build_artifacts` | `boolean` \| `null` | `false` | ⚠️ Deprecated. Store the conda build_artifacts directory as an Azure pipeline artifact. Use `workflow_settings.store_build_artifacts` instead. |
| `timeout_minutes` | `integer` \| `Nullable` \| `null` | `null` | The maximum amount of time (in minutes) that a job can run before it is automatically canceled |
| `upload_packages` | `boolean` \| `null` | `true` | Whether to upload the packages to Anaconda.org. Useful for testing. |
| `user_or_org` | `string` \| `Nullable` \| `null` | `null` | The name of the Azure user or organization. Defaults to the value of github: user_or_org. |

### `AzureRunnerSettings`

- **Type**: object (see nested keys)
- **Description**: This is the settings for runners.

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `install_atl` | `boolean` \| `null` | `false` | Whether to install ATL components for MSVC |
| `pool` | mapping str → `string` \| `null` | — | ⚠️ Deprecated. Use `workflow_settings.vm_image` instead. The pool of self-hosted runners, e.g. 'vmImage': 'ubuntu-latest'", |
| `swapfile_size` | `string` \| `Nullable` \| `null` | `null` | Deprecated. Swapfile size in GiB. Use `workflow_settings.pagefile_size` instead. |
| `timeoutInMinutes` | `integer` \| `null` | `360` | Timeout in minutes for the job |
| `variable_groups` | array of `string` \| `null` | — | List of variable groups to use in Azure CI jobs. If empty and the conda-forge azure project ID is being used, then the value `anaconda-org` is automatically used. |
| `variables` | mapping str → `string` \| `null` | — | Variables |

### `BotConfigAutoMergeChoice`

- **Type**: enum: `"version"`, `"migration"`
- **Allowed values**: `"version"`, `"migration"`

### `BotConfigInspectionChoice`

- **Type**: enum: `"hint"`, `"update"`, `"disabled"`
- **Allowed values**: `"hint"`, `"update"`, `"disabled"`

### `BotConfigVersionUpdates`

- **Type**: object (see nested keys)
- **Description**: Dictates the behavior of the conda-forge auto-tick bot for version updates.

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `allowed_tag_globs` | `string` \| array of `string` \| `null` | `null` | For version sources that parse repo/vcs tags (e.g., `gittags`, `github`, `githubreleases`), the list of glob patterns that define which tags are allowed. This field can be used to filter the set of tags to only those ... |
| `even_odd_versions` | `boolean` \| `null` | `null` | For projects that follow even/odd versioning schemes (like GNOME), set to true to only accept stable versions (even minor numbers: 1.2.x, 1.4.x) and ignore development versions (odd minor numbers: 1.1.x, 1.3.x). Leave... |
| `exclude` | array of `string` \| `null` | `[]` | List of versions to exclude. Make sure branch names are `str` by quoting the value. |
| `nvidia` | `BotConfigVersionUpdatesNVIDIA` \| `null` | — | Bot config for version update PRs using the NVIDIA updater. |
| `random_fraction_to_keep` | `number` \| `null` | `null` | Fraction of versions to keep for frequently updated packages |
| `skip` | `boolean` \| `null` | `false` | Skip automatic version updates. Useful in cases where the source project's version numbers don't conform to PEP440. |
| `sources` | array of `BotConfigVersionUpdatesSourcesChoice` \| `null` | `null` | List of sources to find new versions (i.e. the strings like 1.2.3) for the package. The following sources are available: - `cran`: Update from CRAN - `github`: Update from the GitHub releases RSS feed (includes pre-re... |
| `use_curl` | `boolean` \| `null` | `null` | If True, use `curl` to test if URLs exist, otherwise use `wget`. |

### `BotConfigVersionUpdatesNVIDIA`

- **Type**: object (see nested keys)
- **Description**: Dictates the behavior of the conda-forge auto-tick bot for version updates using the NVIDIA source.

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `compute_subdir` | `string` \| `null` | `null` | For sources from `developer.download.nvidia.com/compute`, this stringdefines the subdirectory in which to find the JSON blob containing metadataabout the latest releases of a package. |
| `json_name` | `string` \| `null` | `null` | For sources from `developer.download.nvidia.com/compute`, this stringdefines the name of the package in the JSON blob containing metadataabout the latest releases of a package. |

### `BotConfigVersionUpdatesSourcesChoice`

- **Type**: enum: `"cran"`, `"github"`, `"githubreleases"`, `"incrementalpharawurl"`, `"librariesio"`, `"npm"`, …
- **Allowed values**: `"cran"`, `"github"`, `"githubreleases"`, `"incrementalpharawurl"`, `"librariesio"`, `"npm"`, `"nvidia"`, `"pypi"`, `"rawurl"`, `"rosdistro"`

### `CIservices`

- **Type**: enum: `"azure"`, `"github_actions"`, `"default"`, `"emulated"`, `"native"`, `"None"`
- **Allowed values**: `"azure"`, `"github_actions"`, `"default"`, `"emulated"`, `"native"`, `"None"`

### `ChannelPriorityConfig`

- **Type**: enum: `"strict"`, `"flexible"`, `"disabled"`
- **Allowed values**: `"strict"`, `"flexible"`, `"disabled"`

### `CondaBuildConfig`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `error_overlinking` | `boolean` \| `null` | `false` | Enable error when shared libraries from transitive dependencies are directly linked to any executables or shared libraries in built packages. For more details, see the [conda build documentation](https://docs.conda.io... |
| `pkg_format` | enum: `"tar"`, `1`, `2`, `"1"`, `"2"` \| `null` | `2` | The package version format for conda build. |
| `zstd_compression_level` | `integer` \| `null` | `16` | The compression level for the zstd compression algorithm for .conda artifacts. conda-forge uses a default value of 16 for a good compromise of performance and compression. |

### `CondaForgeDocker`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `command` | `string` \| `null` | `"bash"` | The command to run in Docker |
| `executable` | `string` \| `null` | `"docker"` | The executable for Docker |
| `fallback_image` | `string` \| `null` | `"quay.io/condaforge/linux-anvil-x86_64:alma10"` | The fallback image for Docker |
| `interactive` | `boolean` \| `Nullable` \| `null` | `null` | ⚠️ Whether to run Docker in interactive mode |
| `run_args` | `string` \| `null` | `""` | Additional arguments to pass to `docker run`. |

### `ConditionalValue__class__bool__`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `os` | array of `PlatformsAliases` \| `PlatformsAliases` \| `Nullable` \| `null` | `null` | Operating systems to set environment variable on (default: all) |
| `platform` | array of `Platforms` \| `Platforms` \| `Nullable` \| `null` | `null` | Platforms to set environment variable on (default: all) |
| `provider` | array of `CIservices` \| `CIservices` \| `Nullable` \| `null` | `null` | CI providers to set environment variable on (default: all) |
| `value` | `boolean` | `false` | Option value |

### `ConditionalValue__class__int__`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `os` | array of `PlatformsAliases` \| `PlatformsAliases` \| `Nullable` \| `null` | `null` | Operating systems to set environment variable on (default: all) |
| `platform` | array of `Platforms` \| `Platforms` \| `Nullable` \| `null` | `null` | Platforms to set environment variable on (default: all) |
| `provider` | array of `CIservices` \| `CIservices` \| `Nullable` \| `null` | `null` | CI providers to set environment variable on (default: all) |
| `value` | `integer` | `null` | Option value |

### `ConditionalValue__class__str__`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `os` | array of `PlatformsAliases` \| `PlatformsAliases` \| `Nullable` \| `null` | `null` | Operating systems to set environment variable on (default: all) |
| `platform` | array of `Platforms` \| `Platforms` \| `Nullable` \| `null` | `null` | Platforms to set environment variable on (default: all) |
| `provider` | array of `CIservices` \| `CIservices` \| `Nullable` \| `null` | `null` | CI providers to set environment variable on (default: all) |
| `value` | `string` | `null` | Option value |

### `DefaultTestPlatforms`

- **Type**: enum: `"all"`, `"native"`, `"native_and_emulated"`
- **Allowed values**: `"all"`, `"native"`, `"native_and_emulated"`

### `GitHubTrustedPublisher`

- **Type**: object (see nested keys)
- **Description**: A GitHub Actions workflow allowed to publish this feedstock.

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `environment` | `string` \| `null` | `null` | The name of a GitHub Actions environment that must be used by the CI job. This field can be used to gate version publishing on a reviewer or a branch. |
| `provider` | const `"github"` | — | — |
| `repository` | `string` | — | The repository the workflow runs in, as `owner/name`. |
| `repository_owner_id` | `integer` | — | The numeric id of the account owning the repository, which pins the trust to that account rather than to a name that could be given up and taken by somebody else. Find it with: ``` curl -s https://api.github.com/users... |
| `workflow` | `string` | — | The file name of the workflow, such as `release.yml`. It must live in `repository`; if the job runs in a reusable workflow, name that file rather than the one that calls it. |

### `GitLabTrustedPublisher`

- **Type**: object (see nested keys)
- **Description**: A GitLab CI/CD job allowed to publish this feedstock.

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `environment` | `string` \| `null` | `null` | The name of a GitLab environment that must be used by the CI job. This field can be used to gate version publishing on a reviewer or a branch. |
| `namespace_id` | `integer` | — | The numeric id of the group the project belongs to, which pins the trust to that group rather than to a path that could be given up and taken by somebody else. Find it with: ``` curl -s <url>/api/v4/groups/<group> \| ... |
| `project_path` | `string` | — | The project the job runs in, as `group/subgroup/project`. |
| `provider` | const `"gitlab"` | — | — |
| `ref_protected` | `boolean` \| `null` | `null` | Require the ref to be protected. |
| `ref_type` | enum: `"branch"`, `"tag"` \| `null` | `null` | Require the job to be running for a ref of this kind. Releases normally come from a tag, and saying so stops a push to a branch publishing. |
| `url` | `string` | `"https://gitlab.com"` | The GitLab instance, which is also the issuer its tokens carry. Set it for a self-managed instance, which has to be reachable over https. It is compared with the token's issuer as written, so no trailing slash. |

### `GithubActionsConfig`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `artifact_retention_days` | `integer` \| `null` | `14` | The number of days to retain artifacts |
| `cancel_in_progress` | `boolean` \| `null` | `true` | Whether to cancel jobs in the same build if one fails. |
| `free_disk_space` | `boolean` \| `Nullable` \| array of enum: `"apt"`, `"cache"`, `"docker"` \| `null` | `false` | ⚠️ Deprecated. Use `workflow_settings.free_disk_space` instead. This setting accepts a boolean or a list containing `apt`, `cache`, and `docker`. When set to `true`, only `apt` and `cache` are cleaned up. Set it to the f... |
| `max_parallel` | `integer` \| `Nullable` \| `null` | `50` | The maximum number of jobs to run in parallel |
| `resize_win_partitions` | `boolean` \| `null` | `false` | ⚠️ Deprecated. Use `workflow_settings.resize_partitions` instead. Whether to resize partitions to use all space on Windows |
| `self_hosted` | `boolean` \| `null` | `false` | ⚠️ Deprecated. Whether to use self-hosted runners. Use `github_actions_labels` in `conda_build_config.yaml` instead. |
| `store_build_artifacts` | `boolean` \| `null` | `false` | ⚠️ Deprecated. Whether to store build artifacts. Use `workflow_settings.store_build_artifacts` instead. |
| `timeout_minutes` | `integer` \| `null` | `360` | The maximum amount of time (in minutes) that a job can run before it is automatically canceled |
| `triggers` | array of _(unspecified)_ \| `null` | `[]` | Triggers for Github Actions. Defaults to push, pull_request, when not self-hosted and push when self-hosted |
| `upload_packages` | `boolean` \| `null` | `true` | Whether to upload the packages to Anaconda.org. Useful for testing. |

### `GithubConfig`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `branch_name` | `string` \| `null` | `"main"` | The name of the branch to execute on |
| `repo_name` | `string` \| `null` | `""` | The name of the repository |
| `tooling_branch_name` | `string` \| `null` | `"main"` | The name of the branch to use for rerender+webservices github actions and conda-forge-ci-setup-feedstock references |
| `user_or_org` | `string` \| `null` | `"conda-forge"` | The name of the GitHub user or organization |

### `LegacyLints`

- **Type**: enum: `"lint_check_usage_of_whls"`, `"lint_noarch_selectors"`, `"lint_stdlib"`, `"hint_os_version"`, `"hint_pip_no_build_backend"`, `"hint_python_min"`, …
- **Allowed values**: `"lint_check_usage_of_whls"`, `"lint_noarch_selectors"`, `"lint_stdlib"`, `"hint_os_version"`, `"hint_pip_no_build_backend"`, `"hint_python_min"`, `"hint_noarch_python_test_latest"`, `"hint_python_version_independent_test_latest"`, `"hint_abi3_cross_python_run_exports"`, `"hint_abi3_missing_abi3audit"`, `"hint_redundant_python_min"`, `"hint_rattler_build_sp_dir"`

### `LinterConfig`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `skip` | array of `LegacyLints` \| `Lints` \| `null` | — | List of lints to skip |

### `Lints`

- **Type**: enum: `"Abi3CrossPythonRunExports"`, `"Abi3MissingAbi3Audit"`, `"CompiledWheelsNotAllowed"`, `"NoMaintainers"`, `"NoarchPythonTestLatest"`, `"NoarchSelectorsV0"`, …
- **Allowed values**: `"Abi3CrossPythonRunExports"`, `"Abi3MissingAbi3Audit"`, `"CompiledWheelsNotAllowed"`, `"NoMaintainers"`, `"NoarchPythonTestLatest"`, `"NoarchSelectorsV0"`, `"NoarchSelectorsV1"`, `"NotParsableHint"`, `"NotParsableLint"`, `"OsVersionLower"`, `"PackageToAvoid"`, `"PinnedDependencyOverridden"`, `"PureWheelsNotAllowed"`, `"PureWheelsNotAllowedNoarch"`, `"PythonBuildBackendHost"`, `"PythonMinPin"`, `"PythonVersionIndependentTestLatest"`, `"RattlerSpdir"`, `"RecommendedTests"`, `"RedundantCompilerOverride"`, `"RedundantPythonMin"`, `"ScriptShellcheckReport"`, `"StdlibJinja"`, `"StdlibMacos"`, `"StdlibSysroot"`, `"SuggestNoarch"`, `"UsePip"`

### `Literal__skip____quick____max__`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `os` | array of `PlatformsAliases` \| `PlatformsAliases` \| `Nullable` \| `null` | `null` | Operating systems to set environment variable on (default: all) |
| `platform` | array of `Platforms` \| `Platforms` \| `Nullable` \| `null` | `null` | Platforms to set environment variable on (default: all) |
| `provider` | array of `CIservices` \| `CIservices` \| `Nullable` \| `null` | `null` | CI providers to set environment variable on (default: all) |
| `value` | enum: `"skip"`, `"quick"`, `"max"` | `"skip"` | Option value |

### `Nullable`

- **Type**: enum: `null`
- **Description**: Created to avoid issue with schema validation of null values in lists or dicts.
- **Allowed values**: `null`

### `Platforms`

- **Type**: enum: `"emscripten_wasm32"`, `"wasi_wasm32"`, `"freebsd_64"`, `"linux_32"`, `"linux_64"`, `"linux_aarch64"`, …
- **Allowed values**: `"emscripten_wasm32"`, `"wasi_wasm32"`, `"freebsd_64"`, `"linux_32"`, `"linux_64"`, `"linux_aarch64"`, `"linux_armv6l"`, `"linux_armv7l"`, `"linux_ppc64"`, `"linux_ppc64le"`, `"linux_riscv64"`, `"linux_s390x"`, `"osx_64"`, `"osx_arm64"`, `"win_32"`, `"win_64"`, `"win_arm64"`, `"zos_z"`

### `PlatformsAliases`

- **Type**: enum: `"linux"`, `"win"`, `"osx"`
- **Allowed values**: `"linux"`, `"win"`, `"osx"`

### `ShellCheck`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `false` | Whether to use shellcheck to lint shell scripts |

### `WorkflowSettings`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `build_workspace_dir` | `string` \| array of `ConditionalValue__class__str__` \| `Nullable` \| `null` | `[]` | Directory to build in. On Linux, defaults to the feedstock's `build_artifacts` directory; it is mounted in the Docker container at `/conda-bld/feedstock_root/build_artifacts`, where the build happens. On macOS, defaul... |
| `free_disk_space` | enum: `"skip"`, `"quick"`, `"max"` \| array of `Literal__skip____quick____max__` \| `Nullable` \| `null` | `[]` | Free up disk space before building. Takes one of the following values: - `skip`: does not do anything (the default) - `quick`: cleans a subset of components that balances space gained against the time necessary to do ... |
| `pagefile_size` | `integer` \| array of `ConditionalValue__class__int__` \| `Nullable` \| `null` | `[]` | Override the default paging (swap) file size, in GiB. For example, 8 means 8 GiB. |
| `resize_partitions` | `boolean` \| array of `ConditionalValue__class__bool__` \| `Nullable` \| `null` | `[]` | Whether to resize partitions to use all available space. Currently only supported for certain providers on GitHub Actions for Windows. |
| `store_build_artifacts` | `boolean` \| array of `ConditionalValue__class__bool__` \| `Nullable` \| `null` | `[]` | Store the outputs of the build process as uploaded CI artifacts. Up to three artifacts in .tar.zstd format (additionally put in a .zip on Azure) are created: - Build artifacts, containing the built packages (if any). ... |
| `tools_install_dir` | `string` \| array of `ConditionalValue__class__str__` \| `Nullable` \| `null` | `[]` | Directory to install build-time tools in. |
| `vm_image` | `string` \| array of `ConditionalValue__class__str__` \| `Nullable` \| `null` | `[]` | Override the VM image used for building. The available values as well as defaults depend on the CI provider used. |

### `build_platform`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `emscripten_wasm32` | `Platforms` \| `null` | `"emscripten_wasm32"` | — |
| `freebsd_64` | `Platforms` \| `null` | `"freebsd_64"` | — |
| `linux_32` | `Platforms` \| `null` | `"linux_32"` | — |
| `linux_64` | `Platforms` \| `null` | `"linux_64"` | — |
| `linux_aarch64` | `Platforms` \| `null` | `"linux_aarch64"` | — |
| `linux_armv6l` | `Platforms` \| `null` | `"linux_armv6l"` | — |
| `linux_armv7l` | `Platforms` \| `null` | `"linux_armv7l"` | — |
| `linux_ppc64` | `Platforms` \| `null` | `"linux_ppc64"` | — |
| `linux_ppc64le` | `Platforms` \| `null` | `"linux_ppc64le"` | — |
| `linux_riscv64` | `Platforms` \| `null` | `"linux_riscv64"` | — |
| `linux_s390x` | `Platforms` \| `null` | `"linux_s390x"` | — |
| `osx_64` | `Platforms` \| `null` | `"osx_64"` | — |
| `osx_arm64` | `Platforms` \| `null` | `"osx_arm64"` | — |
| `wasi_wasm32` | `Platforms` \| `null` | `"wasi_wasm32"` | — |
| `win_32` | `Platforms` \| `null` | `"win_32"` | — |
| `win_64` | `Platforms` \| `null` | `"win_64"` | — |
| `win_arm64` | `Platforms` \| `null` | `"win_arm64"` | — |
| `zos_z` | `Platforms` \| `null` | `"zos_z"` | — |

### `os_version`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `linux_32` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_64` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_aarch64` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_armv6l` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_armv7l` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_ppc64` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_ppc64le` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_riscv64` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |
| `linux_s390x` | enum: `"alma10"`, `"rocky10"`, `"alma9"`, `"alma8"`, `"ubi8"`, `"cos7"` \| `null` | `null` | — |

### `provider`

- **Type**: object (see nested keys)

**Nested keys:**

| Key | Type | Default | Description |
|---|---|---|---|
| `emscripten_wasm32` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `freebsd_64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_32` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `"github_actions"` | — |
| `linux_aarch64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_armv6l` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_armv7l` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_ppc64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_ppc64le` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_riscv64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `linux_s390x` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `osx` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `osx_64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `"azure"` | — |
| `osx_arm64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `wasi_wasm32` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `win` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `win_32` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `win_64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `"github_actions"` | — |
| `win_arm64` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |
| `zos_z` | array of `CIservices` \| `CIservices` \| `boolean` \| `Nullable` \| `null` | `null` | — |

