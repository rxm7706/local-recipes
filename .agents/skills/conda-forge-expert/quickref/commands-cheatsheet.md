# Conda-Forge Commands Cheatsheet

Quick reference for common conda-forge packaging commands.

> **Pixi installs:** `pixi install -e pyforge-foundry-full` is the laptop SBOM (Guild +
> stations). Add `pixi install -e cfe` for the recipe factory (~2 GB). Commands
> below that say `-e cfe` are factory-scoped; Guild/detector tasks use
> `-e pyforge-guild` (see `AGENTS.md`).

## Package Managers

### pixi (Recommended)

```bash
# Install pixi
curl -fsSL https://pixi.sh/install.sh | sh              # macOS/Linux
powershell -c "irm https://pixi.sh/install.ps1 | iex"   # Windows

# Global installs
pixi global install rattler-build
pixi global install conda-smithy
pixi global install grayskull

# Project management
pixi init                          # Initialize project
pixi add numpy pandas              # Add dependencies
pixi add --pypi requests           # Add PyPI dependency
pixi run test                      # Run task
pixi shell                         # Enter environment
pixi lock                          # Lock dependencies
```

### conda/mamba

```bash
# Install from conda-forge
mamba install -c conda-forge <package>
conda install -c conda-forge <package>

# Create environment
mamba create -n myenv python=3.12 numpy
conda activate myenv

# Export environment
mamba env export > environment.yml
```

## Recipe Generation

### grayskull (Python/R packages)

```bash
# --use-v1-format writes recipe.yaml (without it: meta.yaml); the flags are the
# ones the `pypi` and `cran` tasks of the `grayskull` env pass

# From PyPI
grayskull pypi --strict-conda-forge --use-v1-format <package-name>
grayskull pypi --strict-conda-forge --use-v1-format <package-name>==1.2.3        # Specific version
grayskull pypi --strict-conda-forge --use-v1-format https://github.com/user/repo # From GitHub

# From CRAN
grayskull cran --strict-conda-forge --use-v1-format <package-name>

# Output directory
grayskull pypi --strict-conda-forge --use-v1-format <pkg> --output recipes/
```

After generating, review `context.python_min` (it can be below the conda-forge floor) and `source.url` (grayskull 3.1.1 writes `pypi.org`; use `files.pythonhosted.org`).

### rattler-build generate-recipe

```bash
# From PyPI: without -w the recipe is printed to stdout, with -w it is written to a folder
rattler-build generate-recipe pypi numpy -w
rattler-build generate-recipe pypi numpy --version 1.26.0 -w

# From CRAN
rattler-build generate-recipe cran ggplot2 -w

# Convert meta.yaml to recipe.yaml (rattler-build has no converter).
# Exit 100 with a recipe on stdout means "converted with warnings": read them.
conda-recipe-manager convert meta.yaml > recipe.yaml

# Bump version and sha256 and reset the build number (dependencies are not updated)
rattler-build bump-recipe -r recipe.yaml --version 1.2.3 --dry-run
rattler-build bump-recipe -r recipe.yaml --check-only
```

## Building

### rattler-build (Modern)

```bash
# Basic build
rattler-build build -r recipe.yaml
rattler-build build -r recipe.yaml -c conda-forge

# With variant configs. Every --variant-config file outranks the one rattler-build
# loads beside the recipe, so a recipe's own conda_build_config.yaml goes last.
rattler-build build -r recipes/<name>/recipe.yaml \
  --variant-config .ci_support/win64.yaml \
  --variant-config .pixi/envs/cfe/conda_build_config.yaml \
  --variant-config recipes/<name>/conda_build_config.yaml   # only if the recipe has one

# Target platform
rattler-build build -r recipe.yaml --target-platform linux-64
rattler-build build -r recipe.yaml --target-platform osx-arm64

# Debug — note: --debug flag was removed in v0.61 (Mar 2026); use the dedicated subcommand
rattler-build build -r recipe.yaml --render-only   # Render only
rattler-build build -r recipe.yaml --keep-build    # Keep build dir
rattler-build debug setup --recipe recipe.yaml     # Prepare the build env, run nothing
rattler-build debug shell                          # Open a shell in it
rattler-build debug run                            # Re-run the build script

# Environment isolation modes (v0.62+, Apr 2026)
rattler-build build -r recipe.yaml --env-isolation strict       # default; remaps $HOME
rattler-build build -r recipe.yaml --env-isolation conda-build  # legacy compat
rattler-build build -r recipe.yaml --env-isolation none         # debug only — never ship

# Test (one built package file per call; packages sit in per-subdir folders)
rattler-build test --package-file output/<subdir>/<name>-<version>-<build>.conda

# Many recipes at once
rattler-build build --recipe-dir recipes/ --continue-on-failure=skip-dependents --parallel-builds 2
```

