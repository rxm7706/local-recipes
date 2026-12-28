---
marp: true
paginate: false
size: 16:9
title: Governed Analytics — Infographic
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:15px; line-height:1.35; padding:26px 40px 22px; justify-content:flex-start; }
  h1 { letter-spacing:-0.02em; color:#201e1d; margin:0 0 .15em; font-size:1.75em; }
  h2 { letter-spacing:-0.01em; color:#c22a10; margin:.45em 0 .2em; font-size:1em; text-transform:uppercase; }
  p { margin:.3em 0; }
  strong { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .25em; }
  table { display:table; font-size:.74em; border-collapse:collapse; width:100%; margin:0; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:1px 6px; }
  .cols { display:grid; grid-template-columns:1.1fr 1fr; gap:24px; }
---

PYFORGE PRODUCT · `pyforge-governed-analytics` · planned, not approved

# Governed Analytics — the road and what it touches

<div class="cols">
<div>

## The wave road

| Wave | Delivers | Users meet |
|---|---|---|
| **0** | locked supply chain, harness, admission | — |
| **1A** | local channel on S3, zot for bundles | — |
| **1B** | oauth2-proxy gateway, nebi catalogue | team environments |
| **1C** | skillsctl | agent skills after a device sign-in |
| **1D** | portal, package inventory | one sign-in, tiles, what runs |
| **1E** | PostgreSQL git remote (optional) | git that never leaves the cluster |
| **2A** | JupyterHub, jhub-apps, theme | notebooks, apps shared by group |
| **2B** | Airflow 3, OpenLineage to S3 | pipelines AutoSys starts |
| **2C** | AutoSys proxy (optional) | retries that start one run |
| **2D** | Superset 6.1 | dashboards, roles from groups |
| **1A–2D** | desktop profile | every Wave 1–2 service on one computer |
| **3A** | agent frames (follow-on) | skills over read-only MCP |
| **3B** | provenance (follow-on) | digest, manifest, lineage per workload |

Each wave's journeys run on `ci`, `microshift`, `deployed-test`, `deployed` and `local`. Every switch is tested on and off, and ships off.

</div>
<div>

## The integration points

| Service | Reached by | Waves |
|---|---|---|
| Managed PostgreSQL | TLS verify-full, a role per DB | 1B 1D 1E 2A 2B 2D |
| StorageGRID S3 | HTTPS, CA bundle, keys per prefix | 0 1A 1D 2A 2B |
| Managed Redis | `rediss://`, ACL; `/0`–`/3` | 1B 1D 2D |
| OpenShift 4.x | `oc apply -k`, `restricted-v2` | all |
| JFrog Artifactory | token; Conda, PyPI, npm, Go | 0 |
| GitHub Enterprise | HTTPS or SSH | 2A 2B |
| AutoSys | client-credentials JWT | 2B 2C |
| Corporate OIDC IdP | PKCE, device grant, flat groups | 1B–3A |

On the **desktop**, SQLite, a local cache, a folder store and file lineage stand in for PostgreSQL, Redis and S3.

## The boundary

The core names no estate: hosts, groups, buckets and claims sit in **one overlay**, checked by schema. Topology is an overlay component, never a switch. Base, estate and desktop are three profiles over one core.

## Status

Planned and reviewed. The Stories are approved. Nothing is built, published or deployed until the operator gives the release yes, which stays held.

</div>
</div>

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-28</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">657/773</span> · <span data-fact="fleet_stories_done_total">2395/2958</span>
