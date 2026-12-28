---
title: "Package inventory and CEP-13 recipe specs: pyforge-governed-analytics"
status: draft
created: "2026-12-28"
updated: "2026-12-28"
produced_by: "bmad-agent-architect (Winston), with conda-forge-expert knowledge; companion of the architecture spine"
sources:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/seed-brd-nebari-ocp-path-a-zero-helm.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-governed-analytics/research/research-governed-analytics-stack/research-governed-analytics-stack.md
---

# Package inventory and CEP-13 recipe specs

The BRD's § 10 inventory, one row per package (48), with the source each image takes. Versions on conda-forge and PyPI were read on
2026-12-28 (research Q1 table and its source appendix). **Who writes the recipes:** the companion recipes PR,
`recipes(governed-analytics): conda-forge supply-chain recipes for the 48-package inventory`, from its own worktree
(`governed-analytics-recipes`); this planning PR touches nothing under `recipes/` (operator steer 4). **Lagging feedstocks:** where
conda-forge carries a version below the floor, the companion PR adds a local recipe at the pinned version, and the feedstock bump is an
operator call (operator ruling; pyforge-governed-analytics:AD-22).

**Source keys.** `cf` — conda-forge at or above the floor. `local-pin` — local recipe at the pinned version because the feedstock lags
(feedstock bump = operator call). `local-new` — no conda-forge package; a new local recipe. `local-src` — built from vendored source
(pyforge-governed-analytics:AD-23). `hybrid` — PyPI through JFrog in the image's lock (pyforge-governed-analytics:AD-8). `verify` — the lookup failed; recheck before Wave 0 closes.

## The 48 packages

