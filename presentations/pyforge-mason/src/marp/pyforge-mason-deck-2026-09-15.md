---
marp: true
paginate: true
size: 16:9
title: Mason — we forge the blocks, we ship the structure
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

MASON · The Artisan · PyForge Guild · Dream: `docs/dreams/pyforge-mason.md`

# we forge the blocks.<br>we ship the structure.

Mason is the **practical builder** of the factory — once Atlas has mapped the landscape and Warden has cleared the perimeter, Mason binds raw software ingredients into **concrete, production-ready structures**. Behind the persona stands an installable CLI, `pyforge mason`, over the `conda-forge-expert` craft.

| Role | Motto | Grammar | The craft |
| --- | --- | --- | --- |
| Package artisan | "We forge the blocks. We bind the environment. We ship the structure." | <span data-fact="mason_verbs">recipe, package, environment, self-check</span> | `conda-forge-expert`, wrapped and never forked |

---

<!-- _class: dark -->

## Act I

# The Artisan

After the map and the perimeter comes the binding: **raw ingredients into unyielding structures.**

---

## Dual-ecosystem mastery

**PyPI and Conda are complementary building blocks, not rivals.**

PyPI for fast pure-Python agility — a wheel and sdist through PEP 517. Conda for heavy analytics, compiled C-extensions and hardware-accelerated platforms — a v1 `recipe.yaml` for conda-forge, a `.conda` from `pixi build` for a channel. Mason works both sides of the wall as one craft.

---

## Structural integrity

Mason rejects brittle runtime environments. Everything is **deterministic, binary-compatible, reproducible** — developer needs converted into unyielding cross-platform structures.

---

<!-- _class: dark -->

## Act II

# The craft

Recipes, releases, and environment binding.

---

## The three crafts

| Craft | What it is |
| --- | --- |
| **Recipe crafting** | v1 `recipe.yaml` — generated, validated, built, diagnosed and submitted through the wrapped `conda-forge-expert` craft |
| **Library distribution** | one manifest → wheel, sdist **and** conda package; shipped to TestPyPI, PyPI, a channel and conda-forge in one motion |
| **Environment binding** | pip and conda dependencies resolved by conda-lock into one lockfile, with a staleness check for CI |

```
mason recipe build recipes/<name>
mason package --ship pypi,conda-forge
mason environment lock --output conda-lock.yml --platform linux-64,osx-arm64,win-64
```

---

<!-- _class: dark -->

## Act III

# The forge today

Not a vision — an **installable CLI** over the AI-assisted conda-forge packaging factory behind this repo.

---

## A working forge

`pyforge mason` installs anywhere pixi does · the recipe verbs carry the staged-recipes lifecycle from generation to PR submission through the craft · engines found on PATH, never downloaded · gotchas numbered to G<span data-fact="groundtruth_gotcha_max">131</span> in `conda-forge-expert` <span data-fact="cfe_skill_version">8.106.6</span> · campaigns as parameterized waves: refresh, platform expansion, failure remediation.

---

## Ship to both worlds

One release, two registries — the wheel lands on PyPI after a TestPyPI rehearsal, the recipe goes to conda-forge as a pull request, and Mason reports it **pending** until the reviewers act. One lockfile serves every platform. **Downstream usability, maximized.**

---

<!-- _class: lead -->

## The creed

# We forge the blocks. We bind the environment. We ship the structure.

The hand that builds is never the gate that judges: Warden decides whether shipping was allowed, and Herald proclaims what shipped.

Mason · PyForge Guild · Dream to Code

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-11-29</span> · <span data-fact="cfe_skill_version">8.106.6</span> · <span data-fact="bmad_core_version">6.12.2</span> · <span data-fact="fleet_epics_done_total">586/604</span> · <span data-fact="fleet_stories_done_total">2022/2052</span>
