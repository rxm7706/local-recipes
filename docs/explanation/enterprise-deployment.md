---
sources:
  - .agents/skills/conda-forge-expert/scripts/_http.py
  - .agents/skills/conda-forge-expert/scripts/detail_conda_forge_atlas.py
  - .pixi/config.toml
  - docs/reference/pixi-config-jfrog.example.toml
  - .github/workflows/pages.yml
  - .github/workflows/platform-deploy.yml
  - src/platform/deploy/charts/platform/values.yaml
  - src/platform/deploy/overlays/eso
  - docs/how-to/rotate-platform-secrets.md
  - src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py
  - .agents/skills/conda-forge-expert/scripts/vulnerability_scanner.py
  - .agents/skills/conda-forge-expert/scripts/cve_manager.py
verified: 2026-12-25
---

# Enterprise Deployment & Air-Gapped Environments

Complete guide for deploying conda-forge packages in environments without internet access, and integrating with JFrog Artifactory. This document consolidates the architecture for air-gapped setups and the Artifactory proxying mechanism.

## 1. Air-Gapped Environment Setup

> **Procedural steps** relocated to [`docs/how-to/air-gapped-mirror-setup.md`](../how-to/air-gapped-mirror-setup.md) (Story 22.5). This section retains architecture context; follow the how-to for copy-paste commands.

### What actually deploys

`local-recipes` is not a running service — it is a packaging factory plus a set of local tools,
plus (since Story 12.1) a separate Django-based **platform** with its own Helm chart. "Deployment"
means something different for each surface:

| Thing | Deploys? | Detail |
|---|---|---|
| **GitHub Pages docs artifact** (`docs-site/build/site/`) | **Yes — CI deploys one artifact** | Starlight shelf at the site root, herald dossier at `/herald/`, Kedro-Viz at `/dashboard/kedro-viz/` when atlas's `kedro-viz-export` artifact is mounted (skipped, never failed, when absent); built in the `site` env and published by `.github/workflows/pages.yml` (the sole `deploy-pages` caller) to `https://rxm7706.github.io/local-recipes/` |
| Feedstocks / conda packages | **No** | No feedstock-creation workflow exists in this repo; the `pyforge-atlas` tasks `publish` and `publish-range` and the `cfe` task `submit-pr` are operator-invoked, never CI-invoked |
| The **platform** Helm chart (`src/platform/deploy/charts/platform/`) | **Yes, but human-triggered** | Deploys the Django platform (web/worker/beat/consumers, Postgres, Redis, optional Keycloak) via manual `helm install` or the `workflow_dispatch`-only `.github/workflows/platform-deploy.yml` against a Warden-verified digest — never automatic on push. See [`platform-deployment-architecture.md`](platform-deployment-architecture.md) and §§ 7-8 below |
| Other containers (root `Containerfile`, the two `src/platform/compose/*/Containerfile` sidecars) | **No — built and gate-checked in CI only** | The root Guild `Containerfile` and the sidecar Containerfiles are built by `.github/workflows/pyforge-station-tests.yml` / `platform-ci.yml` and run through `scripts/container-gates` (secrets-scan, volumes), but nothing pushes or runs them as a deployed service — CI build-time verification, not deployment |
| `helm/lasuite-docs/values.yaml` | **No** | A values override with no chart and no apply step — a design/intent artifact, unreferenced by any in-repo code path |

The `sentinel` wiki agent and its `conf/base/knowledge.yml` were archived on 2026-12-03 (`archive/src/sentinel/`,
`archive/conf/base/knowledge.yml`); no deploy path ever read them.

Treat `helm/lasuite-docs/` as a design/intent artifact, not a deployable unit — nothing
in this repo applies it automatically.

Air-gapped environments require:
1. **Package Mirror** - Local copy of required packages
2. **Build Tools** - Offline-capable build infrastructure
3. **Channel Configuration** - Point to local mirrors

### Architecture Options

1. **Full Mirror**: Mirror entire conda-forge channel locally. (Pros: Complete package availability. Cons: Large storage, slow sync).
2. **Selective Mirror**: Mirror only required packages and dependencies. (Pros: Smaller footprint. Cons: May miss transitive dependencies).
3. **Artifactory Proxy (Hybrid)**: Use Artifactory to cache packages on-demand. (Pros: Automatic caching. Cons: Requires initial internet access).

## 2. JFrog Artifactory Integration

Artifactory can serve as a Remote Repository (proxy), a Local Repository (internal packages), and a Virtual Repository (combined).

> **Auth-var scope:** `ARTIFACTORY_TOKEN` in this section is used **only** by the raw
> `curl` examples below (repo admin + upload/reindex REST calls). The repo's *runtime*
> HTTP helper (`_http.py`, used by every conda-forge-expert script) does **not** read
> `ARTIFACTORY_TOKEN` — it authenticates with `JFROG_API_KEY` (→ `X-JFrog-Art-Api`) or
> `JFROG_USERNAME` + `JFROG_PASSWORD` (→ Basic). See § 6 for the full runtime env-var set.

### Repository Setup via REST API

**Remote Repository (Proxy)**
```bash
curl -X PUT \
  -H "Authorization: Bearer $ARTIFACTORY_TOKEN" \
  -H "Content-Type: application/json" \
  "https://artifactory.company.com/artifactory/api/repositories/conda-forge-remote" \
  -d '{
    "key": "conda-forge-remote",
    "rclass": "remote",
    "packageType": "conda",
    "url": "https://conda.anaconda.org/conda-forge",
    "repoLayoutRef": "simple-default"
  }'
```