| # | Package | Wave | conda-forge | PyPI | Floor / pin | Source | This repo's recipe today | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | `pixi` | 0 | 0.87.0 | n/a | ≥0.87 | cf | 0.87.0 | |
| 2 | `rattler-build` | 0 | 0.82.0 | n/a | ≥0.82 | cf | 0.81.0 (stale) | |
| 3 | `rattler-index` | 0 | 0.34.12 | n/a | ≥0.34 (`s3` subcommand) | cf | — | |
| 4 | `git` | 0 | 2.56.1 | n/a | — | cf | — | |
| 5 | `oauth2-proxy` | 1B, 2B | 7.15.6 | n/a | ≥7.15 | cf | — | `--oidc-groups-claim`, `--skip-jwt-bearer-tokens` |
| 6 | `zot` | 1A | — | n/a | ==2.1.24 | local-new | — | BRD's 2.1.2 superseded; Go, minimal build |
| 7 | `nebi` | 1B | 0.16 | n/a | ==0.16 | cf if `linux-64` exists, else local-src | — | BRD OQ-04: verify `linux-64`; alpha |
| 8 | `skillsctl` | 1C | — | 0.3.1 | ≥0.3.1 | local-new (refresh) | 0.2.4 (stale) | Go + gRPC |
| 9 | `django-waffle` | 1D | 4.1.0 | 6.0.0 | ==6.0.0 | local-pin | — | feedstock lags two majors |
| 10 | `django-allauth` | 1D | 65.23.4 | 65.23.4 | ≥65.23 | cf | 65.23.1 (stale) | |
| 11 | `django-storages` | 1D | 1.14.6 | 1.14.6 | — | cf | 1.14.6 | |
| 12 | `redis-py` | 1D, 2D | 8.2.1 | 8.2.1 | — | cf | 8.1.0 (stale) | |
| 13 | `python-kubernetes` | 1D | 37.0.3 | 37.0.3 | — | cf | "1.37.4" (name/version mismatch) | |
| 14 | `dulwich` | 1E | 1.2.22 | 1.2.22 | — | cf | 1.2.22 | |
| 15 | `pygit2` | 1E | 1.21.1 | 1.21.1 | — | cf | 1.21.0 (stale) | |
| 16 | `jupyterhub` | 2A | 6.3.0 | 6.3.0 | ≥6.3,<7 | cf | 6.2.0 (below floor) | |
| 17 | `jupyterhub-singleuser` | 2A | 6.3.0 | 6.3.0 | ≥6.3,<7 | cf | 6.2.0 (below floor) | output of the jupyterhub feedstock |
| 18 | `configurable-http-proxy` | 2A | 5.4.0 | n/a | ≥5.4 | cf | 5.3.0 (stale) | split Deployment (pyforge-governed-analytics:AD-9) |
| 19 | `oauthenticator` | 2A | 17.6.0 | 17.6.0 | ≥17.4.0 (17.6 pinned) | cf | 17.6.0 | CVE-2026-33175 |
| 20 | `jupyterhub-kubespawner` | 2A | 7.2.1 | 7.2.1 | — | cf | 7.2.1 | |
| 21 | `jhub-apps` | 2A | 2026.11.1 | 2026.11.1 | ≥2026.11.1 | cf (vendored only if the 4-gate rubric says) | 2026.11.1 | needs `jhsingle-native-proxy ≥0.8.2` |
| 22 | `jupyterlab-jhub-apps` | 2A | — | 0.3.1 | ==0.3.1 | local-new | 0.3.1 | |
| 23 | `nebari-jupyterhub-theme` | 2A | — | 2024.7.1 | ==2024.7.1 | local-new | 2024.7.1 | |
| 24 | `jupyterlab` | 2A | 4.7.0 | 4.7.0 | ≥4.3 | cf | 4.7.0 | |
| 25 | `ipykernel` | 2A | 7.4.0 | 7.4.0 | — | cf | 7.4.0 | |
| 26 | `jupyterlab-git` | 2A | 0.55.0 | 0.55.0 | — | cf | 0.55.0 | |
| 27 | `nbdime` | 2A | 4.0.4 | 4.0.4 | — | cf | 4.0.4 | |
| 28 | `nbstripout` | 2A | 0.9.2 | 0.9.2 | — | cf | 0.9.1 (stale) | git filter in image (pyforge-governed-analytics:AD-11) |
| 29 | `boto3` | 2A | 1.45.8 | 1.45.8 | — | cf | 1.45.0 (stale) | |
| 30 | `s3fs` | 2A | 2026.9.0 | 2026.9.0 | — | cf | 2026.9.0 | |
| 31 | `httpx` | 2A, 2B | 0.29.0 | 0.29.0 | — | cf | 0.29.0 | |
| 32 | `psycopg2` | 1–2 | 2.9.13 | 2.9.13 | — | cf | 3.3.10 (a psycopg 3 number under the psycopg2 name) | companion PR reconciles |
| 33 | `cryptography` | 2B, 2D | 51.0.1 | 51.0.1 | — | cf | 51.0.1 | |
| 34 | `apache-airflow` | 2B | 3.4.1 | 3.4.1 | ≥3.4.1,<4 | cf | 3.3.0 (below floor) | |
| 35 | `apache-airflow-providers-cncf-kubernetes` | 2B | 12.1.0 | 12.1.0 | ≥11.0.0 | cf | 12.0.0 | BRD's ≥10.17.0 superseded (CVE-2026-120353) |
| 36 | `apache-airflow-providers-fab` | 2B | 3.12.1 | 3.12.1 | ≥3.11.2 | cf | 3.12.0 | upgrade with core |
| 37 | `apache-airflow-providers-openlineage` | 2B | 2.21.2 | 2.21.2 | ≥2.21.2 | cf | 2.20.0 (below floor) | |
| 38 | `apache-airflow-providers-amazon` | 2B | 9.23.0 | 9.43.0 | ==9.43.0 | local-pin | — | feedstock lags; `S3ArchiveDagBundle` and remote logs |
| 39 | `apache-airflow-providers-postgres` | 2B | 7.1.2 | 7.1.2 | — | cf | 7.1.2 | |
| 40 | `apache-superset` | 2D | — (feedstock stale) | 6.1.0 | ==6.1.0 | hybrid | 4.1.2 (vulnerable) | companion PR must not ship 4.1.2 for this product |
| 41 | `authlib` | 2D | 1.10.0 | 1.10.0 | — | cf | 1.9.11 (stale) | |
| 42 | `gunicorn` | 2D | 27.0.1 | 27.0.1 | — | cf | 27.0.1 | |
| 43 | `gevent` | 2D | 26.9.0 | 26.9.0 | — | cf | 26.9.0 | |
| 44 | `celery` | 1, 2D | 5.7.0 | 5.7.0 | — | cf | 5.7.0 | |
| 45 | `pyarrow` | 2D | lookup timed out | 27.0.0 | — | verify (cf expected) | 25.0.0 | recheck before Wave 0 closes |
| 46 | `pillow` | 2D | 13.0.0 | 13.0.0 | — | cf | 13.0.0 | |
| 47 | `nebari-frames` | 3A | 0.1.12 | — | ≥0.1.12 | cf | 0.1.8 (stale) | |
| 48 | `provenance-collector` | 3B | — | n/a | pinned commit | local-new (local-src) | — | from the vendored upstream |

**Counts.** `cf` 39 (one, nebi, conditional on `linux-64`); `local-new` 5 (zot, skillsctl, jupyterlab-jhub-apps,
nebari-jupyterhub-theme, provenance-collector; 6 if nebi's `linux-64` build is missing); `local-pin` 2 (django-waffle,
providers-amazon); `hybrid` 1 (apache-superset); `verify` 1 (pyarrow). 39 + 5 + 2 + 1 + 1 = 48. Six packages are absent from conda-forge (zot, skillsctl,
jupyterlab-jhub-apps, nebari-jupyterhub-theme, apache-superset at 6.1, provenance-collector).

**Feedstock bumps owed as operator calls:** django-waffle 4.1.0 → 6.0.0; apache-airflow-providers-amazon 9.23.0 → 9.43.0; and
proposing apache-superset 6.1.0 and zot to conda-forge. None is opened without the operator's ask.

## Additions the plan needs beyond the 48

The BRD's 48 cover the runtime; the plan also needs these (all checked on conda-forge as packages that exist; versions are fixed in
Wave 0's locks):

