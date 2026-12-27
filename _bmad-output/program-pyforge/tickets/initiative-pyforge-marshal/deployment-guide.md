---
doc_type: deployment-guide
project_name: local-recipes
date: 2026-09-05
source_pin: 'conda-forge-expert v8.108.0'
---

# Deployment Guide

> **Re-grounded 2026-07-25** (source_pin → v8.79.1). **Headline corrections:** the repo has **20 pixi environments / 17 features**, not 9 (9 factory + 11 `no-default-feature` product envs — see `development-guide.md` § Environments); every `docs/…` path in this guide was wrong and now points at `docs/reference/…`; and the guide previously never said **what actually deploys**. It does now: exactly one thing — the **Guildhall** dashboard to GitHub Pages at `https://rxm7706.github.io/local-recipes/`. New in this pass: § *CI / CD Considerations* now enumerates all **12 active workflows** (+1 disabled), documents the **two always-on staged-recipes-linter gates** (`maintenance` label for anything outside `recipes/`; the **ungated** `environment.yaml`↔`pixi.toml` sync check), and records that `create_feedstocks.yml` is hard-gated to `conda-forge/staged-recipes` and is therefore a **permanent no-op on this fork** — **no package or feedstock is published from this repo by CI**. Re-verified **unchanged and still accurate**: the `_http.py` SSL + auth chain, the `<HOST>_BASE_URL` mirror-routing convention, the mirror-infrastructure checklist, the `vuln-db` / `files.pythonhosted.org` failure mode, and — prominently — **the JFROG_API_KEY cross-host leak, which is still unfixed**. Live facts: `pixi run --frozen -e local-recipes bmad-groundtruth` (schema **v29**, **46 MCP tools**, **22 executable atlas phases** — 23 cataloged, **G106**, **20 pixi envs**).
>
> **Amended 2026-07-26** (PR #127, full workflow audit): the workflow count above is superseded — **8 active, none disabled**. Five inherited files were deleted after the audit found upstream had already deleted all five, two of them (`correct_directory`, `do_not_edit_example`) back in 2024 when they were folded into `scripts/linter.py`, leaving us carrying dead duplicates for ~2 years. The claim that no package or feedstock is published by CI is now *stronger*, not weaker: there is no feedstock-creation workflow at all. Also fixed here: `linter_issue_comment.yml` had failed **139/139 runs since 2026-06-24** because `scripts/linter_issue_comment.py` hardcoded `{owner}/staged-recipes`, which on this fork resolves to a *different real repo*. Full inventory, provenance and per-workflow "when to use": **`docs/reference/github-workflows.md`**.

> **Re-grounded 2026-09-05** (`source_pin` v8.81.0 → **conda-forge-expert v8.86.1**; hand pass per SYNC-RUNBOOK row 84 after the `bmad-drift` `pin-behind` warn). No structural change to this document's subject in the window — the deltas are CFE-internal retro findings and hardening. CFE releases in the window: v8.82.0–v8.82.3 (`scripts/_paths.py` shared data-dir/repo-root helper; `_http.py` JFrog credential host-gate + public-host floor + credential-kind gating; G108), v8.83.0 (G109/G110; SelfExplainML publish flow in the cheatsheet), v8.84.0 (`github_updater.py --head` HEAD-advance), v8.84.1 (`bmad_suite_metapackage.py` marker-splice fix + test), v8.85.0 (3.11 floor; 438 recipes lost a redundant `context.python_min`, 47 unparseable recipes repaired; `tests/meta/test_dashboard_renders.py` retired), v8.85.1 (G82 / CI-provider table correction), v8.85.2 (`_paths.get_repo_root` marker walk; both compiled slices back in equivalence), v8.86.0 (G111–G113; HEAD mode increments `build.number`; `config/failure-catalog.yaml` regenerated), v8.86.1 (`tests/meta/test_recipe_maintainers_nonempty.py`; the G26 marker-split extension re-landed from orphaned commit `74bc80fe61`). live `bmad-groundtruth` 2026-09-05: schema **v29**, MCP tools **46**, atlas phases **22 executable / 23 cataloged** — all three unchanged since the 2026-07-29 pass; gotchas now **G1–G113** (v8.82.0 G108 `sys.executable` for internal subprocess calls; v8.83.0 G109 upstream can renumber past a dev snapshot, G110 npm bin maps are release-mutable; v8.86.0 G111 `noarch_platforms` is required for selector-carrying noarch recipes, G112 npm-from-commit-archive build with a clean prod reinstall, G113 same-version content changes bump `build.number`); pixi **28 envs / 31 features / 236 tasks (146 in `local-recipes`)** counted from `pixi.toml` (`[environments]` keys / distinct `[feature.<x>…]` names / `[feature.<x>.tasks.<t>]` headers); SKILL.md **4,287 lines**; **71 `.py` files under `scripts/`** (including the `_`-prefixed shared helpers) and **63 entries in `.agents/scripts/conda-forge-expert/`**; conda-forge's Python floor is **3.11** since 2026-09-02 (v8.85.0 — the generator now reads it from the installed pinning). Body figures below that predate this pass (18 / 20 / 26 envs, 17 features, 152 / 106 tasks, G1–G107 / G1–G110, 3,887 lines, 66 canonical scripts) are historical — read them against the live numbers here.

> **Re-grounded 2026-10-04** (`source_pin` → **conda-forge-expert v8.91.5**; hand pass per [SYNC-RUNBOOK.md](SYNC-RUNBOOK.md) Step 2, after the `bmad-drift` `surface-changed` warns pixi_envs 30 → 35, gotcha_max 117 → 120 and skill_version 8.90.5 → 8.91.5 against the 2026-09-12 baseline). One structural change in the window: the default pixi env is now `pyforge-guild` (`pixi.toml`'s `# default-env: pyforge-guild` line, with `default` as its alias), not `local-recipes`. Live factory row (2026-10-04, `python -m pyforge.doctor.sources bmad-drift --groundtruth`): schema **v29** · MCP tools **46** · atlas phases **22** · gotchas **G1–G120** · CFE **v8.91.5**; schema, MCP tools and atlas phases are unchanged. Gotchas added since G113: G114 (a noarch recipe's local build proves only the native leg), G115 (staged-recipes discards the `__win` variant of a noarch recipe), G116 (a noarch recipe with a `build.bat` but no `__unix`/`__win` split ships only the build platform's entry point), G117 (`pixi upgrade --pinning-strategy latest-up` deletes deliberate upper bounds), G118 (one name, a different artifact on another channel), G119 (`pixi lock` keeps a locked record past a new `channel =` pin) and G120 (a Maven source build is not the published jar). pixi **36 environments** across **36 features**: the `[environments]` keys plus the `[environments.python-agent-platform]` table (the drift check counted only the former, and read 35, until doctor Story 6.12). The five added since the baseline are `pyforge-guild` and its alias `default` (the Guild runtime env), `pyforge-foundry-full` and `pyforge-foundry-full-stack` (the laptop SBOM install and its local platform stack, fnd:CUTOVR-CAP-12), and `site`. Body figures below that predate this pass (15 / 18 / 20 / 26 / 28 envs, a `local-recipes` default env, G1–G107 / G1–G110 / G1–G113, 3,887 lines) are historical; read them against the live numbers here. Release notes for the window: `.claude/skills/conda-forge-expert/CHANGELOG.md`.

> **Re-grounded 2026-12-06** (`source_pin` → **conda-forge-expert v8.108.0**; hand pass per [SYNC-RUNBOOK.md](SYNC-RUNBOOK.md) Step 2, marshal Story 25.8, after the `bmad-drift` `surface-changed` warns skill_version 8.91.8 → 8.108.0 and gotcha_max 120 → 131 against the 2026-10-04 baseline). CI's recipe lane moved with the factory: `cfe-regression-net` runs in `cfe` (v8.107.0, steward Epic 159) and under xdist (v8.107.2). One configuration instruction is corrected. `.pixi/config.toml` is a tracked file that carries `run-post-link-scripts = "insecure"`, and was before the baseline; this guide told a reader to put per-user settings in it. In the window the template's header moved to `~/.pixi/config.toml` (2026-11-17, doctor Stories 59.2 and 59.3), and v8.105.2 moved the skill's own guidance there and made `_http.read_pixi_config` merge the system, user and project layers as pixi does. § Configuration Surfaces item 1 and three later instructions below are corrected in place. Live factory row (2026-12-06, `python -m pyforge.doctor.sources bmad-drift --groundtruth`): schema **v29** · MCP tools **46** · atlas phases **22** · gotchas **G1–G131** · CFE **v8.108.0** · **36** environments across **44** features; schema, MCP tools, atlas phases and the environment count are unchanged. Gotchas added since G120: G121 (conda-recipe-manager's v0→v1 conversion leaks a `SentinelType` repr as a mapping key and exits 100), G122 (two dependencies pin disjoint versions of a shared package while upstream's fix is unreleased), G123 (a redirected GitHub repo serves another repo's archive, and a full-snapshot writer never replaces its table with nothing), G124 (a run table is a claim; the recipe's own `cfe-local-build-*` record is the fact), G125 (a `setup.py` that adds the host's `/usr/include`), G126 (a stale mirror's unpinned run deps rot on their own), G127 (a `python` range capped below 3.11 is an empty spec at the 3.11 floor), G128 (keep a Windows-only recipe off a Linux `--rebuild` manifest), G129 (a build inside this repo lets `git describe` see this repo's tags), G130 (the identity snapshot lost patches and dependencies, and a green record does not prove a recipe whole) and G131 (a repackaged prebuilt binary: the copy shell by build host, the measured glibc floor, a private channel locked through a mirror). The environment roster changed inside the same count: `cfe` joined and the `conda-smithy` environment left. Since v8.107.0 (steward Epic 159) recipe work runs in `cfe`, which the CHANGELOG measures at about 2 GB, and no longer in the 9.3 GB `local-recipes` environment: the form is `pixi run -e cfe <task>` (111 tasks), `local-recipes` exposes no task, the recipe lint reaches conda-smithy through `pixi exec` at one pin, and the conda-forge pinning file is read from the running prefix. `pyforge-guild` (116 tasks) carries the detectors and this project's drift check; `default` composes the same features without `openfeature-file-eval`, so since 2026-10-09 it is not an exact alias. Eight features joined since the baseline: `cfe`, `cfe-tasks`, `host-tools`, `interpreter`, `node`, `openfeature-file-eval`, `playwright-full-chromium` and `spec-kit`. Thirty-one of the 36 environments share the `estate` solve group and two share `platform`; `grayskull`, `local-recipes` and `dbgpt-sidecar` solve alone, and at the baseline no environment declared a solve group (steward Stories 159.2 to 159.6). Body figures and commands below that predate this pass (the `conda-smithy` environment, `local-recipes` as the default or the recipe environment, 20 / 26 / 28 envs, 17 or 36 features, G1–G107 / G1–G110 / G1–G113 / G1–G120, 66 canonical scripts, 60 wrappers, SKILL.md at 3,887 or 4,516 lines) are historical; read them against the live numbers here. In this document's body these statements also predate the window's changes and stay as written: per-user pixi settings placed in the project file `.pixi/config.toml` (that file is tracked; the per-user file is `~/.pixi/config.toml`); `staged-recipes-linter.yml` and `scripts/linter.py` described as a gate on every PR (the workflow was deleted 2026-10-14, steward Story 99.7); `dashboard.yml` described as the deploy workflow (deleted 2026-10-14, steward Story 102.1; `.github/workflows/pages.yml` builds `docs-site/` and is the one Pages deploy); the `bmad-preflight` task described as broken (since 2026-11-18 it runs `pyforge steward session check`, steward Story 126.3); the atlas dashboard, WASM and publish tasks (`dashboard-dryrun`, `dashboard-serve`, `vizro-ai-dryrun`, `wasm-build`, `wasm-smoke`, `publish`, `publish-range`, `test-packaging`) named without an environment (they live in the `pyforge-atlas` feature, which the `pyforge-atlas`, `pyforge-container`, `pyforge-foundry-full` and `pyforge-foundry-full-stack` environments compose, and not in `cfe` or `pyforge-guild`: seven since 2026-11-25, steward Story 136.8, and `test-packaging` since 2026-12-03, steward Story 159.4). These documents were last pinned at v8.91.5, so the window read is v8.91.6 through v8.108.0 of `.claude/skills/conda-forge-expert/CHANGELOG.md`.


How to deploy and operate `local-recipes` in enterprise, air-gapped, and JFrog Artifactory environments. This guide consolidates `docs/explanation/enterprise-deployment.md` with the deployment-relevant rules from `project-context.md` and the integration architecture's auth chain.

For interactive dev setup, see `development-guide.md`. For end-to-end source provenance, see `docs/explanation/enterprise-deployment.md` (this guide is the planning view; that file is the operational reference).

---

## What actually deploys

See [`docs/explanation/enterprise-deployment.md`](../../../../docs/explanation/enterprise-deployment.md)
§ *What actually deploys* for the current picture (the Guildhall dashboard via GitHub Pages, the
platform Helm chart via manual `helm install` / `workflow_dispatch`, and what does *not* deploy).

---

## Deployment Modes

See [`docs/how-to/air-gapped-mirror-setup.md`](../../../../docs/how-to/air-gapped-mirror-setup.md)
for the raw-mirror and JFrog-proxied procedural paths (setup + per-session checklists), and
[`docs/explanation/enterprise-deployment.md`](../../../../docs/explanation/enterprise-deployment.md)
for the architecture rationale behind each mode and the mirror-provisioning checklist. The
factory-env-vs-product-env provisioning cost breakdown (which envs a mirror must fully cover, the
`build`-env CI-export note, the `bmad-ui` / `build_artifacts` lock-poisoning gotcha) still lives in
`development-guide.md` § Environments, in this same folder.

---

## Configuration Surfaces

Three places that need configuration for non-open-internet deployments:

### 1. `~/.pixi/config.toml` (per-user)

*(Corrected 2026-12-06: this section named the project file `.pixi/config.toml` and called it gitignored. That file is tracked and carries `run-post-link-scripts = "insecure"`, which the estate needs; never copy a template over it. Pixi merges the system, user and project layers, so a user file adds to it.)*

The primary configuration file for pixi-level network routing. Example for JFrog:

```toml
# ~/.pixi/config.toml (per-user)
default-channels = [
  "https://artifactory.company.com/artifactory/api/conda/conda-forge-virtual"
]

[mirrors]
"https://conda.anaconda.org/conda-forge" = [
  "https://artifactory.company.com/artifactory/api/conda/conda-forge-virtual"
]

[pypi-config]
index-url = "https://artifactory.company.com/artifactory/api/pypi/pypi-virtual/simple"

# Disable sharded repodata (most JFrog conda remote repos don't proxy it correctly):
[repodata-config]
disable-sharded = true

# Use OS-native trust store for corporate CAs:
tls-root-certs = "native"
```

A sample template lives at **`docs/reference/pixi-config-jfrog.example.toml`** (the path moved — an earlier revision of this guide cited `docs/pixi-config-jfrog.example.toml`, which does not exist). Copy it to `~/.pixi/config.toml` and edit hosts.

A skill-level enterprise template also exists at
`.claude/skills/conda-forge-expert/config/enterprise-config.yaml.template`. The shipped
`.claude/skills/conda-forge-expert/config/skill-config.yaml` has
`features.enable_enterprise: false` and `features.enable_airgapped: false` — enterprise behaviour is
**runtime-driven by env vars**, never by committed config.

### 2. Environment variables (per-shell)

#### 2a. Authentication

All of it lives in one file: **`.claude/skills/conda-forge-expert/scripts/_http.py`** (1,024 LOC).

**SSL trust chain**, applied once per process by `inject_ssl_truststore()`:
`REQUESTS_CA_BUNDLE` / `SSL_CERT_FILE` → `truststore.inject_into_ssl()` (system OS anchors) →
certifi default.

**Auth chain**, resolved per request by `auth_headers_for(url)` — first match wins:

| # | Condition | Header emitted |
|---|---|---|
| 1 | `JFROG_API_KEY` set | `X-JFrog-Art-Api` — **★ unconditional, every host. See the leak section below.** |
| 2 | `JFROG_USERNAME` + `JFROG_PASSWORD` | `Authorization: Basic` |
| 3 | host is `github.com` / `api.github.com` and `GITHUB_TOKEN` or `GH_TOKEN` set | `Authorization: Bearer` |
| 3b | same host, no token, but a `~/.netrc` (or `$NETRC`) entry exists | `Authorization: Basic` |
| 4 | any other host with a `~/.netrc` entry | `Authorization: Basic` (covers Artifactory, Nexus, GitLab, …) |
| 5 | otherwise | unauthenticated |

`make_request()` and the `requests` path both delegate to `auth_headers_for`, so the semantics are
identical across the two HTTP paths.

| Variable | Used by | Purpose |
|---|---|---|
| `JFROG_API_KEY` | `_http.py` | `X-JFrog-Art-Api` header for JFrog. **★ Leaks cross-host — see below.** |
| `JFROG_USERNAME` + `JFROG_PASSWORD` | `_http.py` | Basic-auth alternative to `JFROG_API_KEY`. |
| `GITHUB_TOKEN` / `GH_TOKEN` | `_http.py`, gh CLI | GitHub authentication (Phase K + N + submit_pr). |
| `NETRC` | `_http.py` | Non-default `.netrc` path. |
| `REQUESTS_CA_BUNDLE` / `SSL_CERT_FILE` | `_http.py` | Explicit enterprise CA bundle. |

#### 2b. Upstream-host redirects (enterprise routing)

Every external host the atlas talks to is redirectable via a `<HOST>_BASE_URL` env var. Public defaults apply when unset; trailing slashes are stripped automatically. v7.8.0 + v7.8.1 added 15 new resolvers, completing air-gap parity across all upstreams the skill consults.

**Shape of the surface (verified 2026-07-25):** `_http.py` defines **18 explicit resolvers**, plus a
**generic per-channel derivation** — `f"{channel.upper().replace('-','_')}_BASE_URL"` — which yields
`BIOCONDA_BASE_URL`, `PYTORCH_BASE_URL`, and `ROBOSTACK_STAGING_BASE_URL` for the named alternate
channels, for **21** mirror-routing variables in total. Two more live outside `_http.py`:
`ANACONDA_API_BASE_URL` (in `conda_forge_atlas.py`) and the `OSV_*` pair (in `cve_manager.py` /
`vulnerability_scanner.py`). All are listed below.

| Variable | Default host | Used by |
|---|---|---|
| `CONDA_FORGE_BASE_URL` | `https://conda.anaconda.org/conda-forge` | Phase B current_repodata.json |
| `PYPI_BASE_URL` | `https://pypi.org/simple` | Phase D, mapping refresh, recipe-generator |
| `PYPI_JSON_BASE_URL` | `https://pypi.org` | recipe-generator PyPI JSON metadata |
| `S3_PARQUET_BASE_URL` | `https://anaconda-package-data.s3.amazonaws.com` | Phase F S3 path |
| `ANACONDA_API_BASE_URL` (legacy alias `ANACONDA_API_BASE`) | `https://api.anaconda.org` | Phase F API path; `detail_conda_forge_atlas`. **Read in `conda_forge_atlas.py`, not `_http.py`** |
| `GITHUB_BASE_URL` | `https://github.com` | Archive / tarball URLs (cf-graph download, etc.) |
| `GITHUB_RAW_BASE_URL` | `https://raw.githubusercontent.com` | Raw-content URLs |
| `GITHUB_API_BASE_URL` | `https://api.github.com` | Phase K REST + GraphQL. **One var covers GHES** — set to `https://<ghes>/api`. |
| `GITLAB_API_BASE_URL` | `https://gitlab.com/api/v4` | Phase K REST (self-hosted GitLab CE/EE). |
| `CODEBERG_API_BASE_URL` | `https://codeberg.org/api/v1` | Phase K REST (Forgejo, self-hosted Gitea). |
| `NPM_BASE_URL` (also honors npm CLI's `npm_config_registry`) | `https://registry.npmjs.org` | Phase L npm; `npm_updater`; `recipe-generator npm`. |
| `CRAN_BASE_URL` | `https://crandb.r-pkg.org` | Phase L CRAN. |
| `CPAN_BASE_URL` | `https://fastapi.metacpan.org` | Phase L CPAN. |
| `LUAROCKS_BASE_URL` | `https://luarocks.org` | Phase L LuaRocks. |
| `CRATES_BASE_URL` | `https://crates.io` | Phase L crates.io. |
| `RUBYGEMS_BASE_URL` | `https://rubygems.org` | Phase L RubyGems. |
| `MAVEN_BASE_URL` | `https://search.maven.org` | Phase L Maven Central. |
| `NUGET_BASE_URL` | `https://api.nuget.org` | Phase L NuGet. |
| `ENDOFLIFE_BASE_URL` | `https://endoflife.date` | LTS / end-of-life signals (`lts-registry-gap`, `library-futures`, `recommend-2027`). |
| `BIOCONDA_BASE_URL`, `PYTORCH_BASE_URL`, `ROBOSTACK_STAGING_BASE_URL` | the respective `conda.anaconda.org/<channel>` | **Derived generically**, not hard-coded: the channel-resolver builds `<CHANNEL>_BASE_URL` by uppercasing the channel name and replacing `-` with `_`. Any alternate channel gets a var by the same rule. |
| `OSV_API_BASE_URL` | `https://api.osv.dev` | `vulnerability_scanner` (OSV querybatch API). **Read in `vulnerability_scanner.py`, not `_http.py`** |
| `OSV_VULNS_BUCKET_URL` | `https://osv-vulnerabilities.storage.googleapis.com` | `cve_manager` (OSV `<eco>/all.zip` bulk feed). **Read in `cve_manager.py`, not `_http.py`** |
| `PHASE_P_CH_BASE_URL` | (unset) | Phase P ClickHouse endpoint. |

#### 2c. Phase tunables (operational)

| Variable | Default | Purpose |
|---|---|---|
| `PHASE_F_SOURCE` | `auto` | `auto` / `anaconda-api` / `s3-parquet`. Large orgs should use `s3-parquet` to skip api.anaconda.org entirely. |
| `PHASE_F_CONCURRENCY` | **3** (was 8 pre-v7.8.0) | api.anaconda.org per-IP secondary rate limit reliably tripped at 8 workers. |
| `PHASE_H_SOURCE` | `pypi-json` | `pypi-json` / `cf-graph`. `cf-graph` is the safer choice for cold-start backfills. |
| `PHASE_H_CONCURRENCY` | **3** (was 8 pre-v7.8.1) | pypi.org has a documented ~30 req/s per-IP ceiling. |
| `PHASE_F_S3_MONTHS` | unlimited | Trailing-N-months cap for the S3 parquet path. |
| `PHASE_GP_ENABLED` | unset | `1` to enable per-version vulnerability scoring. |
| `PHASE_K_GRAPHQL_DISABLED` | unset | `1` to fall back to REST fanout for GitHub (debug/recovery only). |
| `PHASE_K_GRAPHQL_BATCH_SIZE` | `100` | Repos per GraphQL POST. Stay under ~150 to respect GitHub's node-complexity ceiling. |
| `PHASE_L_CONCURRENCY` | per-host defaults | Legacy uniform cap. Overridden per-source via `PHASE_L_CONCURRENCY_<SOURCE>`. |
| `PHASE_L_CONCURRENCY_<SOURCE>` | npm=4, nuget=4, cran=cpan=luarocks=maven=2, crates=1, rubygems=1 | Per-registry concurrency override. Defaults reflect documented per-host rate limits. |
| `ATLAS_CFGRAPH_TTL_DAYS` | `1.0` | Days the cached cf-graph tarball stays fresh. Weekly-cron users should set to `7` to skip the ~150 MB re-download. Shared across Phases E + J + M. |
| `VDB_HOME` | (auto-set by `vuln-db` env) | AppThreat vdb location. |
| `BOOTSTRAP_<STEP>_TIMEOUT` | sized for cold `--fresh` | Per-step timeout in seconds. |
| `GEMINI_API_KEY` | unset | If the Gemini bridge is used. |

**Setting `*_BASE_URL` env vars**: typical pattern is a per-user `~/.bashrc` / `~/.zshrc` block, OR a per-directory `.envrc` file with `direnv`, OR exported in the pixi env's activation script via `[feature.<env>.activation.env]`.

> **Engineering rule book**: phase-engineering patterns (per-host rate limits, GraphQL batching, Retry-After + jitter, per-registry concurrency, atomic writes, incremental commits + idempotent SQL, streaming tarfiles, page-level checkpoints, `<HOST>_BASE_URL` routing convention) are documented in `.claude/skills/conda-forge-expert/reference/atlas-phase-engineering.md`. Consult before authoring or refactoring a phase.

### 3. Internal mirror infrastructure (JFrog admin domain)

For full air-gap, you need:

- **conda-forge mirror**: JFrog "Conda Remote Repository" pointing at `https://conda.anaconda.org/conda-forge` — proxies channel data
- **PyPI mirror**: JFrog "PyPI Remote Repository" pointing at `https://pypi.org/simple/` — proxies PyPI Simple API
- **`files.pythonhosted.org` mirror** (uncommon but required for many sdist URLs): JFrog "PyPI Remote Repository" pointing at `https://files.pythonhosted.org/` — see `docs/explanation/enterprise-deployment.md` § 3 for why
- **anaconda.org API mirror** (optional, for Phase F API path): JFrog "Generic Remote Repository" pointing at `https://api.anaconda.org/`
- **S3 parquet mirror** (recommended, for Phase F S3 path): JFrog generic repository or internal S3-compatible store seeded from `s3://anaconda-package-data/`
- **GitHub API mirror** (optional, for self-hosted GHES): point `GITHUB_API_BASE_URL` at `https://<ghes>/api`. Covers both REST (Phase K REST tail) and GraphQL (Phase K batched + Phase N + Phase E5).
- **GitLab API mirror** (optional, for self-hosted GitLab): point `GITLAB_API_BASE_URL` at `https://<your-gitlab>/api/v4`. Layout is identical across CE/EE.
- **Codeberg/Gitea API mirror** (optional, for self-hosted Gitea or Forgejo): point `CODEBERG_API_BASE_URL` at `https://<your-gitea>/api/v1`.
- **Phase L registry mirrors** (optional, one per registry your recipes touch): JFrog Remote Repository for each of npm / CRAN / CPAN / LuaRocks / crates / RubyGems / Maven Central / NuGet. Each has its own `<HOST>_BASE_URL` env var. Most enterprise atlases need at most 2-3 of these.
- **OSV API mirror** (optional, for vulnerability scanning): point `OSV_API_BASE_URL` at an internal mirror of `https://api.osv.dev`.
- **OSV bulk-feed mirror** (recommended, for CVE database refresh): point `OSV_VULNS_BUCKET_URL` at a mirror of `https://osv-vulnerabilities.storage.googleapis.com`. The PyPI `all.zip` is ~4 GB; `cve_manager` now streams + resumes (v7.8.1), so a dropped connection at 95% no longer restarts from 0.
- **CVE feed mirror** (NVD, GHSA, OSV): internal copy refreshed by your security team
- **AppThreat vdb mirror**: internal copy of the vdb tarball

The skill's `_http.py` will auto-route to each via the corresponding `*_BASE_URL` env var. No code changes required.

See `docs/explanation/enterprise-deployment.md` § 1-5 for JFrog REST API examples and full setup.

---

## The JFROG_API_KEY Cross-Host Leak (Critical Constraint)

> ★ **When `JFROG_API_KEY` is set in the environment, `_http.py` attaches the `X-JFrog-Art-Api` header to EVERY outbound HTTP request, regardless of destination host.**

**Status 2026-07-25: STILL UNRESOLVED.** Re-verified against
`.claude/skills/conda-forge-expert/scripts/_http.py` — `auth_headers_for()` step 1 is an
unconditional `if os.environ.get("JFROG_API_KEY"):` that runs before any host inspection. The
file's own docstring names it: *"The unconditional JFROG_API_KEY injection in step 1 above is the
documented cross-resolver leak."*

This is the single most important security constraint in the deployment layer. It affects all four parts because all four route their HTTP through `_http.py` (Part 1's `scripts/_http.py`).

### Partial mitigation that now exists in code

`auth_headers_for(url, skip_auth=...)` and `make_request(url, skip_auth=...)` take a **`skip_auth=True`
opt-out** that returns an empty header dict without consulting any env var or netrc entry. It is
used at **8 callsites** today, for known-public endpoints (e.g. dev.azure.com's public conda-forge
feedstock-builds project).

This is a **per-callsite** escape hatch, not a fix: it is opt-in, it must be remembered at every new
callsite, and it defaults to the leaking behaviour. Treat the shell-level patterns below as the real
control.

**Contrast — the leak is fixed in the Kedro reimplementation, and not ported back.** pyforge-atlas's
`conf/base/catalog.yml` states it plainly: *"the legacy `_http.py` JFrog leak is FIXED, not ported:
no global credential injection exists; a JFrog key may only ever be attached to a dataset whose
endpoint-base resolves to an Artifactory host."* Per-dataset credentials, declared in the catalog,
no global injection. That is the shape the `_http.py` fix should take when someone does it.

### What leaks

A `JFROG_API_KEY` exported in a shell that runs:
- `submit_pr` / `prepare_pr` → leaks to `github.com` (PR submission)
- `generate_recipe_from_pypi` → leaks to `pypi.org` (recipe scaffolding)
- `update_recipe_from_github` → leaks to `api.github.com`
- `update_cve_database` → leaks to `nvd.nist.gov`, `osv.dev`, etc.
- `update_mapping_cache` → leaks to `pypi.org`
- `atlas-phase F` in `s3-parquet` or `auto` mode → leaks to AWS S3
- `atlas-phase K` → leaks to `api.github.com`
- `atlas-phase H` in `cf-graph` mode → leaks to `github.com`

### Mitigation patterns

**Pattern A — per-command subshell scoping** (recommended for one-offs):

```bash
( unset JFROG_API_KEY; pixi run -e local-recipes submit-pr <recipe> )
( unset JFROG_API_KEY; pixi run -e local-recipes generate-recipe -- <pkg> )
```

The parentheses spawn a subshell; the unset only affects that subshell; the rest of the parent shell keeps `JFROG_API_KEY` set for JFrog-only work.

**Pattern B — per-shell discipline**:

Maintain two separate terminal panes / tmux windows / sessions:
- **"JFrog-only" pane**: `JFROG_API_KEY` exported here. Only runs commands that hit JFrog mirrors (atlas refresh, `update-cve-db` if mirrored, recipe generation if PyPI fully proxied).
- **"External" pane**: `JFROG_API_KEY` unset. Runs commands that hit github.com (PR submission, autotick).

**Pattern C — direnv `.envrc` scoping**:

Use `direnv` to scope env vars to specific directories:

```bash
# In the .envrc of ~/projects/jfrog-work/:
export JFROG_API_KEY="<key>"
export CONDA_FORGE_BASE_URL="https://artifactory.company.com/..."

# In the .envrc of ~/projects/local-recipes/:
# (no JFROG_API_KEY here — scope is repo-wide for external operations)
```

`direnv` loads `.envrc` automatically when you `cd` into the directory.

**Pattern D — activation hook in `[feature.<env>.activation.env]`**:

```toml
# pixi.toml — risky if applied to the default env
[feature.atlas-jfrog.activation.env]
JFROG_API_KEY = "${JFROG_API_KEY}"  # pass-through from launching shell
CONDA_FORGE_BASE_URL = "https://artifactory.company.com/..."
```

Only export the key in envs that explicitly need it. Don't add it to `feature.local-recipes.activation.env` (the default env) — that would re-introduce the leak on every command.

### What does NOT work

- **Trying to teach `_http.py` to be host-aware**: this is the right long-term fix (deferred work; tracked in auto-memory `project_http_jfrog_unconditional_injection.md`). It requires explicit host allow-lists keyed against `JFROG_API_KEY` exposure. Not currently implemented — `skip_auth=True` is the interim per-callsite opt-out, not the allow-list.
- **Setting `*_BASE_URL` to redirect everything to JFrog**: covers PyPI / conda-forge / anaconda.org, but NOT github.com (no `GITHUB_BASE_URL` is meaningful for the actual `submit_pr` PR-open call — it ALWAYS hits `api.github.com`). The leak still happens.
- **Relying on JFrog logs to detect the leak**: the header is silently rejected by non-JFrog hosts. Detection requires audit at the source (`_http.py` `make_request` callsite).

### Documentation locations

- `docs/explanation/enterprise-deployment.md` § 2 → "Cross-host credential leak" — operational reference with the subshell pattern + enumerated commands
- `_bmad-output/projects/local-recipes/project-context.md` § Air-Gapped/Enterprise — Critical Constraint with the unset-before-external-commands rule
- This doc § "Mitigation patterns" above
- Auto-memory `project_http_jfrog_unconditional_injection.md` — durable reminder

---

## Deployment Checklist

See [`docs/how-to/air-gapped-mirror-setup.md`](../../../../docs/how-to/air-gapped-mirror-setup.md)
§ *JFrog-proxied deployment checklist* for the setup + per-session checklist (JFrog repos, CA
trust, `.pixi/config.toml`, `*_BASE_URL` env vars, CVE/atlas bootstrap, `bmad-preflight` caveat,
`JFROG_API_KEY` scoping, cron subshells). Per-PR duties (the `maintenance` label,
`environment.yaml` sync) are the same always-on repo rules documented in `CLAUDE.md` § PR CI
gates — not air-gap-specific, so not restated here. The periodic-maintenance cadence this
checklist used to carry (weekly `atlas-phase F/G/H/K` + `update-cve-db`, monthly
`bootstrap-data --resume`, quarterly CHANGELOG/drift-pin review) is general factory upkeep, not
air-gap-specific either, and has no single canonical home today — it is not preserved by this
fold; `SYNC-RUNBOOK.md` covers only BMAD-artifact drift-check cadence, a narrower duty.

---

## Special: `vuln-db` Env in JFrog-Proxied Environments

The `vuln-db` env pulls `appthreat-vulnerability-db` from PyPI. On corporate networks, `pixi install -e vuln-db` can fail even when `pypi.org` itself is reachable through JFrog. Root cause: PyPI's Simple API returns wheel/sdist URLs at `files.pythonhosted.org/packages/<aa>/<bb>/<hash>/...`, and a standard JFrog "PyPI Remote Repository" proxies `pypi.org` but **not** `files.pythonhosted.org`.

### Fix

Configure `~/.pixi/config.toml` (corrected 2026-12-06) with `pypi-config.index-url` pointing at JFrog's PyPI Simple endpoint (which rewrites the URLs to flow through JFrog):

```toml
[pypi-config]
index-url = "https://USER:TOKEN@artifactory.company.com/artifactory/api/pypi/pypi-remote/simple"
# OR omit auth from URL and use authentication-override-file:
# index-url = "https://artifactory.company.com/artifactory/api/pypi/pypi-remote/simple"
# authentication-override-file = "/path/to/auth.json"
```

See `docs/explanation/enterprise-deployment.md` § 4 for the full mechanism + diagnostic patterns.

### Verification

```bash
pixi install -e vuln-db -vvv 2>&1 | grep -E "files.pythonhosted|artifactory|401|403|404"
```

Look for `files.pythonhosted.org` connection timeouts → your `index-url` didn't take effect. Look for 401/403 → auth issue. Look for 404 on `appthreat-vulnerability-db` → JFrog allow-list excludes the package.

---

## CI / CD Considerations

### The two always-on PR gates (pre-empt these; don't wait for red CI)

`.github/workflows/staged-recipes-linter.yml` runs
`.github/workflows/scripts/linter.py` on every PR — `opened`, `synchronize`, `reopened`,
**`labeled`, `unlabeled`**. Two of its checks fire constantly on this fork:

**Gate 1 — anything outside `recipes/` requires the `maintenance` label.** The check is
`if "maintenance" not in labels:` → then any changed file not starting with `recipes/` (and any edit
to `recipes/example/meta.yaml` or `recipes/example-v1/recipe.yaml`) is a lint failure. Docs,
`.github/`, `_bmad-output/`, `src/`, `scripts/`, `pixi.toml`, dashboards — all of it.

```bash
gh pr edit <n> --repo rxm7706/local-recipes --add-label maintenance
```

The `labeled` / `unlabeled` triggers exist precisely so adding the label re-runs the job.

**Gate 2 — `environment.yaml` must match `pixi.toml`, and the label does NOT suppress it.** The
check sits *outside* the `maintenance` branch. It runs
`pixi project export conda-environment -e build`, compares it to `environment.yaml` with an exact
`.rstrip()` string comparison, and prints a unified diff on mismatch.

```bash
pixi project export conda-environment -e build > environment.yaml
```

Fix `main` directly whenever a `pixi.toml` dep change lands there. **Verified in sync 2026-07-25.**
Cosmetic artifact worth knowing before someone "cleans it up": the export emits `python` twice —
`>=3.14.6,3.14.*` from `feature.python` and `3.14.*` from the default `[dependencies]`. Both sides
of the comparison contain it, so the check passes; hand-editing `environment.yaml` to dedupe would
**break** it.

The linter's remaining checks: a recipe must live in its own subdirectory under `recipes/`; the
feedstock must not already exist (tried as `name`, `name.replace('-','_')`,
`name.replace('_','-')`, bioconda, plus a PyPI-name collision lookup against
`regro/cf-graph-countyfair`'s `name_mapping.yaml`); every listed maintainer must have commented or
be the PR author (exempt: `conda-forge/r`, `conda-forge/cuda`, and any `org/team` entry); only
`conda-forge/*` teams may be maintainers; and a hint fires when a multi-output recipe omits
`extra.feedstock-name`.

Also: `gh pr create` **must** carry `--repo rxm7706/local-recipes`. This repo is a fork of
`conda-forge/staged-recipes`, so `gh` otherwise defaults the base to `conda-forge:main`.

### The 8 active workflows

> **Re-audited 2026-07-26** (PR #127). Was "12 active + 1 disabled"; five inherited
> files were deleted after the audit found upstream had already deleted all five —
> `correct_directory` and `do_not_edit_example` (2024-09-15, folded into
> `scripts/linter.py` checks #2 and #1), `create_feedstocks` (2025-04-18, moved to
> `conda-forge/admin-requests`), `automate-review-labels` (2026-04-14) and
> `tokens.yml.notused`. Full inventory + provenance:
> **`docs/reference/github-workflows.md`**.

| Workflow | Trigger | Notes |
|---|---|---|
| `staged-recipes-linter.yml` | PR (incl. `labeled`/`unlabeled`) | The two gates above. Runs on `ubuntu-slim` via micromamba |
| `dashboard.yml` | push to `main`, daily cron, dispatch | **The only deploy.** See § GitHub Pages |
| `test-all.yml` | **`workflow_dispatch` only** | "to preserve GitHub Actions quota". Fans out to the three platform workflows via `workflow_call`; caps an `all` run at `head -20` changed recipes; excludes `example`, `example-new-recipe`, `broken-recipes` |
| `test-linux.yml` | `workflow_call` + dispatch | Docker-based, incl. an aarch64 QEMU leg and a CUDA leg |
| `test-macos.yml` | `workflow_call` + dispatch | `macos-15-large` (Intel) + `macos-14` (arm64) |
| `test-windows.yml` | `workflow_call` + dispatch | `windows-2022`, `CONDA_BLD_PATH=D:\bld` |
| `sync-pypi-mappings.yml` | **`workflow_dispatch` only** | Refreshes the PyPI↔conda name mapping. Schedule + push triggers removed after 32/32 failures (its composite action pinned pixi v0.59.0, which cannot parse a `requires-pixi = ">=0.73.0"` manifest); pin raised, cron stays off until one dispatch is observed green |
| `linter_issue_comment.yml` | `issue_comment` — **only** on `please rerun linter` / `/rerun-linter` | Re-requests the linter check suite. Failed **139/139** until PR #127: `scripts/linter_issue_comment.py` hardcoded `{owner}/staged-recipes`, which resolves to a *different real repo* on this fork |

Platform test jobs branch on recipe type: `recipe.yaml` → **rattler-build**, `meta.yaml` →
**conda-build**. Recipe builds are therefore **not automatic on push** — a human dispatches
`test-all`.

**Consequence for deployment planning: no feedstock and no conda package is published from this
repo by CI.** `publish`, `publish-range`, `submit-pr`, `prepare-pr` are all developer-invoked pixi
tasks. If you need artifacts from a PR's CI, pull them with `pixi run pr-artifacts` (Azure DevOps
Build Artifacts REST API).

### Azure DevOps

`azure-pipelines.yml` is inherited from upstream staged-recipes but heavily trimmed (+8 / −69):

- **Branch builds are fully disabled** — `trigger.branches.exclude: ["*"]`.
- PRs to `main` are allowed (`pr: [main]`).
- `[skip ci]` / `[skip azp]` / `[ci skip]` / `[azp skip]` are honored by a `Check` stage that gates
  the `Build` stage.
- Upstream's `fast_finish` and `status` aggregation jobs were **deleted**.
- Templates remain under `.azure-pipelines/` (linux / osx / win).

> **Unverifiable from the repo:** whether an Azure DevOps project is actually attached to this fork.
> The YAML is present and syntactically live, but nothing in-repo proves a pipeline is registered.
> Confirm in the Azure DevOps org before relying on any Azure leg.

If you *do* run on-prem / air-gapped Azure DevOps:

1. **Self-hosted agents** must have pixi + Docker + corporate CA trust
2. **Pixi config**: the same `.pixi/config.toml` from above; usually shipped via a `.pixi/config.toml.template` in the repo and rendered by a pipeline step
3. **JFROG_API_KEY**: stored as an Azure DevOps secret variable; injected per-pipeline-step. Steps that touch external hosts (`submit-pr`) must NOT have it set — the leak above applies to CI exactly as it does to a laptop
4. **Build artifacts retention**: `azure.store_build_artifacts: true` in `conda-forge.yml` (per-recipe overrides under `recipes/<name>/conda-forge.yml`) makes failed-build artifacts downloadable for diagnosis

`.scripts/` (5 CI build drivers) and `.ci_support/{build_all,compute_build_graph}.py` are identical
to upstream — patch them only with a very good reason, since upstream sync will fight you.

For on-prem GitHub Enterprise, replicate `sync-pypi-mappings.yml` and `dashboard.yml` there; both
run against public GitHub by default.

---

## GitHub Pages — the one real deploy target

`.github/workflows/dashboard.yml` publishes the **Guildhall** program console (`docs/dashboard/`) to
GitHub Pages. Verified live 2026-07-25:

| Setting | Value |
|---|---|
| URL | `https://rxm7706.github.io/local-recipes/` |
| Build type | `workflow` (GitHub Actions, not the legacy branch builder) |
| Source | branch `main`, path `/` |
| Visibility | public, **HTTPS enforced** |
| CNAME | none |

Pipeline:

```
push:[main]  |  schedule: 17 6 * * *  |  workflow_dispatch
        ↓            concurrency: group=pages, cancel-in-progress=false
actions/checkout@v4 (fetch-depth: 0 — full history)
        ↓
actions/setup-python@v5 (3.12)
        ↓
Lane 1 /console/ (Guildhall generator retired) --source git
        ↓
actions/configure-pages@v5
        ↓
actions/upload-pages-artifact@v3 (path: docs/dashboard)
        ↓
actions/deploy-pages@v4
```

Two design decisions to preserve:

1. **It regenerates at deploy time and deliberately does NOT commit `data.js` back.** Committing the
   regenerated file would push to `main`, which would re-trigger this workflow — an infinite loop.
   The workflow comment says so explicitly.
2. **`--source git` only upgrades, never downgrades.** It derives DONE state from `main` commit
   subjects. The **committed `data.js` is the seed/floor** — it carries the hand-curated narrative
   plus in-flight and gated state that git history cannot derive. Refresh the seed deliberately with
   `retired-console-check` (which reads the live per-project `sprint-status.yaml` files); never
   assume the deployed site can be reconstructed from `data.js` alone, or vice versa.

Permissions required by the job: `contents: read`, `pages: write`, `id-token: write`.

**Air-gapped note:** there is no air-gapped equivalent. The Guildhall is a public artifact. On an
internal GitHub Enterprise instance, replicate the workflow against that instance's Pages
equivalent, or serve `docs/dashboard/` as static files — it is a self-contained `index.html` +
`data.js`, no backend.

---

## Common Deployment Failure Modes

| Symptom | Root cause | Fix |
|---|---|---|
| `pixi install -e vuln-db` fails on `files.pythonhosted.org` | JFrog only proxies `pypi.org`, not `files.pythonhosted.org` | Use JFrog Simple index in `pypi-config.index-url` (see above) |
| `pixi run validate` fails: TLS / "unable to get local issuer certificate" | Corporate CA not trusted | Set `tls-root-certs = "native"` in `~/.pixi/config.toml` (corrected 2026-12-06) or `REQUESTS_CA_BUNDLE=/etc/ssl/certs/ca-certificates.crt` |
| `pixi run bootstrap-data` Phase F times out | `api.anaconda.org` unreachable | Set `PHASE_F_SOURCE=s3-parquet`; ensure `S3_PARQUET_BASE_URL` points at a mirror or AWS S3 is reachable |
| `pixi run bootstrap-data` Phase H hangs | Per-row pypi.org fan-out on cold start | Set `PHASE_H_SOURCE=cf-graph` (default on `--fresh`) |
| `update-cve-db` fails: NVD unreachable | NVD not mirrored | Ensure internal NVD mirror is set up; AppThreat vdb fetches from multiple sources |
| `submit-pr` returns "Authentication failed" + leaks JFrog header in audit log | `JFROG_API_KEY` set in a shell that hits github.com | Use subshell pattern: `( unset JFROG_API_KEY; pixi run submit-pr ... )` |
| `gh auth status` fails | `GITHUB_TOKEN` not set or expired | `gh auth login` or set `GITHUB_TOKEN` env var |
| Phase K rate-limited (`HTTP 403 secondary rate limit`) | GitHub burst fanout exceeded secondary throttle | Wait + retry with `--reset-ttl`; longer-term mitigation deferred |
| PR red: "Do not edit files outside of the `recipes/` directory" | Linter gate 1 | Add the `maintenance` label (`gh pr edit <n> --repo rxm7706/local-recipes --add-label maintenance`) |
| PR red: "`environment.yaml` is out of sync with `pixi.toml`" **even with the `maintenance` label** | Linter gate 2 is ungated by design | `pixi project export conda-environment -e build > environment.yaml`, commit |
| `gh pr create` opened a PR against `conda-forge/staged-recipes` | This repo is a fork; `gh` defaults base to the upstream | Always pass `--repo rxm7706/local-recipes` |
| `pixi run bmad-preflight` → "No such file or directory" | The task invokes `bash scripts/ensure-bmad-preflight.sh`, which does not exist | Use `pixi run verify-env` + `bmad-groundtruth`. Fixing/removing the task is open work |
| `pixi run scan-project` / `inventory-channel` → task not found | Those tasks live only in the `vuln-db` env | `pixi run -e vuln-db <task>` |
| `pixi.lock` diff shows worktree-absolute `file://` channel paths | An unfrozen re-solve ran inside a bmad-loop worktree | Revert the lock; re-run with `--frozen`. Loop homes now root at `~/.bmad-loops/<slug>` to shorten the path |
| A feedstock never appeared after a merged recipe PR | No workflow creates feedstocks here (`create_feedstocks.yml` was a permanent no-op and is gone as of PR #127) | Expected — this repo publishes nothing. Submit upstream via `pixi run submit-pr` |

---

## Rebuild Implications

If you're rebuilding `local-recipes` on a clean repo and deployment matters:

1. **Author `_http.py` first** — every other Part imports it. Include the truststore + JFrog + GitHub + .netrc chain AND the per-host base-URL override logic. **But do not reproduce the unconditional JFrog injection** — build the host allow-list in from day one. pyforge-atlas's Kedro catalog shows the target shape: per-dataset credentials, attached only where the endpoint-base resolves to an Artifactory host, no global injection.
2. **Document the `JFROG_API_KEY` cross-host leak in 3 places** (CLAUDE.md, project-context, `docs/explanation/enterprise-deployment.md`) — repetition is intentional; agents and humans both need the warning at the surface they read first.
3. **Author `docs/explanation/enterprise-deployment.md`** alongside the skill — without this, every new deployment will rediscover the JFrog gotchas the hard way.
4. **Provide `docs/reference/pixi-config-jfrog.example.toml`** as a copy-pasteable starter for `~/.pixi/config.toml` (corrected 2026-12-06).
5. **Make the `vuln-db` env separate** from `local-recipes` — don't bundle AppThreat into the default env (Contract 6 in integration architecture).
6. **Split factory envs from product envs from the start.** The `no-default-feature = true` pattern is what makes a per-story loop worktree affordable; retrofitting it later means re-deriving every product's run-dep set.
7. **Keep the `environment.yaml`↔`pixi.toml` export check.** It is the only thing that stops the two drifting, and it costs one command.
8. **Future work** (deferred): teach `_http.py` to be host-aware so the JFROG_API_KEY leak becomes architecturally impossible. `skip_auth=True` is today's per-callsite stopgap, not the fix. Tracked in `project_http_jfrog_unconditional_injection.md` auto-memory.
