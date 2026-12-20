---
title: "Product Brief: Mason (pyforge-mason)"
status: draft
created: 2026-07-25
updated: "2026-11-25"   # RE-STAMPED 2026-11-25 (chain-currency spec->brief after the mason Spec amendment of that date; no text moves). Prior "2026-11-11"  # REVIEWED 2026-11-11 (mason Story 37.2, the cutover readiness review in feed order): research -> brief edge for _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/cutover-readiness-audit-2026-11-10.md; dream:, adopted_kernel: and the crew-charter input re-pointed to the paths that exist; OQ-5's floor and the Presenton satellite's status corrected by dated notes; no problem, user, pitch or success criterion moves. See § Currency reconciliation — 2026-11-11 (Story 37.2). Prior "2026-11-05"   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (research -> brief); no CAP, FR or AD is minted. Prior 2026-11-01
project: pyforge-mason
currency_review: "Reviewed 2026-11-11 — against the cutover readiness audit of 2026-11-10 (_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/cutover-readiness-audit-2026-11-10.md) and spec-pyforge-mason as Story 37.1 re-derived it on 2026-11-11. The problem stands: a proven packaging capability trapped in one repository, and no tool that ships one library to both PyPI and conda-forge. The users stand: the individual maintainer or small team already on pixi (A-3). The audit read CAP-1..CAP-7, the CLI this brief pitched, as matching their code. Three facts had moved and are corrected by dated notes, not rewritten: the Dream, the adopted kernel and the crew charter live at new paths; OQ-5's floor is >=3.14 (decision D6 of the cutover readiness plan); the Presenton satellite is retired, never built (operator ruling 'Retire both', 2026-11-10). See § Currency reconciliation — 2026-11-11 (Story 37.2)."
dream: archive/docs/dreams/packaging-factory.md
adopted_kernel: archive/_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-packaging-factory/SPEC.md
inputs:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/domain-packaging-automation-tooling-research-2026-07-25/domain-packaging-automation-tooling-research-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/technical-mason-cli-seam-research-2026-07-25/technical-mason-cli-seam-research-2026-07-25.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/market-mason-packaging-automation-2026-08-08.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/cutover-readiness-audit-2026-11-10.md
  - docs/dreams/pyforge-charter.md (§ 5 Mason; renamed from ecosystem-crew.md)
type: brief
---

# Product Brief: Mason

**dist** `pyforge-mason` · **module** `pyforge.mason` · **CLI** `mason`

> **Consolidated 2026-08-02** — see
> `archive/_bmad-output/projects/pyforge-mason/planning-artifacts/prds/prd-presenton-pixi-image-2026-05-01/`
> / `archive/_bmad-output/projects/pyforge-mason/planning-artifacts/briefs/brief-presenton-pixi-image-2026-07-25/`
> for the original standalone documents.

## Executive Summary

Mason turns this repository's packaging capability into a product. Today that capability is real,
proven, and trapped: the `conda-forge-expert` skill runs a 9-step recipe lifecycle across
769 maintained feedstocks, carries 106 accumulated gotchas and 10 hard constraints, exposes
46 MCP tools, and is backed by 1,186 tests — but it only exists inside a Claude Code session in
one repository. You cannot `pip install` it. You cannot run it in CI. A colleague cannot use it.

Mason is the installable face of that capability plus the half it never had. Three verb families:
`mason recipe` (the full generate → validate → build → diagnose → submit loop), `mason package`
(build and ship a library to PyPI **and** conda-forge in one motion), `mason environment` (resolve
mixed conda+pip dependency sets into one lockfile).

The middle verb is the one nobody else offers. The domain research is unambiguous: Hatch and
maturin are structurally conda-unaware; `pixi publish` targets conda channels and its documentation
is silent on PyPI; conda-smithy and the conda-forge autotick-bot are, by their own documentation,
non-redeployable outside conda-forge's infrastructure. Every serious Python library needs both
ecosystems, and **no single tool spans them**. That gap is not a missing feature in one product —
it is an unowned seam between two toolchains with different governance, and no incumbent's roadmap
claims it.

## The Problem

**For the maintainer shipping a library.** You finish a release. Now you do it twice. You build a
wheel, upload it, and you are done in 90 seconds — that half is solved. Then you switch toolchains
entirely: a different metadata format, a different dependency namespace (`ruamel.yaml` on PyPI is
`ruamel.yaml` on conda but `tree_sitter` is `tree-sitter`), a different build system, a platform
matrix, and a review queue staffed by volunteers. The knowledge that makes the second half fast is
tribal, and the tools that encode it do not talk to the tools that did the first half.