| Package | Why | Expected source |
|---|---|---|
| `apache-airflow-providers-standard` | floor ≥1.22.0 (pyforge-governed-analytics:AD-17) | cf |
| `apache-airflow-providers-common-sql` | floor ≥3.0.0 (pyforge-governed-analytics:AD-17) | cf |
| `jhsingle-native-proxy` | jhub-apps ≥0.8.2 | cf |
| `openlineage-python` | file transport | cf |
| `pytest`, `pytest-bdd`, `pytest-playwright`, `playwright` | harness (pyforge-governed-analytics:AD-13) | cf |
| `pytest-rerunfailures`, `pytest-xdist` | retries, parallel | cf |
| `axe-playwright-python` | a11y | verify; local-new if absent |
| `k6` | load | cf |
| Keycloak, MicroShift container images | CI only (pyforge-governed-analytics:AD-14, pyforge-governed-analytics:AD-15) | internal registry mirror; never deployed to the estate |

**Desktop profile additions (operator steer 5; pyforge-governed-analytics:AD-25 to pyforge-governed-analytics:AD-28).** Never in an estate image; only in the product's desktop pixi
environments. Each was checked on conda-forge on 2026-12-28 (research Q9).

| Package | Why | Version | Expected source |
|---|---|---|---|
| `process-compose` | orchestrates the desktop processes (pyforge-governed-analytics:AD-27) | 1.124.0 | cf (not on PyPI) |
| `caddy` | optional front door on `localhost:8000` | 2.11.9 | cf |
| `rattler-index` | indexes the folder channel (`rattler-index fs`) | 0.34.12 | cf |
| `django-environ` | the settings reader (pyforge-governed-analytics:AD-26) | 0.14.0 | cf (dj-database-url lags at 1.3.0 against 3.2.0 on PyPI, so it is not used) |
| `django-oauth-toolkit` | option B: the portal as a local OIDC provider (pyforge-governed-analytics:AD-28) | 3.4.2 | cf |
| `configurable-http-proxy` | the hub's bundled proxy on the desktop | 5.4.0 | cf (already in the 48) |
| `moto` | optional S3-API parity | 5.2.7 | cf |
| `postgresql` | optional parity process | the estate's major, never raised to clear a solve | cf |
| `sqlite` | the metadata store of each service | 3.55.0 | cf |

## CEP-13 recipe specs (for the companion recipes PR)

Specs, not recipes: the companion PR writes the `recipe.yaml` files. Every recipe is `schema_version: 1`, builds `linux-64`, carries a
license file, and a test that runs the binary or imports the module.

**zot 2.1.24 (`local-new`).** Source: the upstream release tarball at tag `v2.1.24`, sha256 pinned. Build: `go-nocgo`, `make` the
minimal binary for the target OS and arch, install to `$PREFIX/bin/zot`. Tests: `zot --version` prints 2.1.24; `zot verify` on a
sample config. License: Apache-2.0. Note: hold below the next major (storage migration; pyforge-governed-analytics:AD-5).

**skillsctl 0.3.1 (`local-new`, refresh of 0.2.4).** Source: the upstream tag. Build: Go, `CGO_ENABLED=0`; install server and CLI.
Tests: `skillsctl --version`; `skillsctl --help` lists `login`. Note: the PyPI distribution of the same name ships the binary; the recipe
builds from source.

**django-waffle 6.0.0 (`local-pin`).** Source: the PyPI sdist 6.0.0. `noarch: python`; `pip install . --no-deps --no-build-isolation`.
Host: `python`, `pip`, `setuptools`. Run: `python`, `django` at the version range of the 6.0.0 metadata. Tests: `import waffle`;
`pip check`.

**apache-airflow-providers-amazon 9.43.0 (`local-pin`).** Source: the PyPI sdist. `noarch: python`. Run dependencies from the
9.43.0 metadata, with `apache-airflow >=3.4.1`. Tests: import of the S3 hook and the archive bundle class; `pip check`.

**jupyterlab-jhub-apps 0.3.1 and nebari-jupyterhub-theme 2024.7.1 (`local-new`, recipes exist here).** Keep as they are; the
companion PR confirms each builds and tests against jupyterlab 4.7 and jupyterhub 6.3.

**provenance-collector (`local-src`).** Source: the vendored upstream at the commit in `UPSTREAM.lock.yaml`. Build per its language;
tests: `--help`, and a dry run that reads a fixture namespace. The upstream repository is named in the BRD (`provenance-collector-pack`).

**nebi 0.16 (`local-src`, only if conda-forge has no `linux-64`).** Source: the vendored upstream at its 0.16 tag. Build: Go, static.
Tests: `nebi --version`; `nebi serve --help`.

**apache-superset 6.1.0 (`hybrid`, no recipe).** The `ga-superset` image's `pixi.toml` lists the compiled dependencies from conda-forge
and `apache-superset = "==6.1.0"` under `[pypi-dependencies]`; the JFrog PyPI remote serves it. The local recipe at 4.1.2 is not used by
this product.
