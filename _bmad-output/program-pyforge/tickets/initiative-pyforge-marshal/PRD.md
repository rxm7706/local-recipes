---
doc_type: prd
project_name: local-recipes
date: 2026-09-05
version: '1.7.0'
status: approved
tentative_decisions_applied: 2026-05-12
decisions_confirmed: 2026-05-12
source_pin: 'conda-forge-expert v8.86.1'
re_validated: 2026-06-20
input_docs:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/index.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/project-overview.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/integration-architecture.md
  - project-context.md
edit_history:
  - { date: '2026-05-13', via: 'bmad-agent-pm', delta: 'v7.8.1 → v7.9.0 sync after actionable-scope audit (docs/specs/atlas-pypi-universe-split.md): schema v19 → v20, +pypi_universe side table, +pypi-only-candidates CLI/MCP, +Phase D split. PATCH bump (no FR/NFR scope shift; count-and-pin sync).' }
  - { date: '2026-05-13', via: 'bmad-agent-po', delta: 'v7.9.0 → v8.0.0 sync after structural-enforcement + persona-profile bundle (docs/specs/conda-forge-expert-v8.0.md): schema v20 → v21, +v_actionable_packages view, +Phase H serial-aware eligible-rows gate (pypi_version_serial_at_fetch column), +bootstrap-data --profile {maintainer,admin,consumer} with gh-user / phase-L-sources auto-detection, +tests/meta/test_actionable_scope.py, 5 catalog rows 📋 → ✅. Wave C (drop vuln_total) DEFERRED — 4 consumers found, retro-atlas-pypi-universe-split-2026-05-13.md corrected. MINOR bump (no FR/NFR scope shift; new persona-aware UX surface counts as feature-level addition, no breaking PRD-level change — backward-compatible CLI flag).' }
  - { date: '2026-05-15', via: 'bmad-agent-po', delta: 'v8.0.x → v8.1.0 sync after PyPI intelligence layer (docs/specs/atlas-pypi-intelligence.md): schema v21 → v22, +pypi_intelligence side table (35 cols across 5 tiers + operator notes), +pypi_universe_serial_snapshots history, +v_pypi_candidates view, +5 new phases (O/P/Q/R/S), +pypi-intelligence CLI + MCP tool + profile integration. pypi_universe stays reference-data-only (3 cols, locked). Phase P (BigQuery) lazy-imports google-cloud-bigquery for admin-tier opt-in. Phase R bounded to top-N candidate slice (default 5000). All 8 spec open questions pre-resolved before BMAD intake. 51 new tests, 1,064 total. MINOR bump (additive — no FR/NFR scope shift; no existing CLI changes; new pypi-intelligence CLI and MCP tool are opt-in surfaces). Retro: implementation-artifacts/retro-atlas-pypi-intelligence-2026-05-15.md.' }
  - { date: '2026-05-23', via: 'bmad-agent-po', delta: 'v8.1.0 → v8.5.1 sync after env-inspect suite (5 releases: v8.3.1 env-roots utility, v8.3.2 --audit, v8.4.0 --freshness, v8.5.0 Batch A+B+C [5 modes + my_feedstocks CLI + 2 MCP tools], v8.5.1 rename env-roots → env-inspect + clear standing `__init__.py` meta-test false positive introduced by v8.3.0). Closes 5 of 7 📋-open consumer-tier items in atlas-actionable-intelligence.md. Script count ~42 → ~44 (env_inspect.py + my_feedstocks.py); MCP tool count 36 → 37 (added env_inspect 8-mode dispatcher; extended my_feedstocks with triage/limit/include_archived). Atlas phase count and schema body references aligned to v22 / 22 phases (sync-miss from v8.1.0). Meta-test suite: 521/523 pass, 2 documented skips, 0 failures. MINOR bump (additive — no FR/NFR scope shift; no breaking CLI or MCP changes). Retro: implementation-artifacts/retro-env-inspect-suite-2026-05-23.md.' }
  - { date: '2026-05-23', via: 'bmad-agent-po', delta: 'v8.1.0 → v8.5.1 sync after env-inspect suite (5 releases: v8.3.1 env-roots utility, v8.3.2 --audit, v8.4.0 --freshness, v8.5.0 Batch A+B+C [5 modes + my_feedstocks CLI + 2 MCP tools], v8.5.1 rename env-roots → env-inspect + clear standing `__init__.py` meta-test false positive introduced by v8.3.0). Closes 5 of 7 📋-open consumer-tier items in atlas-actionable-intelligence.md. Script count ~42 → ~44 (env_inspect.py + my_feedstocks.py); MCP tool count 36 → 37 (added env_inspect 8-mode dispatcher; extended my_feedstocks with triage/limit/include_archived). Atlas phase count and schema body references aligned to v22 / 22 phases (sync-miss from v8.1.0). Meta-test suite: 521/523 pass, 2 documented skips, 0 failures. MINOR bump (additive — no FR/NFR scope shift; no breaking CLI or MCP changes). Retro: implementation-artifacts/retro-env-inspect-suite-2026-05-23.md.' }
  - { date: '2026-06-20', via: 'bmad-project-context audit', delta: 'v1.5.0 → v1.5.1 sync to integrate deep analysis findings: documented 6 architectural gaps in §7 Constraints (G1-G6) and added 7 future enhancements to §9 Deferred Work (DW21-DW27).' }
  - { date: '2026-06-21', via: 'bmad-agent-po', delta: 'v8.39.0 → v8.41.0 pin bump + narrative re-sync. source_pin re-pinned v8.39.0 → v8.41.0 (frontmatter bumped out-of-band). v8.41.0 (MINOR, additive — no FR/NFR scope shift, no code/test/CLI/schema change) added six feedstock-refresh build-shape Recipe-Authoring Gotchas G46–G53 from the bulk sole-maintainer feedstock refresh (docs/specs/sole-maintainer-feedstock-refresh.md Waves C/D/E): G46 (stale local meta.yaml noarch flag wrong for a genuinely-compiled package — current sdist is source of truth, sibling of G42; case hll/skranger), G47 (stale git-tracked recipe-dir conda_build_config.yaml — verbatim global-CBC copy — breaks build via lint baseline errors + a variant duplicate-entry collision; case hll/jh2), G48 ("Rust/Go upstream" ≠ heavy from-source compile — verify the PEP-517 backend before sizing build / adding compiler(cxx); case wasmtime-py download-and-wrap), G49 (per-Python compiled ≠ abi3 — verify Cargo.toml/setup.py before version_independent+python-abi3; per-Python artifact needs a simple imports+pip_check test not the CFEP-25 triad), G50 (newer CPython dropping a private C-API symbol breaks a compiled build / host pin — cap python matrix with match(python, ">=N") not py<N per G3), G53 (a GitHub monorepo subdir may ship none of the release-time-generated assets — source the PyPI wheel instead or ship a broken empty package). Body resync: F1.7 "Recipe Authoring Gotchas G1-G6 → G1-G45" carried to G1-G53 (F1.7 row + glossary + Appendix C traceability + JTBD mapping), all already reflecting G1-G53 this session. §7 architectural-gaps G1-G6 (system-gap numbering) still untouched. Feature G45 local-only SPA (F1.16/JTBD-1.7) references preserved — G45 is a distinct individual gotcha that remains valid. Gate reports (validation-report-PRD.md, implementation-readiness-report.md) regenerated to the v8.41.0 pin. MINOR bump (additive gotcha catalog; no FR removed, no decision overridden). Verified live: SCHEMA_VERSION=28; 42 @mcp.tool(); 22 phases; 9 environments; G1-G53 (SKILL.md + CHANGELOG v8.41.0).' }
  - { date: '2026-06-24', via: 'bmad-agent-po', delta: 'v8.41.0 → v8.42.1 pin bump (langflow-closure CFE retro). source_pin re-pinned v8.41.0 → v8.42.1. The v8.41.0 → v8.42.1 span (PATCH, additive — no FR/NFR scope shift, no code/test/CLI/schema change) added source-selection gotchas G54–G55 (v8.42.0: sdist > GitHub-source > wheel; build-backend-in-host) and a cfe-block convention clarification (v8.42.1: first build on a recipe with no cfe block → full canonical block). Body resync: F1.7 "Recipe Authoring Gotchas" range carried G1-G53 → G1-G55 (F1.7 row + glossary + Appendix C). Verified live: SCHEMA_VERSION=28; 42 @mcp.tool(); 22 phases; 9 environments; G1-G75 (SKILL.md + CHANGELOG v8.42.1).' }
  - { date: '2026-06-27', via: 'bmad-agent-po (drift-check reconcile)', delta: 'v8.42.1 → v8.52.1 pin bump + narrative re-sync (langflow-suite closure + submission). source_pin re-pinned v8.42.1 → v8.52.1. The span (additive — no FR/NFR scope shift, no code/test/CLI/schema change) added gotchas G56–G75: multi-output-win (G56)/win-unset-build-env (G57)/lookup-feedstock-before-submit (G58); submission-flow + run_constraints reconciliation (G59–G70); G71 win+py3.12 reactor gap; G72 fold-sibling-into-suite; G73 monorepo-tag-ships-no-frontend (cross-platform node-build); G74 atlas-membership-staleness (cross-check live channeldata.json); G75 lean-submission-clean. Body resync: F1.7 range carried G1-G55 → G1-G75. Verified live: SCHEMA_VERSION=28; 42 @mcp.tool(); 22 phases; 9 environments; G1-G75 (SKILL.md + CHANGELOG v8.52.1). PATCH bump (v1.6.0 → v1.6.1).' }
  - { date: '2026-06-28', via: 'bmad-agent-po (drift-check reconcile)', delta: 'v8.52.1 → v8.62.0 pin bump + narrative re-sync (v0→v1 feedstock-migration retro). source_pin re-pinned v8.52.1 → v8.62.0. The span (additive — no FR/NFR scope shift, no code/test/CLI/schema change) added gotchas G76–G87: langflow-win closeout (G76/G77), cfe-submission-pr-staleness (G78), go-licenses --ignore (G79), waived-bug-rebuild (G80), pnpm<11 (G81), staged-recipes-cannot-build-ARM-pre-merge (G82), conda-forge.yml-inert-in-PR (G83), and the v0→v1 feedstock-migration set G84–G87 (feedrattler-remote-only, native-build-summary false-crash, run_deps_from_wheel-patch-divergence, migration-verify-version-first). v8.61.0 also made the universal conda-forge.yml pre-seed the generator DEFAULT (new scripts/_cfy_template.py emits it on every path). Body resync: F1.7 range carried G1-G53 → G1-G87. Verified live: SCHEMA_VERSION=28; 42 @mcp.tool(); 22 phases; 9 environments; G1-G87 (SKILL.md + CHANGELOG v8.62.0). PATCH bump (v1.6.1 → v1.6.2).' }
---

# Product Requirements Document: `local-recipes` Rebuild