**For the maintainer at scale.** conda-forge's autotick-bot does version bumps and migrations
beautifully — for conda-forge. Its own documentation states it "cannot be deployed elsewhere." If
you run a private channel, an air-gapped mirror, a JFrog Artifactory proxy, or a fork, that entire
class of automation is unavailable to you. There is no maintainer-operable equivalent.

**For this repository specifically.** The packaging capability that solves both problems already
exists here and cannot leave. It is a Claude-Code-resident skill: 41,410 lines of canonical Python
reachable only through pixi tasks defined in one `pixi.toml`, with `recipes/` hardcoded in
17 scripts. The asset is real; the distribution is zero.

**How people cope today.** They hand-write recipes and wait through review cycles; they use
grayskull for a first draft and manual labor for everything after; or they simply do not ship to
conda at all, and their users go without.

## The Solution

A single installable CLI, distributed the same way as its siblings — as both a conda package and a
wheel, from one `pyproject.toml`.

```bash
mason recipe build ./recipes/recipe.yaml       # the lifecycle loop, as a command
mason package --target library --ship pypi,conda-forge   # the dual-ship motion
mason environment lock --output conda-lock.txt           # one lockfile across both
```

The architectural core is a decision, not a feature: **Mason holds no recipe knowledge of its
own.** Every recipe operation delegates to the existing `conda-forge-expert` machinery through one
adapter module. Mason owns the product surface — verbs, ergonomics, packaging, error messages,
orchestration. The skill owns recipe semantics, and continues to, because a mandatory retro loop
(CLAUDE.md Rule 2) updates it after every packaging effort. Wrapping means Mason gets those
updates for free. Forking would mean re-earning 106 gotchas and then drifting behind them forever.

Where nothing exists to wrap — PyPI publishing, lock orchestration — Mason builds natively,
orchestrating established engines rather than re-solving or re-building anything. (As landed:
`build`, `twine`, `pixi`, `conda-lock`, plus `gh` for open-PR interrogation; `uv` was considered
in the 2026-08-08 research refresh and not adopted — see § Currency reconciliation.)

## What Makes This Different

**One command, both ecosystems.** The only genuinely unowned capability in the survey. Structural,
not incremental — the incumbents are not converging on it.

**Automation the maintainer operates.** Autotick-class behaviour as an artifact you run, against
your channel, behind your proxy, in your CI. The enterprise-routing groundwork already exists
(truststore + JFrog/GitHub/.netrc auth chain, used by 27 of the 66 canonical scripts).

**Accumulated packaging judgement.** 106 numbered gotchas and 10 constraints — that a PyPI
`source.url` must use the `pypi.org/packages/...` pattern to survive an air-gapped proxy; that a
`build.bat` must `call` every `.cmd` shim or silently terminate. No incumbent knows any of this.
It is the real moat, and Mason's design exists to keep it in one place rather than copy it.

**Agent-native.** Every incumbent is a human CLI. This capability is already reachable by agents
through 46 MCP tools. Mason keeps a machine-callable surface first-class, which is what makes
"steering intent, not syntax" reachable.

**Where we are honest about not differentiating:** `mason environment lock` competes with
conda-lock, which already spans conda and pip via a vendored Poetry solver and is actively
maintained. Mason wraps it. The value there is policy and orchestration, and the scope is small.

## Who This Serves

**Primary — the dual-ecosystem library maintainer.** Ships Python libraries that need both a wheel
and a conda package. Competent with packaging, tired of doing it twice, currently losing hours per
release to the conda half. Success: one command, both ecosystems, no format archaeology.

**Primary — the fleet maintainer.** Maintains many feedstocks (here: 769) and wants autotick-class
automation they control. Success: the maintenance loop runs against their targets, not only
conda-forge's.

**Secondary — the enterprise/air-gapped operator.** Cannot reach public infrastructure; needs the
same lifecycle against internal mirrors. Success: it works behind the proxy without a fork.

**Secondary — the agent.** Calls Mason to package something on a human's behalf. Success: verbs
that are legible to a model, errors that are actionable without a human reading a traceback.

## Success Criteria

**Primary (the master switch).** Mason ships its own release — wheel to PyPI, conda package to a
channel — using `mason package --ship`. Until Mason can ship Mason, the dual-ship claim is
unproven. The repository already dogfoods the exact dual-artifact motion by hand for two sibling
packages, so this is a real and near test, not an aspiration.

**Supporting.**
- Every `mason recipe` operation routes through the CFE adapter — **enforced by a test**, not by
  intent. Zero recipe-domain constants in `pyforge.mason`.
