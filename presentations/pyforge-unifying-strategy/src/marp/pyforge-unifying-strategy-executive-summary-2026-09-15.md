---
marp: true
paginate: true
size: 16:9
title: Foundry Platform — executive summary
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:26px; }
  h1 { letter-spacing:-0.03em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.02em; color:#201e1d; }
  strong { color:#c22a10; }
  a { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#201e1d; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead h3, section.lead strong { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); color:#f3f2f2; }
  hr { border:none; border-top:3px solid #201e1d; margin:.35em 0; }
  table { font-size:.72em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:6px 10px; }
---

<!-- _class: lead -->

EXECUTIVE SUMMARY · FOUNDRY PLATFORM · STEWARD'S CHAIN · `spec-pyforge-unifying-strategy`

# Every station. One host. One estate.

PyForge's stations are each an excellent command-line tool. Foundry Platform (`src/platform/`) mounts them — **one interface, one OIDC session, one command grammar, one event backbone and one query plane** — on one web process over PostgreSQL, Redis and Kubernetes.

---

## The problem, and the shape of the answer

**The problem:** a station alone has its own verbs, its own output and its own way of being asked; nothing shares a sign-in, and no station can tell another that something happened.

**The answer:** a hub-and-spoke host carrying the Wagtail front door (Lane 1), a portal per station under `/stations/<name>/` (Lane 2), role-isolated boards (Lane 3), an MCP face per station for agents, and the `pyforge <station> <noun> <verb>` grammar. Heavy work rides Celery. The host reaches station code through `pyforge.core.station_port` and **never imports `pyforge.*`** but for one dated carve-out, allow-listed file by file (`src/platform/ingest/github_projects/` imports `pyforge.steward.keys` and `.sync`); each station's own command stays first-class.

**The mandate:** offline and regulated — schema change auditable by **database privilege**, identity revocable at the IdP, failure contained by tested invariants, broker links authenticated as well as encrypted.

---

## What an auditor can check

| Check | Result |
| --- | --- |
| `CREATE` as the application account | **refused** — the account reads and writes rows only |
| a portal call to a station | carries a **signed, audience-bound** statement through one client |
| a role revoked at the identity provider | **gone** on the next request |
| a deployed broker with an untrusted certificate | **refused** at start-up |
| run state after the workstation exits | **survives** — proven on a deployed, egress-blocked cluster |

---

## What comes next

- **Next:** a full OIDC session across the portals on a deployed cluster · the cache-eviction proof · agents following each station's skill end to end · the worker image that runs station commands in a cluster.
- **Later:** `python-foundry` regenerates each station from its foundry seed — the Dream, the initiative ticket and its memlog; this repository stays the control plane and is **never archived**.
- **Held lines:** no ninth station · no farm of services · no fourth infrastructure kind · one merge verdict (Warden; scanners as plugins) · no station command absorbed.

<span data-fact="guild_stations">8</span> stations in every form · <span data-fact="spec_capabilities">21</span> capabilities · Spec <span data-fact="spec_status">in-progress</span> · steward stories <span data-fact="steward_stories_done_total">670/1050</span> done.

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">656/741</span> · <span data-fact="fleet_stories_done_total">2381/2856</span>