With `--continue-on-failure` the exit code is 0 even when builds or tests fail:
read the log and `output/broken/`.

### conda-build (Legacy)

```bash
# Basic build
conda-build recipes/my-package
conda-build recipes/my-package -c conda-forge

# Test artifact
conda-build --test path/to/package.conda
conda-build --test path/to/package.tar.bz2

# Debug
conda-build recipes/my-package --debug
conda-build recipes/my-package --keep-old-work
```

### build-locally.py

```bash
# Interactive
python build-locally.py

# Specific platform
python build-locally.py win64
python build-locally.py linux64
python build-locally.py osx64
python build-locally.py osxarm64

# Filter
python build-locally.py --filter "win*"
```

### Local builds via pixi (recommended)

```bash
# Native host platform — fast, no Docker
pixi run -e cfe recipe-build recipes/<name>
# Same build with no rattler or rattler-build configuration loaded (no mirror from them):
CFE_RATTLER_NO_CONFIG=1 pixi run -e cfe recipe-build recipes/<name>

# Cross-platform (downloadable artifact for staged-recipes platforms the
# Azure matrix doesn't build at PR time, e.g. osx-arm64 / linux-aarch64).
# Output: build_artifacts/<config>/<target-platform>/*.conda
pixi run -e cfe recipe-build-cross recipes/<name> osx-arm64
pixi run -e cfe recipe-build-cross recipes/<name> osx-64
pixi run -e cfe recipe-build-cross recipes/<name> linux-aarch64
pixi run -e cfe recipe-build-cross recipes/<name> win-64

# CI-fidelity build inside Docker (the alma9 build image)
pixi run -e cfe recipe-build-docker linux64

# Download CI-published .conda artifacts from a PR (v8.14.0; inverse of
# recipe-build-cross — use when Azure DID build, to spot-check before merge).
# Anonymous Azure auth; idempotent (manifest-cached); --force to re-fetch.
pixi run -e cfe pr-artifacts 33693
pixi run -e cfe pr-artifacts https://github.com/conda-forge/numpy-feedstock/pull/42
```

`recipe-build-cross` injects `cctools_<arch>` + `ld64_<arch>` for osx
targets, shims `install_name_tool`, sets `CONDA_OVERRIDE_OSX/GLIBC`, and
skips tests (verify on the target). See `guides/cross-compilation.md`
§ "Local cross-build for a downloadable artifact" for the win-64
target-platform-aware `build.sh` pattern.

`pr-artifacts` resolves the Azure `buildId` via `gh pr checks`, lists
artifacts via the public Azure REST API (no PAT), and extracts to
`build_artifacts/pr/<pr-number>/<buildId>/extracted/<platform>/*.conda`
— a valid `file://` mamba channel. See
`guides/testing-recipes.md` § "Downloading artifacts from a PR".

### Publishing to the SelfExplainML channel (anaconda.org)

```bash
# ALWAYS pass -s: the bare client asks an interactive anaconda.com-vs-.org
# destination question that hangs non-TTY sessions with
# `error: (25, 'Inappropriate ioctl for device')`.
anaconda -s https://api.anaconda.org whoami   # expect: Username: SelfExplainML
anaconda -s https://api.anaconda.org upload --user SelfExplainML \
    build_artifacts/<config>/<subdir>/<name>-<version>-<build>.conda
```

Auth comes from the keyring (`~/.anaconda/keyring`); bump the matching
pixi.toml floor only AFTER the upload lands, or `pixi install` breaks for
everyone (proven live 2026-08-21, the bmad-suite refresh).

## Linting

```bash
# Lint single recipe (MANDATORY before submission)
conda-smithy recipe-lint recipes/my-package

# Lint all recipes — NOTE (2026-09-05): this run (= the `pixi run -e cfe lint` task)
# ABORTS at the first recipe whose `extra.recipe-maintainers:` is empty (TypeError in
# run_conda_forge_specific; today recipes/Flake8-pyproject, 16 recipes share the defect),
# so every recipe alphabetically after it is silently unlinted. Until that sweep lands,
# lint the recipes you touched by name (next line) and read the whole output, not `tail`.
conda-smithy recipe-lint --conda-forge recipes/*
conda-smithy recipe-lint --conda-forge recipes/<touched-a> recipes/<touched-b>

# Lint with specific checks
conda-smithy recipe-lint recipes/my-package --pedantic
```

## Migration Tools

```bash
# feedrattler (meta.yaml to recipe.yaml feedstock)
pixi exec feedrattler my-package-feedstock gh_username

# conda-recipe-manager
pip install conda-recipe-manager
conda-recipe-manager convert meta.yaml > recipe.yaml

# Rerender feedstock
conda-smithy rerender
```

## Source Checksums