- `mason package` and `mason environment` run with the CFE machinery entirely absent.
- Distribution parity with the sibling packages: `.conda` + wheel + sdist from one `pyproject.toml`.
- A CFE skill update (new gotcha) reaches Mason's behaviour with **no change to Mason**.
- Zero recipe knowledge duplicated. The counter-example is in this repo: `pyforge-atlas` rebuilt its
  capability as ~29,000 lines and the 8,902-line original is still what runs in production. Mason
  must not produce a second implementation of anything.

## Scope

**In (v1).**
- `mason recipe` — the lifecycle loop, delegated to CFE via one adapter module
- `mason package` — build wheel + conda artifact; ship to PyPI; initiate the conda-forge path
- `mason environment lock` — wrap a lock engine, thin (as landed: `conda-lock` only; no
  pixi-lock adapter in v1)
- Packaging as a pixi workspace member, mirroring `pyforge-warden` / `pyforge-atlas` exactly:
  hatchling + `pixi-build-python`, PEP-420 `src/pyforge/mason/`, argparse CLI, lean dependencies,
  engines as conda run-dependencies, the three-task build triad
- A CFE-discovery resolution chain (`--cfe-root` → `MASON_CFE_ROOT` → walk up for `.claude/` →
  structured degradation)

**Out (v1).**
- Any reimplementation of recipe semantics, gotchas, pins, or conda-forge policy — permanently out
- A second MCP server duplicating the existing 46 tools (deferred; Mason-only verbs later)
- Re-solving dependencies; Mason orchestrates solvers, never replaces them
- Multi-ecosystem autotick (CRAN/npm/cargo) — the dream's frontier, not v1
- Replacing the existing pixi task surface (coexistence in v1; see open questions)
- Running with no `.claude/` present at all — undecided and scope-critical

**The known asymmetry, stated up front:** shipping to PyPI is a synchronous upload measured in
seconds. Shipping to conda-forge is a pull request into `staged-recipes` with a human review queue
measured in days. `--ship pypi,conda-forge` cannot be one transaction, and a verb that reports
success when half the work is merely queued would be a correctness bug. The PRD must specify the
reporting contract.

## Vision

Mason is one member of the Ecosystem Crew — the station that binds ingredients into shipped
structures, beside Atlas (mapping), Warden (clearing), Doctor (health). If it succeeds, the
packaging factory stops being a place and becomes a tool: the lifecycle that runs here runs
anywhere, for anyone, against any channel.

The frontier the origin dream already names: multi-ecosystem autotick so the factory is no longer
Python-first; a smart test extractor that re-runs recipe tests against an existing artifact without
rebuilding; a static dependency-version checker that validates ranges rather than existence. Each is
a Mason verb once the station is a product.

The deeper aim is smaller and more stubborn: packaging a library should be a sentence, not an
afternoon of YAML archaeology. Mason is what makes that sentence executable outside the room it was
invented in.

---

## assumptions[]

1. **A-1** — The crew-charter verbs (`recipe build`, `package --ship`, `environment lock`) are
   binding product scope, taken verbatim from `docs/dreams/ecosystem-crew.md` § 5. *(Path note
   2026-11-11: that Dream is now `docs/dreams/pyforge-charter.md`, § 5 Mason.)*
2. **A-2** — "Dual-ecosystem" means conda-forge + PyPI. npm/CRAN/CPAN/LuaRocks are *source*
   ecosystems for recipe generation, not `--ship` targets.
3. **A-3** — The target operator is the individual maintainer or small team already using pixi, not
   conda-forge core infrastructure. If it were the latter, the autotick-bot is the incumbent and
   Mason is redundant.
4. **A-4** — Mason may not modify the CFE surface (governed by `spec-packaging-factory` +
   CLAUDE.md Rule 1). This is the constraint that makes the wrap decision structural.
5. **A-5** — The workspace conventions demonstrated by `pyforge-warden` and `pyforge-atlas`
   (argparse, hatchling + `pixi-build-python`, lean deps, build triad) are normative for new
   members. Inferred from two instances and their comments, not from a written standard.
6. **A-6** — Local measurements (41,410 LOC, 106 gotchas, 46 MCP tools, 1,186 tests) are
   point-in-time at CFE v8.79.1 and will drift. They are used for shape arguments, not commitments.

## open_questions[]

1. **OQ-1** *(scope-critical)* — Must `mason` run in a repository with **no** `.claude/` present
   (arbitrary CI, another org)? *RESOLVED downstream (PRD D-2, spec non-goal): no — `mason
   recipe` requires a discoverable CFE installation and degrades with a structured error without
   one, while `package`/`environment` run anywhere, CFE-absent. Bought deliberately; vendoring
   stayed rejected.*
