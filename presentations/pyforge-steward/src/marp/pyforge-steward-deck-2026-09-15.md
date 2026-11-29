---
marp: true
paginate: true
size: 16:9
title: Steward — provision the line, keep the lights on
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:26px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead h3, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  section.dark { background:#201e1d; color:#f3f2f2; }
  section.dark h1, section.dark h2, section.dark h3, section.dark code { color:#f3f2f2; }
  section.dark strong { color:#ec3013; }
  hr { border:none; border-top:3px solid #201e1d; margin:.4em 0; }
  table { font-size:.78em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:6px 10px; }
---

<!-- 01 · Cover -->

STEWARD · The Provisioner · PyForge Guild · Dream: `docs/dreams/pyforge-steward.md`

# provision the line.<br>keep the lights on.

Steward runs **the estate the factory stands on** — Mason ships artifacts and stops at the registry, Doctor observes and prescribes, **Steward provisions, deploys and operates**. It owns Deployment & Operations, the lifecycle stage where Privilege Drift lives.

| Role | Motto | Owns | Answers |
| --- | --- | --- | --- |
| The estate | "Provision the line. Hold the keys. Keep the lights on." | the estate · keys · Pages | Privilege Drift |

---

<!-- _class: dark -->

## Act I

# The Provisioner

The Implementation view names **Deployment & Operations** a first-class lifecycle stage — Steward is the station that runs it.

---

## Privilege drift

**No privilege outlives its deployment.**

The case the Spec names: a registry API key attached to every outbound request regardless of host. A Doctor finding, **a Steward fix**, and a named regression test that keeps it closed.

---

## Budgets are governance

A **machine-readable ceiling** — `steward budget set --cap 1500usd/month` in the contract's example — validated before it is written. `budget check` answers not-configured until a metered spend source exists: **"no data" is never a pass.**

---

<!-- _class: dark -->

## Act II

# The duties

One CLI, one result shape, one exit-code owner.

---

## The duties and the CLI

| Group | Duties |
| --- | --- |
| **Provision** | provision · estate · init · setup · initrepo · validate-fast · shell-init · session · workspace |
| **Deploy** | pages · deploy (perimeter, static, nic) · catalog |
| **Hold the keys** | keys · restore · revoke · guards |
| **Measure** | budget · ci · preflight · ledger-query · track · measure · sync · load · passport · glass · quarantine |
| **Keep current** | upgrade · suite · cutover |

```
steward init --profile desktop
steward provision --env pyforge-guild
steward keys rotate --scope S --new-identity P
steward budget set --cap 1500usd/month
steward pages deploy --dry-run
```

---

<!-- _class: dark -->

## Act III

# Run by verbs

Every estate chore is **a named duty that returns evidence.**

---

## The estate, run by verbs

**`steward pages`** — the Pages site through one workflow, deployed only when the built tree changed.
**`provision` · `estate`** — any pixi environment by name; the pins moved on one policy with a cadence gate.
**Routing** — every duty inherits one resolver in `_http.py`; air-gap parity is a failing check on the platform.

---

## Deploy services, not artifacts

The differentiator versus Mason: **Mason's job ends when the artifact reaches the registry. Steward's starts there** — the Pages site, the platform on its chart with an OpenShift overlay, NKP on kind next: hardened, budgeted, keyed, observed and answered-for when it breaks.

---

<!-- _class: lead -->

## The creed

# Nothing the factory needs is missing. Nothing it no longer needs stays privileged.

Provision the line. Hold the keys. Keep the lights on.

Steward · PyForge Guild · Dream to Code

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-11-28</span> · <span data-fact="cfe_skill_version">8.106.6</span> · <span data-fact="bmad_core_version">6.12.2</span> · <span data-fact="fleet_epics_done_total">582/600</span> · <span data-fact="fleet_stories_done_total">2017/2047</span>
