---
marp: true
paginate: true
size: 16:9
title: Steward — Executive Summary
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:26px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead h3, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  hr { border:none; border-top:3px solid #201e1d; margin:.4em 0; }
  table { font-size:.8em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:6px 10px; }
---

<!-- _class: lead -->

STEWARD · The Provisioner · `docs/dreams/pyforge-steward.md`
**The estate the factory stands on**

# Provision the line. Keep the lights on.

### Mason stops at the registry. Steward starts there.

Steward owns Deployment & Operations — the lifecycle stage where Privilege Drift lives. It provisions environments and machines before anything runs, deploys services (the Pages site, the platform), owns the credential lifecycle end to end, and declares resource ceilings a machine can read. Every duty answers with evidence.

---

## Why it matters — three outcomes

**No privilege outlives its deployment**
Keys are scoped, encrypted at rest, audited, rotated and revoked; the cross-host JFROG key leak is held closed by a named regression test — a Doctor finding, a Steward fix.

**Budgets as governance, not hope**
A machine-readable ceiling, validated before it is written; `budget check` answers not-configured until a real metered spend source exists — never a fabricated pass.

**Services answered-for**
The Pages site through one workflow, the pixi estate on one pin policy, the platform on its chart — deployed, hardened, observed, and owned when they break.

---

## The numbers

| Metric | Value |
| --- | --- |
| Duties behind one CLI and one exit-code owner | **<span data-fact="steward_verbs">30</span>** |
| Pixi environments in the estate | **<span data-fact="groundtruth_pixi_envs">34</span>** |
| Capabilities shipped on the Spec | **<span data-fact="caps_shipped">199</span>** |
| Capabilities ready, next on the Spec | **<span data-fact="caps_ready">12</span>** |
| Stories done in the ticket tree | **<span data-fact="stories_done_total">665/1045</span>** |

---

<!-- _class: lead -->

## The promise

Nothing the factory needs is missing — and nothing it no longer needs stays privileged.

**Provision the line. Hold the keys. Keep the lights on.**

Steward · PyForge Guild · Dream to Code

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2341/2816</span>
