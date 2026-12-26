---
doc_type: deployment-guide
project_name: local-recipes
date: 2026-12-26
source_pin: 'conda-forge-expert v8.108.0'
---

# Deployment Guide

This guide covers how to deploy and operate `local-recipes` where the open internet is missing or is routed through
JFrog Artifactory: where pixi and the recipe scripts take their configuration, how credentials reach a host, what CI
runs and publishes, the GitHub Pages deploy, Azure DevOps, the common failures, and what a rebuild must keep.

It is the planning view. The operational reference is
[`docs/explanation/enterprise-deployment.md`](../../../../docs/explanation/enterprise-deployment.md), the procedures are
in [`docs/how-to/air-gapped-mirror-setup.md`](../../../../docs/how-to/air-gapped-mirror-setup.md), and interactive
developer setup is in `development-guide.md`.

---

## What actually deploys

CI deploys one thing on its own, the GitHub Pages artifact. A person deploys the platform Helm chart, with `helm install` or the
dispatch-only `.github/workflows/platform-deploy.yml`. No workflow creates a feedstock.
[`docs/explanation/enterprise-deployment.md`](../../../../docs/explanation/enterprise-deployment.md)
§ *What actually deploys* lists each surface.

---

## Deployment Modes

[`docs/how-to/air-gapped-mirror-setup.md`](../../../../docs/how-to/air-gapped-mirror-setup.md) has the raw-mirror and
the JFrog-proxied paths, with their setup and per-session checklists.
[`docs/explanation/enterprise-deployment.md`](../../../../docs/explanation/enterprise-deployment.md) has the reasons
for each mode. A mirror has to cover the environments you install:
[`docs/reference/environments.md`](../../../../docs/reference/environments.md) lists each one and its features.

---

## Configuration Surfaces

Three places need configuration for a deployment without open internet.

### 1. `~/.pixi/config.toml` (per-user)

This is where pixi-level network routing goes. The project file `.pixi/config.toml` is tracked and carries
`run-post-link-scripts = "insecure"`, which the estate needs: never copy a template over it. Pixi merges the system,
user and project layers, so a user file adds to it. Example for JFrog:

```toml
# ~/.pixi/config.toml (per-user)
default-channels = [
  "https://artifactory.company.com/artifactory/api/conda/conda-forge-virtual"
]

# Use the OS trust store for corporate CAs:
tls-root-certs = "system"

[mirrors]
"https://conda.anaconda.org/conda-forge" = [
  "https://artifactory.company.com/artifactory/api/conda/conda-forge-virtual"
]

[pypi-config]
index-url = "https://artifactory.company.com/artifactory/api/pypi/pypi-virtual/simple"

# Disable sharded repodata (most JFrog conda remote repos do not proxy it correctly):
[repodata-config]
disable-sharded = true
```

A sample template is at `docs/reference/pixi-config-jfrog.example.toml`: copy it to `~/.pixi/config.toml` and edit the
hosts. The recipe skill has its own enterprise template,
`.claude/skills/conda-forge-expert/config/enterprise-config.yaml.template`. The shipped
`.claude/skills/conda-forge-expert/config/skill-config.yaml` has `features.enable_enterprise: false` and
`features.enable_airgapped: false`: enterprise behaviour comes from environment variables at run time, never from
committed config.

### 2. Environment variables (per-shell)

#### 2a. Authentication

All of it is in one file, `.claude/skills/conda-forge-expert/scripts/_http.py`.

**SSL trust chain**, applied once per process by `inject_ssl_truststore()`: `REQUESTS_CA_BUNDLE` / `SSL_CERT_FILE`,
then `truststore.inject_into_ssl()` (the OS trust anchors), then the certifi default.

**Auth chain**, resolved per request by `auth_headers_for(url)`. The first match wins:

| # | Condition | Header |
|---|---|---|
| 1 | `JFROG_API_KEY` set, and the host is a configured mirror | `X-JFrog-Art-Api` |
| 2 | `JFROG_USERNAME` + `JFROG_PASSWORD` set, and the host is a configured mirror | `Authorization: Basic` |
| 3 | host is GitHub's, and `GITHUB_TOKEN` or `GH_TOKEN` set | `Authorization: Bearer` |
| 3b | host is GitHub's, no token, a `~/.netrc` (or `$NETRC`) entry exists | `Authorization: Basic` |
| 4 | any other host with a `~/.netrc` entry | `Authorization: Basic` (Artifactory, Nexus, GitLab and the like) |
| 5 | otherwise | none |