> **Re-grounded 2026-07-06** (source_pin → v8.76.0 (2026-07-07 pin-forward); reconciler loop per SYNC-RUNBOOK after the shipped `cyclonedx-universe-inventory` effort, CFE v8.69.0→v8.73.1): conda_forge_atlas schema **v29** (adds the `v_pypi_intelligence_valid` orphan-guard view), **46 MCP tools** (+4: `export_purls`, `universe_sbom`, `inventory_match`, `recommend_2027`), **7 new CLIs** (export-purls, mapping-gap, universe-sbom, inventory-match, add-handoff, library-futures, recommend-2027 — the purl/BOM/gap-matcher/2027–2030-scoring suite), S5a intake formats in `scan_project` (pixi.lock native, pip/conda list text, recipes-as-manifests, pdm.lock/pylock.toml), new skill data (`data/lts-registry.yaml`, vendored SPDX enum), gotchas through **G106**, and the v8.69/v8.70 recipe-generator emission fixes. Full narrative: skill CHANGELOG v8.69.0–v8.76.0 (v8.74–v8.76 add 4 read-only seed-gap suggesters — `lts-registry-gap`, `cwe-seed-gap`, `spdx-schema-gap`, `license-map-gap` — CLI/pixi-only, no MCP tool; schema v29 / 46 MCP tools / 23 phases / G99 / 9 envs all unchanged).


> **Rebuild target:** the AI-assisted, semi-autonomous conda-forge packaging factory + offline-tolerant package-intelligence layer + 46-tool MCP API + BMAD multi-project planning infrastructure. **Not the ~1,660 existing recipes** — those are outputs.

---

## 0. Ownership — what this document is, and what it is not

> **Added 2026-07-25.** This PRD is an **integration view**, not a claim of ownership
> over five crafts.

`local-recipes` was for a long time the only BMAD project **no station owned** — and
that is precisely why it drifted. Every other project is pulled forward by its owning
station's retro loop; this one had nothing pulling it, so the SYNC-RUNBOOK had to
substitute for the missing owner. Handing all five parts to a single Smith would have
made it worse, not better: the Charter's § The Lexicon §4 holds that each Smith works
**one craft, not all**, so one owner here would mean their retro loop grounding four
other stations' work.

It is therefore **decomposed**. Each part traces to the Dream whose craft it is; this
document owns only the **rebuild contract for the whole**:

| Part | Scope | Owning Dream | Station |
|---|---|---|---|
| **1** | conda-forge-expert skill | `docs/dreams/packaging-factory.md` *(practice)* | **Mason** |
| **2** | conda_forge_atlas data pipeline | `docs/dreams/pyforge-atlas.md` | **Atlas** |
| **3** | FastMCP tool surface | `docs/dreams/agent-tool-surface.md` | **Marshal** |
| **4** | BMAD infrastructure | `pyforge-marshal.md` · `pyforge-genesis.md` · `regenerable-factory.md` · `agent-portability.md` | **Marshal** |
| **5** | pyforge-packages | the five product Dreams (`pyforge-{warden,atlas,herald,scribe,doctor}.md`) | **Warden · Atlas · Herald · Scribe · Doctor** |

**The document itself is owned by Marshal, via the `regenerable-factory` practice** —
because what this PRD *is*, is the factory's rebuild spec: *every line of code under a
spec it can be rebuilt from*. That is Marshal's standing practice, and it is the only
reading under which a cross-station artifact has a legitimate single owner: Marshal
owns **the ability to rebuild the whole**, not the crafts that fill it.

Two consequences that bind the rest of this document:

- **Part 5 delegates.** Its features are stated here; its stories are **not**.
  Each of the five products has a complete BMAD chain of its own, in its station's
  initiative under `_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/`.
  Duplicating ~100 product stories into this doc would create two sources of truth for
  the same work.
- **Part 3 got its Dream on 2026-07-25.** The FastMCP surface — 9 features, 46 tools —
  had *no* Dream at all; it survived as a single bullet inside `packaging-factory`. It
  was the one genuine gap this decomposition surfaced, and it now owns the open
  two-server question (see § Part 3).

---

## 1. Vision

**An AI agent — given an empty repo, pixi, and Claude Code — can stand up the full `local-recipes` system (Parts 1-5) and produce conda-forge-ready recipes on first authoring, in any network environment from open-internet to fully air-gapped.**

The rebuild target is the **factory**, not its outputs. A successful rebuild reproduces the five parts faithfully enough that the next conda-forge recipe authored by the system passes review on first land — same as today.

---

## 2. Background & Context

### Why rebuild?

This PRD does not assume a destruction event. The rebuild target supports:

1. **Bootstrapping a clean fork** for an organization that wants the system but cannot accept this repo's full git history (license/audit reasons).
2. **Internal proliferation** — replicating the pattern into adjacent repos (`presenton-pixi-image`, `deckcraft`, etc.) without copy-pasting the skill files.
3. **Disaster-recovery readiness** — a documented architecture is a recoverable architecture.
4. **Onboarding clarity** — new contributors should understand the system from documents, not by reading 4,300 lines of `conda_forge_atlas.py`.

### What's in scope