```bash
# Get SHA256 from URL
curl -sL https://url/to/source.tar.gz | sha256sum

# Get SHA256 from local file
sha256sum source.tar.gz

# PyPI source
curl -sL "https://files.pythonhosted.org/packages/source/p/package/package-1.0.0.tar.gz" | sha256sum
```

## Git Operations

```bash
# Clone staged-recipes
git clone https://github.com/conda-forge/staged-recipes.git
cd staged-recipes

# Create branch for new recipe
git checkout -b add-my-package

# Submit PR
gh pr create --title "Add my-package" --body "Description..."
```

## GitHub CLI

```bash
# Trigger workflow
gh workflow run test-all.yml -f recipes="my-package"
gh workflow run test-linux.yml -f recipes="my-package"
gh workflow run test-windows.yml -f recipes="my-package"
gh workflow run test-macos.yml -f recipes="my-package"

# Watch run
gh run watch

# View logs
gh run view --log
```

## Testing Recipes

```bash
# test-recipes.py (local)
python test-recipes.py --recipe my-package
python test-recipes.py --recipe my-package --all          # All platforms
python test-recipes.py --recipe my-package --dry-run      # Preview
python test-recipes.py --random 5                         # Random recipes
python test-recipes.py --check                            # Check tools
```

## Environment Variables

```bash
# Windows
set CONFIG=win64
set CONDA_BLD_PATH=C:\bld

# Linux/macOS
export CONFIG=linux64
export CONDA_BLD_PATH=/tmp/bld

# Cross-compilation
export build_platform=linux-64
export target_platform=osx-arm64
```

## Debugging

```bash
# Check solver
mamba repoquery depends my-package
mamba repoquery whoneeds my-package

# Check artifact contents (a .conda is a zip around two .tar.zst files: tar cannot read it,
# and unzip does not list what is in the package)
rattler-build package inspect package.conda --paths    # or --all
rattler-build package extract package.conda -d pkg/

# Check repodata
curl -s https://conda.anaconda.org/conda-forge/linux-64/repodata.json | jq '.packages["pkg"]'

# Render recipe
rattler-build build -r recipe.yaml --render-only
conda-render recipes/my-package
```

## Common Patterns

### Get PyPI source URL

**Sdist (preferred):**
```
https://files.pythonhosted.org/packages/source/{first_letter}/{name}/{name}-{version}.tar.gz
```

Example:
```
https://files.pythonhosted.org/packages/source/r/requests/requests-2.31.0.tar.gz
```

**Wheel (only when no sdist exists):**
```
https://files.pythonhosted.org/packages/{py_tag}/{first_letter}/{name}/{name}-{version}-{py_tag}-none-any.whl
```

Example:
```
https://files.pythonhosted.org/packages/py3/r/runcell/runcell-0.1.15-py3-none-any.whl
```

**Never** use the hashed `https://files.pythonhosted.org/packages/<aa>/<bb>/<longhash>/...` URL — it bypasses standard JFrog Artifactory PyPI proxies in air-gapped corporate setups. See `docs/explanation/enterprise-deployment.md` §3.

### Check package exists on conda-forge
```bash
mamba search -c conda-forge my-package
curl -s "https://conda.anaconda.org/conda-forge/noarch/repodata.json" | jq '.packages | keys | map(select(startswith("my-package")))'
```

### Pin subpackage
```yaml
# recipe.yaml
- ${{ pin_subpackage("libfoo", upper_bound="x.x.x") }}
- ${{ pin_subpackage("libfoo", exact=true) }}

# meta.yaml
- {{ pin_subpackage('libfoo', max_pin='x.x.x') }}
- {{ pin_subpackage('libfoo', exact=True) }}
```

## Project Pixi Tasks

Tasks defined in this repo's `pixi.toml` for the local-recipes monorepo. Each is also available as an MCP tool where noted.

> **Tip:** Pixi task names invoke the entrypoint wrapper layer at
> `.agents/scripts/conda-forge-expert/`, which delegates to the canonical
> implementation in `.agents/skills/conda-forge-expert/scripts/`. Run any task
> with `--help` to see its options. Pass extra args after `--`:
> `pixi run -e cfe validate -- recipes/<name>`.

### Environment & preflight