**Local & Virtual Repositories**
Follow the same pattern for `conda-internal` (rclass: local) and `conda-all` (rclass: virtual, containing both).

### Which repository types to provision for full air-gap

Beyond the conda-forge Remote/Local/Virtual trio above, a fully air-gapped deployment needs these
JFrog repository types. The first two cover the `cfe` recipe-factory env; the rest are optional
depending on which atlas phases and recipe ecosystems you use:

- **conda-forge mirror** — JFrog "Conda Remote Repository" pointing at `https://conda.anaconda.org/conda-forge`
- **PyPI mirror** — JFrog "PyPI Remote Repository" pointing at `https://pypi.org/simple/`
- **`files.pythonhosted.org` mirror** (uncommon but required for many sdist URLs) — JFrog "PyPI Remote Repository" pointing at `https://files.pythonhosted.org/` — see § 3 below for why
- **anaconda.org API mirror** (optional, for the atlas Phase F API path) — JFrog "Generic Remote Repository" pointing at `https://api.anaconda.org/`
- **S3 parquet mirror** (recommended, for the atlas Phase F S3 path) — JFrog generic repository or internal S3-compatible store seeded from `s3://anaconda-package-data/`
- **GitHub API mirror** (optional, for self-hosted GHES) — point `GITHUB_API_BASE_URL` at `https://<ghes>/api`
- **GitLab API mirror** (optional, for self-hosted GitLab) — point `GITLAB_API_BASE_URL` at `https://<your-gitlab>/api/v4`
- **Codeberg/Gitea API mirror** (optional, for self-hosted Gitea or Forgejo) — point `CODEBERG_API_BASE_URL` at `https://<your-gitea>/api/v1`
- **Phase L registry mirrors** (optional, one per registry your recipes touch) — a JFrog Remote Repository for each of npm / CRAN / CPAN / LuaRocks / crates / RubyGems / Maven Central / NuGet; most enterprise atlases need at most 2-3
- **OSV API mirror** (optional, for vulnerability scanning) — point `OSV_API_BASE_URL` at an internal mirror of `https://api.osv.dev`
- **OSV bulk-feed mirror** (recommended, for CVE database refresh) — point `OSV_VULNS_BUCKET_URL` at a mirror of `https://osv-vulnerabilities.storage.googleapis.com`
- **CVE feed mirror** (NVD, GHSA, OSV) — internal copy refreshed by your security team
- **AppThreat vdb mirror** — internal copy of the vdb tarball

The conda-forge-expert scripts route to each through the corresponding env var (§ 6) — no code
changes required.

### Client Configuration

**~/.condarc**
```yaml
channels:
  - https://artifactory.company.com/artifactory/api/conda/conda-all
channel_alias: https://artifactory.company.com/artifactory/api/conda
ssl_verify: /etc/pki/tls/certs/company-ca-bundle.crt
```

**pixi.toml**
```toml
[workspace]
channels = ["https://artifactory.company.com/artifactory/api/conda/conda-all"]
```

### Uploading Packages

**Via curl**
```bash
curl -H "Authorization: Bearer $ARTIFACTORY_TOKEN" \
  -T my-package.conda \
  "https://artifactory.company.com/artifactory/conda-internal/linux-64/my-package.conda"
```

*Note: You must trigger a reindex after uploading:*
```bash
curl -X POST \
  -H "Authorization: Bearer $ARTIFACTORY_TOKEN" \
  "https://artifactory.company.com/artifactory/api/conda/conda-internal/reindex"
```

**Via pixi** (estate or private channels, not conda-forge)

- `pixi upload artifactory --url <url> --channel <channel> <file>`, or `pixi upload anaconda --owner <owner> <file>`, uploads a built package.
- `pixi publish --to <channel>` builds the workspace's packages and uploads them.

These are the forms `--help` shows on pixi 0.87.0; none was run against a server. A conda-forge CI-parity build still goes through `pixi run -e cfe recipe-build <recipe>`, which layers the pinning files.

### CI/CD Integration Example (GitHub Actions)

```yaml
name: Build and Publish
on: [push]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Setup conda
        uses: conda-incubator/setup-miniconda@v3
        with:
          channels: ${{ secrets.ARTIFACTORY_CONDA_URL }}
      - name: Build package
        run: |
          rattler-build build -r recipe.yaml -c ${{ secrets.ARTIFACTORY_CONDA_URL }}
      - name: Upload to Artifactory
        env:
          ARTIFACTORY_TOKEN: ${{ secrets.ARTIFACTORY_TOKEN }}
        run: |
          for pkg in output/*/*.conda; do
            curl -H "Authorization: Bearer $ARTIFACTORY_TOKEN" \
              -T "$pkg" \
              "${{ secrets.ARTIFACTORY_URL }}/artifactory/conda-internal/$(basename "$(dirname "$pkg")")/$(basename "$pkg")"
          done
```

### Cross-host credential leak (security warning)

The skill's HTTP helper at `.agents/skills/conda-forge-expert/scripts/_http.py` used to attach the `X-JFrog-Art-Api` header to **every** outbound request whenever `JFROG_API_KEY` was set, whatever the destination host. It no longer does. `auth_headers_for` now gates JFrog credentials (the API key, or `JFROG_USERNAME` + `JFROG_PASSWORD`) to hosts the operator configured as a mirror: a host named by a set `*_BASE_URL` env var or by the pixi config's `mirrors`, `default-channels` or `pypi-config` index URLs. The helper's own public fallback hosts never qualify, and `github.com` / `api.github.com` are always excluded.

Three exposures remain:

- **A `default` entry in `~/.netrc`.** With the gate in place, a request to an unconfigured host falls through to the `.netrc` lookup, so a `default` entry sends its Basic credentials to public hosts. Name the machine explicitly instead.
- **Self-hosted forges.** A GHES or GitLab host named by `GITHUB_API_BASE_URL` / `GITLAB_API_BASE_URL` counts as configured and receives the JFrog credential, not `GITHUB_TOKEN`.
- **Tools outside `_http.py`.** The gate covers the conda-forge-expert scripts only. `gh`, `git`, pixi and uv read their own credentials.

**Shell scoping is still good practice (pick one):**

- **Subshell scoping (for one-off external calls):**
  ```bash
  ( unset JFROG_API_KEY; pixi run -e cfe submit-pr <recipe> --dry-run )
  ```
- **Per-shell discipline**: export `JFROG_API_KEY` only in shells that exclusively touch JFrog-mirrored URLs (typically a dedicated terminal pane for `bootstrap-data`, `update-cve-db`, etc., with the corresponding `*_BASE_URL` env vars also set).
- **Direnv / shell hook**: scope the export to a `.envrc` file in directories that touch JFrog only.
- **Activation hook (`[feature.<env>.activation.env]`)**: pass `JFROG_API_KEY` through only on a dedicated env that needs it:
  ```toml
  # pixi.toml — risky if applied to an everyday env
  [feature.atlas-jfrog.activation.env]
  JFROG_API_KEY = "${JFROG_API_KEY}"  # pass-through from launching shell
  ```
  Never add it to an everyday env's activation (`pyforge-guild`, the session default, or
  `local-recipes`) — that exports the key on every command.

**Commands that reach public hosts** (the hosts the gate keeps the JFrog credential away from, unless you configured them as mirrors):

- `submit_pr`, `prepare_submission_branch` — push to `github.com`
- `generate_recipe_from_pypi` — `pypi.org` API
- `update_recipe_from_github` — `api.github.com`
- `update_cve_database` — the OSV bulk feed
- `update_mapping_cache` — the cf-graph name mapping on `raw.githubusercontent.com`
- `atlas-phase F` or `bootstrap-data` in `auto` mode without `S3_PARQUET_BASE_URL` override — AWS S3
- `atlas-phase H` in `cf-graph` mode — `github.com` tarball

This document is the canonical source for the leak and its mitigations; the retired per-station `project-context.md` rulebooks (Story 30.2, 2026-09-06) used to mirror an older, less complete copy of it.

## 3. PyPI Source URLs in Recipes

The rule is the skill's: `.agents/skills/conda-forge-expert/SKILL.md` § *PyPI `source.url` Must Use the Predictable `files.pythonhosted.org/packages/source/...` Pattern* (skill v8.109.1, 2026-12-08). A recipe stores the predictable path on `files.pythonhosted.org` and never the hashed one. This section says what that asks of a proxy.

### Required URL patterns

**Sdists**
```yaml
source:
  url: https://files.pythonhosted.org/packages/source/m/my-package/my-package-${{ version }}.tar.gz
```
The path is literal and only the version interpolates. Where the sdist's file name uses underscores (`litellm_proxy_extras-0.4.69.tar.gz` for project `litellm-proxy-extras`), the folder keeps the hyphens and the file name keeps the underscores.

**Wheels (`*.whl`)** — only when there is no usable sdist and no GitHub source archive
```yaml
source:
  url: https://files.pythonhosted.org/packages/<py-tag>/m/my-package/my-package-${{ version }}-<py-tag>-none-any.whl
```
where `<py-tag>` is the wheel's Python tag (`py3`, `py2.py3`, `cp310`, etc.). The tag is upstream's: when the package changes its supported Python range, the tag in the URL changes and the recipe is updated with it.

### Anti-pattern

**Do not use** the hashed URL that PyPI's "Download files" tab and its JSON API show:
```yaml
# WRONG: the hash changes when the file is uploaded again
url: https://files.pythonhosted.org/packages/86/8c/3d6c606c.../ayx_plugin_cli-1.1.0-py3-none-any.whl
```

Older recipes carry it; rewrite to the predictable form on touch.

### What the proxy has to serve

Every form ends on `files.pythonhosted.org`. On 2026-12-23 `https://pypi.org/packages/source/r/requests/requests-2.31.0.tar.gz` answered 301 to the same path on `files.pythonhosted.org`, and that path answered 302 to the hashed object. So a recipe's source fetch needs a route to `files.pythonhosted.org`: the second remote that § 4 sets up for `pixi install`.

An earlier version of this section required `pypi.org/packages/...`, on the ground that one `pypi.org` remote proxies it and a `files.pythonhosted.org` URL bypasses that remote. Neither that claim nor the layout of a `files.pythonhosted.org` remote behind Artifactory was run for this page. Check your own proxy with the commands below before a build queue depends on it.

### Verification

Before merging a recipe with a PyPI source URL, run:

```bash
curl -sILo /dev/null -w "%{http_code}\n" "<your URL>"
```

A `200` (or `302` if not following redirects) confirms PyPI serves the file. Then verify content integrity:

```bash
curl -sSL "<your URL>" | sha256sum
```

against the `sha256:` field in the recipe. The `conda-forge-expert` skill's recipe-generator emits these patterns automatically; manual edits should follow the same shape.

## 4. The `vuln-db` pixi env behind a corporate firewall