`make_request()` and the `requests` path both delegate to `auth_headers_for`, so both behave the same.

| Variable | Used by | Purpose |
|---|---|---|
| `JFROG_API_KEY` | `_http.py` | `X-JFrog-Art-Api` header to a configured mirror. See the next section but one. |
| `JFROG_USERNAME` + `JFROG_PASSWORD` | `_http.py` | Basic auth to a configured mirror, in place of the key. |
| `GITHUB_TOKEN` / `GH_TOKEN` | `_http.py`, `gh` | GitHub authentication. |
| `NETRC` | `_http.py` | A `.netrc` path other than the default. |
| `REQUESTS_CA_BUNDLE` / `SSL_CERT_FILE` | `_http.py` | An explicit enterprise CA bundle. pixi reads `SSL_CERT_FILE` only. |

#### 2b. Upstream-host redirects (enterprise routing)

Each external host the recipe skill talks to is redirected by a `<HOST>_BASE_URL` variable. The public default applies
when it is unset, and a trailing slash is stripped. `_http.py` holds a resolver for each upstream and derives
`<CHANNEL>_BASE_URL` for any other channel. `ANACONDA_API_BASE_URL` and the two `OSV_*` variables are read outside it.

| Variable | Default host | Used by |
|---|---|---|
| `CONDA_FORGE_BASE_URL` | `https://conda.anaconda.org/conda-forge` | Phase B current_repodata.json |
| `PYPI_BASE_URL` | `https://pypi.org/simple` | Phase D, mapping refresh, recipe-generator |
| `PYPI_JSON_BASE_URL` | `https://pypi.org` | recipe-generator PyPI JSON metadata |
| `S3_PARQUET_BASE_URL` | `https://anaconda-package-data.s3.amazonaws.com` | Phase F S3 path |
| `ANACONDA_API_BASE_URL` (alias `ANACONDA_API_BASE`) | `https://api.anaconda.org` | Phase F API path; `detail_conda_forge_atlas`. **Read in `conda_forge_atlas.py`, not `_http.py`** |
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
| `PHASE_F_SOURCE` | `auto` | `auto` / `anaconda-api` / `s3-parquet`. A large organisation uses `s3-parquet` and skips api.anaconda.org. |
| `PHASE_F_CONCURRENCY` | 3 | Workers against api.anaconda.org, which limits each IP address. |
| `PHASE_H_SOURCE` | `pypi-json` | `pypi-json` / `cf-graph`. `cf-graph` is the safer choice for a cold-start backfill. |
| `PHASE_H_CONCURRENCY` | 3 | Workers against pypi.org, which limits each IP address. |
| `PHASE_F_S3_MONTHS` | unlimited | Cap the S3 parquet path to the trailing N months. |
| `PHASE_GP_ENABLED` | unset | `1` turns on per-version vulnerability scoring. |
| `PHASE_K_GRAPHQL_DISABLED` | unset | `1` falls back to REST fan-out for GitHub (debug and recovery). |
| `PHASE_K_GRAPHQL_BATCH_SIZE` | `100` | Repositories per GraphQL POST. Stay under about 150 for GitHub's node-complexity ceiling. |
| `PHASE_L_CONCURRENCY` | per registry | One cap for every registry. `PHASE_L_CONCURRENCY_<SOURCE>` overrides it. |
| `PHASE_L_CONCURRENCY_<SOURCE>` | npm 4, nuget 4, cran, cpan, luarocks and maven 2, crates and rubygems 1 | Per-registry concurrency. |
| `ATLAS_CFGRAPH_TTL_DAYS` | `1` | Days the cached cf-graph tarball stays fresh. A weekly cron sets `7`. |
| `VDB_HOME` | set by the `vuln-db` environment | Where the AppThreat vdb lives. |
| `BOOTSTRAP_<STEP>_TIMEOUT` | sized for a cold `--fresh` | Per-step timeout in seconds. |

Set a `*_BASE_URL` in a per-user `~/.bashrc` or `~/.zshrc` block, in a per-directory `.envrc` with `direnv`, or in a
pixi environment through `[feature.<env>.activation.env]`.