```bash
# Confirm the shell is inside the cfe pixi environment
pixi run -e cfe verify-env

# Combined env + BMAD-installation + active-project check before BMAD work
pixi run -e pyforge-guild bmad-preflight

# Full diagnostic on the dev environment (also: run_system_health_check MCP tool)
pixi run -e cfe health-check

# List root packages of a pixi/conda env's resolved dep graph (works for any env)
pixi run -e cfe env-inspect                              # active env
pixi run -e cfe env-inspect -- --environment build       # another pixi env
pixi run -e cfe env-inspect -- --prefix /path/to/prefix  # arbitrary conda prefix
pixi run -e cfe env-inspect -- --json                    # machine-readable

# Manifest audit: classify pixi.toml explicits as pure-intent / transitively-
# covered / drifted. Surfaces candidates to drop from pixi.toml without
# changing the resolved env (verify your pin first).
pixi run -e cfe env-inspect -- --audit                   # active env
pixi run -e cfe env-inspect -- --audit -e build          # another env
pixi run -q -e cfe env-inspect -- --audit --json         # for piping

# Freshness audit: env-vs-conda-forge-vs-PyPI for each installed package,
# bucketed by action (cf-behind-pypi-no-PR / env-behind-cf / in-sync / …).
# Uses conda_forge_atlas for name mapping + bot/PR state; live-fetches PyPI by default.
pixi run -e cfe env-inspect -- --freshness                # roots (default scope)
pixi run -e cfe env-inspect -- --freshness --scope explicits
pixi run -e cfe env-inspect -- --freshness --scope all    # every installed pkg
pixi run -e cfe env-inspect -- --freshness --no-live      # atlas-only, faster
pixi run -e cfe env-inspect -- --freshness --include '^pixi-'  # name regex
pixi run -q -e cfe env-inspect -- --freshness --json      # for piping

# Security audit: CVE counts (KEV / Critical / High / total) per installed pkg
pixi run -e cfe env-inspect -- --security                 # roots scope
pixi run -e cfe env-inspect -- --security --scope all     # full env

# Bus-factor: maintainer count per pkg; flags bus_factor=1 (SPoF) and =0 (unmapped)
pixi run -e cfe env-inspect -- --bus-factor

# License inventory: SPDX rollup + non-permissive flag
pixi run -e cfe env-inspect -- --licenses --scope all

# SBOM emission (CycloneDX 1.6 or SPDX); JSON to stdout
pixi run -q -e cfe env-inspect -- --sbom cyclonedx --scope all > env.cdx.json
pixi run -q -e cfe env-inspect -- --sbom spdx --scope all > env.spdx.json

# Env diff (this env vs another pixi env)
pixi run -e cfe env-inspect -- --diff build               # vs `build` env
```

### Maintainer workflow

```bash
# Per-maintainer feedstock portfolio (sorted by total downloads)
pixi run -e cfe my-feedstocks -- --maintainer rxm7706

# Triage: today's punch list across ALL your feedstocks, ranked by urgency
# (KEV / Critical CVE / CI red / stuck bot / behind upstream / open PRs+issues).
# Severity bands: CRIT (≥1000) → WARN (≥50) → REV (≥10) → ok.
pixi run -e cfe my-feedstocks -- --maintainer rxm7706 --triage
pixi run -e cfe my-feedstocks -- --maintainer rxm7706 --triage --limit 50
pixi run -q -e cfe my-feedstocks -- --maintainer rxm7706 --triage --json
```

### Recipe authoring

```bash
# Validate / lint a recipe
pixi run -e cfe validate recipes/<name>/recipe.yaml
pixi run -e cfe lint-optimize recipes/<name>/recipe.yaml
pixi run -e cfe lint                      # every recipe; one recipe's lint runs inside `validate` above

# Resolve a PyPI package name to its conda-forge equivalent
pixi run -e cfe resolve-name <pypi-name>

# Check that all recipe deps resolve on conda-forge
pixi run -e cfe check-deps recipes/<name>/recipe.yaml

# Validate SPDX license + license_file presence
pixi run -e cfe license-check recipes/<name>/recipe.yaml

# Scaffold a new recipe from PyPI / template / GitHub
pixi run -e cfe generate-recipe <pypi-name>

# Per-source recipe scaffolders. CRAN, CPAN and LuaRocks write
# recipes/<conda-name>/ and keep an earlier recipe.yaml there as recipe.yaml.bak.
pixi run -e cfe generate-cran <r-package>          # CRAN
pixi run -e cfe generate-cpan <perl-module>        # CPAN
pixi run -e cfe generate-luarocks <lua-rock>       # LuaRocks; needs `lua` on PATH (the cfe env has none)
pixi run -e cfe generate-npm <npm-package>         # npm registry

# Grayskull-based scaffolding (alternative entrypoint, separate env)
pixi run -e grayskull pypi <pypi-name>                       # v1 recipe.yaml
pixi run -e grayskull cran <r-package>                       # v1 recipe.yaml
pixi run -e grayskull pypi-v0 <pypi-name>                    # legacy meta.yaml
pixi run -e grayskull cran-v0 <r-package>                    # legacy meta.yaml

# Migrate meta.yaml → recipe.yaml v1 (use --dry-run first)
pixi run -e cfe migrate recipes/<name>/meta.yaml

# Read-only latest-release lookup
pixi run -e cfe version-check --repo <owner>/<repo>
```

### Autotick (recipe updates)