The `vuln-db` feature pulls `appthreat-vulnerability-db` from PyPI. On corporate networks where direct access to `files.pythonhosted.org` is blocked, `pixi install -e vuln-db` fails — even though `pypi.org` itself is reachable through JFrog. This is the **same root cause** as the recipe-source issue in §3, hitting at a different layer (the pixi/uv resolver instead of `rattler-build`'s source fetch).

### Why `_http.py` does not help

The skill's runtime HTTP helper (`.agents/skills/conda-forge-expert/scripts/_http.py`) injects truststore + JFrog/GitHub/.netrc auth into every request **made by the conda-forge-expert scripts**. But `pixi install` runs **before** any script is launched — it goes through pixi → uv → `pypi.org/simple` → `files.pythonhosted.org`. None of that flow touches `_http.py`. Routing the resolver requires a separate fix at the pixi/uv layer.

### Why `files.pythonhosted.org` shows up here

Same mechanism as recipe sources (§3): PyPI's Simple index returns wheel/sdist URLs at `files.pythonhosted.org/packages/<a>/<b>/<hash>/...`, and a standard JFrog "PyPI Remote Repository" proxies `pypi.org` but not `files.pythonhosted.org`. Where the index hands out those URLs, a lock file records them, and `pixi install` asks for them as recorded. So **both hosts need a mirror**: with only the index mirrored, the download from `files.pythonhosted.org` still failed (run on pixi 0.87.0).

### Fix: pixi config (recommended, no committed edit)

Add `[mirrors]` entries to a pixi config file. pixi sends a request for a mirrored URL to the mirror instead, appending the rest of the path, so the committed `pixi.toml` needs no change:

```toml
[mirrors]
"https://pypi.org/simple" = ["https://artifactory.example.com/artifactory/api/pypi/pypi/simple"]
# PLACEHOLDER: replace the whole URL, and check it against your own Artifactory.
"https://files.pythonhosted.org/packages" = ["https://REPLACE-ME.example.com/serves-files-pythonhosted-org-packages"]
```

No layout for the second URL was checked here (there is no Artifactory to check against). It is right when that URL, plus the part of a lock file's download URL that follows `/packages/`, returns the file.

`pypi-config.index-url` is not this fix. It routes the conda-forge-expert scripts and seeds `pixi init`, but does not redirect `pixi install` in an existing workspace. Neither does `UV_INDEX_URL`, which pixi does not read.

A ready-to-edit template lives at **[`docs/reference/pixi-config-jfrog.example.toml`](../reference/pixi-config-jfrog.example.toml)**. Copy it into your per-user pixi config:

```bash
mkdir -p ~/.pixi
cp docs/reference/pixi-config-jfrog.example.toml ~/.pixi/config.toml
$EDITOR ~/.pixi/config.toml    # set your JFrog URLs
pixi install -e vuln-db        # should now succeed
```

:::caution
Do not copy the template over the project file. `.pixi/` is gitignored, but `.pixi/config.toml`
itself is **tracked** in this repo: it carries `run-post-link-scripts = "insecure"`, which the
container builds and Platform CI depend on. Overwriting it shows up as a modified tracked file
and risks committing an internal URL.
:::

Other locations:

- `/etc/pixi/config.toml` — system-wide (needs root).
- `.pixi/config.toml` — the tracked project file; leave it as it is.

Pixi **merges** its config files, the later one winning per key. The `_http.py` runtime layer follows it: `read_pixi_config()` reads what pixi 0.87.0 reads, in pixi's order — the `rattler` and `pixi` system files, the `rattler` and `pixi` user files (`$RATTLER_HOME`, `$XDG_CONFIG_HOME`, `$PIXI_HOME`, the macOS and Windows folders), then `.pixi/config.toml` at the repository root (found from the script's own location, so the working directory does not matter; it stands in only when no root is found) — and `PIXI_NO_CONFIG` and `PIXI_CONFIG_FILE` apply. Two differences are deliberate. On Windows the scripts read no system file: pixi reads its two `C:\ProgramData` files only when no non-administrator can modify them, a check the scripts cannot make, so a mirror named only there does not reach them. And a file pixi itself would refuse for one of the keys the scripts read (a `mirrors` key that is no URL, a `keyring-provider` pixi does not know) is skipped whole, as pixi skips it. A mirror set in `~/.pixi/config.toml` therefore reaches pixi **and** the conda-forge-expert scripts, beside the tracked project file's own key. It does **not** reach a recipe build (see below). For the keys the scripts read, the merge, as `pixi config list` shows it on 0.87.0:

- a non-empty `default-channels` replaces the lower list whole; an empty one is unset;
- `[mirrors]` is a union over its source URLs, and a source named in two layers takes the later layer's target list whole;
- `[pypi-config]` merges per key, except `extra-index-urls`, which concatenates, earlier layer first. pixi drops the table from a `rattler` file.

The scripts use only `mirrors`, `default-channels` and `pypi-config` from these files (conda-forge and PyPI routing, plus the JFrog host gate of § 2); every other upstream is routed by its `*_BASE_URL` env var (§ 6).

### Recipe builds read the rattler configuration

rattler-build 0.81.0 loads `~/.config/rattler/config.toml`, `~/.config/rattler-build/config.toml` and the system files. It does not read `~/.pixi/config.toml`, although its `--help` mentions the pixi configuration files. Behind a firewall, put the conda `[mirrors]` entries in `~/.config/rattler/config.toml` as well; pixi reads that file too. `CFE_RATTLER_NO_CONFIG=1` makes the skill's builds pass `--no-config`.

### Verified pixi 0.87.0 config schema

Probed against the pixi 0.87.0 binary on 2026-12-23 (`pixi config list` over a scratch config); values that are accepted:

| Key | Type | Notes |
|---|---|---|
| `pypi-config.index-url` | URL string | Primary PyPI index for `pixi init` and the conda-forge-expert scripts. Set to `https://<jfrog-host>/artifactory/api/pypi/<repo>/simple`. It does not redirect `pixi install` in an existing workspace; `mirrors` does. |
| `pypi-config.extra-index-urls` | list of URL | Fallback indexes; uv tries each in order. |
| `pypi-config.keyring-provider` | enum | Only `"disabled"` or `"subprocess"` are accepted. It did not reach a mirrored request (see Auth below). |
| `pypi-config.allow-insecure-host` | list of host | Skip TLS verification for specific hosts (foot-gun — prefer `tls-root-certs`). |
| `tls-root-certs` | enum | `"webpki"` (Mozilla bundle) or `"system"` (OS trust store). `"native"` still parses but warns that it is deprecated and renamed to `"system"`; `"all"` also parses with a warning. Most enterprise users want `"system"` to pick up corporate CA roots. |
| `tls-no-verify` | bool | Global TLS bypass — never set this in prod. |
| `run-post-link-scripts` | enum | `"insecure"` or `"false"`. The tracked project config already sets `"insecure"`. Set to `"insecure"` when packages fail because post-link / activation scripts didn't run — common with Intel MKL, CUDA, and internal tooling wheels. Pixi disables them by default for safety; opting in is reasonable on a curated internal JFrog feed. |
| `proxy-config.{http,https,non-proxy-hosts}` | strings / list | Only if you're behind an HTTP CONNECT forward proxy. |
| `default-channels` | list of URL/spec | Channels for commands that take none from a workspace (`pixi exec`, `init`, `global install`). A workspace install ignores it; route installs with `mirrors`. Set to your JFrog Conda Virtual Repository (e.g., `https://<jfrog-host>/artifactory/api/conda/conda-forge-external-virtual`). |
| `repodata-config.disable-sharded` | bool | Set to `true` so pixi requests classic `repodata.json` instead of sharded repodata. Most JFrog Conda Remote Repository deployments don't proxy the sharded protocol correctly (404s during solve). |
| `repodata-config.disable-{zstd,bzip2}` | bool | Companion toggles for compressed repodata formats; flip to `true` if your JFrog returns 404s on `.json.zst` or `.json.bz2` requests. `disable-jlap` is no longer a key: pixi 0.87.0 ignores it with a warning. |
| `mirrors` | table | URL mirrors, what routes `pixi install` through JFrog: `{ "https://conda.anaconda.org/conda-forge" = ["https://<jfrog>/artifactory/api/conda/conda-forge-external-virtual"] }`, one entry per channel the workspace uses, plus the two PyPI hosts above. |
| `authentication-override-file` | path | JSON file mapping hosts to tokens. |

### Auth

pixi picks the credential by the **mirror's** host. Pick **one** (both run on pixi 0.87.0 against a local mirror that required auth, for a conda channel, the PyPI index and the download):

- **`pixi auth login --token <token> https://<jfrog-host>`** — sent as `Authorization: Bearer`. Stored in the OS keyring, or in `~/.rattler/credentials.json` where there is none; `RATTLER_AUTH_FILE` points elsewhere.
- **`~/.netrc`.** Add: `machine artifactory.example.com login alice password <api-key>`.

Credentials written into a mirror URL did not reach the mirror, and neither did `pypi-config.keyring-provider = "subprocess"`: the requests arrived with no `Authorization` header. The keyring provider is asked for an index URL that itself names a user.

### Air-gap check and config isolation

- `pixi install --offline` uses cached data only, so it fails on anything the cache lacks.
- `--config-file <file>` (`PIXI_CONFIG_FILE`) reads that file instead of the system and user files; `--no-config` skips them. The project's `.pixi/config.toml` applies either way.

### Diagnostic: trace a failing install

```bash
pixi install -e vuln-db -vvv 2>&1 | grep -E "files.pythonhosted|artifactory|TLS|cert|401|403|404"
```

Common signatures:

- **`files.pythonhosted.org` connection timeout/refused** → no mirror covers it. Add `[mirrors]` entries for `https://pypi.org/simple` and `https://files.pythonhosted.org/packages`; check them with `pixi config list mirrors`.
- **TLS / `unable to get local issuer certificate`** → corporate CA root not trusted. Set `tls-root-certs = "system"` in pixi config when the CA is in the OS trust store, or point pixi at your CA file: `SSL_CERT_FILE=/etc/ssl/certs/ca-certificates.crt`. pixi does not read `REQUESTS_CA_BUNDLE`.
- **HTTP 401/403** → JFrog needs auth. Use one of the auth methods above.
- **HTTP 404 on `appthreat-vulnerability-db`** → JFrog's PyPI Remote Repository is configured with a curated allow-list that doesn't include the package. Ask your JFrog admin to verify the upstream URL is `https://pypi.org/simple/` and remove the allow-list (or add the package).

### Org-level alternative (if you have JFrog admin)

Add a **second** Remote Repository targeting `https://files.pythonhosted.org/`, and use it as the target of the second `[mirrors]` entry above. A lock file that records `files.pythonhosted.org` URLs needs that entry. This is the same repository §3 refers to for recipe source URLs.

## 5. `detail-conda-forge-atlas` build-matrix fallback (v6.1.0+)

The `detail-conda-forge-atlas` script now has a two-stage chain for the build-matrix section. This matters for air-gapped users because **the two stages hit completely different APIs and your IT may have proxied one but not the other**.

### Stage 1: anaconda.org files API (preferred)

`detail_conda_forge_atlas.py:fetch_anaconda_files` hits `https://api.anaconda.org/package/conda-forge/<name>/files`. Override the base via:

```bash
export ANACONDA_API_BASE=https://artifactory.corp/artifactory/anaconda-org-remote
export ANACONDA_API_BASE_URL=$ANACONDA_API_BASE
```

> **Var name:** the two scripts read different names, so set both. `detail_conda_forge_atlas.py`
> reads only `ANACONDA_API_BASE` (no `_URL`). `conda_forge_atlas.py` resolves
> `ANACONDA_API_BASE_URL` (the `*_BASE_URL` family in § 6) first, then falls back to
> `ANACONDA_API_BASE`.

This works only if your JFrog admin has set up a Generic Remote Repository proxying `api.anaconda.org`. Many shops haven't, because anaconda.org's metadata API is rarely on the standard "things to mirror" checklist.

### Stage 2: conda channel `current_repodata.json` (fallback)

When Stage 1 returns any error, `fetch_repodata_build_matrix` walks `_http.resolve_conda_forge_urls()`:

| Priority | Source | Notes |
|---------:|--------|-------|
| 1 | `CONDA_FORGE_BASE_URL` env var | Set this to your JFrog conda-forge mirror |
| 2 | Pixi `mirrors` of `https://conda.anaconda.org/conda-forge` or of a folder above it; the longest key wins, and `oci://` and `s3://` targets are skipped | Every config file pixi reads, merged as pixi merges them, the later file winning per source URL (§ 4) |
| 3 | Pixi `default-channels` URL entries containing `conda-forge` (a bare channel name is skipped) | Same merged config as row 2; the latest file that sets the key supplies the whole list |
| 4 | `https://repo.prefix.dev/conda-forge` | Public CDN mirror |
| 5 | `https://conda.anaconda.org/conda-forge` | Last-resort default |

For each subdir (atlas-derived, or the standard 7), fetches `<base>/<sd>/current_repodata.json` and selects the latest matching package by `timestamp`. JFrog auth (`X-JFrog-Art-Api` for tokens, Basic for username+password) is injected automatically by `_http.make_request`:

```bash
export CONDA_FORGE_BASE_URL=https://artifactory.corp/artifactory/conda-forge-remote
export JFROG_API_KEY=$MY_TOKEN
# OR:
export JFROG_USERNAME=alice
export JFROG_PASSWORD=$MY_PASSWORD
```

The build-matrix header label is dynamic so you can see which source actually produced the data:

```
Build matrix (6 subdirs, latest per subdir from https://repo.prefix.dev/conda-forge)
```

vs. the happy path:

```
Build matrix (7 subdirs, latest per subdir from anaconda.org)
```

### What you lose on the fallback

- **`upload_time`** — `current_repodata.json` carries `timestamp` (build time, in millis), not upload time. The renderer prints the date column as empty when this happens. The data is still there; it's just a slightly different timestamp.
- **Stale-only builds** — `current_repodata.json` is a subset of `repodata.json`: only the latest version per Python tag per subdir. If a package had a build that's been superseded for the same Python version, it won't appear. In practice this is what you want anyway.
- **Deprecated subdirs** — `win-32` (deprecated 2018) is excluded from the standard subdir set. If the atlas record happens to track a historical win-32 build, it won't show on the fallback path. You'll see `linux-64`, `linux-aarch64`, `linux-ppc64le`, `noarch`, `osx-64`, `osx-arm64`, `win-64`.

### Verifying the fallback

```bash
# Force the files API to fail and confirm the channel mirror picks up the slack:
ANACONDA_API_BASE=https://nope.invalid pixi run -e cfe detail-conda-forge-atlas django

# Check the source-summary footer — you should see anaconda failing AND
# conda-forge channel (repodata) succeeding, with the resolved base URL.
```

### Verifying with a JFrog mirror

```bash
# Point at your JFrog channel mirror and confirm the build-matrix header
# shows the JFrog URL (not anaconda.org or prefix.dev).
ANACONDA_API_BASE=https://nope.invalid \
CONDA_FORGE_BASE_URL=https://artifactory.corp/artifactory/conda-forge-remote \
JFROG_API_KEY=$MY_TOKEN \
  pixi run -e cfe detail-conda-forge-atlas django
```

## 6. Runtime enterprise routing — the `*_BASE_URL` override family

Every outbound HTTP call made by the `conda-forge-expert` scripts flows through
`_http.py`, which resolves each upstream through an **ordered chain**: an
env-var override first, then public CDN mirrors, then the canonical public host
last. Set the override to your JFrog (or other) mirror and the whole toolchain —
generators, atlas phases, CVE refresh, name-mapping — routes through it. The
conda-forge and PyPI chains also read the merged pixi config (§ 4) after their
env var; every other chain is env-var only. Either way **nothing is ever
committed**.

Each `resolve_*_urls()` helper in `_http.py` reads one env var. Three are read outside `_http.py`: `conda_forge_atlas.py` reads `ANACONDA_API_BASE_URL` directly (§ 5), `vulnerability_scanner.py` reads `OSV_API_BASE_URL` and `cve_manager.py` reads `OSV_VULNS_BUCKET_URL`.