Before you write or change an atlas phase, read
`.claude/skills/conda-forge-expert/reference/atlas-phase-engineering.md`: per-host rate limits, GraphQL batching,
`Retry-After` with jitter, atomic writes, checkpoints and the `<HOST>_BASE_URL` routing convention.

### 3. Internal mirror infrastructure (JFrog admin domain)

For a full air gap you need:

- **conda-forge mirror**: a JFrog conda remote repository pointing at `https://conda.anaconda.org/conda-forge`
- **PyPI mirror**: a JFrog PyPI remote repository pointing at `https://pypi.org/simple/`
- **`files.pythonhosted.org` mirror** (needed by many sdist URLs): a second PyPI remote repository pointing at
  `https://files.pythonhosted.org/`; `docs/explanation/enterprise-deployment.md` § 3 says why
- **anaconda.org API mirror** (optional, Phase F API path): a generic remote pointing at `https://api.anaconda.org/`
- **S3 parquet mirror** (recommended, Phase F S3 path): a generic repository or an S3-compatible store seeded from
  `s3://anaconda-package-data/`
- **GitHub API mirror** (optional, self-hosted GHES): point `GITHUB_API_BASE_URL` at `https://<ghes>/api`
- **GitLab API mirror** (optional): point `GITLAB_API_BASE_URL` at `https://<your-gitlab>/api/v4`
- **Codeberg or Gitea API mirror** (optional): point `CODEBERG_API_BASE_URL` at `https://<your-gitea>/api/v1`
- **Phase L registry mirrors** (optional): one remote for each registry your recipes touch, each with its own
  `<HOST>_BASE_URL`
- **OSV API mirror** (optional): point `OSV_API_BASE_URL` at a mirror of `https://api.osv.dev`
- **OSV bulk-feed mirror** (recommended, CVE database refresh): point `OSV_VULNS_BUCKET_URL` at a mirror of
  `https://osv-vulnerabilities.storage.googleapis.com`. The PyPI `all.zip` is about 4 GB; `cve_manager` streams it to
  disk and resumes a dropped connection
- **CVE feed mirror** (NVD, GHSA, OSV): an internal copy your security team refreshes
- **AppThreat vdb mirror**: an internal copy of the vdb tarball

`_http.py` routes to each through its `*_BASE_URL` variable, with no code change.
`docs/explanation/enterprise-deployment.md` § 2 has the JFrog REST examples.

---

## The JFROG_API_KEY Cross-Host Leak

`auth_headers_for` sends a JFrog credential (the API key, or the user name and password) only to a host you configured
as a mirror: a host named by a set `*_BASE_URL` variable, or by `mirrors`, `default-channels` or a `pypi-config` index
URL in the pixi config. The helper's own public fallback hosts never qualify, and GitHub's hosts are excluded.

Three exposures stand:

- **A `default` entry in `~/.netrc`.** A request to an unconfigured host falls through to `.netrc`, so a `default` entry
  sends its Basic credentials to public hosts. Name the machine.
- **Self-hosted forges.** A GHES or GitLab host named by `GITHUB_API_BASE_URL` or `GITLAB_API_BASE_URL` counts as
  configured and receives the JFrog credential, not `GITHUB_TOKEN`.
- **Tools outside `_http.py`.** `gh`, `git`, pixi and uv read their own credentials.

A caller that must send nothing passes `skip_auth=True`. Scoping the key to the shells that talk to JFrog stays good
practice. The canonical text, the commands that reach public hosts and the scoping patterns are in
[`docs/explanation/enterprise-deployment.md`](../../../../docs/explanation/enterprise-deployment.md)
§ *Cross-host credential leak* and § *Credential-leak opt-out*.

---

## Deployment Checklist

