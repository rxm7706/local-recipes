# pyforge-atlas

General documentation (architecture, operations, how-tos): docs/MAP.md at the repository root.

[![Powered by Kedro](https://img.shields.io/badge/powered_by-kedro-ffc900?logo=kedro)](https://kedro.org)

Kedro/Dagster/DuckDB data-pipeline migration of the `conda_forge_atlas` orchestrator — the
`pyforge.atlas` PEP 420 namespace package living beside `pyforge.warden`. Atlas
**provides data** (feedstock/upstream intelligence produced by its pipelines);
Warden **uses that data** (as one input to its compliance axes) — the only code
edge between them points the other way: atlas optionally imports warden's
`ComplianceReport` schema/validators via the `pyforge-atlas[gate]` extra
(consumed at the Wave-F F4 gate node). No `warden -> atlas` import exists; both
tools stay independently installable.

**Status:** 12 Kedro pipelines live (`artifactory_downloads`, `catalog_index`, `core`,
`derived_artifacts`, `pypi_intelligence`, `query_plane_cache`, `seed_gaps`,
`semantic_packages`, `universal_sbom`, `upstream_discovery`, `vcs_health`,
`vulnerability`), plus the MCP read surface, the Vizro dashboard and the
trending-candidates engine. That list is the one `find_pipelines()` discovers
and `tests/unit/test_pipeline_inventory.py` reds when the two drift (it carried
8 names for three pipelines' worth of drift — Story 27.3, DW-FU-20-3-2).

## Run

A plain `pyforge-atlas` install is its front alone, on `pyforge-core`; the pipeline engine (Kedro and the libraries
the pipelines import) is the `kedro` extra, `pyforge-atlas[kedro]` for pip and `extras = ["kedro"]` for pixi, which
`-e pyforge-atlas` installs. Without it, `--version`, `--help` and the bare listing still answer, and a verb runs in
`-e pyforge-atlas` or names it (Story 33.3). `cli_front.py` is that front and `engine_kedro.py` the one adapter that
imports Kedro; `[tool.pyforge.install-split]` in `pyproject.toml` names the base modules the dependency gate holds
to the base dependencies.

`pyforge atlas …` (or the `pyforge-atlas` binary) is Kedro's project command
group for this project: `run`, `ipython` and `package` (Story 33.1). Run it
from the repository root, like every pixi task here (the package is
repo-local; an install outside the checkout has no project to bootstrap): the
binary runs each command against this member dir's `conf/` and `data/`, the
same project root the MCP face uses, and gives the caller its cwd back
afterwards. Because the command
runs with the member dir as its cwd, a relative path you pass to `run`
(`--config`, `--conf-source`) or put in a `PYFORGE_ATLAS_*` variable resolves
against `src/shared/packages/pyforge-atlas/`, not your shell's directory; pass
absolute paths.

```bash
pixi run -e pyforge-atlas pyforge atlas --version               # one line, no Kedro loaded
pixi run -e pyforge-atlas pyforge atlas run --pipelines core    # one pipeline
pixi run -e pyforge-atlas pyforge atlas run --pipelines core,vcs_health
pixi run -e pyforge-atlas pyforge atlas run                     # the whole __default__ DAG
pixi run -e pyforge-atlas pyforge atlas                         # lists the commands, runs nothing
pixi run -e pyforge-atlas pyforge-atlas ipython                 # interactive (pyforge atlas ipython works too)
```

The unified `pyforge` front door runs the station binary with captured output
and no stdin (`pyforge-core`'s `PosixProcess`), so `pyforge atlas ipython` is not
interactive and a long `pyforge atlas run` prints its log only when it exits.
Call the `pyforge-atlas` binary directly for an IPython shell or a streamed log.

`--pipelines` takes comma-separated names (Kedro 1.6 deprecates the singular
`--pipeline`). Catalog datasets are listed through the MCP tool
`list_atlas_datasets`, not the CLI. For a fresh clone, run
`pyforge-atlas-bootstrap` (below) first.

## Develop

Run from the repository root (the parent pixi workspace):

```bash
pixi run --frozen -e pyforge-atlas kedro-test            # Wave A gate: import smokes + Kedro namespace seam + layout
pixi run -e pyforge-atlas pyforge-atlas-build-conda      # conda pkg (.conda) via pixi-build-python -> dist-conda/
pixi run -e pyforge-atlas pyforge-atlas-build-dist       # wheel + sdist via hatchling -> dist/
pixi run -e pyforge-atlas pyforge-atlas-build            # all three artifacts
```

The `pyforge-atlas` environment is lean by design (`no-default-feature`): loop
worktrees materialize THIS env, never the fat `local-recipes` env. It carries
the built package plus its conda run-dependencies (`kedro`, `kedro-datasets`,
`kedro-dagster`, `dagster`, `duckdb`, `vizro` and the rest of the package's own
`pixi.toml` list), with `pyforge-warden` and the test tooling (`pytest`,
`hatchling`, `python-build`) added at feature level by the root pixi.toml —
warden is default-installed in-repo without becoming a hard run-dep of the
built conda artifact (the `[gate]` extra stays genuinely optional externally).

The Python package is the dotted namespace package `pyforge.atlas`
(`src/pyforge/atlas/`, **no** `src/pyforge/__init__.py`) — Kedro resolves it via
`[tool.kedro] package_name = "pyforge.atlas"`. `conf/local/` is gitignored;
`conf/base/catalog.yml` declares every API source + persisted output of the
pipelines (Story A2 began it with seven), with endpoint bases in `conf/base/globals.yml`
and per-dataset TTLs in `conf/base/parameters.yml`. `conf/base/seeds/` holds
the git-tracked JSON seeds behind the air-gap "tracked seed" fetch mode
(Story 21.4: `discovery_aoss_free_python_seed.json`, the Google AOSS free-tier
Python list, and `discovery_anaconda_dist_2026x_seed.json`, the Anaconda
Distribution 2026.x package table used as the scrape fallback). They are NOT
written by any pipeline — re-acquire them by running the two pure parsers
(`pyforge.atlas.datasets.parse_aoss_python_package_names` /
`parse_anaconda_dist_html`) over the live docs and hand-commit the result
under git review.

Relative dataset paths (the `data/<layer>/<dataset_name>/` outputs and the
store/seed defaults in `globals.yml paths:`) are absolutized by Kedro's own
`_convert_paths_to_absolute_posix` against `project_path` — the **Kedro
member dir** (`src/shared/packages/pyforge-atlas`), which is also the pixi
`cwd` `pyforge-atlas-bootstrap` runs `kedro run` from (corrected by Story
21.8/DW-FU-21-2 — an earlier "resolves against the repo-root CWD" premise
here did not hold for the one real `kedro run` this project has). `data_root`
defaults member-relative (`data/`); `seed_root` defaults to a member-dir-
relative escape (`../../../../.agents/skills/conda-forge-expert/data`) that
lands on the true repo-root seed directory. `kedro-catalog-check` asserts
every resolved default still stays inside the repo as a whole. `data_root`
and `seed_root` are individually env-overridable (`PYFORGE_ATLAS_DATA_ROOT`,
`PYFORGE_ATLAS_SEED_ROOT`). Since Story 21.1 (CAP-1) the three § 3.4
external-refresh stores — `vdb_store`, `osv_offline_store`, `pypi_conda_map`
— live UNDER the data root at `${data_root}/stores/vdb`,
`${data_root}/stores/osv`, `${data_root}/stores/pypi_conda_map.json` (no
`.claude/data/conda-forge-expert/…` default and no dedicated env var of
their own any more — `PYFORGE_ATLAS_DATA_ROOT` is the one override point for
all three).

### `pyforge-atlas-bootstrap` — fresh-clone Kedro bootstrap (Story 21.1, CAP-1)

```bash
pixi run -e pyforge-atlas pyforge-atlas-bootstrap
```

Materializes nine pipelines (`core`, `pypi_intelligence`, `vulnerability`,
`vcs_health`, `upstream_discovery`, `derived_artifacts`, `seed_gaps`,
`artifactory_downloads`, `semantic_packages`) as ONE combined Kedro run (`kedro run
--pipelines <list>` sums them into a single DAG and lets Kedro's own
topological sort order every node — no hand-guessed sequence) under
`PYFORGE_ATLAS_DATA_ROOT`, with no prior `bootstrap-data` run and no
`CONDA_FORGE_ATLAS_DB` required on this path. `semantic_packages` joined with Story
38.1: it and `derived_artifacts` read each other's outputs (the release cadence
in, find-alternative's scorer out), so they build in this one DAG, never one
after the other. `artifactory_downloads` joined the
chain with Story 21.6 (CAP-3): `build_identity_packages_primary` reads its
`enterprise_jfrog_names` output as a cross-pipeline input, and
`params:artifactory.virtual_repos` defaults to `[]`, so the pipeline stays
functionally inert on a default run — zero live JFrog calls, zero new
credentials. `tools/bootstrap.py` runs first: it creates the `stores/vdb` /
`stores/osv` directories up front, and seeds an EMPTY
`conf/local/credentials.yml` stub (every key in its `CREDENTIAL_KEYS`:
`github_token`, `bigquery_adc`, and the `gitlab_token`, `codeberg_token`,
`npm_token`, `crates_token`, `rubygems_token` and `nuget_token` the VCS-host
and registry entries reference) only when one is not already there — Kedro
resolves every catalog entry's `credentials:` key eagerly regardless of
`--pipeline`, so a totally absent file would `KeyError` before a single node
runs; every referencing dataset already degrades to an offline no-op or an
anonymous call by default, so the stub only matters
for getting PAST catalog construction, never for a real fetch. A real
operator's own `credentials.yml` (with real tokens) is left untouched.

After a build, `pyforge atlas run --pipelines catalog_index` writes the
bootstrap-index-health board's table (Story 37.10): every catalog entry's last
write, row count, tier and status. It reads what the build wrote, so it runs on
its own, last; `pipeline_registry` keeps it out of `__default__` for the same
reason, and the Pages job runs it after the bootstrap.

**Fetcher-less discovery stores (Story 27.2; Stories 34.6, 36.1):** `discovery_basilisk_packages_raw`,
`discovery_aoss_premium_python_raw` and `discovery_anaconda_dist_2026x_raw` have no live refresher
when live public sources are off
(`pyforge.atlas.live_public_sources`; on, the default in dev and staging, they fetch their own
public pages). A store with no refresher still has its refresh-trigger node fire, but degrades to
last-good/empty plus a stale marker (AD-13). `tools/bootstrap.py` prints the stores that apply in
the pre-run summary as *expected stale*.

**Operator env block (Story 21.8: extended past the CAP-1 subset to cover
every variable touched by the full bootstrap + `--live-catalog` chain,
21.1–21.7):**

| Variable | Required for the smoke | Effect |
|---|---|---|
| `PYFORGE_ATLAS_DATA_ROOT` | No (defaults to the member `data/`) | Overrides `data_root` — every store/output path resolves under it; also the argument you point `--live-catalog` (below) at once the bootstrap completes |
| `PYFORGE_ATLAS_SEED_ROOT` | No (defaults to the repo-root-relative `.agents/skills/conda-forge-expert/data`, resolved as a member-dir-relative escape — DW-FU-21-2, fixed by Story 21.8) | Overrides where the `seed_gaps` pipeline reads its three git-tracked seeds (`lts-registry.yaml`, `cwe_categories_seed.json`, `spdx.schema.json`); only needed if you relocate that shared skill-data directory |
| `PYFORGE_ATLAS_LOCAL_RECIPES_DIR` | No (defaults to `../../../../recipes`, Story 27.2 / DW-FU-21-8) | Overrides the live `recipes/` tree `discovery_local_recipes_raw` scans for the identity join's `Local_Recipes_URL` / `Local_Build_Status` overlay. The default is member-dir-relative (same Kedro `project_path` anchor as `seed_root`) so a default `pyforge-atlas-bootstrap` run scans the real repo `recipes/` tree. |
| `PYFORGE_ATLAS_LOCAL_RECIPES_REPO_SLUG` | No (defaults to `rxm7706/local-recipes`, Story 27.2 / DW-FU-21-6-3) | GitHub tree URL slug for `Local_Recipes_URL` when the scanned directory name is used in the link template. |
| `PYFORGE_ATLAS_BASILISK_TOKEN` | No (unset: the Basilisk advisory stores send nothing) | Story 36.1 (CAP-66): the Basilisk token, read at the fetch (not a catalog credential: Kedro resolves those eagerly). With `pyforge.atlas.basilisk_population` on and `PYFORGE_ATLAS_CREDENTIALED=1`, `vulnerability_basilisk_raw` and `vulnerability_basilisk_detail_raw` send `Authorization: Bearer <token>` over https to `api.basilisk.prefix.dev` only. The package listing (`discovery_basilisk_packages_raw`) needs no token. |
| `PYFORGE_ATLAS_CREDENTIALED` | No (unset: no credentialed request is sent) | Story 35.1 (CAP-65): the one opt-in for a credentialed run. Only the exact value `1` turns it on; it is read when a dataset would fetch, never at import. With `pyforge.atlas.live_vcs_universe` on (dev), `vcs_github_api_raw` sends its GraphQL POST with `Authorization: Bearer <github_token>` to `api.github.com` only when this is `1`; otherwise it sends nothing and keeps last-good under a `stale` marker that names the switch. The bootstrap's `conf/local/credentials.yml` is a placeholder: for a credentialed run put a real token there, for example `github_token: {token: ${oc.env:GITHUB_TOKEN}}`. Unit tests and CI never set it. |
| `GITHUB_TOKEN` / `GH_TOKEN` (via `credentials.yml`'s `github_token`) | No | Reused by every GitHub-authenticated entry (Story 21.6 CAP-3): the default `vcs_health` run's refresh-trigger node hands `GitHubRequestDataset` an empty repo-identifier batch, so `save()` makes zero network calls without it (Story 21.2); `ot_project_1_board_raw` and `discovery_staged_recipes_prs_raw` (the identity join's board + staged-PR overlays) share the same credential and likewise degrade to empty/last-good rather than raising |
| `GOOGLE_APPLICATION_CREDENTIALS` (via `credentials.yml`'s `bigquery_adc`) | No | Only an attended BigQuery run needs it (`PHASE_P_ENABLED=1` with `PHASE_P_SOURCE=bigquery`, through `BigQueryDownloadsDataset.run_gated()`); the catalog load never reads it. The default `pypi_intelligence` run returns an empty BigQuery-downloads frame, and so does `PHASE_P_ENABLED=1` alone (the ClickHouse rows stand); with both set the catalog load raises and names the attended run |
| `--live-catalog PATH` (CLI flag, not an env var) | N/A | Passed to `scripts/conda-forge-packaging-inventory-operations_metrics.py` (Story 21.3) — point it at the SAME `PYFORGE_ATLAS_DATA_ROOT` a bootstrap run populated to read Tier 0–2 verification fields from Parquet instead of live HTTP/the legacy workbook; add `--live-catalog-only` to fail loudly (non-zero exit) instead of degrading when a required dataset is missing/stale |
| `identity_complete_export.parquet` (derived output path) | No (materialized by bootstrap) | Story 23.5 canonical 63-column complete export — lands at `${PYFORGE_ATLAS_DATA_ROOT}/derived/identity_complete_export/identity_complete_export.parquet` after the `derived_artifacts` pipeline runs; supersedes the quartet's gist-time four-way merge |
| `OT_IDENTITY_GIST_ID` | No (only for `--gist-only` publish) | Secret gist id for `scripts/conda-forge-packaging-inventory-operations_ot_identity.py --gist-only`; also readable from `.env.local` at the repo root. Never commit the id. |
| `--gist-only` (CLI flag, not an env var) | N/A | Passed to `scripts/conda-forge-packaging-inventory-operations_ot_identity.py` (Story 23.6) — reads `${PYFORGE_ATLAS_DATA_ROOT}/derived/identity_complete_export/identity_complete_export.parquet` and republishes the identity gist markdown + canvas dashboards via `pyforge.atlas.dashboard.identity_gist`; add `--skip-gist` for offline tests |

**Epic 21–23 steady-state operator flow (Story 23.7, zero Excel workbook):**

```bash
# 1. Materialize the full Kedro data plane (Tier 0–3 + enterprise + complete export)
export PYFORGE_ATLAS_DATA_ROOT=/tmp/atlas-bootstrap-out   # optional; defaults to member data/
unset CONDA_FORGE_ATLAS_DB                                         # must stay unset on this path
pixi run -e pyforge-atlas pyforge-atlas-bootstrap

# 2. Regenerate the inventory metrics CSV/Markdown from Atlas Parquet (no workbook)
python scripts/conda-forge-packaging-inventory-operations_metrics.py \
  --live-catalog "$PYFORGE_ATLAS_DATA_ROOT" \
  --output-csv /tmp/inventory-verified.csv

# 3. Republish the OT identity gist from the complete export (no row regeneration)
export OT_IDENTITY_GIST_ID=<secret>                # or set in .env.local
python scripts/conda-forge-packaging-inventory-operations_ot_identity.py \
  --gist-only --skip-gist                                 # omit --skip-gist to publish live
```

No step reads `docs/Analysis_Dataset-2026-08-12.xlsx` or any successor workbook.
Vizro identity pages (`identity-catalog`, `identity-ops`, `identity-workbook`) read
`identity_complete_export.parquet` exclusively — not the retired 22.1 bridge export.

Excludes `universal_sbom` (entry-scoped, needs `--params sbom_intake_path`;
spec non-goal) and `query_plane_cache` (its input is steward's export). Re-running
is idempotent (each
external-refresh store honors its own TTL; AD-13 never clobbers last-good).

## Air-gapped / enterprise provisioning (AC-4)

Two routing layers cover everything this project fetches. Configure both when
running behind JFrog Artifactory or on an air-gapped network; neither requires
changes to committed files.

### 1. Solver layer — `.pixi/config.toml [pypi-config]`

`pixi install`/`pixi lock` (conda + the PyPI-exception deps) resolve **before**
any project code runs, so they are routed by pixi's own config, not by code.
Follow **`docs/explanation/enterprise-deployment.md` § 4** (single source of truth) — it
covers the JFrog PyPI index (`pypi-config.index-url` /
`extra-index-urls`), corporate CA roots (`tls-root-certs = "native"`),
disabling sharded repodata against JFrog remotes, and why hashed
`files.pythonhosted.org` URLs bypass the standard `pypi.org` proxy (§ 3).

```bash
mkdir -p ~/.pixi                                           # the user file: the project's .pixi/config.toml is tracked
cp docs/reference/pixi-config-jfrog.example.toml ~/.pixi/config.toml   # from the repo root
$EDITOR ~/.pixi/config.toml                                # set JFrog URL + auth
```

### 2. Runtime layer — `_http.py`-style `resolve_*_urls` overrides

At runtime the pipeline follows the conda-forge-expert convention (spine
AD-2/AD-13): every external host is resolved through a `resolve_<host>_urls()`
chain that consults a `<HOST>_BASE_URL` environment variable first (e.g.
`CONDA_FORGE_BASE_URL`, `S3_PARQUET_BASE_URL`), falling back to the public
host; truststore + JFrog/GitHub/`.netrc` auth are injected per request. Set the
`*_BASE_URL` vars to your internal mirrors — env vars only, never committed
config. Reference implementation:
`.agents/skills/conda-forge-expert/scripts/_http.py` and
`docs/explanation/enterprise-deployment.md` § 2/§ 6.

Since Story A2 the convention is **catalog-level** (the `resolve_*_urls`
successor): `conf/base/globals.yml` declares every override point as
`${env_or:<HOST>_BASE_URL,<public-default>}` — the 27 `endpoint_bases`
(26 live + the reserved `BASILISK_BASE_URL`), the five `extra_overrides`
(`ANACONDA_API_BASE_URL`, `OSV_VULNS_BUCKET_URL`, `BIGQUERY_BASE_URL`,
`PURL_ASSOCIATOR_BASE_URL`, `CLICKHOUSE_PYPI_BASE_URL`), the
three vulnerability `fetcher_urls`, and the store/seed `paths`. Catalog
entries reference `${globals:...}` and never hardcode a host; an explicit
env var always beats the public default (`env_or` resolver registered in
`src/pyforge/atlas/settings.py`). `kedro-catalog-check` count-asserts the
override surface.

### 3. Credential layer — per-host keys in `conf/local/credentials.yml` (Story A2)

Credentials attach **per destination host only** (FR-1/AD-2 — this fixes,
never ports, the legacy `_http.py` global JFrog-header injection; the
interim legacy workaround was `unset JFROG_API_KEY`). The gitignored
`conf/local/credentials.yml` holds per-host keys, each referenced by
exactly the dataset(s) whose host needs it:

| Key | Attached to | Environment source |
|---|---|---|
| `github_token` | `vcs_github_api_raw`, `ot_project_1_board_raw` and `discovery_staged_recipes_prs_raw` (all on the GitHub API host) | `GITHUB_TOKEN` / `GH_TOKEN` |
| `bigquery_adc` | `pypi_bigquery_downloads_raw` only (admin/attended-only, NFR-2) | `GOOGLE_APPLICATION_CREDENTIALS` (ADC) |
| `gitlab_token` | `vcs_gitlab_api_raw` only | none read; set the value in `credentials.yml` |
| `codeberg_token` | `vcs_codeberg_api_raw` only | none read; set the value in `credentials.yml` |
| `npm_token` | `vcs_registry_npm_raw` only | none read; set the value in `credentials.yml` |
| `crates_token` | `vcs_registry_crates_raw` only | none read; set the value in `credentials.yml` |
| `rubygems_token` | `vcs_registry_rubygems_raw` only | none read; set the value in `credentials.yml` |
| `nuget_token` | `vcs_registry_nuget_raw` only | none read; set the value in `credentials.yml` |
| `jfrog` | no shipped entry (see below) | `JFROG_API_KEY` or `JFROG_USERNAME`+`JFROG_PASSWORD` |

Credential references are **static, per-entry catalog config**: an entry
carries a credential only because its `credentials:` key is written in
`catalog.yml`. There is **no** mechanism that attaches the `jfrog` key
dynamically to "hosts that resolve to Artifactory" — overriding a
`*_BASE_URL` to point at your Artifactory mirror does *not* make requests
authenticated. Today no shipped entry references `jfrog`; a JFrog-routed
deployment must add the `credentials: jfrog` reference to the specific
mirrored entries (the scoping test then requires the entry's hostname to
suffix-match an Artifactory host). The dynamic per-host attachment
mechanism is an **OPEN item** owned by Story B5 (external-refresh /
enterprise routing — `DW-B5-3` in the station's `deferred-work-ledger.md`); until it lands, per-entry
static references are the only supported route.

`netrc` remains a per-host runtime fallback, never catalog config. Nothing
credential-bearing is ever committed (`conf/local/**` + `conf/**/*credentials*`
are gitignored; the per-host key convention is documented here instead of a
tracked example file precisely because of that ignore pattern).
`kedro-catalog-check`'s credential-scoping test enforces the allowlist —
including that a JFrog-**named** key (any key containing `jfrog`/`artifactory`,
case-insensitive) is never reachable from an entry whose hostname does not
suffix-match an Artifactory host. Credentialed runs are attended-only
(NFR-2); the gate itself uses stub credentials and never touches a live
endpoint.

## Task inventory

| Task (root workspace) | What it does |
|---|---|
| `kedro-test` | Wave A deterministic gate (AD-11): runs both halves of the suite, `pyforge-atlas-test` and `pyforge-atlas-live-test` — `pyforge.atlas` + `pyforge.warden` + `kedro_dagster` import smokes, the Kedro bootstrap/session seam on the dotted package, scaffold-layout invariants (also collects `tests/unit/catalog/`) |
| `kedro-catalog-check` | Wave A gate 2 (Story A2, AD-11): `pytest src/shared/packages/pyforge-atlas/tests/unit/catalog -q` — offline catalog resolution w/ stub credentials, no-inline-IO + AD-1 meta-tests, naming/layer/TTL/path conventions, the 27 override points (26 live + 1 reserved), per-host credential scoping |
| `pyforge-atlas-bootstrap` | Story 21.1 (CAP-1): fresh-clone Kedro bootstrap — creates the `stores/{vdb,osv}` dirs + a credentials stub, then runs nine pipelines (Story 38.1: with `semantic_packages`) as one combined `kedro run --pipelines <list>` under `PYFORGE_ATLAS_DATA_ROOT` (see the section above) |
| `pyforge-atlas-build-conda` | conda package via `pixi build` (pixi-build-python wraps the hatchling wheel) |
| `pyforge-atlas-build-dist` | wheel + sdist via `python -m build --no-isolation` |
| `pyforge-atlas-build` | both of the above |
