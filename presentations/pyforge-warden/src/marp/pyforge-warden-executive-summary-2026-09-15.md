---
marp: true
paginate: true
size: 16:9
title: Warden — Executive Summary
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:26px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  a { color:#c22a10; }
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

WARDEN · `pyforge-warden`
**Six axes by identity · four live · one exit code**

# Catch risky dependencies before they ship.

### One gate. Both Python ecosystems.

A single CI gate for both Python worlds — **PyPI** applications and the **conda / conda-forge** scientific, analytics and ML/AI data stacks. Four live axes — unused dependencies, known and exploited CVEs, risky licenses, unsupported versions — and one honest verdict: risky merges blocked, a pass never faked. Provenance and maintenance are named and unbuilt. As of <span data-fact="tree_commit_date">2026-11-28</span>.

<!-- Executive one-slide summary. Warden is a CI dependency-trust gate covering both Python ecosystems. -->

---

## Why it matters — three outcomes

**Cover both worlds · PyPI + conda-forge**
Application Python **and** the scientific / ML / AI data stack — one gate covers both, with pluggable engines (deptry, osv-scanner with the KEV and EPSS feeds, license-expression, the end-of-life tiers) behind one report.

**Four live axes · every dependency risk**
Hygiene and security gate by default; license and currency gate when configured and feed a visible `warn` when not. Anything unassessed reads `indeterminate` — never silently green.

**Trust at scale · auditable, fleet-wide**
Schema-validated reports, a CycloneDX SBOM and expiring, committed waivers — one verdict per repo across an operator-designated fleet, without ever writing your source.

---

## The numbers

| Metric | Value |
| --- | --- |
| Capabilities shipped in the Spec | **<span data-fact="caps_shipped">29</span>** |
| Stories done in the tracked ledger | **<span data-fact="stories_done_total">97/97</span>** |
| Recipe manifests its extractor is held against | **<span data-fact="recipes_count">7872</span>** |
| Writes to your host or source | **never** |

---

<!-- _class: lead -->

## Honest by design — no false greens

Warden refuses to fake a pass. If it can't prove your dependencies are safe, it fails — until you pin them, formally accept the risk on a clock, or explicitly run `--warn-only`.

**An honest "not verified" beats a false "all clear."**

Warden · module `pyforge.warden` · dist `pyforge-warden`

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-11-28</span> · <span data-fact="cfe_skill_version">8.106.6</span> · <span data-fact="bmad_core_version">6.12.2</span> · <span data-fact="fleet_epics_done_total">582/600</span> · <span data-fact="fleet_stories_done_total">2017/2047</span>
