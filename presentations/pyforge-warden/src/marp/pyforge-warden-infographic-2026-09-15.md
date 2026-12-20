---
marp: true
paginate: true
size: 16:9
title: Warden — Infographic
style: |
  section { background:#f3f2f2; color:#201e1d; font-family:'Archivo',Arial,Helvetica,sans-serif; font-size:24px; }
  h1 { letter-spacing:-0.02em; color:#201e1d; }
  h2,h3 { letter-spacing:-0.01em; color:#201e1d; }
  strong { color:#c22a10; }
  a { color:#c22a10; }
  code { background:#eae9e9; color:#c22a10; padding:0 .3em; }
  section.lead { background:#ec3013; color:#f3f2f2; }
  section.lead h1, section.lead h2, section.lead h3, section.lead strong, section.lead code { color:#f3f2f2; }
  section.lead code { background:rgba(255,255,255,.15); }
  section.part { background:#201e1d; color:#f3f2f2; }
  section.part h1, section.part h2, section.part strong { color:#f3f2f2; }
  hr { border:none; border-top:3px solid #201e1d; margin:.3em 0; }
  table { font-size:.64em; border-collapse:collapse; }
  th { background:#201e1d; color:#f3f2f2; text-align:left; }
  th,td { border:1px solid #d3d0cf; padding:5px 9px; }
  ul { font-size:.86em; }
---

<!-- _class: lead -->

PYFORGE GUILD · THE GUARDIAN · `spec-pyforge-warden` · Dream <span data-fact="dream_status">specified</span> · Spec <span data-fact="spec_status">in-progress</span> · as of <span data-fact="tree_commit_date">2026-12-19</span>

# Warden

`pyforge-warden` · `pyforge.warden` · console script `warden`

One CLI that guards both Python ecosystems — the **PyPI** world of applications and libraries, and the **conda / conda-forge** world of scientific computing, analytics and ML/AI data platforms. Warden runs pluggable engines across **six axes** of dependency trust — **hygiene**, **security**, **license** and **currency** live and gating today; **provenance** and **maintenance** named as the destination — and returns one schema-validated report behind one exit code. The soul of it is a promise stated in the negative: **Warden refuses to fake a pass.**

---

<!-- _class: part -->

## ACT I — Two engines, no gate

The problem and the model

---

## 01 · The problem

Dependency **hygiene** and dependency **security** are two disjointed tools and two disjointed pipelines — **deptry** and **osv-scanner** — stitched in CI by brittle glue that decides whether to fail the build. And conda / pixi projects are second-class in both: neither engine parses `environment.yml`, `meta.yaml`, `recipe.yaml` or `pixi.toml`, so a feedstock maintainer's only option is to hand-translate a recipe into a fictional `requirements.txt` — lossy, stale the instant the recipe changes, quietly wrong. **Every incumbent scanner requires an *installed* environment; nobody else serves pre-build source-manifest scanning, and nobody else brings dependency hygiene to conda at all.**

---

## 02 · Two ecosystems, one gate

Python isn't one ecosystem. Warden is built for both — and treats the scanning engines as **pluggable**, not fixed: an axis registers behind the existing engine seam with an axis string; there is no separate axis protocol.

---

## 03 · The manifests Warden discovers, plus lockfiles — resolved natively, never rendered

The manifest engine is the wedge: neither scanning engine parses conda/pixi manifests. No untrusted input is ever executed — the extraction zone imports no execution primitive and renders no template; `yaml.safe_load` only, enforced by an AST-denylist meta-test. Rendering untrusted Jinja is forbidden, which rules out every authoritative renderer on the runtime path — they *evaluate*.

---

## 04 · The spine — one `Component`, one `ResolvedInventory`

Discovery, routing and extraction **produce** the inventory; axis producers **annotate** it; report, SBOM and verdict **read** it. No stage reaches around it or redefines a parallel shape. Identity is `(ecosystem, name, concrete_version)`; the purl is derived and its non-identity qualifiers stripped before any comparison.

---

## 05 · The contract at a glance — every capability shipped

Every capability carries a success criterion written to fail when the capability is absent. The Spec reads <span data-fact="spec_status">in-progress</span> with <span data-fact="caps_shipped">29</span> capabilities shipped; the Dream reads <span data-fact="dream_status">specified</span>; the ticket tree reads <span data-fact="stories_done_total">101/103</span> stories across <span data-fact="epics_done_total">37/38</span> epics. The kernel contract first, then the capabilities that carry it into the estate.

| Holds | What it means |
| --- | --- |
| **The kernel** (CAP-1 … CAP-12) | one command and one exit, source manifests pre-build, assessed versus present, the per-axis verdict, tunable policy, waivers and baselines, report and SBOM as data, typed failure routing, the on-ramp, determinism, air-gap, the fix-PR actuator |
| **The estate half** (CAP-13 … CAP-29) | the eligibility union, the web face, the promotion gate, the TEA advisory, the fix that finishes, opengrep SAST, the fleet, the hook book, the public contract |


---

<!-- _class: part -->

## ACT II — The cast

The stations outside · the engines on the floor · the persona

---

## 06 · The Guild — <span data-fact="guild_stations">8</span> stations, one guardian

The station is the post, not the person: each is a lifecycle stage plus its independent verdict, under the doctrine's sharpest line — **the hand that builds is never the gate that judges.** Warden holds the one PR-gate verdict for the whole estate; every other station reads it and none re-derives it. Chips show each station's initiative in the ticket tree, stories done over stories total.

---

## 07 · The engines on the floor — consumed, not authored

Where Marshal has its sub-agents on the floor, Warden has its engines and feeds: each a conda run-dependency of the package's own `pixi.toml`, provisioned from conda-forge, pinned to a **tested version range** rather than an exact pin, failing loud when out of range. That range is the guard against silent upstream output-schema drift — and it is also the distribution gate. Every one is a named subprocess through a single normalization helper: machine output forced to a system-temp file, `NO_COLOR=1`, `stdin=DEVNULL`, explicit UTF-8 decode, undecodable output mapped to a typed error.

---

## 08 · Persona, grammar and the skills wielded

Skills are wielded, never worn: the Smith authors and upgrades them, and the harness that governs the agent is deliberately not a skill. Warden's identity is a persona plus one content skill plus the advisory lenses it reaches for beside the gate — never as a second gate.

---

<!-- _class: part -->

## ACT III — Running the line

One invocation · the paths · the lattice · the gradient · the relay

---

## 09 · One invocation, one pipeline

**Stream discipline, and what is deliberately unstable.** The report goes to stdout; all diagnostics, progress and warnings to stderr; in machine mode stdout is a single valid document or empty, never partial. Human text output and stderr are **explicitly unstable** and may change any release — declaring non-contract is itself a stability statement. *Output* evolves by adding fields and bumping a version; *input* (config keys, the waiver and baseline schemas) evolves by accepting the old form forever, then deprecate → warn → remove, because those keys live across a fleet; an unknown or future waiver-file version is rejected with a typed error, never guessed. The exit enum is frozen.

---

## 10 · Three ways a repo flows through the scanner

The same one invocation resolves differently by what it finds. Each discovered manifest travels one of these paths — reported per manifest under union coverage, with its resolution depth stated, never implied.

---

## 11 · The verdict lattice and the exit projection — seven rungs, four codes

Hygiene and security **gate by default**: DEP001 blocks on a high-confidence mapping; CVSS-critical **and** any CISA-KEV-listed advisory on a pinned version block regardless of CVSS. `--fail-on` lowers the severity bar; `--min-epss` adds an exploitability threshold. License and currency are **flag-activated** — unconfigured they feed a visible `warn`, never a silent clean. A minimum-coverage floor (`--fail-under-coverage`) exists but defaults off, so first contact is never gated on coverage.

| Rung | Exit |
| --- | --- |
| `error` | 2 |
| `policy-violation` · `indeterminate` | 1 |
| `warn` | 0 — 1 under `--warn-as-error` |
| `bypassed` · `clean` · `not-applicable` | 0 |


---

## 12 · The autonomy gradient — what the gate may decide, and where it stops

Warden's autonomy is total inside its verdict and zero outside it. It extracts freely, assesses every registered axis, and decides one status and one exit that nobody else may recompute — and then it stops. Everything past the line belongs to a human commit, a forge API, or another station; the tool never writes the tree.

---

## 13 · Phase × persona × skills — where the guardian stands in the pipeline

The Charter's master pipeline flow, read as a rota: which station holds each phase, what Warden does there, and which skill is wielded. Warden holds exactly one phase — the audit — and its verdict is read at the build, the promotion and the fleet.

---

## 14 · The relay — the fourth baton, and the one verdict everyone reads

The crew hands configurations and assets to one another in sequence, supervised start to finish by Marshal and framed by Herald. Warden holds the baton once — the audit — and its verdict is the artifact the line sequences on before and after.

---

<!-- _class: part -->

## ACT IV — The product

The CLI · what comes out · the doctrine · the stack · which tool when · escalation

---

## 15 · The shipped CLI — <span data-fact="warden_verbs">1</span> verb, one contract, every knob a flag

Console script <span data-fact="console_entry">warden</span>, package `pyforge-warden` <span data-fact="package_version">0.1.0</span>, run through the unified grammar `pyforge warden …`. `argparse`, not Click or Typer; `--version` is top-level only. One verb carries the whole Spec — `--self-check` is a flag on it, not a second subcommand — because a second verb would be a second contract to freeze. `--json` is another spelling of `--format json`.

`warden scan [path]` · `--format text|json` · `--json` · `--sbom-output PATH` · `--self-check` · `--warn-only` · `--baseline PATH` · `--baseline-emit` · `--bypass --reason TEXT` · `--open-fix-prs` · `--fix-prs-dry-run` · `--pixi-environment NAME` · `--pixi-platform PLATFORM`


---

## 16 · What comes out

The canonical artifact — schema-validated against a committed report schema, versioned, its producer **closed**. Coverage per axis with denominators and resolution depth; every withheld component and its reason; every applied suppression echoed once; the `actuation` section outside status and exit composition.

---

## 17 · The doctrine — nine lines the code is tested against

Never false-green. · Indeterminate is the mechanism. · One owner of the verdict. · Engines are consumed, not authored. · No execution of untrusted input. · The tool never writes the repository. · No silent egress. · Coverage improves only by evidence. · Derive, never declare.

---

## 18 · Local & workstation mode

CI is the primary consumer — but the supported **first contact is a developer at a terminal**. Same CLI, same lattice, same exit codes; local mode softens nothing.

---

## 19 · The stack — lean by doctrine

A dedicated lean package in the parent pixi workspace: `no-default-feature`, so the `pyforge-warden` environment carries only the built package, its conda run-dependencies and a test runner. "Lightweight" means runtime footprint, not total cost — the fixture-maintenance tax on conda selectors and Jinja grammars is real. pixi is a build/dev-environment floor; the tool never invokes pixi at runtime, except the fix-PR actuator's real `--open-fix-prs` path, which runs the estate's solver in a throwaway copy.

---

## 20 · Which tool, when

Warden is the fleet edge — one of several scanning surfaces in the estate. It complements, not replaces, the atlas and container tooling; each entry point answers a different question, and exactly one of them is a gate.

---

## 21 · Escalation and the ledger — how a finding becomes work, and whose

A fleet operator routes every failure to its owner without reading a log: the exit code says which family, the typed error kind says which desk, and the report names the package, the finding, the manifest location and a remediation path. Each hop past the verdict is owned by someone other than Warden — which is the point.

---

<!-- _class: part -->

## ACT V — Who it serves, where it runs

Scale · the rings · value by leader · the control plane · air-gap · the seams

---

## 22 · Who runs it, at what scale

**A fleet-level verdict stays a by-design non-capability.** The fleet run in `django-warden` is N `warden scan` verdicts, one per repo, under a job status that is never a verdict; no fleet-wide pass/fail, score or roll-up is composed, and nothing opens on a fleet repo without an operator's approval. Retention and retrieval of evidence — storage, indexing, query-over-time — belong to the CI system, precisely because the tool never writes the repository. The gate-disabled anti-metric is not measurable in-tool; it is defended by proxies: false-green = 0, a warn-only on-ramp, and an auditable, expiring bypass. Deployment cost holds at p95 over a pinned reference corpus with the engines stubbed — engine scan time scales with dependency count and is not ours to promise.

---

## 23 · Three rings — scan the whole supply chain

Warden runs at three depths. The further out it scans, the more it **prevents** rather than reports. Scope today is the consumption edge — the first ring; within it there are **two modes, one identity**: edge mode with no data estate at runtime is the shipped differentiator; fleet mode, estate-backed, is roadmap. Both compose to the same lattice and the same exit codes.

---

## 24 · What each leader gets

The same report feeds eight executive scorecards — each measured on a different outcome. What ships today is the per-repo gate and its data; the scorecards themselves are the control plane's vision, fed by a contract that already exists.

---

## 25 · At enterprise scale — the control plane

Governing a Python OSS footprint across thousands of repos needs more than a per-repo gate. Warden's report contract is the feed for a fleet-wide control plane — **vision, deliberately unbuilt**: the fleet control plane, OSPO and leader scorecards sit in the vision bucket by the Spec's own non-goals. What the gate already emits is what every column below would read.

---

## 26 · Open-source policy, governance & sustainability

Consuming OSS at scale is a stewardship responsibility, not just a risk to gate. Warden's report feeds the OSPO's policy, obligation and sustainability practice — the license and currency axes are the first two of its instruments already in the gate.

---

## 27 · Enterprise and air-gap — a gate that carries nothing in, and proves it

An air-gapped or firewalled fleet can run the gate with **no network at all**, and know how fresh its data was. This is the strongest form of the claim — an outside-the-process observation, not an in-process promise: `strace -f -e trace=network` wraps the full `warden scan` process tree over the real corpus and asserts zero internet-family syscalls anywhere in the trace.

---

## 28 · Integration surface — the pluggable ecosystem

A producer-agnostic report contract lets tools slot in as an **engine**, an **enrichment feed**, a **scanner plugin**, or a downstream **consumer**. Ecosystem badges — **pip** · **conda** · **pixi** (filled = natively supported by that tool).

---

<!-- _class: part -->

## ACT VI — The road ahead

Now, next, later · the on-ramp · the creed

---

## 29 · Now · next · later

Everything under **NOW** is shipped and verified. **NEXT** is the Spec's own v1.x order and the release. **LATER** is the vision bucket by name: no owner, no trigger, and said so.

---

## 30 · Start here — the on-ramp

Adoption starts at a terminal, not a pipeline. Three steps from first run to fleet gate — the same command each time.

---

<!-- _class: lead -->

## The creed

# Warden refuses to fake a pass.

If it can't prove your dependencies are safe, it fails — until you pin them, formally accept the risk on a clock, or explicitly run `--warn-only`. An honest "not verified" beats a false "all clear." Halt the threat. Clear the axes. Protect the perimeter — and never, ever write the tree.

---

## Ledger

<span data-fact="tree_commit_date">2026-12-19</span> · <span data-fact="cfe_skill_version">8.110.4</span> · <span data-fact="bmad_core_version">7.2.1</span> · <span data-fact="fleet_epics_done_total">623/655</span> · <span data-fact="fleet_stories_done_total">2233/2298</span>