2. **OQ-2** — Does `--ship conda-forge` mean "open a staged-recipes PR" (asynchronous, human-gated)
   or "upload to a conda channel" (synchronous)? *RESOLVED downstream (PRD D-3): both, as
   distinct targets — `conda-forge` (async, reports `pending` + PR reference) and
   `channel:<name>` (synchronous upload via `pixi upload prefix`).*
3. **OQ-3** — Does Mason eventually **replace** the ~105 CFE pixi tasks, or coexist indefinitely?
   *RESOLVED for v1 (PRD D-4): coexistence; nothing removed or deprecated. Migration is its own
   effort, post-seam-proof.*
4. **OQ-4** — Credential model for `--ship pypi`: *RESOLVED (PRD D-5): API token, read at point
   of use, validated pre-build; OIDC/trusted publishing deferred past v1 (the 2026-08-08
   research flags it as the market's golden path — a live v2 candidate).*
5. **OQ-5** — Python floor: *RESOLVED (PRD D-6): `>=3.12`, matching warden.* *(Superseded
   2026-11-11: the floor is `>=3.14`, decision D6 of the cutover readiness plan; the package has
   declared it since 2026-09-07, and PRD D-6 and NFR-11 now say so.)*
6. **OQ-6** — Does Mason own multi-ecosystem autotick, or is that Marshal/Steward territory? The
   dream places it in the packaging factory; the crew charter omits it from Mason's cadence.
   *(Still open at crew level — carried through PRD OQ-3 to v2 scoping.)*
7. **OQ-7** — Coverage risk: the competitive survey ran without a web-search budget and was built
   from known primary sources. *RESOLVED 2026-08-08: the discovery sweep ran with live web
   evidence (`market-mason-packaging-automation-2026-08-08.md`) — no dual-ship entrant exists;
   the D-1 gap held. See § Currency reconciliation below.*

---

## Currency reconciliation — 2026-08-26 (as-built truth-up)

The product this brief pitched is **shipped**: the fleet ledger reported the station complete
2026-08-21 (11 epics / 50 stories all `done`; post-completion stories 10.1/11.1/11.2 landed
2026-08-25/26). The three verb families exist exactly as the Executive Summary framed them —
`mason recipe` (eight lifecycle verbs, all delegated through the one CFE adapter), `mason
package` (build + the dual-ship motion with asymmetric receipts, `pending` never collapsed into
success — the "known asymmetry" paragraph above became the shipped reporting contract), and
`mason environment` (lock + check via conda-lock). "Mason ships Mason" is proven at the
rehearsal tier (S-3.8's dry-run-plan self-hosting proof + S-3.9's TestPyPI rehearsal gate); the
irreversible public PyPI publish has not been executed.

### The 2026-08-08 research wave, folded

The market refresh (`_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/market-mason-packaging-automation-2026-08-08.md` — the discovery
sweep this brief's OQ-7 asked for, run with live web evidence; the same wave also refreshed the
2026-07-25 domain report's ground-truth counts to 67 canonical scripts / 60 wrappers / 46 MCP
tools) moved five market facts, none of which broke the pitch:

1. **Recipe generation commoditized at the v1 format level** — grayskull emits v1 `recipe.yaml`
   and rattler-build grew `generate-recipe`. Mason's `recipe new` stays a thin delegation;
   delegation-fidelity is what keeps Mason indifferent to which generator CFE uses.
2. **`pixi publish` shipped — conda-only.** The dual-ship gap (this brief's core differentiator)
   got a dated second confirmation: nobody offers "one CLI, both ecosystems, one receipt." The
   nearest analogues (whl2conda, hatch-conda-build) are dual-build, not dual-ship.
3. **The lockfile war ended by absorption, mostly pixi's way** — conda-lock's own maintainer
   calls pixi the future; conda natively reads both lockfile formats since May 2026. The
   research recommended pixi-first for Epic 4; **the implementation chose conda-lock-only** — a
   named divergence, revisitable behind the engine protocol.
4. **Publishing grew a security dimension** — OIDC trusted publishing and Sigstore attestations
   are the market's golden path. v1 stayed token-based (D-5); this is the clearest v2 candidate
   the brief's Vision should inherit.
5. **pixi-build is still preview but crossed an adoption threshold** (CPython, SciPy, Xarray,
   Dask build with it) — the repo's bet looks market-aligned rather than eccentric.

Recommendation adoption, named: channel upload via the pixi upload family — **adopted**
(`pixi upload prefix`); neutral `pypi_upload` adapter name and uv as uploader — **not adopted**
(shipped as `engines/twine.py`, twine the engine); pixi-first lock engine — **not adopted**
(conda-lock only). The counter-example this brief cites (atlas's ~29,000-line unused rebuild)
stayed avoided: zero recipe knowledge in Mason is enforced by the planted-fixture deny-list
meta-test, and the seam-guard suite is green.

Scope grew past this brief under other contracts (Epics 6–11: the CFE-rebuild pilot + re-scope
gate, machine-checked recipe knowledge, the pixi base-layer convention, workflow_call CI + the
air-gap contract socket, the build-engine hook, and the station persona + `/stations/mason/`
portal slice) — the station is more than the CLI this brief pitched, and the brief remains the
record of the CLI's own pitch.

## Currency reconciliation — 2026-11-01

*Trigger: the chain-currency `research→brief` edge. `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/egm-audit-2026-11-01.md` landed on
2026-11-01: the residue of the EGM fleet audit (marshal Story 113.7, `spec-pyforge-marshal:MARSHL-CAP-302`).*

**What the research carries.** Fresh-context reviewers read MASON-CAP-29 and MASON-CAP-35 (the mint stage) and
Epics 19 and 25 (the decompose stage): 30 findings, 23 accepted, 7 rejected, none deferred (mint 18:
16 accepted, 2 rejected; decompose 12: 7 accepted, 5 rejected). Three rules-stage findings on the
mason skills' `--yes` wording (RUL-Z6, RUL-D1, RUL-C6) were accepted onto this station's Spec too.

**What moved upstream.**
- `spec-pyforge-mason` re-derived MASON-CAP-29 and MASON-CAP-35 on 2026-11-01; no CAP was added, dropped or
  renumbered. MASON-CAP-29: Mason's skill tier is six skills, five of its own plus `conda-forge-expert`,
  and its success names `pyforge-mason-test` and the widened skill-tier meta-tests, with no skill
  count or version pinned. MASON-CAP-35: the scope comes from one named atlas query and is compared to it,
  the published version is the atlas's `latest_conda_version` within `<atlas_max_age_d>`, and every
  recipe ends in the ruled outcome set, with G95 a local end state. CFE diff-apply regeneration and
  platform expansion left MASON-CAP-35 by operator ruling 2026-11-01. Open Question 14 records three gate
  results no ruling names.
- Fix stories: 4.5 (a repeated `--platform` keeps every value; a repeated `package ship --to` is a
  usage error) and 19.6 (the skill meta-tests scan every skill file, G-id and CLI verb) are done;
  25.17 (Epic 25's build records) and 25.18 (Wave A's residue) are at backlog.
- The `pyforge-mason` and `mason-package` skills now say `--yes` is outward work, run only on the
  operator's explicit ask.

**What this brief keeps.** The CLI's pitch stands: three verb families, dual-ship with asymmetric
receipts, and every recipe judgement delegated to CFE. The audit touched the skill tier and the
feedstock campaign, which grew past this brief under other contracts (above), and one CLI fact:
`mason environment lock|check` now takes `--platform` repeated as well as comma-separated. No pitch
claim, success criterion or open question here moves, and no architecture decision moved.
**Content changed:** this section and `updated:`.

---

## Satellite: Presenton (air-gapped conda-native repackaging)

**Retired 2026-11-10, never built** (operator ruling "Retire both", `docs/dreams/pyforge-unifying-strategy.md`
§ Realization log). `spec-pyforge-mason` MASON-CAP-8..MASON-CAP-13 read `(retired 2026-11-10: never built)`; B does not rebuild
them, and a later want re-enters as a new Dream entry. The text below stays as history; its "BLOCKED" status is the
record of the 2026-08-02 consolidation. *(Note added 2026-11-11, Story 37.2.)*

**Status: BLOCKED.** This satellite brief was finalized 2026-07-25 and describes a genuinely
different product from `mason` itself: an air-gapped, conda-forge-native repackaging of the
third-party Presenton AI deck-generation app for Red Hat OpenShift, registered to the same station
(Mason repackages it) but sharing no architecture, code, or timeline with the `mason` CLI above. Its
owning Dream (`docs/dreams/presenton-pixi-image.md`) carries `status: archived`,
`archived-reason: blocked`, `blocked-on: Phase-0 decision gate (Epic 1)` — no story has entered
implementation, and the PRD's six Phase-0 exit criteria (most load-bearingly, whether Microsoft's
disconnected on-prem stack already ships a Copilot-for-PowerPoint-equivalent) remain unresolved.

**Contradiction flagged.** This satellite's own governing Spec (`spec-presenton-pixi-image`, prior
to this consolidation) was rewritten 2026-08-02 into an archived retirement record that names, as an
explicit non-goal, "Folding this Dream's intent into `pyforge-mason`'s own narrative" — reasoning
that "the two are genuinely different subject matter... archiving this separately (rather than
absorbing it) reflects that difference honestly." Folding this brief into Mason's own brief, as done
below, directly overrides that prior decision. It is done here at the user's explicit direction,
after being shown that separation language — recorded rather than silently resolved. The Dream-level
narrative and the epics/blocked-status stay separate; only the planning-chain documents (this brief,
the PRD, the architecture spine, and the Spec) are consolidated into one per-station document.

