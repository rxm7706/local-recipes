---
marp: true
paginate: true
size: 16:9
title: Mason — the infographic, slide by slide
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

<!-- _class: lead -->

MASON · The Artisan Builder · `spec-pyforge-mason`

# Forge the blocks. Bind the environment. Ship the structure.

The installable face of the packaging craft, plus the half nobody else has: `mason recipe` wraps `conda-forge-expert` through one port and never forks it; `mason package` ships to PyPI **and** conda-forge in one motion; `mason environment` binds conflicting worlds into one lockfile. As of <span data-fact="tree_commit_date">2026-12-26</span>.

---

<!-- _class: dark -->

## Act I — A craft that needs a door

The craft is deep and proven — a recipe lifecycle, gotchas numbered to G<span data-fact="groundtruth_gotcha_max">132</span>, <span data-fact="groundtruth_mcp_tools">46</span> MCP tools — and on its own it lives inside one session in one repository. No single tool ships a library to both ecosystems.

**The seam:** wrap by capability, not by product. Recipe verbs are a timed subprocess through `cfe.py`; `package` and `environment` are built natively, because nothing in the craft builds a wheel, uploads to an index or orchestrates a lock.

---

## The contract at a glance

| Holds | What it means |
| --- | --- |
| **The kernel** (CAP-1 … CAP-7) | one port, the recipe face, the dual ship, the lockfile, the CLI contract, distribution, and the seam proven by tests |
| **The estate** (CAP-18 … CAP-27) | the recipe mirror, its metadata and campaigns, the machine-checked catalog, the craft's own machinery |
| **The floor and the skills** (CAP-28, 29, 30, 32, 33, 34) | one diff ref, pixi uncapped, Mason's own skill tier, the craft's validation made honest |
| **Reach** (CAP-36, CAP-37) | a factory-island build, and three sockets: the build-engine hook, the air-gap contract, the boot re-index |

<span data-fact="caps_shipped">24</span> shipped · <span data-fact="caps_ready">2</span> ready · Spec <span data-fact="spec_status">in-progress</span>

---

<!-- _class: dark -->

## Act II — The cast

Atlas maps, Warden clears the perimeter, Mason builds and ships, Doctor watches the pulse, Herald proclaims — supervised by Marshal, remembered by Scribe, provisioned by Steward. **The hand that builds is never the gate that judges.**

Mason's skill tier: `pyforge-mason` (the station skill), `mason-package`, `mason-environment`, the two feedstock campaign skills — and `conda-forge-expert`, wielded and never replaced.

---

## Act III — Running the line

| Step | What happens |
| --- | --- |
| **Recipe** | `new` → `validate` → `build` → `diagnose` → `optimize` → `scan` → `submit` → `update`, each one adapter call into the craft |
| **Ship** | `package ship` builds, checks versions agree and credentials are present, then attempts each target on its own |
| **Rehearse** | `pypi-test` runs first and gates `pypi`; a dry run is the default; `--yes` confirms |
| **Report** | `not_attempted` · `failed` · `pending` · `terminal`, one state per target — pending is never success |

---

<!-- _class: dark -->

## Act IV — The product

`pyforge mason` <span data-fact="mason_verbs">recipe, package, environment, self-check</span> — one envelope under `--format json`, exit codes from one module, every path and option a row of `contract.md`.

`self-check` always exits 0 and names what this machine cannot run. A wrapped tool that fails makes Mason exit 1; an unresolvable craft exits 3; a bare noun exits 2.

---

## Act V — Who it serves, where it runs

- **The maintainer:** one sentence ships a library to both ecosystems, and each target's state is reported honestly.
- **The colleague:** `package` and `environment` run with no craft on disk.
- **The security lead:** no credential read of Mason's own; engines from the mirrored channel set, never downloaded.
- **The air gap:** a distribution contract with an empty backend registry by design; installers register as separate deliverables.

---

<!-- _class: lead -->

## Act VI — Now · next · later

**Now:** the CLI, the seam proof, the skill tier, the factory island and the sockets. **Next:** the public publish of `pyforge-mason`, the last sentinel-key recipes, the cutover of the ship root. **Later:** multi-ecosystem autotick, application shapes, trusted publishing.

# We forge the blocks. We bind the environment. We ship the structure.

<!-- herald-ledger-band -->

---

## Ledger

<span data-fact="tree_commit_date">2026-12-26</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.3.0</span> · <span data-fact="fleet_epics_done_total">633/718</span> · <span data-fact="fleet_stories_done_total">2349/2824</span>