```bash
# PyPI / GitHub / npm autotick — all support --dry-run
pixi run -e cfe autotick recipes/<name>/recipe.yaml
pixi run -e cfe autotick-github recipes/<name>/recipe.yaml
pixi run -e cfe autotick-npm recipes/<name>/recipe.yaml
```

### Local builds (Docker-less rattler-build)

```bash
# Diagnose available platforms / SDKs first
pixi run -e cfe build-local-check

# Native build (linux-64) with full tests
pixi run -e cfe build-local recipes/<name>

# All supported platforms (skips tests on cross-targets)
pixi run -e cfe build-local-all recipes/<name>

# Download MacOSX SDK to ./SDKs/ for osx-* cross-builds
pixi run -e cfe build-local-setup-sdk
```

### Per-platform build runners (Docker / native)

These wrap `build-locally.py` and live in dedicated feature envs (`linux`,
`osx`, `win`). Use them when you want the full per-platform variant matrix
rather than a single rattler-build invocation.

```bash
pixi run -e linux build-linux            # all linux-* configs (Docker on host)
pixi run -e osx build-osx                # all osx-* configs (native; macOS only)
pixi run -e win build-win                # all win-* configs (native; Windows only)

# Activation-script siblings — populate per-platform shell env (sourced auto by pixi)
pixi run -e osx build-osx.env
pixi run -e win build-win.env
```

### Cross-channel package intelligence (Atlas)

```bash
# Build / refresh the conda-forge atlas (~165 MB SQLite, ~10 min first time)
pixi run -e cfe build-conda-forge-atlas

# Query the atlas for a single package
pixi run -e cfe query-conda-forge-atlas <name>

# Atlas summary stats
pixi run -e cfe stats-conda-forge-atlas

# Detail card with cross-channel + build matrix.
# Build matrix tries api.anaconda.org first; on failure (corporate egress
# blocks) it falls back to current_repodata.json from a conda channel
# mirror via _http.resolve_conda_forge_urls() — see "Air-gap fallback"
# below. Add --vdb in the vuln-db env for multi-source CVE lookup.
pixi run -e cfe detail-conda-forge-atlas <name>
pixi run -e vuln-db detail-conda-forge-atlas <name> --vdb

# Scope the vuln scan to a specific version (defaults to latest_conda_version
# from the atlas). Useful when you want CVEs affecting a release you're pinned to.
pixi run -e vuln-db detail-conda-forge-atlas <name> --version 5.2.12 --vdb --vdb-all

# Same as above, but using the convenience wrapper task that presets --vdb --vdb-all.
pixi run -e vuln-db detail-conda-forge-atlas-vdb <name> --version 5.2.12

# Air-gap fallback: when api.anaconda.org is blocked but a conda channel
# mirror is reachable, the build matrix is fetched from current_repodata.json.
# The resolver chain is: CONDA_FORGE_BASE_URL env → pixi `mirrors` →
# pixi `default-channels` → repo.prefix.dev/conda-forge →
# conda.anaconda.org/conda-forge. JFrog auth headers (X-JFrog-Art-Api or
# Basic) are injected automatically when the relevant env vars are set.
CONDA_FORGE_BASE_URL=https://artifactory.corp/artifactory/conda-forge \
JFROG_API_KEY=$MY_KEY \
  pixi run -e cfe detail-conda-forge-atlas <name>
```

### Phase P — BigQuery PyPI downloads (opt-in, admin profile)

```bash
# One-time setup (per workstation)
# 1. Set GCP billing project in .env (gitignored)
echo 'PHASE_P_BQ_PROJECT=<your-gcp-project-id>' >> .env

# 2. ADC auth — opens browser for OAuth (linux + macOS only; the
#    `gcloud` env is separate from cfe because the SDK is ~91 MB)
pixi run -e gcloud gcloud auth application-default login \
    --project <your-gcp-project-id>

# 3. Enable the BigQuery API on the project (one-time, two options):
#    (a) browser: console.developers.google.com/apis/api/bigquery.googleapis.com/overview?project=<id>
#    (b) gcloud CLI (requires a *separate* second auth):
pixi run -e gcloud gcloud auth login
pixi run -e gcloud gcloud services enable bigquery.googleapis.com \
    --project <your-gcp-project-id>

# Run Phase P standalone — DEFAULT (ClickHouse free public mirror; $0).
# v8.16.0+ uses ClickHouse by default; no auth, no billing, ~30 s refresh.
PHASE_P_ENABLED=1 pixi run -e cfe \
    python .agents/scripts/conda-forge-expert/atlas_phase.py P

# Or as part of a channel-wide refresh:
PHASE_P_ENABLED=1 pixi run -e cfe bootstrap-data --profile admin

# Opt into BigQuery instead (when you need raw event data; costs money):
PHASE_P_SOURCE=bigquery PHASE_P_BQ_PROJECT=<gcp-project-id> \
PHASE_P_MAX_COST_USD=25 \
    pixi run -e cfe bootstrap-data --profile admin
```