The full standalone document follows, verbatim, unchanged from its 2026-07-25 finalized form.

# Product Brief: presenton-pixi-image

## Executive Summary

`presenton-pixi-image` repackages the open-source Presenton AI deck-generation app as a fully air-gapped OCI image deployable on Red Hat OpenShift Container Platform (OCP), built from conda-forge-native recipes and assembled via pixi + pixitainer, with no LibreOffice and no non-conda-forge packages in the runtime. It exists for one reason: regulated enterprises (govtech/fintech/defense-adjacent) whose data classification prohibits the cloud version of Microsoft 365 Copilot are stuck producing decks by hand — slower, and systematically worse in language and style, than LLM-assisted tooling. Nobody has cleared the intersection of *Copilot-class capability* and *survives security review* for this segment. This product does, by construction: every dependency resolved from governed channels, every image reproducible, no call home.

The core claim — Copilot-class capability the buyer is *allowed to install* — is unusually well-timed and unusually urgent at the same time. Presenton is mature enough to repackage cleanly; conda-forge's Chromium-bundling pattern and the pixi/rattler-build toolchain make the air-gap posture achievable in 2026. But Microsoft is not standing still: as of 2026-02-24 Microsoft shipped its own disconnected/on-prem stack (Azure Local disconnected operations + Microsoft 365 Local + Foundry Local) aimed at exactly this buyer. Whether that stack already includes a Copilot-for-PowerPoint-equivalent is unconfirmed — and that single unknown is now the most consequential open question this project carries into Phase 0.

