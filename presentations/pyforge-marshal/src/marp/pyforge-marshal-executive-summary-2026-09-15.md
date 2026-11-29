---
marp: true
paginate: true
size: 16:9
title: Marshal — Executive Summary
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

MARSHAL · The Commander · `docs/dreams/pyforge-marshal.md`
**Graduated autonomy a human can trust**

# Enforce the spec. Run the line.

### Validated code, not vibes.

Marshal is the BMAD-method orchestrator of the PyForge factory: specs in, validated code out, every run visible. Autonomy as a **gradient** — attended stories first, then unattended loops wrapped in verify gates and quality gates, with a hard rule that anything the agent cannot safely decide **escalates to a human** instead of being guessed.

---

## Why it matters — three outcomes

**Anti-vibe by construction**
Structural inputs only: per-story intent contracts, multi-lens adversarial review, a deterministic verify against the merged tree before every landing — and a cold-reading challenger for the specs themselves.

**Many lines, one floor**
One isolated worktree home per station, one story per station in flight, stations draining in parallel — `marshal factory drain` walks every backlog with the gates still on.

**Every run stays visible**
Run journals written before the act, run state published over one hop, sprint ledgers promoted on landing — progress is derived from facts, never hand-trusted.

---

## The numbers

| Metric | Value |
| --- | --- |
| Marshal's own stories, built by the line it runs | <span data-fact="marshal_stories_done_total">565/568</span> |
| Capabilities shipped on the Marshal Spec | <span data-fact="caps_shipped">300</span> |
| Stories done fleet-wide, every Guild station | <span data-fact="fleet_stories_done_total">2017/2047</span> |
| Epics done fleet-wide | <span data-fact="fleet_epics_done_total">582/600</span> |

---

<!-- _class: lead -->

## The promise

A story enters as an approved spec and leaves as merged, verified code — or it pauses for a human. There is no third path.

**The hand that builds must not be the gate that judges it.**

Marshal · bmad-loop + `bmad-build-auto` · PyForge Guild

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-11-28</span> · <span data-fact="cfe_skill_version">8.106.6</span> · <span data-fact="bmad_core_version">6.12.2</span> · <span data-fact="fleet_epics_done_total">582/600</span> · <span data-fact="fleet_stories_done_total">2017/2047</span>