**Cost (verified 2026-06-12 via live dry-run preflight):**
- 90-day first-pull: ~9.5 TB → ~$59 at $6.25/TB (fits $100 default cap)
- 30-day monthly refresh: ~3.5 TB → ~$22 (**EXCEEDS $10 default cap** —
  raise `PHASE_P_MAX_COST_USD=25` or use weekly/daily cadence)
- 7-day weekly refresh: ~860 GB → ~$5.37 (fits $10 default cap)
- 1-day daily refresh: ~140 GB → ~$0.88 (fits $10 cap easily)

Default cadence is monthly (`PHASE_P_TTL_DAYS=30`) but the empirical
cost exceeds the default $10 cap. Choose: (a) weekly cadence
(`PHASE_P_TTL_DAYS=7`) keeps you under the cap; (b) monthly cadence
requires `PHASE_P_MAX_COST_USD=25`. See
`reference/atlas-phase-engineering.md` § 13 for the full cost model and
re-running the dry-run preflight to refresh these numbers.

### Vulnerability scanning (vuln-db env)

```bash
# Build / refresh the AppThreat multi-source vulnerability DB (~5–10 min)
pixi run -e vuln-db vdb-refresh

# Run Phase G (vdb risk-summary) after a vdb refresh — the pixi task works for G:
pixi run -e vuln-db atlas-phase G
# Phase G' (per-version scoring) CANNOT go through the pixi task — pixi's task
# shell chokes on the apostrophe ("Expected closing single quote"). Activate the
# env via shell-hook and invoke the script directly (v8.68.0):
eval "$(pixi shell-hook -e vuln-db)" && \
  PHASE_GP_ENABLED=1 python .agents/scripts/conda-forge-expert/atlas_phase.py "G'"
# NOTE: single-phase atlas-phase runs write results to conda_forge_atlas.db but do NOT
# rewrite conda_forge_atlas_meta.json — the meta file keeps the last FULL build's
# phase entries (G/G' may still read "skipped" there; the DB is the truth).

# Refresh the lighter OSV CVE DB used by scan-vulnerabilities
pixi run -e cfe update-cve-db

# Scan a recipe's pinned deps using the local OSV DB
pixi run -e cfe scan-vulnerabilities recipes/<name>/recipe.yaml

# Scan a project tree (or --github URL) across pixi.lock, pixi.toml, Cargo.lock,
# requirements.txt, pyproject.toml, environment.yml, Containerfile.
# Add --os for OS-level CVEs, --brief for summary, --sbom {cyclonedx,spdx}.
pixi run -e vuln-db scan-project <path-or-dir>
pixi run -e vuln-db scan-project --github <owner>/<repo>

# Inventory a channel/mirror (conda repodata.json, PyPI Simple, npm, crates.io).
# JFrog auth via env vars; --diff for upstream comparison; --health for mirror signals.
pixi run -e vuln-db inventory-channel <url-or-file>
```

### Atlas intelligence (v7.0.0)

The conda_forge_atlas data layer (~16 schema versions, 15 phases, 12 MCP tools).
All read-side CLIs are **offline-safe**; Phase G's *fresh* vuln data
needs the `vuln-db` env (cached counts work everywhere).