| Env var | Upstream it redirects | Used by |
|---|---|---|
| `PYPI_BASE_URL` | `pypi.org/simple` | the scripts' index lookups; a recipe build does not read it and takes its source through `[mirrors]` (§ 3) |
| `PYPI_JSON_BASE_URL` | `pypi.org/pypi/<pkg>/json` | `generate_recipe_from_pypi`, version checks |
| `CONDA_FORGE_BASE_URL` | `conda.anaconda.org/conda-forge` repodata | atlas build-matrix, feedstock reuse |
| `ANACONDA_API_BASE_URL` | `api.anaconda.org` files/metadata API | atlas build; `detail-conda-forge-atlas` reads `ANACONDA_API_BASE` (§5) |
| `GITHUB_API_BASE_URL` | `api.github.com` | version/release checks |
| `GITHUB_BASE_URL` | `github.com` (tarballs, git) | GitHub-source recipes, cf-graph |
| `GITHUB_RAW_BASE_URL` | `raw.githubusercontent.com` | raw file fetch |
| `GITLAB_API_BASE_URL` | `gitlab.com/api` | GitLab-source recipes |
| `CODEBERG_API_BASE_URL` | `codeberg.org/api` | Codeberg-source recipes |
| `NPM_BASE_URL` | `registry.npmjs.org` | npm generator |
| `CRAN_BASE_URL` | CRAN | R generator |
| `CPAN_BASE_URL` | MetaCPAN | Perl generator |
| `LUAROCKS_BASE_URL` | LuaRocks | Lua generator |
| `CRATES_BASE_URL` | `crates.io` | Rust generator |
| `RUBYGEMS_BASE_URL` | `rubygems.org` | Ruby generator |
| `MAVEN_BASE_URL` | Maven Central | Java generator |
| `NUGET_BASE_URL` | NuGet | .NET generator |
| `ENDOFLIFE_BASE_URL` | `endoflife.date` API | LTS/currency signals |
| `S3_PARQUET_BASE_URL` | `anaconda-package-data` S3 bucket | download stats (Phase F) |
| `OSV_API_BASE_URL` | `api.osv.dev` | vulnerability scan (`vulnerability_scanner.py`) |
| `OSV_VULNS_BUCKET_URL` | `osv-vulnerabilities.storage.googleapis.com` bulk feed | CVE database refresh (`cve_manager.py`) |
| `<CHANNEL>_BASE_URL` | any anaconda.org channel (uppercase, `-`→`_`; e.g. `BIOCONDA_BASE_URL`, `PYTORCH_BASE_URL`) | cross-channel presence (Phase Q) |

### Two independent TLS-trust chains

Enterprise CA roots are honored in **two separate layers** — set both if the
corporate CA is not in the default bundle:

1. **The resolver layer (pixi/uv)** — `tls-root-certs = "system"` in
   pixi config, or `SSL_CERT_FILE` naming the CA file. Applies to `pixi install` /
   dependency solves *before* any script runs (see § 4).
2. **The runtime layer (`_http.py`)** — `inject_ssl_truststore()` runs at script
   start and honors `REQUESTS_CA_BUNDLE` / `SSL_CERT_FILE` first, then falls back
   to `truststore.inject_into_ssl()` (OS trust anchors). Applies to every
   conda-forge-expert script call.

### Credential-leak opt-out: `skip_auth`

Beside the host gate described in § 2, a caller can drop auth altogether:
`auth_headers_for(url, skip_auth=True)` and `make_request(..., skip_auth=True)`
return no auth headers, so JFrog/GitHub tokens never attach to known-public
endpoints. Resolvers for public-only APIs pass `skip_auth=True` at their call
sites. The shell-scoping mitigations remain the right tool for the CLI entry
points listed in § 2.

## 7. Secrets profile (R-20 / red-team X-7)

The platform chart (canopy:AD-12 / AD-19) never renders a Kubernetes
`Secret` or embeds credential values in Pod specs. Every workload reads
credentials from a **pre-created** Secret (`values.existingSecret`, default
`platform-secrets`) via `secretKeyRef`. Story 48.4 documents **who creates
that Secret** and **how keys rotate** for two deployment profiles.

Full rotation procedures (ordered steps, the assertion key swap, DB role
coordination) live in
[`docs/how-to/rotate-platform-secrets.md`](../how-to/rotate-platform-secrets.md). Platform deploy
details and the manual `kubectl create secret` quick-start are in
[`platform-deployment-architecture.md`](platform-deployment-architecture.md).

### 7.1 Developer profile — age + steward keys

**Custody.** The age identity that decrypts local SOPS-encrypted files is
**never committed**. Typical custody:

| Holder | Storage | Rotation trigger |
|--------|---------|------------------|
| Individual developer | `keys.txt` in `~/.config/sops/age/` or `SOPS_AGE_KEY_FILE` | Compromise suspicion, offboarding, or annual hygiene |
| CI deploy job | GitHub Actions / OpenShift secret `SOPS_AGE_KEY` (one line, `AGE-SECRET-KEY-…`) | Same, plus whenever the job's scope changes |
| Shared ops laptop | OS keychain or hardware token export path recorded in `.steward/keys-inventory.yaml` | `steward keys rotate --scope <name> --new-identity <path>` on calendar or incident |

**Inventory.** Steward records metadata (never values) in
`.steward/keys-inventory.yaml` — scope, provenance (`issued` vs `observed`),
status, and `last_rotated`. Issue a new age identity with
`steward keys rotate --scope <name> --new-identity <path>`; retire without re-encryption via
`steward keys revoke --scope <name>` (see the keys runbook).

**Platform bootstrap (dev).** For local CRC/kind installs, operators still
create `platform-secrets` manually (see the platform deployment page). Age decrypts
*repository-side* encrypted files at deploy time; the Kubernetes Secret is
populated by whoever runs `kubectl create secret` or `helm` with
`--set-file` — the chart does not bridge those two steps automatically in
this profile.

### 7.2 Enterprise profile — Vault + External Secrets Operator

**Custody.** HashiCorp Vault (or compatible) holds authoritative secret
material. The **External Secrets Operator (ESO)** syncs Vault paths into the
in-cluster `platform-secrets` Secret on a refresh interval. The platform
image performs **no Vault HTTP** — ESO is cluster infrastructure, not an
application dependency (canopy:AD-19).

