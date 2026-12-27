---
marp: true
paginate: true
size: 16:9
title: Doctor — Executive Summary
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

DOCTOR · The Physician · `docs/dreams/pyforge-doctor.md`
**One bedside manner over the fleet's vitals**

# Check the vitals. Keep the ecosystem alive.

### Sound machinery before the run. A finger on the pulse after the ship.

Doctor is the health and diagnostics authority of the factory: pre-flight checks so the loop never starts on broken machinery, continuous monitoring so shipped packages never rot silently, prescriptions — not bare reports — so every finding arrives with its ordered fix, and the standing verdict on every other station's artifacts. It consolidates instruments the factory already runs across conda_forge_atlas and Warden.

---

## Why it matters — the outcomes

**Fail fast, not mid-build**
A missing engine is caught in triage — before the factory spins — where it costs seconds instead of a wasted run.

**Nothing rots silently**
Staleness, new advisories, abandonment, adoption — watched across the shipped estate; regressions surface the moment they appear, not when a user hits them.

**Prescriptions, not reports**
Every diagnosis is partitioned and ranked — KEV first, then EPSS, then the smaller upgrade lag — with a named root cause and, when known, the next safe version.

**No station grades itself**
Every detector whose subject is another station's artifact is a Doctor source that imports nothing of the station it judges.

---

## The numbers

| Metric | Value |
| --- | --- |
| Tracked recipes in the estate the pulse watches | <span data-fact="recipes_count">8075</span> |
| Verbs behind one schema-validated report | <span data-fact="doctor_verbs">5</span> |
| Capabilities shipped · ready on the Spec | <span data-fact="caps_shipped">90</span> · <span data-fact="caps_ready">2</span> |
| Doctor's ticket tree, stories done | <span data-fact="stories_done_total">268/270</span> |
| Advisory overlays feeding triage | **KEV · EPSS · CWE** |

---

<!-- _class: lead -->

## The promise

The factory only stays autonomous if something is always watching its health — and knows what to do when it falters.

**Check the vitals. Diagnose the fault. Keep the ecosystem alive.**

Doctor · PyForge Guild · Dream to Code

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">656/741</span> · <span data-fact="fleet_stories_done_total">2381/2856</span>