## The Problem

An analyst in a SCIF, a compliance officer at a regional bank, a program manager on a classified contract — all need to turn a 40-page internal document into a board-ready deck, and none of them can reach the cloud to do it with AI assistance. Today they build by hand: slower than LLM-assisted peers elsewhere in the org, and the output is systematically weaker in structure and language. The tools that would help — Marp, python-pptx + Jinja2 templates — clear procurement trivially (pure local code, zero exfiltration risk) but fail the actual job: they stamp templates, they don't summarize long-form source material into a reviewable draft. The tool that *would* do the job, Microsoft 365 Copilot for PowerPoint, is cloud-only with no on-prem or disconnected path for this data-classification tier.

The buyer (CISO/platform engineering) and the end user (the analyst) want different things from the same purchase, and both have to be satisfied or the deal doesn't renew: the buyer needs zero exfiltration paths and zero unreviewed dependencies to approve it once; the user needs a draft worth editing, not a template worth ignoring.

## The Solution

Six (now provisionally five-to-seven, pending Phase-0 decisions — see Scope) conda-forge recipes replace every opaque or LibreOffice-dependent piece of the Presenton pipeline with source-available, air-gap-buildable components: a clean-room Playwright-based export runtime, a PPTX assembler, a thumbnail injector, a bundled-Chromium recipe, and the `llmai` provider-abstraction library Presenton already depends on. These compose into one OCI image, deployed via a standard Helm chart on OCP, consuming any OpenAI-compatible LLM endpoint as configuration — an internal corporate proxy (Tier 1, the default), a bundled `llama.cpp` sidecar (Tier 2), or an init-container model fetch from an internal registry (Tier 3). A sideloadable VS Code extension (`copilot-bridge`, already speced and built for this repo) covers the developer inner-loop. New research materially simplified this scope: upstream Presenton has already solved template import without LibreOffice, using nothing but the Python standard library and `pdfplumber` — so one of the originally-planned recipes disappears from v1 scope entirely, and the corresponding LibreOffice-licensing risk (PyMuPDF/AGPL) goes with it.

## What Makes This Different

Nothing else clears both halves of the bar at once. Marp and python-pptx+Jinja2 clear provenance but not capability. LibreOffice Impress plus local LLM plugins can deploy air-gapped but has no integrated agent-orchestration UX for deck-class workflows. SlidesGPT, Gamma, and Tome are SaaS — air-gap-incompatible by construction, though they shape what "good" looks like for end users. `hugohe3/ppt-master` is architecturally interesting (SVG→DrawingML) but requires an external LLM API and cannot deploy inside a perimeter. Two additional self-hosted comparables surfaced during research (`Cherzing/AIPPT`, `busto-dev/PepeteX`) neither publishes regulated-buyer or air-gap-specific positioning — this remains, as far as this research can tell, uncontested ground.

