---
marp: true
paginate: true
size: 16:9
title: Governed Analytics — Executive Summary
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:24px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  section.part { background:#201e1d; color:#f3f2f2; }
  section.part h1, section.part h2, section.part strong { color:#f3f2f2; }
  table { font-size:.62em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:5px 9px; }
  ul { font-size:.86em; }
---

<!-- _class: lead -->

PYFORGE PRODUCT · A SPEC UNIT OF STEWARD · `pyforge-governed-analytics` · planned, not approved

# Governed Analytics

Governed notebooks, pipelines and dashboards on the estate's own OpenShift, built from locked conda-forge packages with **zero Helm** — and a product the next estate can take as it is.

---

## The problem

- Data scientists, engineers and analysts need notebooks, pipelines and dashboards **inside** a regulated estate: no public pulls, no privileged pods, no in-cluster databases.
- Every estate that tries rebuilds the same stack by hand, and bakes its own hosts, groups and buckets into the code.
- Nothing proves, after a deploy, that each user journey still works.

---

## What it is

| Users meet | Built on |
|---|---|
| One corporate sign-in, tiles by group | Django portal, oauth2-proxy |
| Notebooks on pinned environments, apps shared by group | JupyterHub, jhub-apps, nebi catalogue |
| Pipelines the enterprise scheduler starts, with lineage | Airflow 3, AutoSys, OpenLineage to S3 |
| Dashboards with roles from groups | Superset 6.1 |
| Agent skills fetched after a device sign-in | skillsctl |
| Which packages run in each pod | package inventory from every image's manifest |

---

## Two mandates, one boundary

- **Deploy here:** OpenShift `restricted-v2`, managed PostgreSQL, StorageGRID S3, managed Redis, JFrog remotes, GitHub Enterprise, AutoSys, the corporate IdP.
- **Stay a product:** the core names no estate. Every host, group, bucket and claim stands in **one overlay**, checked against a schema; a boundary check refuses an estate value anywhere else.
- Topology is chosen by overlay components, never by runtime flags.
- **Three profiles, one core:** base, estate and a **desktop** profile, where a developer runs every Wave 1–2 service from pixi alone: SQLite, a local cache, a folder store, files for lineage.

---

## The decisions the operator locked

| # | Decision |
|---|---|
| 1 | Generic corporate OIDC; Keycloak only as an optional overlay |
| 2 | Device grant (RFC 8628) for CLIs; flat `groups`, mapped by one setting |
| 3 | Zero Helm: one pixi-on-UBI9 Containerfile and `oc apply -k` |
| 4 | Two namespaces, a single-namespace fallback; user code isolated in both |
| 5 | AutoSys starts Airflow 3 runs; an optional idempotent proxy |
| 6 | GitHub Enterprise for notebooks; an optional PostgreSQL git remote |
| 7 | Airflow assets and an S3 lineage sink; an optional bounded receiver |
| 8 | skillsctl first; agent frames later |
| 9 | Superset 6.1 from the local `superset` 6.1.0 recipe; hybrid lock if that recipe is withdrawn |
| 10 | A desktop developer profile for Waves 1–2: Linux, macOS, Windows through WSL2 |

---

## The road

| Wave | Delivers |
|---|---|
| 0 | Locked supply chain; the acceptance harness and admission tests |
| 1A–1E | Local channel and zot; gateway and nebi; skillsctl; portal and inventory; optional git remote |
| 2A–2D | Notebooks and apps; pipelines; optional AutoSys proxy; dashboards |
| 1A–2D | The desktop profile, beside each service as it lands |
| 3A–3B | Agent frames; provenance (follow-ons) |

Twelve epics and forty Stories make the first release; two outline Stories follow it.

---

## Proved by its users' journeys

- Every journey is written as Gherkin scenarios and runs against `--target` of `ci`, `microshift`, `deployed-test`, `deployed` or `local`.
- `local` runs every scenario the desktop can prove, and lists each estate-only one it skips.
- Each runtime switch is tested **on and off**; production defaults are off with the legacy path intact.
- After every deploy, the same suite runs read-only against the estate: the automated user and functional tests the operator asked for.

---

<!-- _class: part -->

## What the operator decides next

The Stories are approved. Name, namespaces, CI admission, IAM identities and feedstock HOLD are recorded. The release yes stays held until CI is green and the companion recipes pull request then this plan's pull request merge.

Nothing is built, published or deployed until then.

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-28</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">657/773</span> · <span data-fact="fleet_stories_done_total">2395/2958</span>