[`docs/how-to/air-gapped-mirror-setup.md`](../../../../docs/how-to/air-gapped-mirror-setup.md) § *JFrog-proxied
deployment checklist* has the setup and per-session checklist. The duties of every pull request are not specific to an
air gap: see [the two pull request rules](#the-two-pull-request-rules).

Periodic upkeep, all in `-e cfe`: weekly, `atlas-phase` F, G, H and K and `update-cve-db`; monthly,
`bootstrap-data -- --resume`; quarterly, read the recipe skill's `CHANGELOG.md`. The BMAD documents have their own
drift check, described in `SYNC-RUNBOOK.md`.

---

## Special: `vuln-db` Env in JFrog-Proxied Environments

The `vuln-db` environment has a PyPI dependency, `appthreat-vulnerability-db`. On a corporate network
`pixi install -e vuln-db` can fail although `pypi.org` is reachable through JFrog: PyPI's Simple API returns wheel URLs
at `files.pythonhosted.org`, and a remote repository that proxies only `pypi.org` does not cover that host.

Point `pypi-config.index-url` in `~/.pixi/config.toml` at JFrog's PyPI Simple endpoint, which rewrites the URLs to flow
through JFrog:

```toml
[pypi-config]
index-url = "https://USER:TOKEN@artifactory.company.com/artifactory/api/pypi/pypi-remote/simple"
# or leave the credential out of the URL:
# index-url = "https://artifactory.company.com/artifactory/api/pypi/pypi-remote/simple"
# authentication-override-file = "/path/to/auth.json"
```

To check:

```bash
pixi install -e vuln-db -vvv 2>&1 | grep -E "files.pythonhosted|artifactory|401|403|404"
```

A timeout on `files.pythonhosted.org` means the `index-url` did not take effect. A 401 or 403 is an authentication
fault. A 404 on `appthreat-vulnerability-db` means the JFrog allow-list excludes the package.
`docs/explanation/enterprise-deployment.md` § 4 has the mechanism and the diagnostics.

---

## CI / CD Considerations

### The two pull request rules

`AGENTS.md` § *Policy* states both, the pull request template lists them, and no workflow enforces them.

**1. A change outside `recipes/` carries the `maintenance` label.**

```bash
gh pr edit <n> --repo rxm7706/local-recipes --add-label maintenance
```

**2. A `pixi.toml` change regenerates `environment.yaml` in the same pull request.**

```bash
pixi project export conda-environment -e build > environment.yaml
pixi run -e pyforge-guild pyforge steward validate-fast   # reports drift between the two files
```

Create a pull request with `gh pr create --repo rxm7706/local-recipes`.

### Workflows

Every workflow file, with its triggers, its gating and its jobs, is on the generated page
[`docs/reference/github-workflows.md`](../../../../docs/reference/github-workflows.md). What that page does not hold:

- **Recipe builds do not start on push or pull request.** A person dispatches `test-all.yml`, which calls the three
  platform workflows. With `recipes: all` it takes the first 20 recipes.
- **Runners.** `test-linux.yml` builds linux-aarch64 on `ubuntu-latest` under QEMU emulation. `test-macos.yml` runs
  osx-64 on `macos-15-intel` and osx-arm64 on `macos-latest`. `test-windows.yml` builds win-64 on `windows-latest`.
- **Recipe format picks the builder.** `recipe.yaml` builds with rattler-build and `meta.yaml` with conda-build.
- **What leaves CI besides Pages.** A test workflow uploads to an anaconda.org channel when a dispatch sets
  `upload_channel`, which needs the `ANACONDA_API_TOKEN` secret. `platform-ci.yml` pushes images when the repository
  variable `PLATFORM_CI_PUSH_REGISTRY` is `true`. `substrate-nightly.yml` uploads to the `substrate-nightly`
  prerelease.

`pixi run -e cfe pr-artifacts` downloads the build artifacts of a conda-forge pull request from Azure DevOps.
`publish`, `publish-range` (in `-e pyforge-atlas`), `submit-pr` and `prepare-pr` (in `-e cfe`) are run by a person.

### Azure DevOps

`azure-pipelines.yml` comes from conda-forge's staged-recipes, trimmed:

- Branch builds are off (`trigger.branches.exclude: ["*"]`).
- Pull requests to `main` are built (`pr: [main]`).
- A `Check` stage skips the `Build` stage on `[skip ci]`, `[skip azp]`, `[ci skip]` or `[azp skip]`.
- The templates are in `.azure-pipelines/` (linux, osx, win). They run the build drivers in `.scripts/`, which call
  `.ci_support/build_all.py`.

Nothing in the tree shows whether an Azure DevOps project is registered for this repository. Confirm it there before you
rely on an Azure leg.

For Azure DevOps on premises or behind an air gap:

1. Self-hosted agents need pixi, Docker and the corporate CA.
2. A pipeline step writes the agent's `~/.pixi/config.toml`.
3. Keep `JFROG_API_KEY` as a secret variable and pass it only to the steps that talk to your mirrors.

---

## GitHub Pages — the one Pages deploy

`.github/workflows/pages.yml` is the only caller of `actions/deploy-pages`. It builds `docs-site/build/site/` in the
`site` environment and publishes it at `https://rxm7706.github.io/local-recipes/`:

| Path | Content |
|---|---|
| `/` | the Starlight documentation shelf |
| `/herald/` | herald's dossier |
| `/dashboard/kedro-viz/` | atlas's Kedro-Viz export, when that artifact exists |
| `/marketplace/` | the BMAD marketplace, while its flag is on |

It builds on a pull request, on a push to `main` and on a schedule. It deploys from `main` only, when the tree hash
differs from the live `build.json` or, once a day, when the live build is over 24 hours old and its commit moved.
`pyforge steward pages build`, `deploy` and `status` drive it.

After a deploy the site also ships as `pages-site.zip` on the `pages-site` prerelease, for a host that cannot reach
`github.io`. On GitHub Enterprise the workflow takes its base URL and path from the host's own Pages settings.

---

## Common Deployment Failure Modes

| Symptom | Root cause | Fix |
|---|---|---|
| `pixi install -e vuln-db` fails on `files.pythonhosted.org` | JFrog proxies `pypi.org` only | Point `pypi-config.index-url` at JFrog's Simple index (above) |
| TLS "unable to get local issuer certificate" | Corporate CA not trusted | `tls-root-certs = "system"` in `~/.pixi/config.toml` for pixi; `REQUESTS_CA_BUNDLE` for the Python scripts |
| `pixi run -e cfe bootstrap-data` Phase F times out | `api.anaconda.org` unreachable | `PHASE_F_SOURCE=s3-parquet`, with `S3_PARQUET_BASE_URL` at a mirror or AWS S3 reachable |
| `pixi run -e cfe bootstrap-data` Phase H hangs | Per-row pypi.org fan-out on a cold start | `PHASE_H_SOURCE=cf-graph` (the choice `--fresh` makes) |
| `pixi run -e cfe update-cve-db` fails | The OSV bulk feed is unreachable | `OSV_VULNS_BUCKET_URL` at a mirror |
| A JFrog header shows in the audit log of a host that is not yours | A `*_BASE_URL` or pixi mirror entry names it, or a tool other than `_http.py` sent it | Correct the entry, or run the command in a subshell that unsets `JFROG_API_KEY` |
| `gh auth status` fails | `GITHUB_TOKEN` not set or expired | `gh auth login`, or set `GITHUB_TOKEN` |
| Phase K rate-limited (`HTTP 403 secondary rate limit`) | GitHub's secondary throttle | Wait, then `pixi run -e cfe atlas-phase K --reset-ttl` |
| `gh pr create` opens against another repository | No `--repo` | Pass `--repo rxm7706/local-recipes` |
| `scan-project` or `inventory-channel` task not found | Both live in the `vuln-db` environment only | `pixi run -e vuln-db <task>` |
| `pixi.lock` diff shows worktree-absolute `file://` channel paths | A re-solve without `--frozen` inside a worktree | Revert the lock and run again with `--frozen` |
| A merged recipe pull request has no feedstock | No workflow here creates one | Submit upstream with `pixi run -e cfe submit-pr` |

---

## Rebuild Implications

If you rebuild `local-recipes` on a clean repository and deployment matters:

1. **Write `_http.py` first**; every other part imports it. Include the truststore, JFrog, GitHub and `.netrc` chain,
   the per-host base-URL override, and the host gate on JFrog credentials. Gate self-hosted forges too.
2. **Keep the leak text in one place**, `docs/explanation/enterprise-deployment.md`, and point at it.
3. **Write `docs/explanation/enterprise-deployment.md`** beside the skill, so that a new deployment does not rediscover
   the JFrog traps.
4. **Ship `docs/reference/pixi-config-jfrog.example.toml`** as a starter for `~/.pixi/config.toml`.
5. **Keep `vuln-db` a separate environment**; do not put AppThreat in an everyday one.
6. **Split factory environments from product environments from the start.** `no-default-feature = true` is what makes a
   per-story worktree affordable.
7. **Keep the `environment.yaml` export check.** It is what stops that file and `pixi.toml` drifting.