The honest version of the moat: it isn't a secret algorithm, it's the supply-chain work. Today the customer would have to integrate six unsigned upstream artifacts (a closed-source export binary, a closed-source PyInstaller converter, a browser binary nobody ships on conda-forge, an LLM abstraction library, and more) and own that integration risk themselves. With this, they integrate one signed OCI image with one SBOM and we own it. That's the actual product.

**The one thing that could erase this overnight, and where it stands today:** Microsoft's cloud government rollout (GCC/GCC-High/DoD/IL5) is well underway and does *not* threaten this product — none of it is disconnected. But Microsoft's own on-prem/disconnected infrastructure stack (Azure Local disconnected operations, Microsoft 365 Local, Foundry Local) went GA worldwide on 2026-02-24, five months before this brief was written. The infrastructure pieces needed to assemble a disconnected Copilot-equivalent are now all shipped by Microsoft directly. Whether the actual PowerPoint-generation application layer rides on top of that stack today is **unconfirmed** — Phase 0 must resolve this before committing further build investment, not defer it to a yearly monitoring cadence.

## Who This Serves

- **Buyer** — CISO / platform engineering director owning the OCP cluster. Signs once; needs a turnkey, mirrorable image with zero exfiltration paths and zero unreviewed dependencies.
- **Analyst (renewal-driving user)** — turns a 40-page internal document into a 12-slide draft "I'd rather edit than write from scratch," without leaving the secure workstation. Quality bar is *better than writing it by hand at 2am*, explicitly not M365-Copilot parity.
- **OCP operator (day-0 / day-2)** — deploys via Helm, configures the LLM provider tier, later rotates credentials and responds to CVEs and pinned-dependency breaks.
- **Recipe-maintainer** (us) — tracks upstream Presenton drift (six-plus clean-room artifacts = six-plus divergence vectors); wears a "fixture maintainer" hat during periodic online-capture sessions.
- **VS Code developer** — sideloads the `copilot-bridge` extension for a local OpenAI/Anthropic-compatible dev loop; JetBrains developers get a docs-only fallback in v1.
- Out of scope: the end web user of upstream Presenton (we don't touch its UI), and the JetBrains-native plugin (deferred to v2).

## Success Criteria

Two gates that don't collapse into each other, because either one failing kills the product on its own axis:

- **Buyer-gate (binary, procurement-visible):** all recipes upstream-merged on conda-forge → landed on the customer's JFrog Artifactory mirror → OCI image on the customer's registry; SBOM (CycloneDX + SPDX) and a signed-image (cosign) attestation shipped with every build; a versioned `/metrics` schema artifact.
- **User-gate (behavioral, renewal-driving):** ≥60% of pilot decks show "edit-not-rewrite" behavior (edit-distance or self-report); ≤30 min P95 prompt-to-first-slide-renderable; ≤10s P95 per-refinement latency on Tier-1 endpoints.
- **Pilot acceptance:** one pilot customer, three-signatory signoff (CISO/platform-owner + named end-user lead + backup-signatory continuity clause), within 12 weeks of go-live (18 with the one-time extension) or the program resets to Phase-0 scoping rather than limping forward.
- **The Microsoft watch is no longer a background item.** The existing yearly-plus-gate-coupled-plus-RSS monitoring design is right in shape but appears to have missed the 2026-02-24 announcement — Phase 0 needs to both answer the Copilot-deck-generation-inclusion question directly and confirm the watch mechanism's channel coverage actually would have caught it.

## Scope

**In for v1**, revised from the pre-existing draft per this research pass:

- `presenton-export-node`, `pptx-assembler`, `pptx-thumbnail-inject`, `playwright-with-chromium`, `llmai` (re-pinned to 0.2.8) — five confirmed-necessary recipes, unchanged rationale from the original scope.
- `template-style-extractor` — **removed.** Upstream already does LibreOffice-free template import (DOCX/PPTX/XLSX/ODF via stdlib, PDF via `pdfplumber`) with a smaller footprint than what was proposed; rebuilding it would duplicate work upstream has already shipped, on a stack that's already conda-forge-clean.
- The memory/RAG subsystem (`mem0ai` + `fastembed-vectorstore`) — **new, undecided.** Both are unconditional Presenton dependencies with no conda-forge presence. Phase 0 must decide: two more recipes, or a documented v1 feature-drop (disable memory/chat-history).
- Everything else from the pre-existing PRD's platform layer carries forward as-is: brand-compliance enforcement (three-lane UX), observability (`/metrics`, scrape-only), chargeback (emit-only), the three-tier LLM provider model, the `copilot-bridge` VSIX dev path.

**Explicitly out:** knowledge-base integration beyond prompt + uploaded files, the full JetBrains plugin, `chromium` upstreamed directly to conda-forge (still stalled at staged-recipes#21431, no 2026 movement), SVG→DrawingML fidelity.

**Phase 0 gates the build**, and now carries one more hard-blocking item beyond the four already defined: confirm whether Microsoft's disconnected stack includes deck-generation capability before committing further engineering investment.

## Vision

Two to three years out, if this works: the OCP image is a reference deployment pattern other regulated-enterprise AI tooling in this factory follows (the Steward station already exists for exactly this); `chromium` lands on conda-forge directly and the vendored-binary recipe retires; upstream Presenton open-sources its export pipeline and the clean-room reimplementations retire too; and — the harder-nosed version of this vision — the product's reason to exist is still standing because Microsoft's on-prem stack turned out to be infrastructure without the application layer, or arrived too late, or arrived and this product had already earned the trust relationship. Either way, the six-week fire drill to find out happens in Phase 0, not two years from now.

## Currency reconciliation — 2026-11-05

*Chain-currency cascade (research -> brief), EGM audit, marshal Story 113.18.*

The station's audit record joins this brief's inputs: `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/egm-audit-2026-11-05.md` (marshal Story 113.18, `spec-pyforge-marshal:MARSHL-CAP-302`): 17 high findings, 10 accepted, 7 rejected, 0 deferred; the medium and low findings are not triaged. The product scope does not change.

## Currency reconciliation — 2026-11-11 (Story 37.2)

*Trigger: the chain-currency `research→brief` edge. `_bmad-output/program-pyforge/tickets/initiative-pyforge-mason/research/cutover-readiness-audit-2026-11-10.md` landed on
2026-11-10: the read-only cutover readiness audit of Mason and conda-forge-expert, and the operator's rulings of
2026-11-10 (`docs/dreams/pyforge-unifying-strategy.md`, Realization log). This is a review, not a re-stamp: the brief
was read against the audit and against `spec-pyforge-mason` as Story 37.1 re-derived it on 2026-11-11.*

**What the research carries.** The audit found the Mason CLI kernel, `spec-pyforge-mason` MASON-CAP-1..MASON-CAP-7, matching its
code, and the rest of the chain saying less than the truth: conda-forge-expert has no Spec of its own, the Presenton
set and the closed rebuild campaign were marked shipped, the factory-island build and three socket modules sat in no
capability, the package manifest and the Spec stated a 3.12 floor, and the PRD and spine had last been reviewed before
MASON-CAP-28..MASON-CAP-35. The rulings that followed retire the never-built Presenton set (MASON-CAP-8..MASON-CAP-13), keep conda-forge-expert
`A-only` until its own Spec Story (mason Story 39.2), and set the floor at 3.14 (decision D6).

**What this brief keeps.** The problem stands: the capability is real and still trapped in one repository, and no tool
ships one library to PyPI and conda-forge in one motion. The users stand: the individual maintainer or small team
already on pixi (A-3), not conda-forge's core infrastructure. The pitch's three verb families, the asymmetric ship
receipt and the rule that every recipe judgement is delegated to conda-forge-expert are what CAP-1..CAP-7 still say.
No success criterion moves. Capabilities minted since (MASON-CAP-36, the native factory-island build; MASON-CAP-37, the three
sockets) extend the station under the Spec, as the scope growth recorded in § Currency reconciliation — 2026-08-26 did.

**What was corrected.** Three facts, each by a dated note beside the original text:
- `dream:` and `adopted_kernel:` name `archive/docs/dreams/packaging-factory.md` and
  `archive/_bmad-output/projects/pyforge-mason/planning-artifacts/specs/spec-packaging-factory/SPEC.md`, where both
  moved with the one archive home (`spec-one-chain-per-station:CHNSTN-CAP-11`); the crew-charter input and A-1 name
  `docs/dreams/pyforge-charter.md`, the Dream `ecosystem-crew.md` was renamed to.
- OQ-5's floor is `>=3.14`; PRD D-6 and NFR-11 are amended in the same story.
- The Presenton satellite is retired, never built; its text stays as history.

**Content changed:** this section, the frontmatter (`updated:`, `currency_review:`, `dream:`, `adopted_kernel:`,
`inputs:`), and the three dated notes on A-1, OQ-5 and the Presenton satellite.