**Overlay example.** Copy and edit the manifests under
`src/platform/deploy/overlays/eso/`:

1. `secretstore-vault.example.yaml` — `SecretStore` pointing at your Vault
   mount (TLS, auth method, and namespace are site-specific).
2. `externalsecret-platform-secrets.example.yaml` — `ExternalSecret` that
   materializes the chart's required keys:

   | Kubernetes key | Purpose |
   |---|---|
   | `DJANGO_SECRET_KEY` | Django `SECRET_KEY` |
   | `DATABASE_URL` | App-role DML URL |
   | `MIGRATION_DATABASE_URL` | Migration-role DDL URL (Liquibase Job) |
   | `POSTGRES_PASSWORD` | Postgres container bootstrap password |
   | `REDIS_PASSWORD` | Redis AUTH (Story 12.6) |
   | `LANGFLOW_SUPERUSER_PASSWORD` | The mounted Langflow's superuser password (Story 78.1) |
   | `KEYCLOAK_ADMIN_PASSWORD` | Keycloak bootstrap admin (bundled OIDC profile only; Story 48.9) |
   | `COMPONENT_OIDC_CLIENT_SECRET` | BYO IdP client secret (`oidc.profile=byo` only) |
   | `PYFORGE_ASSERTION_PRIVATE_KEY` | RS256 assertion minter (optional env; inject when mint path is live) |
   | `PYFORGE_ASSERTION_PUBLIC_KEY` | RS256 assertion verifier (optional env) |

   Remote Vault paths in the example are placeholders (`secret/data/platform/…`);
   replace them with your mount layout before apply.

**Apply order.** Install ESO → configure Vault auth → apply `SecretStore` →
apply `ExternalSecret` → verify `platform-secrets` exists → `helm install`
the core chart. See `src/platform/deploy/overlays/eso/README.md`.

### 7.3 Rotation summary

| Secret | Profile | High-level action |
|--------|---------|-------------------|
| `DJANGO_SECRET_KEY` | Both | Update Secret → rolling restart web/worker/beat/consumers; sessions invalidate |
| `REDIS_PASSWORD` | Both | Update Secret → restart redis Deployments → rolling restart platform pods |
| DB roles (`DATABASE_URL`, `MIGRATION_DATABASE_URL`, `POSTGRES_PASSWORD`) | Both | Rotate password in Postgres → update all three keys atomically → migrate Job if schema tools need DDL role → rollout |
| Assertion PEM pair | Both | Dual-key window: publish new public PEM to verifiers, wait ≥6 minutes (the five-minute assertion TTL plus clock-skew buffer), switch minter to new private PEM, remove old public PEM; verify with runbook one-liners |

Detailed commands and ordering constraints are in the steward keys runbook.

## 8. OIDC identity profile (STEWRD-CAP-86 / Story 48.9)

Production identity is OIDC-delegated (`COMPONENT_OIDC_*` in
`src/platform/config/settings/base.py`). Stage-1 refuses boot without
`COMPONENT_OIDC_ISSUER`, `COMPONENT_OIDC_JWKS_URL`, and
`COMPONENT_OIDC_AUDIENCE` on deployed runtimes.

### 8.1 Default profile — Keycloak in-cluster (bundled)

**Decision (2026-09-09):** Keycloak ships as a chart `Deployment` + `Service`
+ Ingress, with realm-as-code in a ConfigMap and state stored in the
**existing PostgreSQL** instance (separate `keycloak` database). This is
**not** a new infra kind — the lock remains PostgreSQL + Redis + Kubernetes.

| Setting | Default |
|---------|---------|
| `oidc.profile` | `bundled` |
| Keycloak image | `quay.io/keycloak/keycloak:26.4.0` (matches local compose) |
| Browser issuer | `https://<keycloak.ingress.host>/realms/platform` |
| In-cluster JWKS | `http://<release>-keycloak.<namespace>.svc.cluster.local:8080/realms/platform/protocol/openid-connect/certs` |
| Client | `platform-web` (public + PKCE — no chart/realm secret sync) |

**Required Secret keys (bundled):** all § 7.2 keys plus
`KEYCLOAK_ADMIN_PASSWORD` for bootstrap admin. Platform pods receive
computed `COMPONENT_OIDC_*` env vars from the chart — operators do not
hand-set issuer/JWKS for bundled installs.

**Co-decision with Story 49.6:** this story names the **provider**;
49.6 sets `IDP_CLAIMS_SNAPSHOT` / `IDP_USERINFO` for per-request role
re-read. Neither story may contradict the other's deployment choice.

### 8.2 BYO IdP escape hatch (`oidc.profile=byo`)

For estates with an existing IdP (including air-gapped mirrors of one):

```yaml
oidc:
  profile: byo
  byo:
    issuer: https://idp.example/realms/platform
    jwksUrl: https://idp.example/realms/platform/protocol/openid-connect/certs
    clientId: platform-web
    audience: platform-web
```

No Keycloak workloads render. `COMPONENT_OIDC_CLIENT_SECRET` must exist
in `platform-secrets` when the BYO client is confidential. External SaaS
IdPs were rejected as the **default** because air-gapped estates cannot
reach them (`PLTFRM-CAP-6` parity) — BYO remains available for sites that
operate their own IdP inside the boundary.

### 8.3 Infra-kinds note

Keycloak is application software on the chart's PostgreSQL — the same
pattern as Langflow in-process or DB-GPT sidecar: a deployment decision,
not a fourth backing-service kind.