```bash
# Build / rebuild the atlas
pixi run -e cfe build-conda-forge-atlas
PHASE_E_ENABLED=1 pixi run -e cfe build-conda-forge-atlas    # incl. cf-graph
PHASE_N_ENABLED=1 PHASE_N_MAINTAINER=rxm7706 \
    pixi run -e cfe build-conda-forge-atlas                    # + GitHub live data

# Phase F download source: auto | anaconda-api | s3-parquet (default auto;
# auto probes api.anaconda.org once and falls through to S3 on failure)
PHASE_F_SOURCE=s3-parquet pixi run -e cfe build-conda-forge-atlas
PHASE_F_S3_MONTHS=24 PHASE_F_SOURCE=s3-parquet \
    pixi run -e cfe build-conda-forge-atlas                    # trailing-24-months cap

# Per-package detail card (offline)
pixi run -e cfe detail-conda-forge-atlas <pkg>
pixi run -e vuln-db detail-conda-forge-atlas-vdb <pkg>                   # with live vdb scan

# Maintainer triage
pixi run -e cfe staleness-report --maintainer <handle>
pixi run -e cfe staleness-report --by-risk --has-vulns
pixi run -e cfe staleness-report --bot-stuck

# Feedstock health (Phase M cf-graph + Phase N GitHub live)
pixi run -e cfe feedstock-health --maintainer <handle> \
    --filter stuck   # or: bad / open-pr / ci-red / open-issues / open-prs-human / all

# Dependency graph queries (Phase J)
pixi run -e cfe whodepends <pkg>                     # forward
pixi run -e cfe whodepends <pkg> --reverse           # who depends on this

# Multi-source upstream-of-record comparison (Phase H/K/L)
pixi run -e cfe behind-upstream --maintainer <handle>

# CVE delta vs prior snapshot (Phase G snapshot history)
pixi run -e cfe cve-watcher --maintainer <handle> \
    --severity C --only-increases

# Per-version downloads + release cadence (Phase I)
pixi run -e cfe version-downloads <pkg>
pixi run -e cfe release-cadence --maintainer <handle>

# Lifecycle & alternatives
pixi run -e cfe adoption-stage --package <pkg>
pixi run -e cfe find-alternative <archived-pkg>

# Per-platform / per-Python / per-channel breakdowns (Phase F+ Wave 3, v8.19.0)
pixi run -e cfe platform-breakdown <pkg>                       # single-pkg
pixi run -e cfe platform-breakdown --top 50 --platform linux-aarch64
pixi run -e cfe platform-breakdown --feedstock-roundup --maintainer <handle>
pixi run -e cfe pyver-breakdown <pkg>                          # single-pkg
pixi run -e cfe pyver-breakdown --policy-check --maintainer <handle> \
    --threshold-pct 2.0                                                   # bump-safe finder
pixi run -e cfe channel-split <pkg>                            # single-pkg
pixi run -e cfe channel-split --defaults-share-min 10.0 --top 50
pixi run -e cfe channel-split --migration-checklist --maintainer <handle> \
    > migration-issue.md                                                  # paste into GitHub issue

# Unified scanner (also has inventory-channel and scan-project below)
pixi run -e vuln-db scan-project <path>                          # local manifest discovery
pixi run -e vuln-db scan-project --image python:3.12             # container (syft/trivy)
pixi run -e vuln-db scan-project --sbom-in <file>                # CycloneDX/SPDX/syft/trivy
pixi run -e vuln-db scan-project --conda-env <env-path>          # live conda env
pixi run -e vuln-db scan-project --venv <venv-path>              # live Python venv
pixi run -e vuln-db scan-project --helm-chart <chart-path>       # helm template
pixi run -e vuln-db scan-project --kustomize <overlay-path>      # kustomize build
pixi run -e vuln-db scan-project --argo-app <cr.yaml>            # Argo CD Application
pixi run -e vuln-db scan-project --flux-cr <cr.yaml>             # Flux HelmRelease/Kustomization
pixi run -e vuln-db scan-project --kubectl-all                   # live K8s cluster scan
pixi run -e vuln-db scan-project --oci-manifest <ref>            # registry probe (no SBOM)
pixi run -e vuln-db scan-project <path> --license-check \
    --target-license Apache-2.0                                  # license compatibility
pixi run -e vuln-db scan-project <path> --sbom cyclonedx \
    --enrich-vulns-from-atlas                                    # SBOM with offline vuln annotations

# cyclonedx-universe-inventory suite (Waves A–D, v8.71.0)
pixi run -e cfe export-purls -- --json                 # six purl+mapping artifacts (regen after every atlas rebuild)
pixi run -e cfe mapping-gap -- --json                  # conda↔pypi gap recovery (DRY-RUN; --write to apply)
pixi run -e cfe universe-sbom -- --mapped-only         # full-universe BOM (slices: --actionable/--conda/--pypi-only)
pixi run -e cfe inventory-match -- pixi.lock --json    # gap/version-lag buckets for MY inventory
pixi run -e cfe inventory-match -- reqs.txt \
    --policy policy.toml --weights crit.csv                      # CI gate: rc 2 on violations
pixi run -e cfe add-handoff -- --matches match.json    # ADD-bucket packaging worklist (bounded enrichment first)
pixi run -e cfe library-futures -- --package numpy     # 2027–2030 survival score for one package
pixi run -e cfe lts-registry-gap                       # propose lts-registry.yaml entries (read-only; git review decides)
pixi run -e cfe lts-registry-gap -- --json --limit 20  # machine summary, capped per tier
pixi run -e cfe recommend-2027 -- pixi.lock \
    --sbom-in bom.json --sbom-out scored.cdx.json                # THE window scorecard + annotated BOM
pixi run -e cfe cwe-seed-gap                           # propose cwe_categories_seed.json entries (offline; git review decides)
pixi run -e cfe spdx-schema-gap -- --json --drift      # propose spdx.schema.json enum adds + upstream staleness
pixi run -e cfe license-map-gap                        # propose _LICENSE_TO_SPDX entries for unmapped PyPI licenses (git review decides)
```

### Maintenance & sync

