---
marp: true
paginate: true
size: 16:9
title: Doctor — check the vitals, keep the ecosystem alive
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

DOCTOR · The Physician · PyForge Guild · Dream: `docs/dreams/pyforge-doctor.md`

# check the vitals.<br>keep the ecosystem alive.

Doctor is the **health and diagnostics authority** of the factory — sound machinery before the run, a finger on the fleet's pulse after the ship, and the standing verdict on every other station's artifacts. Its instruments already exist across conda_forge_atlas and Warden; **Doctor is the consolidation.**

| Role | Motto | Before | After |
| --- | --- | --- | --- |
| Health authority | "Check the vitals. Diagnose the fault. Keep the ecosystem alive." | pre-flight diagnostics | continuous fleet monitoring |

---

<!-- _class: dark -->

## Act I

# The Physician

Verify the machinery is sound **before** the factory runs; keep monitoring the shipped estate **afterward** — diagnosing faults early, prescribing the fix before an outage.

---

## Preventive vigilance

A fault caught in triage is **cheaper than one caught in production**.

The self-check runs before the factory spins — a missing engine fails fast, never mid-build; an unscoped credential is reported before anyone's run needs it.

---

## Continuous pulse

Never one-and-done. Once packages ship, Doctor keeps watching — **staleness, new advisories, abandonment, adoption, upstream lag** — surfacing regressions the moment they appear.

---

<!-- _class: dark -->

## Act II

# The practice

The verbs and their CLI.

---

## The duties

| Duty | When | What |
| --- | --- | --- |
| **Pre-flight diagnostics** | before the factory spins | engines, environment hygiene, plan durability |
| **Fleet monitoring** | continuously, post-ship | staleness and advisories by default; abandonment, adoption, upstream lag on request |
| **Remediation guidance** | on every diagnosis | partitioned, ranked prescriptions with a named root cause |

```
pyforge doctor check --env --engines
pyforge doctor monitor --fleet --watch staleness,cve
pyforge doctor diagnose --target <feedstock> --prescribe
```

---

<!-- _class: dark -->

## Act III

# Organs that already beat

Doctor is the **consolidation of instruments the factory already runs** — not an invention from scratch.

---

## Existing instruments

**The conda_forge_atlas health surface** — `feedstock-health` · `staleness-report` · `behind-upstream`.
**The conda_forge_atlas advisory and lifecycle watch** — `cve-watcher` · `release-cadence` · adoption.
**Warden's engine self-check** — called as a library, never re-implemented.

One bedside manner over all of them.

---

## Prescriptions, not reports

Doctor never stops at a finding. With `--prescribe`, every finding lands in **actionable, blocked or accepted-risk**; the actionable set is ranked — KEV first, then EPSS, then the smaller upgrade lag — and each prescription names its **root cause** and, when known, the next safe version.

---

## The standing verdict

The station that builds an artifact is never the final word on it.

| Subject | What Doctor judges |
| --- | --- |
| **The Marshal's row** | durability, plan regression, false-green stories, forward dependencies, chain completeness |
| **The chain** | requirement arrows, frozen paths, capability-ledger rows, the writer lock |
| **The estate and the decks** | steward's CI surfaces, the Pages site, herald's decks and docs pages |

```
python -m pyforge.doctor.sources writer-lock --json
```

---

## Operability, not policy

| Exit | Means |
| --- | --- |
| `0` | no failing finding — a warn never moves the exit |
| `2` | a failing finding, a usage error or a refused actuator |
| `130` | interrupted |

Findings stay **advisory** or become Warden inputs — never a second PR gate, never a false green.

---

<!-- _class: lead -->

## The creed

# Check the vitals. Diagnose the fault. Keep the ecosystem alive.

The factory only stays autonomous if something is always watching its health.

Doctor · PyForge Guild · Dream to Code

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2341/2816</span>