| In scope | Out of scope |
|---|---|
| Pixi monorepo scaffolding (18 envs / 17 features, 154 tasks — 106 in the `local-recipes` feature) | The ~1,660 recipes under `recipes/` |
| conda-forge-expert skill (Part 1, 66 Tier-1 scripts / 57 Tier-2 wrappers + docs) | Recipe-specific upstream patches |
| conda_forge_atlas data pipeline (Part 2, 22 executable phases, schema v29 — 21 tables + 5 views) | Historical CHANGELOG entries (only TL;DR + structure) |
| FastMCP server (Part 3, 46 tools) | Auxiliary `gemini_server.py` (optional) |
| BMAD infrastructure (Part 4: the installed skills, the custom layer, one initiative per station) | Personal `.envrc` files, IDE-specific config |
| **pyforge-packages (Part 5, 5 hatchling dists, one PEP 420 `pyforge` namespace)** | Per-product planning (each has its own BMAD chain) |
| Enterprise/air-gap layer (`_http.py`, JFrog) | Production JFrog mirror setup (operator's problem) |
| Tests (41 files + meta-tests for invariants) | Recipe corpus tests (covered by conda-forge CI) |
| Documentation (SKILL.md, reference, guides, quickref) | This repo's existing `docs/specs/` (preserved as inputs, not rebuilt) |

---

## 3. Users & Jobs-to-be-Done

### Primary users

#### U1: Maintainer (rxm7706 today, future operators)

**JTBD-1.1**: "Author a new conda-forge recipe with confidence that it will pass review on first land."
- Today: 10-step autonomous loop in Claude Code via `conda-forge-expert` skill.
- Success: ≤15 min from `pixi run generate-recipe -- <pkg>` to `pixi run submit-pr -- <pkg>` for a noarch:python package; no review revisions on first PR.

**JTBD-1.2**: "Diagnose why a build failed without reading 4,000 lines of rattler-build output."
- Today: `analyze_build_failure` MCP tool + `guides/ci-troubleshooting.md`.
- Success: failure cause identified in ≤3 min; root-cause fix applied via `edit_recipe`.

**JTBD-1.3**: "Find which of my feedstocks have new upstream releases."
- Today: `behind-upstream` / `staleness-report` CLIs querying conda_forge_atlas.db.
- Success: weekly cron produces a triage list; no per-feedstock manual checks.

**JTBD-1.4**: "Plan a multi-recipe feature with BMAD without losing track of conda-forge constraints."
- Today: BMAD↔CFE integration rules in CLAUDE.md (mandatory skill invocation + retro).
- Success: BMAD-driven story-spec implementations produce conda-forge-ready recipes; no late-stage "wait, this violates STD-001" surprises.

**JTBD-1.5**: "Get a daily punch list across all my feedstocks ranked by urgency."
- Today: `my-feedstocks --triage --maintainer <handle>` (added v8.5.0). Composes Phase G CVE counts + Phase N CI-red flags + Phase M stuck-bot attempts + Phase H upstream lag + open PR / issue counts into one severity-banded score (CRIT ≥1000 / WARN ≥50 / REV ≥10 / ok).
- Success: top-N (default 25) actionable rows per session-start; the CRIT+WARN bands give a "drop-everything" set, REV gives a review queue, all without five separate CLI calls.

**JTBD-1.6**: "Audit my pixi-managed env from multiple angles from a single CLI."
- Today: `env-inspect` (added v8.3.1, renamed at v8.5.1 — was `env-roots`). Eight modes share one `--scope roots|explicits|all` filter: default (graph roots), `--audit` (manifest hygiene: pure-intent / transitively-covered / drifted), `--freshness` (env vs conda-forge vs PyPI lag, live PyPI fetch by default), `--security` (CVE rollup), `--bus-factor` (single-maintainer SPoF list), `--licenses` (SPDX rollup + non-permissive flag), `--sbom {cyclonedx,spdx}` (standard SBOM emission), `--diff OTHER_ENV` (cross-env set+version delta).
- Success: env-side question answered in one command without ad-hoc SQL against `conda_forge_atlas.db`; partial-results-with-stale-warning when atlas is older than 7 days; live PyPI fetch (default-on, 6 h disk cache) keeps `--freshness` accurate even on stale atlas data.

**JTBD-1.7**: "Package an internal, non-conda-forge submittable web application for local use."
- Today: Feature G45 local-only SPA packaging pattern (`noarch:generic`, nodejs build, static site to `share/`, python `http.server` launcher in `bin/`).
- Success: A frontend SPA is packaged and runnable locally without adhering to upstream conda-forge submission constraints.

#### U2: Enterprise operator (air-gap / JFrog admin)

**JTBD-2.1**: "Stand up `local-recipes` inside an air-gapped enterprise without modifying the codebase."
- Today: `.pixi/config.toml` + `*_BASE_URL` env vars + JFrog mirrors.
- Success: full atlas build runs without touching `pypi.org`, `api.anaconda.org`, or AWS S3 directly; only JFrog endpoints.

**JTBD-2.2**: "Operate without leaking credentials to unintended hosts."
- Today: subshell pattern + per-shell `JFROG_API_KEY` discipline.
- Success: zero `X-JFrog-Art-Api` headers in non-JFrog access logs (verified by audit).

#### U3: AI agent (Claude Code or BMAD agent)

**JTBD-3.1**: "On first activation in a conda-forge task, find the constraints and tools I need without re-reading the entire codebase."
- Today: SKILL.md + project-context.md + INDEX.md cascade.
- Success: a Claude Code agent reads ≤3 files before producing a first-pass recipe.

**JTBD-3.2**: "After completing a recipe authoring effort, update the skill with novel findings."
- Today: Rule 2 retro mandate in CLAUDE.md.
- Success: skill version bumps appropriately; CHANGELOG TL;DR reflects every closed effort.

### Secondary users

#### U4: Downstream conda-forge reviewers

JTBD-4.1: Review recipes produced by `local-recipes` without paying a complexity tax. Success: PR descriptions explain non-obvious decisions; recipes pass lint clean.

#### U5: Future contributor (human or agent) to `local-recipes` itself

JTBD-5.1: Add a new MCP tool / pipeline phase / skill reference without breaking invariants. Success: meta-tests catch three-place-rule violations; CHANGELOG entry is written by the contributor, not requested by reviewer.

---

## 4. Goals & Non-Goals

### Goals

| ID | Goal | Measurable outcome |
|---|---|---|
| G1 | **Faithful rebuild of Parts 1-5** | All 46 MCP tools functional; all 22 executable atlas phases run; the active project resolves + 6-layer merge works; every installed skill loads; all five `pyforge` distributions build and import-coexist under the shared PEP 420 namespace |
| G2 | **First-pass recipe authoring success rate ≥90%** | First-pass conda-forge PR acceptance (no review-comment revisions on lint/policy issues) ≥9 of 10 recent recipes |
| G3 | **Atlas refresh resilient to interrupts** | Mid-run kill of `bootstrap-data --fresh` resumes cleanly via `phase_state` cursor + TTL gates; ≤5% rework |
| G4 | **Air-gap operation parity** | Full atlas build + recipe authoring + PR submission run with all `*_BASE_URL` set to JFrog endpoints + `JFROG_API_KEY` correctly scoped; zero cross-host leak |
| G5 | **MCP server availability ≥99% during a Claude Code session** | Server auto-starts at session boot; tool calls fail gracefully on script error without crashing the server |
| G6 | **Drift-detection contract enforces re-sync discipline** | When skill CHANGELOG ships a new MINOR, `last_synced_skill_version` pin signals re-sync; project-context.md and PRD/architecture re-verified within 1 week |
| G7 | **BMAD multi-project hygiene** | `BMAD_ACTIVE_PROJECT` names the project of each invocation; per-project `.bmad-config.toml` overlays apply; no cross-project artifact pollution |

### Non-goals

| ID | Non-goal | Rationale |
|---|---|---|
| NG1 | Rebuild the ~1,600 recipes | Recipes are outputs of the system, not part of it |
| NG2 | Match the existing repo's git history | History is not architecturally significant |
| NG3 | Support conda-build as a parallel build engine | Pixi + rattler-build is the chosen path; conda-build is migration-only |
| NG4 | Implement an enterprise admin UI | CLI + Claude Code is the surface; no web UI |
| NG5 | Match every PATCH-level CHANGELOG entry verbatim | Rebuild tracks MINOR-level functional parity; PATCH fixes accrue post-rebuild via normal retro discipline |
| NG6 | Implement the `.mcp.json` deferred work | Current path-convention discovery is sufficient; explicit registration is a v2 enhancement |
| NG7 | Implement the `_http.py` host-aware refactor | Mitigation patterns (subshell scoping) are documented; architectural fix is a v2 enhancement |

---

## 5. Features

Features are organized by Part. Each feature has an ID, priority (P0 = must-ship, P1 = should-ship, P2 = nice-to-have), and a one-line acceptance description.

### Part 1: conda-forge-expert skill (16 features)

| ID | Feature | Priority | Acceptance |
|---|---|---|---|
| F1.1 | 3-tier directory architecture | P0 | `scripts/` + `.agents/scripts/.../conda-forge-expert/` + `.claude/data/conda-forge-expert/` directories exist with the discipline enforced by `tests/meta/test_all_scripts_runnable.py` |
| F1.2 | 10-step autonomous loop in SKILL.md | P0 | SKILL.md § "Primary Workflow: The Autonomous Loop" enumerates 10 ordered steps with step 8b as the human gate |
| F1.3 | 5 Critical Constraints | P0 | SKILL.md § "Critical Constraints" enumerates: never-mix-formats, stdlib-required, python-min, PyPI-url-pattern, build.bat-call-prefix |
| F1.4 | 44 Tier 1 canonical scripts | P0 | All 44 scripts in `scripts/` accept `--json` and emit valid JSON on stdout |
| F1.5 | 36 Tier 2 CLI wrappers + pixi tasks | P0 | All 36 wrappers in `.agents/scripts/conda-forge-expert/` delegate to Tier 1 via subprocess; each has a matching pixi task |
| F1.6 | 17-lint-code recipe optimizer | P0 | `optimize_recipe` flags STD-001 through OPT-NNN with structured output |
| F1.7 | 106 Recipe Authoring Gotchas (G1-G107) | P0 | SKILL.md § "Recipe Authoring Gotchas" enumerates G1-G107 with cause + fix |
| F1.8 | 41 recipe templates across 13 ecosystems | P0 | `templates/` contains v1 + v0 variants for python, rust, go, c-cpp, r, java, ruby, dotnet, fortran, multi-output, nodejs, perl + conda-forge-yml config-template; verified 41 files (39 `.yaml` + 2 `.yml`) / 13 dirs at 2026-05-12 |
| F1.9 | 11 reference docs + 8 guides + 2 quickrefs | P0 | All documentation files exist with content; `INDEX.md` task→tool navigator points correctly |
| F1.10 | `MANIFEST.yaml` + `install.py` portability | P1 | The skill can be moved to another repo and `install.py` bootstraps the wrappers + pixi tasks |
| F1.11 | Build failure protocol | P0 | SKILL.md § "Build Failure Protocol" enumerates stop/preserve/analyze/root-cause/apply/retry with 3-cycle escalation |
| F1.12 | Migration protocol (v0 → v1) | P0 | `migrate_to_v1` uses feedrattler; "strangler pattern" — migrate-in-same-PR-as-touch. Emphasizes the massive active migration effort to replace legacy `meta.yaml` files. |
| F1.13 | Mapping subsystem (PyPI ↔ conda) | P0 | `pypi_conda_mappings/` (current) + `mappings/` (legacy) coexist; `name_resolver.py` uses both |
| F1.14 | 41 tests (unit + integration + meta) | P0 | `pixi run test` passes offline subset; `pixi run test-all` passes full suite (meta-tests enforce three-place rule + schema-header invariant) |
| F1.15 | CHANGELOG.md with TL;DR | P0 | TL;DR section reflects the current MINOR/PATCH version; older entries chronological |
| F1.16 | Local-Only SPA Packaging (Feature G45) | P1 | Support for `noarch:generic` packages that build via `nodejs` (`npm ci` + `npx vite build`) and provide a Python `http.server` launcher, bypassing upstream submission rules. |

### Part 2: conda_forge_atlas data pipeline (14 features)

| ID | Feature | Priority | Acceptance |
|---|---|---|---|
| F2.1 | SQLite schema v29 with 21 tables + 4 views (incl. `pypi_universe` side table separating PyPI directory from working set + `pypi_intelligence` enrichment + `pypi_universe_serial_snapshots` history + per-day/platform/python/channel download tables [`pypi_downloads_daily`, `package_platform_downloads`, `package_python_downloads`, `package_channel_downloads`] + `cisa_kev` overlay [v8.5.3] + `epss_scores` + `cwe_categories` [v8.6.0]; views `v_actionable_packages`, `v_pypi_candidates`, `v_packages_enriched`, `v_current_version_vulns`) | P0 | `init_schema()` creates packages + 20 supporting tables + 4 views; SCHEMA_VERSION constant matches (=28); v19→v28 migrations applied idempotently on stale DBs |
| F2.2 | 22 phases (B → N + PyPI-intelligence O/P/Q/R/S; live order B/B.5/B.6/C/C.5/D/O/P/Q/R/S/E/E.5/F/G/G'/H/J/K/L/M/N — O/P/Q/R/S added v8.1.0) via PHASES registry | P0 | `conda_forge_atlas.py:PHASES` list matches the 22-tuple order; case-insensitive `get_phase()` works |
| F2.3 | `bootstrap-data` orchestrator | P0 | `--fresh`, `--resume`, `--status`, `--no-vdb`, `--no-conda-forge-atlas`, `--phase-h-source` flags; per-step timeouts via `BOOTSTRAP_<STEP>_TIMEOUT` |
| F2.4 | `atlas-phase <ID>` single-phase CLI | P0 | `--reset-ttl`, `--list`; supports B/B.5/B.6/C/C.5/D/O/P/Q/R/S/E/E.5/F/G/G'/H/J/K/L/M/N |
| F2.5 | TTL gates on F/G/H/K phases | P0 | Scoped `UPDATE packages SET *_fetched_at = NULL` predicates match phase eligibility; tested by `test_atlas_phase_reset_ttl.py` |
| F2.6 | `phase_state` checkpointing on B/D/N | P0 | Cursor stored + read; status enum (in_progress/completed/failed); resume skips items ≤ cursor |
| F2.7 | Phase F S3 parquet backend | P0 | `PHASE_F_SOURCE=auto\|anaconda-api\|s3-parquet`; auto path probes api.anaconda.org, falls through |
| F2.8 | Phase H cf-graph offline backend | P0 | `PHASE_H_SOURCE=pypi-json\|cf-graph`; `--fresh` defaults to cf-graph for fast cold-start |
| F2.9 | 60s progress heartbeat + capped cadence | P0 | `progress_every = min(max(N, len // 40), 2500)` + 60s wall-clock heartbeat closes "Phase H hangs" UX bug |
| F2.10 | 21 public CLIs (2 orchestration + 16 query + 3 external-catalog fetchers — `fetch-cisa-kev` v8.5.3, `fetch-epss` + `fetch-cwe-catalog` v8.6.0; query-CLI set incl. `pypi-intelligence` v8.1.0 + `env-inspect` v8.3.1/v8.5.1 + `my-feedstocks --triage` v8.5.0 + v8.6.0 flag additions on `staleness-report` / `my-feedstocks` / `cve-watcher` / `detail-conda-forge-atlas`) | P0 | All have Tier 2 wrappers + pixi tasks; all read-side CLIs offline-safe; the three catalog fetchers are opt-in operator-invoked maintenance (auto-pulled by maintainer + admin profiles; consumer profile skips for air-gap preservation) |
| F2.11 | Phase G/G' require `vuln-db` env | P0 | Phases short-circuit cleanly if `vuln-db` not active; `VDB_HOME` env var auto-set by env activation |
| F2.12 | Idempotent additive schema migrations | P0 | `init_schema()` on a stale DB migrates to v28 without data loss |
| F2.13 | PyPI-intelligence layer (phases O/P/Q/R/S) | P0 | The pipeline enriches PyPI-namespace candidates into the `pypi_universe` reference table + `pypi_intelligence` side table (activity band, official 30/90-day downloads, cross-channel presence, per-project license/classifiers/packaging shape) and computes a `conda_forge_readiness` score (0-100) + `recommended_template` per candidate; surfaced via the `pypi-intelligence` + `pypi-only-candidates` read-side CLIs; profile-gated (admin = all five phases, maintainer = O+Q, consumer = O only) |
| F2.14 | Security-signals overlays (CISA KEV / EPSS / CWE) | P0 | The atlas overlays three external security catalogs onto vulnerable packages — `cisa_kev` (CISA Known Exploited Vulnerabilities), `epss_scores` (Exploit Prediction Scoring System), `cwe_categories` (CWE weakness classification) — pulled by opt-in operator-invoked fetchers (`fetch-cisa-kev`, `fetch-epss`, `fetch-cwe-catalog`); maintainer + admin profiles auto-pull all three, consumer profile skips for air-gap preservation; Phase G / G' rolls the signals up so `vuln_kev_affecting_current` + max-EPSS + top-CWE populate |

### Part 3: FastMCP server (9 features)

> **Owning Dream:** `docs/dreams/agent-tool-surface.md` (**Marshal**) — authored
> 2026-07-25. Until then this part had no Dream at all, surviving as one bullet
> inside `packaging-factory`. **Open question it now owns:** the factory runs
> **two** FastMCP servers — this 46-tool one in `conda_forge_server.py` plus `pyforge-atlas`'s own
> **11-tool** server (`src/shared/packages/pyforge-atlas/src/pyforge/atlas/mcp/server.py`).
> The second is additive by accident rather than by design; whether the surface
> federates, merges, or stays split is undecided. Note also that registration is
> manual (`~/.claude.json`), so **a fresh clone gets zero tools** — the sharpest
> gap between `regenerable-factory`'s promise and what a new machine gets.

| ID | Feature | Priority | Acceptance |
|---|---|---|---|
| F3.1 | `conda_forge_server.py` with `FastMCP("conda-forge-expert")` | P0 | Server starts via stdio transport; registers as `conda-forge-expert` |
| F3.2 | 46 `@mcp.tool()` registrations (incl. `pypi_only_candidates` v7.9.0, `pypi_intelligence` v8.1.0, `env_inspect` 8-mode dispatcher v8.5.0/v8.5.1, extended `my_feedstocks` with triage v8.5.0, + the 7 net-new tools in F3.9) | P0 | All 46 tools enumerated in `architecture-mcp-server.md` § "The Tools by Surface" are present and functional |
| F3.3 | Thin-subprocess wrapper pattern | P0 | Every tool body is ≤30 lines; delegates via `_run_script(SCRIPT_PATH, args)` |
| F3.4 | `_run_script` helper with 3-tier error handling | P0 | Handles FileNotFoundError, JSONDecodeError, TimeoutExpired; returns structured error dict |
| F3.5 | 2 async tools (`trigger_build`, `update_cve_database`) | P0 | Async tools use `Context` for progress reporting; fire-and-forget pattern for builds |
| F3.6 | Out-of-band state files (`build_summary.json`, `build.pid`) | P0 | Files at repo root; tolerated when absent |
| F3.7 | `mcp_call.py` JSON-RPC client | P1 | Allows shell-side tool invocation outside Claude Code; 300s timeout |
| F3.8 | `gemini_server.py` auxiliary | P2 | Gemini API bridge; requires `GEMINI_API_KEY`; not required for primary flow; includes `urllib` fallback if `requests` is unavailable |
| F3.9 | 7 net-new MCP tools (atlas + ops surfaces) | P0 | `pypi_intelligence` + `pypi_only_candidates` (PyPI-intelligence surface), `platform_breakdown` + `pyver_breakdown` + `channel_split` (download-breakdown surface), `download_pr_artifacts` (PR-artifact downloader), `env_inspect` (8-mode pixi-env auditor) are each registered and return valid JSON |

### Part 4: BMAD infrastructure (10 features)

| ID | Feature | Priority | Acceptance |
|---|---|---|---|
| F4.1 | BMAD modules, pinned by `skills-lock.json` | P0 | `_bmad/` directory with `config.toml` + `custom/` + `method/scripts/` + `scripts/` |
| F4.2 | 6-layer config merge | P0 | `resolve_config.py` merges layers 1-6 in priority order; verified by per-layer override tests |
| F4.3 | Active-project resolution (3 priorities) | P0 | `--project <slug>` > `BMAD_ACTIVE_PROJECT` env > none |
| F4.5 | Installed skills | P0 | The BMAD modules' skills + the engineering-practice skills + **1 repo-specific** (`conda-forge-expert`), each a folder of `.agents/skills/` with a SKILL.md. The rebuild holds no stray `.claude/skills/data/` directory (no SKILL.md inside). All loadable via `Skill` tool. |
| F4.6 | `conda-forge-expert` repo-specific skill | P0 | Lives at `.claude/skills/conda-forge-expert/`; Parts 1-3 reference it |
| F4.7 | Per-skill customization layer | P1 | `_bmad/custom/<skill>.toml` files merge with skill's `customize.toml` via `resolve_customization.py` |
| F4.8 | Multi-project directory layout | P0 | One initiative folder per station under `_bmad-output/program-pyforge/tickets/` + `_bmad-output/projects/<slug>/implementation-artifacts/` per project |
| F4.9 | CLAUDE.md BMAD↔CFE integration rules | P0 | Rule 1 (mandate skill invocation) + Rule 2 (mandate retro closeout) codified verbatim |
| F4.10 | `project-context.md` with drift-detection contract | P0 | Foundational rules + `last_synced_skill_version` MINOR pin + `(Sync: ...)` tags per section |

### Cross-cutting features (8 features)

| ID | Feature | Priority | Acceptance |
|---|---|---|---|
| FX.1 | `_http.py` auth chain (truststore + JFrog + GitHub + .netrc) | P0 | Single source of outbound HTTP for all parts; per-host `*_BASE_URL` overrides functional |
| FX.2 | 9 pixi envs | P0 | `linux`, `osx`, `win`, `build`, `grayskull`, `conda-smithy`, `local-recipes` (default), `vuln-db`, `gcloud` (Phase P BigQuery auth) |
| FX.3 | JFROG_API_KEY cross-host leak mitigation docs | P0 | Documented in CLAUDE.md + project-context.md + docs/enterprise-deployment.md + deployment-guide.md |
| FX.4 | `vuln-db` env separation | P0 | AppThreat vdb deps NOT in default env; activation hook sets `VDB_HOME` |
| FX.5 | `docs/pixi-config-jfrog.example.toml` starter | P1 | Drop-in `.pixi/config.toml` template for JFrog deployments |
| FX.6 | Permission gate config (`.claude/settings.json`) | P0 | Sensible default allow-list; per-namespace MCP tool permissions; `--force` push denied |
| FX.7 | `build-locally.py` Docker wrapper | P0 | Linux builds run in Docker; osx/win run on host; cross-compile via SDKs/ |
| FX.8 | AI Provenance Tracking Hook | P1 | **Retired 2026-11-25** (steward Story 134.2). `.claude/hooks/post-tool-call.py` posted each edited file's path to a local provenance server; no harness registered it and no file in the tree served its endpoint, so it never ran. The file and its test are removed |

### Part 5: pyforge-packages (5 features)

> **Owning Dreams:** the five product Dreams — `pyforge-{warden,atlas,herald,scribe,doctor}.md`.
> **This section states features, not stories.** Each product carries its own complete
> BMAD chain in its station's initiative; duplicating them here would create two sources
> of truth. Rebuild scope is the *shape* — the namespace, the workspace wiring, the envs —
> not the products' internals.

| ID | Feature | Priority | Acceptance |
|---|---|---|---|
| F5.1 | Five hatchling-built distributions under `src/shared/packages/` | P0 | `pyforge-warden`, `pyforge-atlas`, `pyforge-herald`, `pyforge-scribe`, `pyforge-doctor` each build from their own `[package]` table |
| F5.2 | One PEP 420 implicit `pyforge` namespace | P0 | **No** distribution ships `src/pyforge/__init__.py` — that absence is load-bearing; all five import-coexist when installed independently |
| F5.3 | Pixi workspace members via path dependencies | P0 | Each is a member with its own `[package]` and **no** `[workspace]` table; root `[workspace]` sets `preview = ["pixi-build"]` and deliberately has no `members` key |
| F5.4 | Six lean `no-default-feature` product envs | P0 | `pyforge-{warden,atlas,doctor,scribe,herald}` + `bmad-ui` resolve independently of the 9 factory envs (18 envs / 17 features total) |
| F5.5 | Per-product gates wired as pixi tasks | P0 | Each product's test gate is invocable from the root workspace (e.g. `pyforge-warden-test`, `kedro-test`) |

**Total features: 62** — 16 (Part 1) + 14 (Part 2) + 9 (Part 3) + 10 (Part 4) + 5 (Part 5) = 54 in the parts, plus 8 cross-cutting (FX.1–FX.8).

---

## 6. Success Metrics

Quantitative measures that determine rebuild success. Measured post-deploy on a fresh installation.

### Functional parity metrics

| Metric | Target | How measured |
|---|---|---|
| MCP tools functional | 46 / 46 | `mcp_call.py <tool>` returns valid JSON for each |
| Atlas phases run to completion | 22 / 22 | `atlas-phase <ID>` exits 0 for each on a non-fresh DB |
| Pixi envs build cleanly | 9 / 9 | `pixi install -e <env>` succeeds for each |
| Skills load via Skill tool | 65 / 65 | Each skill activatable via `Skill:` invocation |

### Performance metrics

| Metric | Target | Note |
|---|---|---|
| `bootstrap-data --fresh` cold time (auto-mode) | ≤90 min | Was 30-45 min in production; rebuild can budget 2x slack |
| `bootstrap-data --resume` warm time (TTL gates active) | ≤45 min | Same as production |
| `atlas-phase F` (S3 parquet, warm) | ≤30 sec | Parquet cache hit |
| `atlas-phase H` (cf-graph, cold) | ≤60 sec | Bulk local file scan |
| Single MCP tool call overhead (subprocess) | ≤500 ms | Includes Python startup + script import + JSON encode |
| `pixi run validate -- recipes/<pkg>` | ≤5 sec | rattler-build --render + schema validation |

### Quality metrics

| Metric | Target | Note |
|---|---|---|
| Test suite pass rate (`pixi run test`) | 100% | Offline subset, deterministic |
| Test suite pass rate (`pixi run test-all`) | ≥98% | Full suite incl. network/slow; allows transient network failures |
| Meta-test enforcement (`test_all_scripts_runnable.py`) | 100% | Every Tier 1 script accounted for |
| First-pass conda-forge PR acceptance | ≥90% | Recipes authored by the rebuilt system pass review on first land |

### Air-gap metrics

| Metric | Target |
|---|---|
| Full atlas build with `JFROG_API_KEY` unset | Pass |
| Full atlas build with `*_BASE_URL` set to JFrog endpoints | Pass |
| Zero `X-JFrog-Art-Api` headers in non-JFrog access logs (operator audit) | Pass |
| Recipe submission with `JFROG_API_KEY` scoped to subshell | Pass |

---

## 7. Constraints & Assumptions

### Technical constraints

| ID | Constraint | Rationale |
|---|---|---|
| C1 | **Pixi 0.67.2+** as the only env manager | No conda, no venv, no manual env setup |
| C2 | **Python 3.11+** | `_bmad/scripts/*.py` use stdlib `tomllib` (3.11+) |
| C3 | **rattler-build, not conda-build** | Modern build engine; v0 conda-build is migration-only |
| C4 | **v1 `recipe.yaml`, not v0 `meta.yaml`** | All new recipes; v0 is migration source only |
| C5 | **SQLite (WAL mode)** for conda_forge_atlas.db | Single-file portability; concurrent reads; no DB server |
| C6 | **FastMCP** for MCP server | Python-native; auto-discovery by Claude Code |
| C7 | **BMAD-METHOD v7+** | The multi-project layout is the ticket store: one program, one initiative per station |
| C8 | **No public-host hard dependencies** (atlas pipeline) | Air-gap support via S3 parquet + cf-graph backends |
| C9 | **All HTTP through `_http.py`** | Single auth chain; consistent JFROG/GitHub/.netrc handling |

### Business / operational constraints

| ID | Constraint | Rationale |
|---|---|---|
| C10 | **BSD-3-Clause license** | Compatible with conda-forge ecosystem |
| C11 | **`rxm7706` as default maintainer** | The current operator's identity |
| C12 | **Five target platforms** | linux-64 + linux-aarch64 + osx-64 + osx-arm64 + win-64 (matches conda-forge expectations) |
| C13 | **Drift-detection contract is non-negotiable** | `last_synced_skill_version` MINOR pin is the rebuild's correctness backstop |

### Assumptions

| ID | Assumption | Risk if false |
|---|---|---|
| A1 | Operator has Docker available for Linux builds | High — `recipe-build-docker` task can't run; must use `recipe-build` directly on host |
| A2 | Operator has `gh` CLI installed and authenticated | High — `submit_pr` / `prepare_pr` fail; rebuilt system unusable for PRs |
| A3 | Claude Code is the primary execution surface | Medium — for shell-only operators, `mcp_call.py` is the fallback; BMAD workflows still need Claude Code |
| A4 | JFrog Artifactory has Conda + PyPI Remote Repositories configured (for air-gap deployments) | Medium — operator must configure mirrors; pre-rebuild blocker if mirrors don't exist |
| A5 | `github.com` is reachable (or proxied) for cf-graph tarball | Low — Phase H fallback to pypi-json path if github.com unreachable |
| A6 | Operator does not commit `JFROG_API_KEY` to `~/.bashrc` | Critical — cross-host leak guaranteed if true; doc warning is the only mitigation |

### System Gaps & Limitations

| ID | Gap / Limitation | Description / Context |
|---|---|---|
| L1 | Strict Format Segregation | `build_all.py` cannot mix `meta.yaml` and `recipe.yaml` in a single build batch. |
| L2 | WSL Limitations for `meta.yaml` | `conda-build` fails natively on WSL due to Windows filesystem constraints, forcing a fallback to Docker. |
| L3 | Rattler Dependency Resolution | Build scripts delegate topological sorting to rattler's internal resolution instead of building a precise native graph. |
| L4 | Incomplete Pixi Integration | System scripts (e.g. `build-locally.py`) are not fully unified under native `pixi.toml` tasks yet. |
| L5 | Ecosystem Support for Autotick Bot | Automatic updater tools are heavily optimized for PyPI/GitHub, but lack equivalent support for CRAN, npm, or Cargo. |
| L6 | macOS Docker Isolation | There is persistent friction and required workarounds when simulating Linux builds via Docker on Apple Silicon. |

---

## 8. Open Questions → Confirmed Decisions

The 7 open questions below are **CONFIRMED by operator (rxm7706) 2026-05-12**, with the recommended outcome accepted in each case. PRD status flips to `approved`. Sprint planning is unblocked across all 5 waves.

History: tentatively resolved 2026-05-12 → operator-confirmed 2026-05-12 (same day, single review pass).

### Q-PRD-01 (Part 3, P1) → TENTATIVE: include `.mcp.json` in v1

**Should the rebuild include `.mcp.json` registration for the MCP server?**

- **Pros**: portable across Claude Code installations; explicit; survives Claude Code version changes
- **Cons**: extra file to maintain; current path-convention discovery works
- **Recommendation**: include in v1 rebuild; the cost is minimal and the operator benefit (no surprises in fresh installs) is high
- **Source**: deferred per `docs/specs/claude-team-memory.md` Q13

**✅ CONFIRMED DECISION (2026-05-12, operator-approved): ACCEPTED — include `.mcp.json` in v1.**
- **Story confirmed**: E10.S9 (Author `.mcp.json` registration) stands as written.
- **Operator override**: If you change this to "defer", move E10.S9 to deferred work (DW11) and update the readiness report.

### Q-PRD-02 (cross-cutting, P0) → TENTATIVE: carry forward; refactor in v2

**Should `_http.py` be refactored to be host-aware in the rebuild, or carry forward the cross-host leak as a documented constraint?**

- **Pros (refactor now)**: architecturally eliminates the security risk
- **Cons**: substantially more complex `_http.py`; requires per-host policy tables; risk of breaking some currently-working flows
- **Recommendation**: carry forward as documented constraint in v1; refactor in v2. Justification: mitigation patterns are well-documented in 3 places; refactor scope is large enough to warrant its own design pass
- **Source**: deferred per auto-memory `project_http_jfrog_unconditional_injection.md`

**✅ CONFIRMED DECISION (2026-05-12, operator-approved): ACCEPTED — defer host-aware refactor to v2.**
- **No story changes**: DW2 (in §9) covers the v2 work; v1 ships with documentation-based mitigation.
- **Risk acknowledged**: PRD R8 (operator hygiene as security boundary) explicitly accepts this trade-off.
- **Operator override**: If you decide to refactor in v1, add a new epic (Epic 3.5 between current Epic 3 and Epic 4) with ~6-8 stories covering host-allow-list policy tables + per-host-config + unit tests. Estimate: 1-2 sprint-weeks.

### Q-PRD-03 (Part 1, P2) → TENTATIVE: promote G6 to SKILL.md

**Should the rebuild promote G6 (`get_build_summary` false negatives) from CHANGELOG v7.7.1 to SKILL.md § "Recipe Authoring Gotchas"?**

- **Pros**: closes a known doc drift; agents reading SKILL.md first will see the warning
- **Cons**: SKILL.md is already 914 lines
- **Recommendation**: yes — add G6 to SKILL.md as part of v1 rebuild; cost is one paragraph
- **Source**: noted in `architecture-conda-forge-expert.md` § Recipe Authoring Gotchas

**✅ CONFIRMED DECISION (2026-05-12, operator-approved): ACCEPTED — promote G6 to SKILL.md.**
- **Story confirmed**: E6.S1f (SKILL.md gotchas section) includes G6 (was "G1-G6" but noted as Q-PRD-03 dependent).
- **Closes doc drift**: this is one of the "no drift on rebuild" benefits.
- **Operator override**: trivial to revert — drop G6 from E6.S1f acceptance criteria.

### Q-PRD-04 (Part 2, P1) → TENTATIVE: simple 60s backoff in v1

**Should Phase K (VCS version lookup) include built-in rate-limit backoff in the rebuild?**

- **Pros**: closes the GitHub secondary rate-limit failure mode; reduces operator pain
- **Cons**: backoff logic adds complexity; current `--reset-ttl`-per-day cron pattern works
- **Recommendation**: add a simple 60s-on-403-secondary backoff; full exponential backoff is a v2 enhancement
- **Source**: auto-memory `project_phase_k_secondary_rate_limit.md`

**✅ CONFIRMED DECISION (2026-05-12, operator-approved): ACCEPTED — simple 60s-on-403 backoff in v1; full exponential deferred to v2.**
- **New story added**: E8.S17 (Phase K secondary-rate-limit backoff) — see Epic 8 in `tickets.toml`.
- **Scope**: detect HTTP 403 with `secondary rate limit` body; sleep 60s; retry once; if still 403, mark `github_version_last_error` and skip the row.
- **Acceptance**: synthetic-fixture test: 403 → sleep → retry → success path; 403 → sleep → 403 → error path. Both tested.
- **Estimated complexity**: S (~10-15 LOC + test).
- **Operator override**: drop E8.S17 to revert; existing TTL pattern still works.

### Q-PRD-05 (Part 4, P0) → TENTATIVE: include empty sibling-project stubs

**Should the rebuild include sibling BMAD projects (`deckcraft`, `presenton-pixi-image`) or just `local-recipes`?**

- **Pros (siblings included)**: rebuilt repo immediately supports multi-project pattern; better testbed for active-project resolution
- **Cons**: siblings have their own complexity; some are gitignored
- **Recommendation**: rebuild includes empty `_bmad-output/projects/{deckcraft,presenton-pixi-image}/` directories + `.bmad-config.toml` stubs; full sibling artifacts are out of scope (operator imports them as needed)
- **Source**: open

**✅ CONFIRMED DECISION (2026-05-12, operator-approved): ACCEPTED — empty sibling stubs + .bmad-config.toml.**
- **Story confirmed**: E2.S7 (Create deckcraft + presenton-pixi-image stubs) stands as written.
- **Scope**: each sibling gets `_bmad-output/projects/<slug>/` with empty planning and implementation folders + a single `.bmad-config.toml` declaring the project name + empty overrides. No content.
- **Operator override**: drop E2.S7 to skip; only `local-recipes` would exist. (Not recommended — defeats the multi-project testbed value.)

### Q-PRD-06 (cross-cutting, P1) → TENTATIVE: include CI templates with `.template.yml` suffix

**Should the rebuild include CI pipelines (Azure DevOps + GitHub Actions)?**

- **Pros**: rebuilt repo is immediately CI-ready
- **Cons**: CI is operator-environment-specific (Azure org, GitHub repo URL, secrets)
- **Recommendation**: include CI templates as `.azure-pipelines/*.template.yml` + `.github/workflows/*.template.yml`; operator renames + customizes
- **Source**: open

**✅ CONFIRMED DECISION (2026-05-12, operator-approved): ACCEPTED — ship CI as `.template.yml` files; operator renames + customizes.**
- **Story confirmed**: E12.S9 (Author CI pipeline templates) stands as written.
- **Scope**: `.azure-pipelines/recipe.yml.template`, `.github/workflows/sync-pypi-mappings.yml.template`, `.github/workflows/*.yml.template` covering build + lint + sync-mappings.
- **Documentation**: `deployment-guide.md` § CI / CD includes "rename + customize" instructions.
- **Operator override**: if you'd rather ship empty placeholders or skip entirely, drop or modify E12.S9.

### Q-PRD-07 (Part 1, P2) → TENTATIVE: do NOT commit macOS SDK; document acquisition

**Should the rebuild include the macOS SDK (`SDKs/MacOSX11.0.sdk.tar.xz`) for cross-compile?**

- **Pros**: enables linux-host → osx-64 cross-compile out-of-the-box
- **Cons**: 200MB committed binary; license compliance concerns
- **Recommendation**: do NOT commit; document SDK acquisition + extraction in `deployment-guide.md`; provide `pixi run build-local-setup-sdk` task that fetches from operator-provided location
- **Source**: open

**✅ CONFIRMED DECISION (2026-05-12, operator-approved): ACCEPTED — do not commit SDK; provide acquisition docs + setup task.**
- **Story confirmed**: E13.S2 (Author `docs/enterprise-deployment.md`) includes a "Cross-compile SDK acquisition" subsection.
- **Pixi task confirmed**: `pixi run build-local-setup-sdk` task in `pixi.toml` (already exists in Wave 1 Epic 1 scope; no change needed).
- **Operator override**: if you do want to commit the SDK, add it to `SDKs/` and remove the acquisition docs. Be aware of the licensing risk.

---

### Decision summary

| Q-PRD | Decision | Affected stories | Operator status |
|---|---|---|---|
| Q-PRD-01 | INCLUDE `.mcp.json` | E10.S9 confirmed | ✅ CONFIRMED 2026-05-12 |
| Q-PRD-02 | DEFER host-aware refactor | None (DW2 stands) | ✅ CONFIRMED 2026-05-12 |
| Q-PRD-03 | PROMOTE G6 to SKILL.md | E6.S1f scope expanded | ✅ CONFIRMED 2026-05-12 |
| Q-PRD-04 | SIMPLE 60s backoff | **E8.S17 added** | ✅ CONFIRMED 2026-05-12 |
| Q-PRD-05 | INCLUDE sibling stubs | E2.S7 confirmed | ✅ CONFIRMED 2026-05-12 |
| Q-PRD-06 | INCLUDE CI templates | E12.S9 confirmed | ✅ CONFIRMED 2026-05-12 |
| Q-PRD-07 | DO NOT commit SDK | E13.S2 scope expanded | ✅ CONFIRMED 2026-05-12 |

**Net story changes**: +1 story (E8.S17 for Q-PRD-04). All decisions confirmed; PRD §12 sign-off promoted to `approved`.

---

## 9. Deferred Work (out of scope for v1 rebuild)

Captured here so they aren't forgotten. All have detailed treatment in source docs.

| ID | Description | Source |
|---|---|---|
| DW1 | `.mcp.json` server registration (if Q-PRD-01 chooses defer) | `docs/specs/claude-team-memory.md` Q13 |
| DW2 | `_http.py` host-aware refactor | `project_http_jfrog_unconditional_injection.md` |
| DW3 | Phase K rate-limit exponential backoff | `project_phase_k_secondary_rate_limit.md` |
| DW4 | Phase F+ richer metrics (rolling 30/90-day downloads, trend slope) | `docs/specs/atlas-phase-f-s3-backend.md` Waves 2-3 |
| DW5 | `platform_breakdown`, `pyver_breakdown`, `channel_split` MCP tools | Same spec, Wave 3 |
| DW6 | conda-forge-tracker subsystem | `docs/specs/conda-forge-tracker.md` |
| DW7 | copilot-bridge VS Code extension | `docs/specs/copilot-bridge-vscode-extension.md` |
| DW8 | DB-GPT conda-forge packaging | `docs/specs/db-gpt-conda-forge.md` |
| DW9 | Claude team memory subsystem | `docs/specs/claude-team-memory.md` |
| DW10 | Cursor SDK local recipe | `_bmad-output/projects/local-recipes/implementation-artifacts/spec-cursor-sdk-local-recipe.md` |
| DW11 | Extend per-batch checkpoint + hard-timeout watchdog pattern (introduced in v8.5.2 Phase K hang fix) to Phases L (registry version) and M (cf-graph pr_info); both still write checkpoints only at phase end | `retro-phase-k-hang-fix-2026-05-23.md` § Follow-up |
| ~~DW12~~ ✅ **SHIPPED v8.5.3 (2026-05-23)** | ~~Fix the `packages.vuln_*_affecting_current` rollup-staleness drift: columns can go stale between Phase G runs when Phase B advances `latest_conda_version` afterward. The 2026-05-23 channel-wide CVE audit found 6 false positives (airflow, ibis-framework, jupyterlite-core, pytorch-cpu, starlette, strawberry-graphql) where the atlas-stored count flagged the feedstock as currently vulnerable but the live vdb scan saw the new latest version is clean. Fix: either re-run the rollup as a Phase G' tail step after every Phase B advance, OR drop the rollup columns and compute the predicate at query time from `package_version_vulns JOIN packages.latest_conda_version`. Second option preferred — eliminates the drift class entirely.~~ **Both options shipped** for defense in depth: `v_current_version_vulns` SQL view (query-time-correct; new code should prefer the view) + `_phase_g_sync_current_rollup` tail step on `phase_g_prime_per_version_vulns` (keeps the rollup columns valid for backward-compat). See CHANGELOG v8.5.3 DW12 section. | This session's CVE audit (`/tmp/conda-forge-atlas-cve-audit-20260523-170057.md`) + atlas-signal-scope analysis |
| ~~DW13~~ ✅ **SHIPPED v8.5.3 (2026-05-23)** | ~~Expand vdb sources beyond OSV + GitHubSource. Current `vdb.meta` shows only those two are loaded (893,580 records) — `aqua` source (which carries the CISA KEV catalogue), `nvd.py`, and `npm.py` ingestors exist in `appthreat-vulnerability-db` but aren't invoked. Loading the aqua source would populate `vuln_kev_affecting_current` (currently always 0 across the channel). Trade-off: ~+800 MB to the vdb cache; worth it for the security signal.~~ **Closed via Path C, not the original `--cache-os` plan**: the appthreat aqua source hardcodes `kevc` (CISA KEV directory) into `DEFAULT_IGNORE_SOURCE_PATTERNS` with no env-var override, so `--cache-os` downloads 33 GB without delivering the KEV signal (first attempt crashed mid-pull confirming the trap). Replaced with `cisa_kev` table (schema v23) + `fetch-cisa-kev` pixi task pulling the ~2 MB CISA JSON feed directly, + Phase G / G' overlay that ORs the local KEV set with vdb's per-CVE `kev` field. 1,602 CVEs loaded in 0.74 s on the live run; 19 new unit tests. See `.claude/skills/conda-forge-expert/CHANGELOG.md` v8.5.3 entry and retro at `_bmad-output/projects/local-recipes/implementation-artifacts/retro-dw12-dw13-2026-05-23.md`. | This session's appthreat-vulnerability-db source-coverage analysis |
| DW14 | Phase G' rollup expansion — atlas currently tracks only Critical/High/KEV-affecting-current. vdb exposes additional severity-relevant signals at no extra fetch cost: Medium-affecting-current count (where ≥3 Medium aggregate to High-equivalent risk), Low-affecting-current count, EPSS score (Exploit Prediction Scoring System), CWE category mapping (RCE vs DoS vs traversal), and `withdrawn` advisory filter. Plus PyPI yanked-flag (PEP 592) channel-wide (Phase R captures it for top-N candidates only). **Mostly addressed by v8.6.0** (`docs/specs/atlas-appthreat-deep-signals.md`): EPSS + CWE rollup ✅ SHIPPED via Waves A+B (commits e4ba891cd2 + e22c531ac2; schema v23 → v24 → v25 with epss_scores + cwe_categories side tables + 4 packages columns; 213 + 216 actionable packages enriched live); withdrawn-filter VERIFIED-UNNECESSARY because vdb's OSV + GHSA sources skip withdrawn at ingest (`appthreat-vulnerability-db/lib/osv.py:91` + `gha.py:184-185`); blint binary-hardening CANCELLED Wave C pre-implementation (low signal in conda-forge's hermetic compile env). **Residual open for v8.7.x:** Medium-affecting-current count + Low-affecting-current count + PEP-592 yanked-flag channel-wide. | This session's atlas-signal-scope redefinition |
| ~~DW15~~ ✅ **SHIPPED v8.6.0 (2026-05-24)** | ~~_placeholder reserved during 2026-05-23 retro for follow-on AppThreat-ecosystem signals (EPSS / CWE / withdrawn) — superseded by the v8.6.0 spec `docs/specs/atlas-appthreat-deep-signals.md` which bundles them into Waves A-D._~~ **Shipped** via Waves A + B of v8.6.0 (Wave C cancelled pre-implementation — see DW14 mostly-addressed note + CHANGELOG v8.6.0 entry). | retro-appthreat-deep-signals-2026-05-24.md § Follow-ups |
| DW16 | _placeholder reserved during 2026-05-23 retro for "pixi-task cmd-change CI check" — a meta-test that detects single-line `cmd =` edits in `pixi.toml` (via `git diff origin/main pixi.toml`) and runs the affected task's `--help` or `--dry-run` to catch flag-flip traps like the `--cache → --cache-os` 33 GB-crash incident. Out of v8.6.0 scope (atlas-signal work); pick up as a tooling-spec when next pixi.toml cmd-edit causes incident. | retro-dw12-dw13-2026-05-23.md § Follow-ups |
| ~~DW17~~ ✅ **SHIPPED (reconciled 2026-06-20)** | ~~`scan_project --pixi-lock <file>` mode via cdxgen `parsePixiLockFile` shell-out. cdxgen DOES support pixi.lock (verified 2026-05-23 against `CycloneDX/cdxgen` `lib/helpers/utils.js@9798-9920`; emits `pkg:conda/<name>@<version>-<build>?os=<subdir>` purls with URL + sha256 + license + `depends:` edges), but does NOT parse `recipe.yaml`/`meta.yaml` directly. Today `scan_project` accepts `--conda-env`, `--venv`, `--sbom-in`, manifest/lockfile types — but not `--pixi-lock`. Add a new input mode that shells out to `cdxgen -t pixi -o /tmp/bom.json <path>` and re-enters the `--sbom-in` code path with the produced BOM.~~ **Shipped via a native Python `pixi.lock` parser, NOT the cdxgen shell-out this row anticipated** (avoiding the Node.js/cdxgen runtime dep): `parse_pixi_lock(path) -> list[Dep]` defined at `.claude/skills/conda-forge-expert/scripts/scan_project.py:109` and wired into the auto-detected lock-file dispatch at line 3097 (`("pixi.lock", parse_pixi_lock)`). `scan_project` now handles `pixi.lock` directly. See deferred-work.md § DW17. | `docs/specs/atlas-appthreat-deep-signals.md` Appendix A § "Where cdxgen-on-pixi.lock would belong" |
| DW18 | Defensive hardening pass for the three external-catalog fetchers (`cisa_kev_fetcher.py` v8.5.3 + `epss_fetcher.py` + `cwe_catalog_fetcher.py` v8.6.0): gzip-size cap on unbounded `gzip.decompress(raw)` (hostile mirror or DNS-hijack could serve a small gzip that expands to GBs); magic-bytes + Content-Type validation before parse (captcha HTML page or empty body currently surfaces as opaque `BadGzipFile` / `JSONDecodeError`); numeric range sanity on `_normalize_percentile` (NaN/inf/negative pass through `float()`; if FIRST changes percentile scale every row becomes 0-10000 silently); BOM + CRLF handling in `_parse_snapshot_date`; empty-feed sanity (refresh on empty CSV / header-only file currently reports success and moves mtime forward). ~6-8 stories — single cross-cutting sprint after v8.6.0 ships; reuses Path C pattern; could fold into a `_external_feed_validator.py` shared helper. NOT applied during v8.6.0 because FIRST.org is a canonical published source (sec-cert.com infra), the same shape ships in production via v8.5.3 `cisa_kev_fetcher.py` without incident, and defensive hardening crossing 3+ files belongs in its own focused sprint. | implementation-artifacts/spec-appthreat-deep-signals-wave-a.md step-04 review (blind hunter C2/C3/H1-H4, edge case hunter rows 1-7 + 18-19) + retro-appthreat-deep-signals-2026-05-24.md § Follow-ups |
| DW19 | Per-package CVE list / real Phase U via a new `package_cves` table joining `packages` → CVE IDs. Today `packages.vuln_*_affecting_current` and `package_version_vulns.vuln_max_epss_score` are aggregated counts only — CVE-level information is lost after Phase G/G' completes. A `package_cves` table would unlock: (a) a genuine standalone Phase U that re-derives max-EPSS without re-running vdb scans (cheap fast-path when the EPSS feed refreshes daily but vdb data is still warm); (b) CWE-list-per-package (currently only top-CWE + categories-json); (c) future EPSS-history charting per package. Originally specced as part of v8.6.0 Wave C's Phase U; cancelled because the parent spec conflated "rerun max-EPSS computation" with "re-fetch vdb data" — equivalent today without the per-package CVE list. Effort: ~6-8 stories (new table + ingest from Phase G' + read-side queries + Phase U operator entry-point + tests). Only worth doing if operator demand for the fast-path materializes. | retro-appthreat-deep-signals-2026-05-24.md § Follow-ups + deferred-work.md § "Phase U (EPSS overlay phase) — cancelled" |
| DW20 | Extend the committed CWE seed mapping `data/cwe_categories_seed.json` beyond the current 67 well-known CWEs. 877 of 944 MITRE CWEs default to 'Other' in the v8.6.0 ship; quarterly review + expansion would improve operator triage precision. Cheap (~1 hour of CWE → 7-category bucketing per review). Source: v8.6.0 Wave B live verification — channel-wide distribution shipped Info-Disclosure 133 / DoS 24 / RCE 21 / Other 18 / Injection 9 / Traversal 5 / Auth-Bypass 4 / Memory-Safety 2; the 18 'Other' actionable hits are the cheapest wins to re-bucket first. | retro-appthreat-deep-signals-2026-05-24.md § Follow-ups |
| DW21 | **Unified Mixed-Graph Orchestrator**: Modify `build_all.py` to construct a unified dependency graph tagging each node with its build tool (`conda-build` or `rattler-build`), enabling v0 and v1 recipes to build in unified topological order. | Deep Analysis (2026-06-20) |
| DW22 | **First-Class Pixi Tasks**: Migrate legacy shell/batch wrappers (`run_win_build.bat`, etc.) into `pixi.toml` tasks, unifying the execution model. | Deep Analysis (2026-06-20) |
| DW23 | **Optimized WSL Workspace Mapping**: Implement a script that securely bind-mounts or copies `recipes/` into the native Linux filesystem (ext4) on WSL to bypass DrvFs performance penalties. | Deep Analysis (2026-06-20) |
| DW24 | **Interactive Dashboard**: Build a local lightweight web dashboard (e.g. Streamlit or FastAPI) to visualize dependency graphs, display live build logs, highlight CVEs, and allow 1-click PRs. | Deep Analysis (2026-06-20) |
| DW25 | **Advanced Dependency Version Checker**: Update `check_dependencies` to statically analyze constraint availability (e.g., `numpy >=2.0`) on conda-forge. | Deep Analysis (2026-06-20) |
| DW26 | **Smart Test Extractor**: Create a tool that parses `tests:` from `recipe.yaml` to provision environments and run tests dynamically against existing artifacts without full recompilations. | Deep Analysis (2026-06-20) |
| DW27 | **Ecosystem-aware Scaffolders**: Expand `generate_recipe_from_pypi` to other native scaffolders (like CRAN/Cargo) by wrapping tools like `boa` or `rattler-build` natively. | Deep Analysis (2026-06-20) |

---

## 10. Risks

| ID | Risk | Probability | Impact | Mitigation |
|---|---|---|---|---|
| R1 | Skill version drift between rebuild start and finish | High | Medium | Pin the skill version at PRD re-validation time (`source_pin` in this file's frontmatter) |
| R2 | Operator misconfigures `_http.py` and creates a worse cross-host leak | Medium | High | Comprehensive doc in 3+ places; subshell pattern is the simplest mitigation; consider DW2 promotion if any incidents |
| R3 | rattler-build introduces breaking change during rebuild | Low | High | Pin `rattler-build-conda-compat >=1.2.0,<2.0.0a0` (already in pixi.toml); track upstream releases |
| R4 | BMAD-METHOD ships v7.0 with breaking changes to skill format | Medium | Medium | Pin BMAD installer version; defer upgrade to a post-rebuild dedicated effort |
| R5 | Operator runs rebuild on a host without Docker | Medium | High | Document as A1 assumption; rebuild deployment-guide.md includes Docker setup or "non-Docker" fallback path |
| R6 | conda-forge changes Python floor before rebuild ships | Medium | Low | Floor is documented in SKILL.md + project-context.md + Part 1's `python-min-policy.md`; update in same retro |
| R7 | New conda-forge lint code added post-rebuild | High | Low | Run `optimize_recipe.py` against the upstream conda-forge linter periodically; add the code to the 17 |

---

## 11. Dependencies

### External dependencies (cannot rebuild without)

- **Pixi runtime** (`pixi 0.67.2+`) — operator installs separately
- **BMAD-METHOD** installer — operator installs via `bmad-method` PyPI package (or equivalent)
- **rattler-build CLI** — pixi-managed
- **gh CLI** — pixi-managed
- **conda-forge ecosystem** (channels, conda-forge.yml schema, lint rules) — read-only dependency

### Internal sequencing dependencies

Per `project-parts.json`'s `rebuild_dependencies.build_order`:

1. **Part 4 (BMAD infra)** — must exist for planning to happen
2. **Part 1 (CFE skill)** — every other code part references it
3. **Part 2 (conda_forge_atlas)** — extends Part 1's `scripts/`
4. **Part 3 (MCP server)** — wraps Part 1's scripts

Cross-cutting (`_http.py`, pixi.toml, `JFROG_API_KEY` discipline) should land in Part 1 to bootstrap Parts 2 and 3.

---

## 11.5 Timeline

This is a **personal-time rebuild effort with no firm calendar deadline**. The operator (rxm7706) drives sprint cadence based on availability. Targets below are aspirational ranges, not commitments.

| Milestone | Aspirational target | Status |
|---|---|---|
| PRD approved (this doc) | within 2 weeks of issue date | draft |
| Architecture + epics approved | within 4 weeks of PRD approval | draft |
| Wave 1 complete (Foundation) | within 8 weeks of approval (~3 sprints) | not started |
| Wave 2 complete (Part 1 skill) | within 18 weeks of approval (~8 sprints) | not started |
| Wave 3 complete (conda_forge_atlas) | within 26 weeks of approval (~6 sprints after Wave 2) | not started |
| Wave 4 complete (Parts 3+4) | within 30 weeks of approval (~2 sprints after Wave 3) | not started |
| Wave 5 complete (hardening) | within 34 weeks of approval (~2 sprints after Wave 4) | not started |
| Rebuild signed off | within 36 weeks of approval | not started |

**Sprint cadence assumption**: 1 sprint = 1 week of focused effort (AI-assisted development changes the math significantly vs. traditional estimates).

**Re-baseline trigger**: if the operator goes 2+ weeks without progress in any wave, re-baseline the schedule at the next retro. Aspirational targets above are **not commitments**; they exist so the rebuild has a sense of direction.

**Status flip mechanism**: when an actual completion date is recorded, replace the aspirational target with `YYYY-MM-DD` and update `status` to `complete`. The frontmatter `status` field flips from `draft` → `in_progress` → `complete` accordingly.

---

## 12. Approvals & Sign-off

**PRD APPROVED 2026-05-12.** All sign-off conditions met:

- [x] **Q-PRD-01 through Q-PRD-07 confirmed (2026-05-12)** — operator (rxm7706) accepted all 7 recommendations
- [x] **Operator (rxm7706) acknowledges scope** — confirmed via decision approval
- [x] Architecture doc consolidating Parts 1-5 produced (`architecture.md` — Part 5 added 2026-07-25)
- [x] Epics + stories produced (`tickets.toml` — 193 stories, 0 XL after MF4 splits + Q-PRD-04 addition)
- [x] Validation report (`validation-report-PRD.md`) — REVISE verdict superseded by MF2 + MF3 applications
- [x] Implementation readiness report (`implementation-readiness-report.md`) — CONDITIONAL_READY → **READY** after MF1 confirmation
- [ ] First epic's stories estimated and assigned (next step: begin Sprint 1 = Epic 1 Pixi Monorepo Bootstrap)

**Status history**:
- 2026-05-12 (initial): `status: draft`
- 2026-05-12 (after MF2 + MF3 applied): `status: draft` (still pending decisions)
- 2026-05-12 (after tentative decisions applied): `status: tentative_approved`
- **2026-05-12 (after operator confirmation): `status: approved`** ← currently here

**Re-baseline triggers** (after approval):
- Skill CHANGELOG ships v7.8.0+ (MINOR bump) → re-verify volatile PRD sections (Features §5, Open Decisions §8, Success Metrics §6 air-gap)
- Operator overrides a confirmed decision → revise the affected stories + bump PRD version
- New must-fix items surfaced in implementation → may require PRD revision and re-approval cycle

---

## Appendix A: Glossary

- **Tier 1** — canonical Python implementation in `.claude/skills/conda-forge-expert/scripts/`
- **Tier 2** — thin CLI wrappers in `.agents/scripts/conda-forge-expert/`
- **Tier 3** — runtime data state in `.claude/data/conda-forge-expert/`
- **CFE** — conda-forge-expert skill (Part 1)
- **MCP** — Model Context Protocol (Anthropic's tool-use protocol)
- **BMAD** — the AI-driven dev framework (`bmad-method`)
- **CFEP-25** — conda-forge Enhancement Proposal #25 (python_min triad)
- **G1-G53** — Recipe Authoring Gotchas in SKILL.md
- **STD-001 / TEST-002 / etc.** — Lint codes from `recipe_optimizer.py`
- **Phase B/F/H/K/N/...** — atlas pipeline phases
- **TTL gate** — phase eligibility predicate based on `*_fetched_at` column
- **phase_state** — checkpoint table tracking phase progress + cursors

## Appendix C: JTBD ↔ Feature Traceability Matrix

Maps each of the 57 features in §5 to its **primary JTBD** (the user job it most directly serves) and optional **secondary JTBD(s)** (additional jobs it supports). Resolves Step D6 finding in `validation-report-PRD.md`.

### Part 1: conda-forge-expert skill (16 features)

| Feature | Primary JTBD | Secondary | Why this serves the JTBD |
|---|---|---|---|
| F1.1 (3-tier architecture) | JTBD-3.1 | JTBD-5.1 | Discipline lets new agents navigate; meta-test enforces |
| F1.2 (10-step autonomous loop) | JTBD-1.1 | JTBD-3.1 | The loop IS the agent's mental model of recipe authoring |
| F1.3 (5 Critical Constraints) | JTBD-1.1 | JTBD-4.1 | Non-negotiables prevent auto-rejection |
| F1.4 (44 Tier 1 scripts) | JTBD-1.1 | JTBD-3.1, JTBD-1.5, JTBD-1.6 | Behavior source-of-truth |
| F1.5 (36 Tier 2 wrappers + tasks) | JTBD-1.1 | JTBD-1.4 | Pixi-task surface for shell + BMAD use |
| F1.6 (17-lint-code optimizer) | JTBD-1.1 | JTBD-4.1 | Catches lint issues pre-review |
| F1.7 (G1-G53 gotchas) | JTBD-1.2 | JTBD-3.1 | Non-obvious failures enumerated so agents avoid them |
| F1.8 (41 templates / 13 ecosystems) | JTBD-1.1 | — | Recipe scaffolding |
| F1.9 (11 reference + 8 guides + 2 quickrefs) | JTBD-3.1 | JTBD-1.2, JTBD-5.1 | Documentation cascade |
| F1.10 (MANIFEST.yaml + install.py) | JTBD-5.1 | — | Portability enables reuse in other repos |
| F1.11 (Build failure protocol) | JTBD-1.2 | JTBD-3.1 | Diagnosis workflow under pressure |
| F1.12 (Migration protocol) | JTBD-1.1 | — | v0→v1 strangler pattern |
| F1.13 (Mapping subsystem) | JTBD-1.1 | — | PyPI→conda name resolution |
| F1.14 (41 tests) | JTBD-5.1 | JTBD-1.1 | Regression protection during rebuild + future work |
| F1.15 (CHANGELOG with TL;DR) | JTBD-3.2 | JTBD-5.1 | Drift-detection source for project-context re-sync |
| F1.16 (Local-Only SPA Packaging) | JTBD-1.7 | — | Bypasses submission constraints for internal use |

### Part 2: conda_forge_atlas data pipeline (14 features)

| Feature | Primary JTBD | Secondary | Why this serves the JTBD |
|---|---|---|---|
| F2.1 (SQLite schema v29) | JTBD-1.3 | — | Single source of intelligence data; `pypi_universe` side table separates PyPI directory from conda-actionable working set |
| F2.2 (22 phases via PHASES registry) | JTBD-1.3 | JTBD-2.1 | Pipeline structure enables refresh + air-gap |
| F2.3 (`bootstrap-data` orchestrator) | JTBD-1.3 | JTBD-2.1 | Single command refreshes everything |
| F2.4 (`atlas-phase <ID>` CLI) | JTBD-1.3 | — | Cheap single-phase refresh |
| F2.5 (TTL gates on F/G/H/K) | JTBD-1.3 | JTBD-2.1 | Stale-row re-fetch cheap; full rebuild rare |
| F2.6 (`phase_state` checkpointing) | JTBD-1.3 | — | Mid-run kill resumes cheaply |
| F2.7 (Phase F S3 parquet backend) | JTBD-2.1 | — | Closes api.anaconda.org dependency |
| F2.8 (Phase H cf-graph backend) | JTBD-2.1 | JTBD-1.3 | Closes pypi.org dependency; fast cold start |
| F2.9 (60s heartbeat + capped cadence) | JTBD-1.3 | — | "Phase H hangs" UX bug closed |
| F2.10 (21 public CLIs) | JTBD-1.3, JTBD-1.5, JTBD-1.6 | JTBD-4.1 | Read-side intelligence surface |
| F2.11 (Phase G/G' require vuln-db) | JTBD-2.1 | JTBD-1.1 | Vulnerability scanning data |
| F2.12 (Idempotent schema migrations) | JTBD-5.1 | — | Safe to re-run on stale DBs |
| F2.13 (PyPI-intelligence layer O/P/Q/R/S) | JTBD-1.3 | JTBD-1.1 | Surfaces conda-actionable PyPI candidates with readiness score + recommended template |
| F2.14 (Security-signals overlays KEV/EPSS/CWE) | JTBD-1.5 | JTBD-1.3 | Severity-ranks vulnerable feedstocks for the daily punch list |

### Part 3: FastMCP server (9 features)

| Feature | Primary JTBD | Secondary | Why this serves the JTBD |
|---|---|---|---|
| F3.1 (FastMCP server + name) | JTBD-3.1 | JTBD-1.4 | MCP wire format for Claude Code |
| F3.2 (42 `@mcp.tool()` registrations) | JTBD-3.1 | JTBD-1.4 | Tool surface for agents |
| F3.3 (Thin subprocess wrapper pattern) | JTBD-5.1 | — | Maintainability; logic in Tier 1, wire format in Part 3 |
| F3.4 (`_run_script` 3-tier error handling) | JTBD-3.1 | — | Graceful failure; server doesn't crash |
| F3.5 (2 async tools) | JTBD-1.1 | — | Long-running builds + CVE refresh don't block |
| F3.6 (Out-of-band state files) | JTBD-3.1 | — | Async build outcome bridging |
| F3.7 (`mcp_call.py` JSON-RPC client) | JTBD-5.1 | — | Shell-side fallback (operator-as-user; covers a 5th persona JTBD: "Operate without Claude Code") |
| F3.8 (`gemini_server.py` auxiliary) | (No primary JTBD) | — | **Justification weak** — P2 priority; serves "fallback model backend" need that isn't a primary JTBD. Consider moving to deferred work if no operator demand. |
| F3.9 (7 net-new MCP tools) | JTBD-1.3 | JTBD-1.2, JTBD-1.6 | PyPI-intelligence + download-breakdown + PR-artifact + env-audit surfaces for agents |

### Part 4: BMAD infrastructure (10 features)

*(Part 5 · pyforge-packages — 5 features — is enumerated in § 5; it delegates its
stories to the five product projects and adds no appendix rows of its own.)*

| Feature | Primary JTBD | Secondary | Why this serves the JTBD |
|---|---|---|---|
| F4.1 (BMAD modules) | JTBD-1.4 | — | Planning framework substrate |
| F4.2 (6-layer config merge) | JTBD-1.4 | JTBD-5.1 | Multi-project / multi-operator config without conflict |
| F4.3 (Active-project resolution) | JTBD-1.4 | — | Right project context per command |
| F4.5 (65 installed skills) | JTBD-1.4 | JTBD-3.1 | Planning + dev + review surfaces |
| F4.6 (`conda-forge-expert` skill) | JTBD-1.1 | (all) | Part 1 anchor |
| F4.7 (Per-skill customization) | JTBD-5.1 | — | Override defaults without forking skills |
| F4.8 (Multi-project layout) | JTBD-1.4 | JTBD-5.1 | Sibling projects coexist |
| F4.9 (CLAUDE.md BMAD↔CFE rules) | JTBD-1.4 | JTBD-3.2 | Rules 1 + 2 prevent coordination failures |
| F4.10 (project-context.md + drift contract) | JTBD-3.1 | JTBD-3.2 | Foundational rules every agent reads |

### Cross-cutting (7 features)

| Feature | Primary JTBD | Secondary | Why this serves the JTBD |
|---|---|---|---|
| FX.1 (`_http.py` auth chain) | JTBD-2.1 | JTBD-2.2 | Single auth chain enables env-var-driven overrides |
| FX.2 (9 pixi envs) | JTBD-1.1 | JTBD-2.1 | Per-task tooling without conflict |
| FX.3 (JFROG_API_KEY leak docs) | JTBD-2.2 | — | Operator hygiene for the system's most consequential security constraint |
| FX.4 (vuln-db env separation) | JTBD-1.1 | — | Default env stays lean |
| FX.5 (`docs/pixi-config-jfrog.example.toml`) | JTBD-2.1 | — | Copy-pasteable starter for JFrog deployments |
| FX.6 (`.claude/settings.json` permission gates) | JTBD-1.1 | JTBD-2.2 | Defaults safe; `--force` push denied |
| FX.7 (`build-locally.py` Docker wrapper) | JTBD-1.1 | — | Linux builds don't pollute host env |
| FX.8 (AI Provenance Tracking Hook; retired 2026-11-25) | JTBD-5.1 | — | Real-time audit of AI agent actions (not provided: the tree holds no such hook) |

### JTBD coverage check

13 JTBDs × 57 features cross-checked: **every JTBD has ≥1 primary feature serving it**.

| JTBD | Count of primary features | Lowest-coverage JTBD |
|---|---|---|
| JTBD-1.1 (author recipe) | 15 | — |
| JTBD-1.2 (diagnose build failure) | 2 | — |
| JTBD-1.3 (find feedstocks with new upstream) | 6 | — |
| JTBD-1.4 (plan multi-recipe feature) | 7 | — |
| JTBD-1.5 (get daily punch list) | 1 | — |
| JTBD-1.6 (audit pixi env) | 1 | — |
| JTBD-1.7 (package local-only web app) | 1 | — |
| JTBD-2.1 (air-gap deployment) | 5 | — |
| JTBD-2.2 (no credential leak) | 1 | ⚠️ Single feature serves this JTBD; consider whether FX.3 alone is sufficient |
| JTBD-3.1 (agent on first activation) | 7 | — |
| JTBD-3.2 (retro updates skill) | 1 | ⚠️ Single feature (F1.15 CHANGELOG) serves this; the retro contract itself is in F4.9 |
| JTBD-4.1 (reviewer experience) | 0 → secondary on F1.3, F1.6 | ⚠️ No primary feature for JTBD-4.1 — reviewer experience comes from upstream side-effects of F1.3 + F1.6 |
| JTBD-5.1 (future contributor) | 8 | — |
| (operator-without-Claude-Code, implicit in F3.7) | 1 | ⚠️ Not a formally-defined JTBD; consider adding to §3 |

### Findings from the matrix

1. **F3.8 (Gemini auxiliary) has no primary JTBD.** Confirms validation finding D6. Either define a "fallback model backend" JTBD or move F3.8 to deferred work.
2. **JTBD-4.1 (reviewer experience) has zero primary features.** All features serving it do so as secondary effects. Either (a) acknowledge this is intentional (reviewer experience is downstream of authoring quality, not a direct PRD target) or (b) add a primary feature like "Recipe self-explanation in PR description."
3. **JTBD-2.2 (no credential leak) is served by only one feature** — FX.3 (documentation). The architectural fix (DW2 `_http.py` host-aware refactor) is deferred. Document this explicitly: the system's primary defense against the JFROG leak is operator discipline, not architecture.
4. **F3.7 (mcp_call.py) implies a 5th persona** ("operator without Claude Code"). Either define explicitly in §3 or accept it as latent.

---

## Appendix B: References

Primary input documents:
- [_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/index.md](./index.md)
- [_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/project-overview.md](./project-overview.md)
- [_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-conda-forge-expert/architecture-conda-forge-expert.md](./architecture-conda-forge-expert/architecture-conda-forge-expert.md)
- [_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-conda-forge-atlas/architecture-conda-forge-atlas.md](./architecture-conda-forge-atlas/architecture-conda-forge-atlas.md)
- [_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-mcp-server/architecture-mcp-server.md](./architecture-mcp-server/architecture-mcp-server.md)
- [_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/architecture-bmad-infra/architecture-bmad-infra.md](./architecture-bmad-infra/architecture-bmad-infra.md)
- [_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/integration-architecture.md](./integration-architecture.md)
- [AGENTS.md](../../../../AGENTS.md)

Supporting:
- [CLAUDE.md](../../../../CLAUDE.md)
- [.claude/skills/conda-forge-expert/CHANGELOG.md](../../../../.claude/skills/conda-forge-expert/CHANGELOG.md)
- [docs/explanation/enterprise-deployment.md](../../../../docs/explanation/enterprise-deployment.md)