```bash
# Refresh the PyPI ↔ conda name mapping cache (also: update_mapping_cache MCP tool)
pixi run -e cfe update-mapping-cache

# Sync with upstream conda-forge/staged-recipes (rebases local commits)
pixi run -e pyforge-guild sync-upstream-conda-forge


# Submit a finished recipe to conda-forge (also: submit_pr MCP tool; use --dry-run first)
pixi run -e cfe submit-pr <recipe-name>

# Match a build error log against known failure patterns
pixi run -e cfe analyze-failure <path-to-error-log>

# Regenerate config/failure-catalog.yaml from SKILL.md's gotcha corpus (G1-G110);
# --check diffs the committed catalog against a fresh regen without writing
pixi run -e cfe generate-failure-catalog
pixi run -e cfe generate-failure-catalog -- --check
```

### Tests

```bash
# Offline / fast subset
pixi run -e cfe test

# CI-parity regression suite (spec-surface + CFE meta/unit gates)
pixi run -e cfe test-ci

# Full suite incl. live-network tests
pixi run -e cfe test-all

# Coverage report
pixi run -e cfe test-coverage

# Run test-recipes.py (random / targeted recipe smoke validation)
pixi run -e cfe test-recipes
```

### Enterprise routing (JFrog Artifactory, internal mirrors)

Routing is **runtime-driven** via `_http.py`; nothing enterprise-specific lives in the committed `pixi.toml`. Set whichever env vars apply before `pixi run`:

```bash
# JFrog auth — first match wins (API key beats user/pass)
export JFROG_API_KEY=...                 # → X-JFrog-Art-Api header
# or:
export JFROG_USERNAME=... JFROG_PASSWORD=...   # → Basic auth

# GitHub API auth (only attached to *.github.com hosts; never leaks elsewhere)
export GITHUB_TOKEN=...                  # or GH_TOKEN

# Mirror redirection
export CONDA_FORGE_BASE_URL=https://artifactory.example.com/artifactory/conda-forge
export ANACONDA_API_BASE=https://artifactory.example.com/artifactory/anaconda
export GITHUB_API_BASE=https://github.example.com/api/v3
export S3_PARQUET_BASE_URL=https://artifactory.example.com/artifactory/anaconda-package-data  # Phase F S3 parquet mirror

# System trust roots (override only if your CA bundle isn't at the default)
export REQUESTS_CA_BUNDLE=/etc/ssl/certs/ca-certificates.crt
export SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt

# Or use ~/.netrc for any host (Basic auth, picked up automatically)
# machine artifactory.example.com login alice password ...
```

See `docs/explanation/enterprise-deployment.md` for the full air-gapped setup.

### Pixi/uv install layer (separate from `_http.py`)

`pixi install -e vuln-db` resolves PyPI deps via uv **before** any conda-forge-expert script runs, so `_http.py`'s auth chain doesn't apply. If install fails on `files.pythonhosted.org` behind your firewall, add PyPI mirrors to the pixi config:

```toml
# ~/.pixi/config.toml
[mirrors]
"https://pypi.org/simple" = ["https://<jfrog-host>/artifactory/api/pypi/<repo>/simple"]
"https://files.pythonhosted.org/packages" = ["https://<jfrog-host>/artifactory/<files-remote>/packages"]
```

In the pixi config it is `[mirrors]` that redirects the install:
`pypi-config.index-url` does not reach an existing workspace, and `UV_INDEX_URL`,
`UV_NATIVE_TLS` and `UV_KEYRING_PROVIDER` do nothing. For a corporate CA set
`tls-root-certs = "system"` or `SSL_CERT_FILE`. For auth use
`pixi auth login --token <token> https://<jfrog-host>` or `~/.netrc`, keyed by the
mirror's host: `pypi-config.keyring-provider = "subprocess"` does not reach a mirror
(the request arrives with no `Authorization` header).

```bash
# Start from the example. Never copy over the project's .pixi/config.toml:
# that file is tracked. Pixi and the CFE scripts (_http.read_pixi_config)
# both merge system -> user -> project, and both honour PIXI_CONFIG_FILE,
# PIXI_NO_CONFIG, PIXI_HOME and XDG_CONFIG_HOME. rattler-build reads none of
# it: a recipe build takes a mirror from ~/.config/rattler/config.toml.
mkdir -p ~/.pixi
cp docs/reference/pixi-config-jfrog.example.toml ~/.pixi/config.toml
$EDITOR ~/.pixi/config.toml    # set JFrog URLs + tls-root-certs, add the two PyPI mirrors; auth: pixi auth login or ~/.netrc
pixi config list mirrors       # check what pixi read
pixi install -e vuln-db
```

Diagnose with `pixi install -e vuln-db -vvv`. See `docs/explanation/enterprise-deployment.md` § 4 for the full schema, auth methods, and JFrog admin alternative.
