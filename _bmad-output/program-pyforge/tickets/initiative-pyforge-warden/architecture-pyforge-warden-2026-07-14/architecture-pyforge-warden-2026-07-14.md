---
name: 'Warden (pyforge-warden)'
altitude: feature   # added 2026-09-08 for fleet consistency; the other seven spines all declare it
stepsCompleted:
  - step-01-init
  - step-02-context
  - step-03-starter
  - step-04-decisions
  - step-05-patterns
  - step-06-structure
  - step-07-validation
  - step-08-complete
inputDocuments:
  - planning-artifacts/prd.md
  - planning-artifacts/implementation-readiness-report-2026-07-11.md
  - docs/specs/pyforge-warden.md
  - docs/specs/cfe-atlas-datapipeline-kedro-migration.md
referenceImplementation: src/shared/packages/pyforge-warden/  # pixi build member; stories 1.1-1.4 shipped (14 modules incl. models/verdict/interfaces/report/hygiene/engines/inventory; 4 runtime deps); deptry+osv-scanner conda run-deps
pinnedEngineContracts:  # grounded 2026-07-11 — the wrapped-engine contracts the design pins against
  deptry:
    docs: https://deptry.com/usage/
    rules: "DEP001 missing / DEP002 unused / DEP003 transitive / DEP004 misplaced-dev / DEP005 stdlib-dependency (gloss corrected 2026-07-16 — verified against deptry 0.25.1; the original unused-dev label was wrong, see hygiene.py)"
    severity: "NONE — uniform violations, no CVSS (confirms Gap A: hygiene = separate warn-axis)"
    json: "--json-output / -o → array of {error:{code,message}, module, location:{file,line,column}}"
    config: "[tool.deptry] ignore / per_rule_ignores / exclude / extend_exclude (FR9)"
  osv-scanner:
    docs: https://google.github.io/osv-scanner/output/
    json: "--format json → JSON to stdout, all else to stderr; results[].packages[].{package{name,version,ecosystem}, vulnerabilities[]{id,aliases,...Full OSV}, groups[]{ids}}"
    severity: "CVSS inside Full-OSV severity field; NO CISA-KEV flag — we join KEV ourselves (2026-07-15 replan reversed the deferral: v1 story 6.4 sources CISA KEV as a cached feed, FR36)"
    exitCodes: "0 no-vulns / 1 vulns-found (EXPECTED, not error) / 127 DB-load/coverage error (MULTIPLEXED: DB-absent|corrupt-zip|missing -L file|unknown parser) / 128 no-packages-found. Reconciled by the Story-1.4 spike: a DB-absent/empty 127 and 128 are COVERAGE GAPS -> indeterminate, not exit-2; any OTHER 127 -> error"
axisDataContracts:  # added 2026-07-15 (story-0.1 replan) — the axis-3/4 + KEV data surfaces the design pins against
  license-expression: "nexB/AboutCode SPDX normalizer (the ONE new runtime dep); inputs = conda about:license (pre-build) + importlib.metadata (PEP 639/legacy/trove); no source scanning (FR32)"
  cisa-kev: "cached JSON feed; offline default, opt-in online never silent; per-feed provenance {source, snapshot_at, max_age_ok}; absent/stale under a KEV policy → indeterminate (FR36; cache/lifecycle owned by story 6.4)"
  first-epss: "cached FIRST.org feed (D12 2026-07-16 — v1); same posture + provenance as cisa-kev; absent/stale under an active --min-epss policy → indeterminate (FR36; story 6.7; shared feeds.py layer)"
  endoflife-date: "cached feed via the _http.py resolve_endoflife_urls() mirror pattern (FR34)"
  lts-registry: "bundled src/pyforge/warden/data/lts-registry.yaml via importlib.resources; build-time snapshot_at + max_age_ok on every derived verdict (NFR-S9)"
workflowType: 'architecture'
lastStep: 8
status: 'final'   # was 'complete' (legacy workflow vocabulary); the fleet spine vocabulary is 'final'
completedAt: '2026-07-11'
project_name: 'pyforge-warden'
user_name: 'rxm7706'
date: '2026-07-11'
updated: "2026-12-24"   # RE-STAMPED 2026-12-24 (warden's TEA advisory runs the skill, Epic 40): chain-currency cascade (PRD -> arch); no AD added, amended or removed. Prior "2026-12-18"   # RE-STAMPED 2026-12-18 (warden's requirement lines in EARS form, warden Story 39.1): chain-currency cascade (PRD -> arch); no AD added, amended or removed. Prior "2026-11-29"   # RE-STAMPED 2026-11-29 (warden discovers the PyPI manifests): chain-currency cascade (PRD -> arch); no AD added, amended or removed. Prior 2026-11-26: RE-STAMPED 2026-11-26 (the tag rule reaches station source): chain-currency cascade (PRD -> arch); no AD added, amended or removed. Prior 2026-11-12: RE-STAMPED 2026-11-12 (the cutover readiness close, warden Story 25.2): prd->arch cascade; § Project Structure's tree is re-drawn as built (every module under src/pyforge/warden), the two Python floor lines read 3.14 (decision D6), and the 2026-08-26 determinism.py bullet no longer says --deterministic pins anything (operator ruling 2026-11-10). No AD added, amended or removed. See § Currency reconciliation — 2026-11-10. Prior "2026-11-05"   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (PRD -> arch); no CAP, FR or AD is minted. Prior "2026-11-01"   # RE-STAMPED 2026-11-01 (EGM fleet audit, marshal Story 113.7): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-01 (the Spec's 2026-11-01 re-derive of CAP-23..CAP-26; fix stories 13.2, 14.4, 15.2 and 16.6-16.10, all done): they land on the 2026-09-28 Decisions 1 and 2 and the subprocess, temp-file and verdict rules as written; the Technical Constraints pixi line reads 0.80.0 (was 0.72.2) and the fix-PR actuator's egress bullet is scoped by process, as Decision 2 already decided; manifest_locations.py recorded; no AD added, amended or removed. See § Currency reconciliation — 2026-11-01. Prior "2026-10-26"   # RE-STAMPED 2026-10-26 (Story 20.2): prd->arch cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 20.2) (the 23 NFR lines arrowed; eight requirement ids re-spelled to the CHAIN-STANDARD § 6 grammar by operator ruling): this spine's live citations of NFR-R3a/NFR-R3b, NFR-P-warm/-cold/-concurrency, FR30, FR33 and FR35 read NFR-R3.1/NFR-R3.2, NFR-P2/P3/P4, FR-30, FR-33 and FR-35; no AD added, amended or removed. See § Currency reconciliation — 2026-10-26 (Story 20.2). Prior "2026-10-26"   # RE-STAMPED 2026-10-26 (Story 20.1): prd->arch cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 20.1) (the Spec's capability text restored; no requirement moves); no AD moves. See § Currency reconciliation — 2026-10-26 (Story 20.1). Prior "2026-10-25"   # RE-STAMPED 2026-10-25 (Story 19.1): prd->arch cascade for the PRD's § Currency reconciliation — 2026-10-25 (Story 19.1) (six FR arrows written to the capabilities that realize them); no AD moves. See § Currency reconciliation — 2026-10-25 (Story 19.1). Prior "2026-10-11"   # RE-STAMPED 2026-10-11: chain-currency cascade (spec -> PRD -> arch) for the operator's 2026-10-11 rulings (Story 16.1 re-scoped to an operator-designated github.com organisation read through the operator's gh login; Story 16.5 minted); lands on the 2026-09-28 Decision 2 as written, no AD amended. See § Currency reconciliation — 2026-10-11. Prior: RE-STAMPED 2026-10-10: chain-currency cascade (spec -> PRD -> arch) for Stories 15.1 and 16.1's gates clearing (keys blocked -> backlog by operator ruling); no AD amended. See § Currency reconciliation — 2026-10-10. Prior: RE-STAMPED 2026-10-07: chain-currency cascade (spec -> PRD -> arch) for Story 17.1's landing and Stories 14.1-14.2 (FR-41 / CAP-24); lands on the 2026-09-28 Decision 1 and the subprocess, temp-file and no-execution rules as written, no AD amended; one older divergence recorded (tea_advisory.py spawns its own subprocess). See § Currency reconciliation — 2026-10-07. Prior 2026-10-03 (Phase 4+5)   # RE-STAMPED 2026-10-03 (Phase 4+5): prd->arch cascade for the Phase 4+5 deferral rulings (Epic 17, a fix story); no AD amended. Earlier: RE-STAMPED 2026-09-28: chain-currency cascade (spec -> PRD -> arch) for FR-41..FR-43 / CAP-24..26 (Epics 14-16); § Currency reconciliation — 2026-09-28 appended (two boundary decisions recorded, no prior decision reversed). Prior 2026-09-27   # RE-STAMPED 2026-09-27: chain-currency cascade for CAP-23 (prd -> arch), no AD delta; the dead first `updated:` key (2026-09-20, fleet consistency pass) removed -- YAML last-wins read only this one. Prior 2026-09-20   # RE-STAMPED 2026-09-20: chain-currency cascade (py-rattler floor, foundry-full union solve), no AD delta; prior 2026-09-17: one-chain warden fold cascade (PRD -> spine). Duplicate `updated:` key removed so YAML last-wins matches the 2026-09-17 front-matter stamp. No AD added, changed or removed.
currency_review: "Reviewed 2026-09-07 — cascade from the PRD's 2026-09-07 reconciliation (Epic 11 landed: two advisory lenses registered in the existing pyforge.core.hooks plugin bundle, no new architectural surface; DW-FU-11-2's fail-closed roster-missing posture resolved inside the existing plugin-error seam). v1 body and the 2026-08-26 entry below remain accurate. See § Currency reconciliation — 2026-09-07."
type: architecture
title: "Architecture Decision Document"
created: '2026-07-14'
---

# Architecture Decision Document

_This document builds collaboratively through step-by-step discovery. Sections are appended as we work through each architectural decision together._

## Project Context Analysis

### Requirements Overview

**Functional Requirements (40, 12 areas A–L — re-based 2026-07-16 per D12) — architecturally, a 7-stage pipeline over one shared object:**

```
Discover(FR1) → Route-per-section(FR2) → Extract(FR3–7) → ┬─ Axis 1 Hygiene: deptry (FR8–9)
                                                          ├─ Axis 2 Security: osv-scanner + KEV feed (FR10–13, FR36)
                                                          ├─ Axis 3 License: license-expression (FR32; gating:false → warn)
                                                          └─ Axis 4 Currency: LTS/endoflife/N-1 tiers (FR34; gating:false → warn)
   → Coverage+Report assembly(FR14–17; per-axis, FR38 amendment) → Verdict/Gate(FR18–23, FR37) → Waivers(FR24–26)
   → SBOM + machine contract(FR27–28)  ⟂  CLI + config wrapper(FR29–31)
   (axes 3–4 + KEV added by the 2026-07-15 story-0.1 replan — § Multi-axis reconciliation)
```

The **resolved-inventory object** is the spine (this *is* Gap B): discovery + extraction produce it; both engine paths annotate it; report, SBOM, verdict, and coverage all read it. "BOM component count == resolved-inventory count" is meaningful only because they share it.

**Non-Functional Requirements — the dominant architectural drivers:**
- **C0 (never false-green)** is the shaping force → fail-loud everywhere; verdict on report **content**, never an engine exit code; typed errors; no-meaningful-scan guards. Every module inherits it.
- **Security S1–S9** split the design into a **stdlib-lean, execution-free extractor** (the library-policy revision — § NFR-S1 reframe — retired "stdlib-only") (AST-denylist, ReDoS line-bound, no template render) vs. a **hardened engine-runner** (input purity, secure temp, `_engine_env` normalization) vs. a **schema-aware serializer** (S7 output neutralization).
- **NFR-R3.2 determinism** → report assembly canonicalizes (sort, pin volatile fields, `--deterministic` mode).
- **NFR-P** → all v1 axes run **in parallel**; stdlib-lean; offline DB + cached KEV/EPSS/endoflife feeds. **NFR-I1/I3** → schema-validated report + CycloneDX 1.6 + pure-JSON stdout.

### Scale & Complexity
- **Medium engineering, high stakes.** Single-process CLI — no service, database, network server, or UI. Domain: DevSecOps supply-chain tooling.
- **Estimated architectural components: ~7** — discovery/router · extractor · engine-runner · resolved-inventory model · verdict-composer · report/SBOM serializer · CLI/config — plus cross-cutting security & determinism layers.
- Complexity concentrates in exactly the three blocking gaps: the lossy E1 extractor, the resolved-inventory model (Gap B), and the osv/deptry output-orchestration + verdict math (Gaps A & C).

### Technical Constraints & Dependencies
- **stdlib-lean library** (argparse / tomllib / re + the targeted safe deps: PyYAML `safe_load`, packaging, cyclonedx-python-lib, `jsonschema` — a RUNTIME dep per FR14; the original "empty `dependencies`" scaffold note is superseded, 4 runtime deps shipped); engines (`deptry`, `osv-scanner`) as **conda run-deps** (provisioned, not fetched — OD1).
- **Pinned engine contracts (2026-07-11):** deptry = no-severity + `--json-output`; osv = `--format json` (JSON→stdout, else→stderr) + exit `{0 clean, 1 vulns-found=EXPECTED, 127 DB-load/coverage error, 128 no-packages}` — Story-1.4-reconciled: 127 is multiplexed and a DB-absent/empty 127 → `indeterminate` (coverage gap, gated by the content pre-flight below), other 127 → `error`; 128 → `indeterminate`.
- python ≥ 3.14, the package's `requires-python` (decision D6, 2026-11-10: the source uses PEP 758's unparenthesised `except A, B:`); pixi ≥ 0.80.0, the workspace's `requires-pixi` (**a build/dev-env floor — the tool never invokes pixi at runtime**, except the fix-PR actuator's real `--open-fix-prs` path under a tested range whose floor is that same `requires-pixi` — § Currency reconciliation — 2026-09-28, Decision 1; `pixi.lock` is `safe_load`-parsed; clarified 2026-07-12; floor corrected 2026-11-01 from 0.72.2, Story 14.4); `pixi-build-python` packaging; never-writes-repo (NFR-R3.1/S4); offline-first vuln data.
- **Open dependency question (D1):** the waiver YAML writer may pull one small YAML lib *or* emit-for-human-to-commit — resolved in Architectural Decisions.

### Cross-Cutting Concerns Identified
1. **Resolved-inventory model** (Gap B) — spans discovery → extraction → both engines → report/SBOM/verdict/coverage.
2. **Verdict-composition state machine** (FR20/J9) — the C0 acceptance property; ingests every finding source + the pinned osv exit codes.
3. **Typed-error taxonomy + ownership routing** (FR21) — every failure path; must map osv `127`/`128` and deptry non-zero.
4. **Determinism** (NFR-R3.2) — every emit path.
5. **Security invariants** (S1–S8) — extractor + engine-runner + serializer boundaries.
6. **Split coverage accounting** (hygiene vs vuln) — discovery denominator → per-engine coverage → report.

## Starter Template Evaluation

### Primary Technology Domain
CLI tool — a **non-interactive, single-process, stdlib-only Python CLI**. No web/mobile/desktop/API-server dimension; no UX/starter concerns (database, styling, real-time, PWA all N/A).

### Starter Options Considered
| Candidate | Verdict |
|---|---|
| Click / Typer / Rich CLI starters | ❌ Ruled out by the stdlib-only NFR (no third-party runtime deps; the S1 AST-denylist forbids importing execution primitives) |
| cookiecutter-pypackage / hatch `new` | ❌ Redundant — the scaffold already provides hatchling packaging |
| oclif / framework generators | ❌ JS ecosystem; N/A |

### Selected Starter: NONE — use the existing scaffold

**Rationale** *(wording superseded by the library-policy revision — the binding constraint is stdlib-LEAN + no-execution, § NFR-S1 reframe; the no-CLI-framework conclusion still holds)*: the lean-runtime constraint is load-bearing (lightweight fleet gate + S1 security), so no third-party CLI framework is permissible. The existing scaffold at `src/shared/packages/pyforge-warden/` already establishes the entire foundation.

**Technical stack (locked — versions fixed by PRD + scaffold, nothing to verify):**
- Language/runtime: Python ≥ 3.14 (the package's `requires-python`; decision D6, 2026-11-10)
- CLI: `argparse` (stdlib) — *not* Click/Typer
- Config parse: `tomllib` (stdlib); manifest extraction: `re` (stdlib)
- Packaging: `hatchling` + `pixi-build-python` (conda build member)
- Engines: `deptry`, `osv-scanner` as conda run-deps (provisioned)
- Test: `pytest`; lint: `ruff`; schema validation: `jsonschema` (test-only)

**Note:** the first implementation story is **complete-the-scaffold** (wire E1–E4 into the existing `cli.py` stub), not create-from-template.

## Core Architectural Decisions

*Resolves the PRD's blocking Architecture Open Questions (Gaps A/B/C) + the connective-tissue open questions, hardened through an advanced-elicitation + party-mode roundtable (PM/Architect/Dev) whose decisive finding was that the first-draft resolutions shipped a **false-green on the beachhead's most common artifact** — corrected below. The E1 extraction strategy is grounded in the `conda-forge-expert` skill's recipe-format references (v0/v1 Jinja + selector semantics; gotchas G20/G3/G43/G93). The generic web-app decision categories (Data/DB, Auth, API-server, Frontend, Cloud-hosting) are **N/A** for a stdlib-lean single-process CLI.*

### Cross-cutting: the false-green triad (the acceptance invariant, non-negotiable)
Three decisions are **only sound together** — fix one without the others and the cardinal-rule (never false-green) reopens:
1. **New verdict state `indeterminate`** — added to the J9 lattice **above `warn`**: `error > policy-violation > indeterminate > warn > bypassed > clean > not-applicable`. Gap-C's *withheld / skipped / unresolved* outcomes route here — **never** to `not-applicable`. A clean sibling axis can therefore never mask "we couldn't scan what existed." (`not-applicable` = *nothing existed to scan*; `indeterminate` = *something existed we could not/would not scan*.)
2. **7→4 exit projection (locked; `indeterminate` pinned 2026-07-12):** exit **0** only when the vuln axis is `clean` **or** truly `not-applicable`. Mapping: `{clean, not-applicable, bypassed} → 0`; `warn → 0` (configurable); `policy-violation → 1`; **`indeterminate` → 1** (a trustworthy run honestly reporting unproven cleanliness is a policy-family outcome — never a silent 0); `error → 2` (**exit 2 stays reserved for operational failure** — the run itself is untrustworthy — preserving J3's fleet routing `rc==2 → infra owner`); SIGINT → 130. Status-severity and exit are deliberately different orderings.
3. **Gap-C withhold** — honest, but load-bearing on #1+#2.

Every non-`clean` status carries **`status.driver`** (axis + finding id) — an exit-2 that can't say "critical CVE" vs "blocking DEP001" is an incoherent contract.

### Multi-axis reconciliation (2026-07-15 — story-0.1 replan)

The spec re-tiered the product to a four-axis v1 (`docs/specs/pyforge-warden.md` § Reconciliation; canonical FR32–FR38). Architectural deltas, all additive to the shipped 1.1–1.4 contract:

- **Axis registry = the open string mechanism that already shipped.** No `Axis` protocol exists or is needed (OD7 retired): license/currency producers register behind the existing `Engine` seam with `axis="license"` / `axis="currency"`. The one hard-coded seam is `report.py`'s `_REPORT_AXES` tuple — grown in the 6.1 amendment, without which a new axis's coverage claim is silently dropped.
- **One sanctioned schema amendment (6.1, FR38 — scope hardened 2026-07-16 by the adversarial gate):** additive `schema_version` bump — per-axis `gating` bool · `license`/`currency` sections with per-section coverage/provenance (incl. bundled-data `snapshot_at`/`max_age_ok`, NFR-S9) · **the license/currency finding-ID families + typed verdict encoding** (schema-validated fields, never free-text `indeterminate:` reason tokens — policy tables and baseline/waiver matching key ONLY on these; closes adversarial F1) · **the post-verdict `actuation` section** (F3) · **the suppression rung-discriminator** (baseline vs waiver echo, F8) · `kev_date` + `epss {score,percentile}` + per-feed KEV/EPSS provenance. Coordinated set: `report-schema.json` · `models.py` · `report.py` (self-validation + `_REPORT_AXES` + **unknown-axis fail-loud**: a coverage claim for an unregistered axis is a hard error, never silently dropped — F6) · the exact-13 `Component` test (+ Gap-B merge/fold semantics for each new field) · fixtures. The producer re-closes behind it. **Hard sprint dependency (mechanical, not advisory): no 6.x producer story may land before 6.1 (F6).**
- **Two-mode policy (FR37 + FR-33/FR-35 — D12; ownership pinned 2026-07-16):** on an axis whose policy flags are **unconfigured**, `unknown`/`denied`/`eol` feeds a `warn` rung (driver names the axis) — visible in status, exit 0; `--warn-as-error` escalates. **Configuring any axis policy flag activates that axis's gate in v1**: denied/eol → `policy-violation`, unknown → `indeterminate`. **Single-owner escalation (F2): stories 6.2/6.3 deliver producers + flag parsing into the FR-30 tables ONLY — axis producers never feed a rung above `warn` (enforced by a producer meta-test); story 6.5 SOLELY owns the escalation mapping.** **`gating` bool single-writer (F7): `config.py` computes it from the parsed flags; producers and the report READ it — no second writer.** **Tighten-only, redefined (F4): the shipped 1.2 `indeterminate` backstop is a PLACEHOLDER pending each axis's real mapping, not a floor — a new axis's defined mapping (warn unconfigured / gate configured) supersedes the backstop for that axis; the C0 bound (never toward `clean`) is the invariant.** C0 and the verdict.py sole-ownership guard hold unchanged.
- **Baseline & grandfathering (FR39, story 6.8 — D12; module boundary corrected 2026-07-24, implementation review):** `waiver.py` reads the committed, schema-validated `.warden-baseline.yaml` (not a separate `baseline.py` — `feeds.py`'s own shipped precedent, one module housing KEV+EPSS+endoflife rather than one file per feed, is the consolidation this mirrors. The originally planned two-file split was avoidable-but-gratuitous, not impossible: `apply_waivers`'s single matching loop needs the `BaselineEntry` type FROM the new module while that module imports matching primitives (`_is_finding_family_id`/`_is_expired`/`_parse_timestamp`) FROM `waiver.py` — resolvable one-directionally via a `TYPE_CHECKING`-guarded type-only import, since `waiver.py` already uses `from __future__ import annotations`, but only at the cost of splitting one engine's types across two files for zero behavioral gain). Suppression is keyed on the stable finding-ID grammar (the waiver key); expiry = waiver semantics; applied entries echo in the report; the gate blocks NEW findings only. Read-only (NFR-R3.1); `--baseline-emit` prints, never writes.
- **Fix-PR actuator (FR40, story 6.9 — D12; construction order pinned 2026-07-16):** `actuator.py` is the ONLY module permitted forge-API egress inside `warden scan`'s process — opt-in (`--open-fix-prs`), env-credentialed; the scanned tree is never written. *(Scoped by process 2026-11-01, following the Spec's re-derived No-silent-egress Constraint, EGM audit WAR-M-C3: the fleet's read-only GitHub clients, `fleet_github_rest.py` and `fleet_github_graphql.py`, egress only in `django-warden`'s operator-started worker, as § Currency reconciliation — 2026-09-28, Decision 2 decided; an approved fleet proposal's draft PR leaves through this actuator.)* **Invocation order (F3): `cli.py` is the sole invoker — compose verdict (exit code FIXED here) → run actuator → assemble report including the `actuation` section (a 6.1 schema slot) → emit.** A failed PR-open lands in `actuation` + stderr — outside status/exit composition, never an FR20 rung; `actuation` content joins the NFR-R3.2 volatile-field set (excluded from `--deterministic` byte-identity). **Dry-run (F9): `--fix-prs-dry-run` shares the real code path up to the egress seam, writes its intent into the same `actuation` section (stdout stays ONE pure document, NFR-I3), and opens no sockets — the C0c carve-out applies ONLY to the real path.** **Carve-out rule (binding):** the socket-deny harness change is scoped to `actuator.py` under the real flag and lands IN story 6.9 — never a global loosening.
- **Feed-cache layer (stories 6.4 → 6.3/6.7; ownership pinned 2026-07-16):** KEV + **EPSS** + endoflife.date are cached feeds under the NFR-S2 posture (offline default, opt-in online never silent, `_http.py` mirror chain); absent/stale KEV or EPSS under an active KEV/`--min-epss` policy → `indeterminate` (review-T1; D12). **`feeds.py` skeleton (one cache layout, one provenance shape) lands IN 6.4 and precedes 6.3/6.7 — no axis builds a private cache (F5). Staleness/max-age defaults live in `feeds.py`; overrides come only through the FR-30 ConfigLoader; axes never compute staleness.** **Enrichment mutation point (F10): KEV/EPSS enrich findings at exactly one position — inside the vuln producer BEFORE findings enter policy dedup — never post-dedup.** Bundled data (LTS registry, conda→pypi map) carries build-time age provenance (NFR-S9, review-T4).
- **Distribution gate (6.6):** engine run-deps move from `"*"` to tested version ranges (NFR-C1 — range, not pin); v1 JFrog / v1.x public publish block on it (review-T-a). **Publish mechanics (operational envelope, deferred-with-owner):** pixi-build wheel/conda artifacts pushed to the internal JFrog PyPI + conda repos per `docs/enterprise-deployment.md` routing — the how is 6.6's Dev Notes + the spec DoD, not an architecture invariant.
- **CI consumption (operational envelope):** the fleet consumes Warden as exit code + the `ComplianceReport` artifact (machine stdout, NFR-I3); SARIF export is the v1.x bridge to code-scanning UIs. No CI-platform coupling is an invariant.

### GAP A — deptry-severity → verdict → **two-axis, per-rule ceiling**
deptry emits *no severity* (uniform DEP001–005, confirmed from upstream docs). Both axes compute a status in the **same** lattice; "separate axis" = a separate **default ceiling** + `status.driver`:
- **DEP001 (missing dependency) blocks by default** — but **gated on conda↔PyPI name-mapping confidence**: block on a high-confidence mapping, `warn` on an ambiguous one (a mapping miss must not become a false-red disable-driver, per this repo's known name-unreliability).
- **DEP002 (unused) / DEP003 (transitive) / DEP004 (misplaced) / DEP005 (stdlib-dependency) → `warn`** by default (false-positive-prone on conda recipes that legitimately carry deps deptry can't see).
- The **hygiene→status table** and the **CVSS severity thresholds** are *our* policy artifacts (deptry has no severity, osv has no gate) → both live in the **FR-30 `ConfigLoader`** (overridable via the config tables). The CVSS gate (FR18) reads only the vuln axis. *(Status corrected 2026-07-16: story 1.3 landed `hygiene.py:hygiene_rung` with `DEFAULT_HYGIENE_POLICY` = **DEP001–005 all `warn`** — DEP001 is DELIBERATELY warn until story 2.1 ships the mapping-confidence gate that upgrades it to block-on-high-confidence (the Gap-A decision stands; only its activation is 2.1-owned). Unknown DEP code → indeterminate. FR-30's ConfigLoader overrides remain E3 scope. DEP001-blocks-by-default re-confirmed by owner 2026-07-15 as the POST-2.1 default.)*

### GAP B — ComplianceReport ↔ CycloneDX → **one `ResolvedInventory`, two artifacts**
One internal model, projected into two independent emitted artifacts:
- **`Component{ name, version|None, ecosystem, pypi_identity:(name,version)|None, purl, provenance:[(manifest,section)], hygiene_covered, vuln_matchable, indeterminate_reason|None }`**.
- **Identity = `(ecosystem, name, concrete_version)`**; purl is *derived*, its non-identity qualifiers **stripped before any comparison**. Merge rules: same identity across manifests/sections → **one** component with a **provenance list** (not scalar — a dep in `host:` *and* `run:` is one component); `(name,None)` merges into `(name,version)` **only when exactly one concrete version** exists (zero → stays one `indeterminate`; ≥2 → the bare entry stays a distinct `indeterminate` — never guess-attribute a version); different version, same `(eco,name)` → **distinct components, both scanned** (honest count inflation, stated).
- **Two artifacts:** `ComplianceReport` (JSON, `report-schema.json`) → stdout/`--output`; **CycloneDX 1.6 SBOM** → `--sbom-output` only. **Invariant `len(SBOM.components) == len(inventory) == report.inventory_count`**, evaluated **post-merge** with the **root project excluded** (it is CycloneDX `metadata.component`, not a dependency). The report *references* the SBOM (path/ref), never embeds it; schema versions decoupled (NFR-I2).
- **deptry↔inventory join is per-code** (not uniform — `importlib.metadata.packages_distributions()` reflects the CLI's env, not the target, so a uniform module→dist join is unbuildable offline): **DEP001** (module axis) → `component_ref = None` by construction; **DEP002/3/4** (declared-dep-name axis) → join to a component by name. Hygiene findings are **not** required 1:1 with inventory (the invariant holds because SBOM/inventory = the manifest-declared set). Import→distribution enrichment for DEP001 → **out of v1 scope**.

### GAP C — osv input contract + offline DB → **ecosystem-identity predicate + name-level tier + provisioned DB**
- **osv has no conda ecosystem** — it keys advisories by `(ecosystem, name, version)` over PyPI/npm/Go/… so a conda dep is parsed as **PyPI**. A pinned-but-differently-named conda pkg (`pytorch`→`torch`, native `openssl`) fed to osv matches the *wrong* PyPI identity → **silent false-green**. So `vuln_matchable = (pypi_identity ≠ None) AND (version resolved to ==X.Y.Z)`. `pypi_identity` is resolved **only** from trustworthy provenance: pixi.lock `pypi:` entries · explicit PyPI sections (`[pypi-dependencies]`, `environment.yml` `- pip:`) · a **bundled static conda→pypi map** (the CLI is offline — it cannot call the MCP `get_conda_name` mapper; regenerable from the atlas `export-purls` TSVs **or parselmouth-direct** — prefix-dev's published mapping, for non-atlas orgs; added 2026-07-12). Unmapped → `None`. Conda `=1.2` is a *prefix* (`1.2.*`), **not** an exact match → withheld as `range-only`.
- **Withhold reason enum:** `no-version | unmapped-ecosystem | native-nonpypi | range-only`. ~~osv's temp input file must be named literally `requirements.txt`~~ — **REMOVED (Story 1.4):** the `-L <parser>:<path>` override forces the parser, so osv's temp input may use any secure name (parser id is `requirements.txt`).
- **Name-level CVE tier (rescues beachhead value):** for a mapped-but-unversioned dep, query the DB "does this package carry *any* critical CVE across any version?" → `indeterminate: carries known critical CVEs — pin/lock to prove immunity` (a ranked worry-list + lock-nudge, not a dead "12%"). **Guardrail: coverage improves ONLY by resolving (read the lock) or name-level flagging — NEVER by assuming a version.**
- **osv exit codes read as content, never as the gate** (Story-1.4-reconciled): `0` no-vulns, `1` vulns-found=EXPECTED, `127` **multiplexed** — a DB-absent/empty/corrupt `127` is a *coverage gap* → `indeterminate` (gated by the DB content pre-flight, not the exit code alone), any **other** `127` (osv crashing with a valid DB) → `error`; `128` no-packages → `coverage: skipped` → `indeterminate`; any exit code **outside {0,1,127,128}** → `error`. Absence of an expected field is an error, not a zero.
- **Offline DB:** pre-provisioned as a conda package (`{ecosystem}/all.zip`), run **full `--offline`** (not `--offline-vulnerabilities` — that egresses on transitive resolution); **trust-anchor = conda package integrity** (the DB ships integrity-checked); **staleness from the DB package build-date** (`--db-max-age`, default 7d → stale ⇒ degrade/fail-loud, never confident-clean). **DB content pre-flight (INVARIANT, Story 1.4):** a present-but-EMPTY or content-corrupt `all.zip` makes osv exit **0** with an empty body — a false-green that neither the exit code nor a namelist count catches. The loader MUST run a **content** pre-flight (parse + validate the OSV advisory shape, advisory-count ≥ 1, at osv's case-sensitive `PyPI` dir segment) before trusting a clean; a **provenance-less** DB (`snapshot_at=None`) routes to `indeterminate`, never `clean`.
- **Resolution-depth honesty:** the coverage block states **`direct-only` vs `locked-closure`** (a loose manifest lists direct deps only; transitive vulns are invisible without a lockfile) — prefer a lockfile input, downgrade the coverage claim for a loose manifest.

### E1 extraction strategy — **non-rendering parse-as-data + a supported-construct matrix**
NFR-S1 forbids rendering untrusted Jinja, which rules out `conda-build MetaData`/grayskull/rattler-build on the runtime path (they *evaluate*), and rules out CRM/conda-souschef as the primary parser (G93: CRM crashes on odd comments → fails NFR-R1). E1 does a **bounded, non-rendering two-pass scrape**:
- **Pass 1 — capture context without executing:** v0 → regex-capture `{% set K=V %}`; v1 → `safe_load` the `context:` block.
- **Pass 2 — neutralize + `safe_load`:** v1 `recipe.yaml` is valid YAML → `safe_load` **directly**; v0 `meta.yaml` is not → capture `# [selector]` marks, strip `{% … %}` statement lines, substitute simple `{{ VAR|filter }}` via **our own safe-filter allowlist** (never a Jinja engine), then `safe_load`. Walk `requirements.{build,host,run}` + `test(s).requirements` + `outputs[].requirements`; `run_constrained`/`run_constraints` entries are **constraints, not dependencies** — excluded or flagged `provenance: constraint`, out of vuln matching + SBOM counts (corrected 2026-07-12; matches the shipped `scan_project` semantics).

**Supported-construct matrix (the FR-flagged unowned deliverable — owned here):**

| Construct | Handling |
|---|---|
| `numpy >=1.20` | ✅ name + spec |
| `{{ name }}` / `${{ version }}` (VAR∈context) | ✅ resolve to literal |
| `${{ compiler("c") }}` / `stdlib("c")` | ⚠️ variant-expanded **build-tool** → mark + **exclude** from the scanned set |
| `${{ pin_subpackage('foo') }}` | ⚠️ **intra-recipe output** → mark `internal-subpackage`, **exclude** from external deps |
| `# [linux]` / `if: linux then/else` | ⚠️ **union both branches**, tag each with its condition |
| `{{ version.replace(...) }}` expr logic | ⚠️ version field → `version=None` (Gap-C `range-only`); name field → best-effort |
| `{% for %}`-generated deps | ❌ degrade block to name-only+marked |
| bare `{{ }}` in a v1 file (G20) | ⚠️ literal text → raw string + malformed-recipe flag |

**v0↔v1 differences the parser must encode:** prefix `{{ }}` vs `${{ }}` (G20); context via `{% set %}` vs `context:` block; selectors `# [sel]`/`py < N` vs `if/then/else`/`match(python,…)`; section rename `run_constrained` → `run_constraints`; v0 needs neutralizing, v1 `safe_load`s directly.

**Validation (feeds J8/NFR-R1):** a **differential-oracle corpus test** — for each real recipe, assert E1's dep set **⊇ the authoritative renderer's** (rattler-build v1 / conda-build v0, both already in-repo) modulo name-only-marked. Ground truth *without* executing untrusted input at runtime. Two 2026-07-12 additions: **py-rattler `LockFile`** serves as a *test-side* second oracle for `extract/lockfiles.py` (never a runtime dep — the lean policy holds), and `prefix-dev/rattler-build-parser-tests` supplies out-of-repo adversarial recipes for the corpus gate.

### Library policy (stdlib-first; targeted conda-provisioned deps)
Per the directive to relax pure-stdlib: **stdlib where it suffices, targeted libs where they materially improve fidelity/resilience, always via safe APIs.**

| Lib | Buys | Guardrail |
|---|---|---|
| **PyYAML** (`safe_load`/`safe_dump`) | clean-YAML parse (pixi.lock/environment.yml/conda-lock) + safe waiver I/O | `safe_load` only; recipe Jinja still **not** YAML-parsed |
| **packaging** | version/specifier logic (Gap-C `==` vs conda `=` prefix vs ranges) | — |
| **cyclonedx-python-lib** | spec-correct CycloneDX 1.6 → **NFR-S7 output-neutralization + NFR-I1** for free | the maintained encoder *is* the injection defense |
| **jsonschema** | runtime `ComplianceReport` self-validation | — |
| stdlib retained | `argparse`, `tomllib`, `re` (Jinja neutralize), `subprocess`, `hashlib`, `tempfile` | argparse (no Click) |

**NFR-S1 reframed:** the constraint was never "stdlib-only" — it is **"no *execution* of untrusted input"** (no `eval`/`exec`/`compile`, no `subprocess` in the extractor, **no Jinja rendering, no `jinja2` import**, `yaml.safe_load` only). The AST-denylist targets execution primitives, not third-party imports. Honest trade-off: more deps = more supply-chain surface for a supply-chain tool — mitigated by conda-provisioning (integrity-checked), pinning, safe-APIs-only, and the tool **dogfooding itself** on its own deps.

### Smaller resolutions
- **D1 waiver → keep `.yaml` (FR9 UNCHANGED)** — with `yaml.safe_dump` available the "stdlib can't write YAML safely" driver disappears; the tool emits the `--bypass` stanza for the human to commit and reads via `safe_load` (never writes the repo, NFR-S4). *(Removes a PRD delta.)*
- **FR-30 → a `ConfigLoader` component** owns the dual `[tool.pyforge-warden]` schema (pyproject+pixi, per-key precedence, conflict-surfaced), the hygiene→status table, and the CVSS thresholds.
- **Multi-manifest selection (FR1) → union coverage** — scan all discovered manifests, report per-manifest; honest coverage means the denominator includes everything found.
- **Determinism (NFR-R3.2) → `--deterministic` mode** pins the volatile-field set (timestamps, CycloneDX `serialNumber`/`bom-ref` from a content hash, set-ordering→sorted, abs-paths→repo-relative, DB-version); default is decision-deterministic.
- **Engine orchestration** runs deptry + osv **in parallel** through the `_engine_env()` normalization helper (temp-file output, `NO_COLOR=1`, `stdin=DEVNULL`, utf-8 decode → undecodable = typed error).

### 🚩 PRD deltas to land via `bmad-correct-course` (kept in sync)
New `indeterminate` verdict state (revises J9/FR20/status vocab) · name-level CVE tier (new FR) · bundled conda→pypi map (v1 asset) · DEP001-blocks-by-default with mapping-confidence (revises FR18/Gap-A) · kill symmetric positioning (coverage-by-artifact-resolvability: pixi.lock = vuln-hero, bare recipe = hygiene + risk-surface + lock-nudge) · no-version-assumption guardrail · direct-vs-locked coverage · **library-policy NFR revisions (P1 "lean not stdlib-only", S1 "no execution not no-imports")** · the E1 supported-construct matrix as an owned deliverable. *(FR9/D1 no longer changes — TOML reversal withdrawn.)*

## Implementation Patterns & Consistency Rules

*The generic web patterns (DB/API/REST/events/state/loading-UI) don't apply — this is a single-process, stdlib-lean Python CLI. These rules exist so parallel dev-agents/stories produce compatible code around the **one shared model, the canonical enums, and the security/determinism invariants**.*

### Module structure (by pipeline stage — one module per capability)
```
pyforge/warden/
  cli.py            # argparse surface, exit-code emission (FR29/31)
  config.py         # ConfigLoader — dual [tool.*] TOML, per-key precedence, policy tables (FR-30)
  discovery.py      # FR1 — enumerate/classify manifests, resolved scan set
  routing.py        # FR2 — per-section ecosystem classification (conda vs pypi)
  extract/          # E1 — one submodule per format; NO execution primitives (S1)
    recipe_v1.py  meta_v0.py  environment_yml.py  pixi.py  pyproject.py  requirements.py
  inventory.py      # the ResolvedInventory + Component model (the spine)
  interfaces.py     # SHIPPED (1.2) — strategy Protocols + EngineResult + DefaultPolicy (the Engine seam the multi-axis producers register behind)
  mapping.py        # bundled static conda→pypi map (v1 asset)
  engines.py        # _engine_env() + deptry/osv runners (parallel), output parse
  vuln.py           # osv input synthesis, name-level CVE tier, indeterminate classing
  hygiene.py        # deptry per-code join
  license.py        # Axis 3 producer — SPDX via license-expression (FR32; 6.2)   [2026-07-15]
  currency.py       # Axis 4 producer — LTS/endoflife/N-1 tiers + runtime_python (FR34; 6.3)   [2026-07-15]
  feeds.py          # KEV + EPSS + endoflife cached-feed layer: cache, max-age, provenance (FR36; 6.4/6.7)   [2026-07-15/16]
  actuator.py       # FR40 fix-PR actuator — sole forge-egress module in warden scan's process, opt-in, post-verdict (6.9)   [2026-07-16; scoped 2026-11-01]
  report.py         # ComplianceReport assembly + jsonschema validation
  sbom.py           # CycloneDX 1.6 via cyclonedx-python-lib
  verdict.py        # J9 lattice + 7→4 exit projection {0,1,2,130} + status.driver
  waiver.py         # .yaml read (safe_load) + --bypass stanza emit (safe_dump); + FR39 baseline & grandfathering (6.8) — one suppression engine, two file formats, no separate baseline.py (mirrors feeds.py's own consolidation)   [2026-07-16; corrected 2026-07-24]
  errors.py         # NOT CREATED (ratified, Story 1.7) — the value-based ErrorKind/ErrorRecord in models.py, caught at the engine/CLI seam boundaries, IS the shipped FR21/NFR-R5 implementation; no raised-exception hierarchy
  determinism.py    # canonicalization + --deterministic pinning
```
`tests/` mirrors it; fixtures in `tests/fixtures/{recipes,lockfiles,malicious}/`. *(Where this list and § Project Structure's tree differ — e.g. `models.py` — the § Project Structure tree is authoritative.)*

### The single-source-of-truth rules (highest-conflict)
- **ONE `Component` + `ResolvedInventory`** (frozen dataclasses in `inventory.py`) — every stage annotates the *same* objects; no stage re-defines a parallel shape. Identity + merge logic lives **only** here.
- **Canonical enums (StrEnum, never string literals):** `Status {clean, warn, policy-violation, error, bypassed, not-applicable, indeterminate}` · `ErrorKind {unparsable-manifest, engine-unavailable, engine-output-unrecognized, engine-output-unparseable, engine-execution-failed, engine-timeout, config-parse, config-validation, internal-error}` · `WithholdReason {no-version, unmapped-ecosystem, native-nonpypi, range-only, ambiguous-identity}` *(grew additively 2026-07-13 — the sanctioned growable enum)* · `Ecosystem {pypi, conda}`. Defined once; imported everywhere.
- **The verdict lattice + exit projection live only in `verdict.py`** — no other module maps a status to an exit code.

### Naming & typing
- `snake_case` functions/modules, `PascalCase` classes, `SCREAMING_SNAKE` constants; the helper is `_engine_env()`. Full type hints (py3.12 `X | None`, `list[...]`); `from __future__ import annotations`.

### Security invariants (enforced as code rules + meta-tests)
- **Extractor modules import no execution primitive** — no `eval`/`exec`/`compile`/`__import__`/`os.system`/`subprocess`/**`jinja2`**; `yaml.safe_load` only. Enforced by an AST-denylist meta-test over `extract/` (mirrors the CFE `test_actionable_scope` pattern).
- **Engine calls only via `_engine_env()`** — file-output to system-temp (never the scanned tree), `NO_COLOR=1`, `stdin=DEVNULL`, argv lists (**never `shell=True`**, never manifest-data as flags), explicit utf-8 decode → undecodable = typed error.
- **Temp files via `tempfile.mkstemp`/`mkdtemp`** (`0600`/`0700`); ~~the osv input file basename is literally `requirements.txt`~~ — the osv input may use any secure temp name via the `-L requirements.txt:<path>` parser override (Story 1.4).
- **Serialize only through a schema-aware encoder** (cyclonedx-python-lib for SBOM; `json.dumps` for the report) — never string-concatenate input-derived values (S7).

### Determinism discipline (NFR-R3.2)
- **Never iterate a `set` for output** — `sorted()` every list before emit; JSON with `sort_keys=True`, fixed separators, `ensure_ascii`. No unguarded `datetime.now()`; the volatile-field set is pinned in `--deterministic` mode (timestamps, `serialNumber`/`bom-ref` from content hash, repo-relative paths, DB-version).

### Error & stream discipline
- **Content, never returncode:** the verdict reads report *content*; osv exit `1` is expected, `127`/`128` map to typed errors; a crash-with-no-output is a hard `error`, never empty-clean.
- **Streams:** report → **stdout**, all diagnostics → **stderr**; in `--format json`, stdout is one valid document **or empty** (pure-JSON invariant).
- **Errors:** value-based `ErrorRecord` (kind + owner + message) in `models.py` — ratified at Story 1.7 as the shipped FR21/NFR-R5 implementation (no `errors.py` exception hierarchy); caught at the engine/CLI seam boundaries → typed report + exit code. No bare tracebacks reach stdout.

### Test conventions (the teeth)
- **pytest**; the **corpus-conformance gate** (0 uncaught exceptions across ~1,950 `recipes/*/{recipe.yaml,meta.yaml}`, ratcheted `unparseable_rate` baseline) + the **differential-oracle** test (E1 dep-set ⊇ rattler-build/conda-build render) + the **false-green=0** adversarial fixture gate + **twice-run byte-identical in `--deterministic`**. Security tests assert enforced *mechanisms* (AST-denylist, socket-guard, `mkstemp`, injected-timeout), not unprovable negatives.

## Project Structure & Boundaries

### Complete project tree (extends the existing scaffold)

*Re-drawn 2026-11-10 (Story 25.2) from the package as built. The v1 tree it replaces planned `determinism.py`,
`errors.py`, `extract/_jinja.py`, `extract/requirements.py` and `tests/conformance/`, none of which exists
(§ Currency reconciliation — 2026-08-26 and — 2026-11-10). Which of these symbols other packages import is in the
Spec's `contract.md`.*

```
src/shared/packages/pyforge-warden/
├── pyproject.toml              # requires-python >=3.14; deps pyyaml, packaging, cyclonedx-python-lib, jsonschema, packageurl-python, license-expression, pyforge-core; the `warden` script; ten pyforge.core.hooks entry points
├── pixi.toml                   # pixi-build member; python >=3.14; deptry, osv-scanner in their tested ranges; opengrep (linux-64)
├── README.md   .gitignore   .warden-baseline.yaml   # the baseline the package's own dogfood scan reads
├── scripts/
│   ├── generate_conda_pypi_map.py                     # regenerates data/conda_pypi_map.json
│   ├── refresh_kev_feed.py  refresh_epss_feed.py  refresh_endoflife_feed.py   # fill the feed cache feeds.py reads
│   └── harvest_corpus.py  dogfood_scan.py             # the conformance corpus; the package scanning itself
├── src/pyforge/warden/
│   ├── __init__.py             # __version__; points at the station Spec
│   ├── cli.py                  # E4 — `warden scan`: argparse, scan orchestration, exit emission (FR29/31); --deterministic parsed, read by nothing
│   ├── config.py               # ConfigLoader (FR-30): dual [tool.pyforge-warden] TOML, precedence, policy tables
│   ├── models.py               # enums (Status/ErrorKind/WithholdReason/Ecosystem), ErrorRecord, report/finding types (no errors.py)
│   ├── inventory.py            # Component + ResolvedInventory (the spine; identity + merge)
│   ├── interfaces.py           # strategy Protocols + EngineResult + DefaultPolicy (the Engine seam)
│   ├── discovery.py            # FR1 — bounded, deterministic manifest discovery → resolved scan set
│   ├── routing.py              # FR2 — per-section ecosystem classification
│   ├── extract/                # E1 — non-execution zone (AST-denylist enforced)
│   │   ├── __init__.py         #   dispatch by format
│   │   ├── _identity.py        #   shared identity resolution + component construction (no _jinja.py: each format module neutralizes its own templating)
│   │   ├── recipe_v1.py  meta_v0.py  environment_yml.py  pixi.py
│   │   ├── lockfiles.py        #   pixi.lock + conda-lock.yml → locked closure; one pixi environment and platform on request (WARDEN-CAP-18)
│   │   └── pyproject.py        #   PyPI-delegate input (no requirements.py: the engines parse requirements natively)
│   ├── native_lockfiles.py     # non-Python lockfiles (npm, Go, Cargo) delegated to osv-scanner (WARDEN-CAP-26's kernel half)
│   ├── mapping.py              # bundled conda→pypi map loader (the map carries no snapshot and no age check)
│   ├── engines.py              # the only subprocess site: _engine_env() + deptry/osv/opengrep/tea runners, engine and pixi ranges
│   ├── hygiene.py              # E2 — deptry per-code join → inventory
│   ├── vuln.py                 # E3 — offline DB resolution + content pre-flight, osv input synthesis, name-level tier, indeterminate classing
│   ├── license.py              # Axis 3 — SPDX license verdicts + the license warn-cap (FR32)
│   ├── currency.py             # Axis 4 — LTS registry / endoflife / N-1 tiers + runtime_python; the registry's 180-day age (FR34)
│   ├── feeds.py                # KEV + EPSS + endoflife feed cache, staleness, provenance (FR36)
│   ├── waiver.py               # FR24-26 + FR39 — one suppression engine: waivers, baseline & grandfathering, the --bypass stanza
│   ├── verdict.py              # J9 lattice + 7→4 exit projection {0,1,2,130} + status.driver (sole owner)
│   ├── report.py               # E4 — ComplianceReport assembly, canonical JSON, jsonschema self-validate (no determinism.py)
│   ├── sbom.py                 # E4 — CycloneDX 1.6; serialNumber and metadata.timestamp stay volatile
│   ├── actuator.py             # FR40 / FR-41 — opt-in, post-verdict fix-PR actuator; forge egress inside warden scan's process
│   ├── fix_solver.py           # FR-41 — fix-target solver seam and the bounded default pixi-lock solver
│   ├── manifest_edit.py        # FR-41 — field-scoped manifest requirement edits
│   ├── manifest_fixup.py       # FR-41 — throwaway-copy manifest fix preparation
│   ├── manifest_locations.py   # where each dependency is declared; shared by warden scan and the fleet approve
│   ├── fleet_github_rest.py    # WARDEN-CAP-26 — GET-only GitHub REST org listing, called only from django-warden's worker
│   ├── fleet_github_graphql.py # WARDEN-CAP-26 — query-only GitHub GraphQL project-item listing
│   ├── hooks.py                # WARDEN-CAP-27 — the PR-gate hook book on pyforge.core.hooks; Warden owns the verdict
│   ├── scanner_plugins.py      # WARDEN-CAP-27 — the default plugin bundle + optional scanner plugins (WARDEN_OPTIONAL_SCANNERS)
│   ├── sast.py                 # WARDEN-CAP-25 — opengrep SAST advisory lens
│   ├── tea_advisory.py         # WARDEN-CAP-23 — the tea-test-review advisory lens
│   ├── sources.py              # WARDEN-CAP-13 — external evidence sources + the standalone identity API (a library; no CLI caller)
│   ├── eligibility.py          # WARDEN-CAP-14 — estate-wide eligibility union with provenance
│   ├── eligibility_sbom.py     # WARDEN-CAP-15 — CycloneDX projection of eligibility results
│   └── data/
│       ├── report-schema.json  # the report data contract (schema 1.1.0)
│       ├── conda_pypi_map.json # bundled conda→pypi identity map
│       ├── lts-registry.yaml   # bundled LTS registry (its own updated: date; a copy of the CFE canonical)
│       └── sast-rules/         # the estate's opengrep rules
└── tests/
    ├── conftest.py
    ├── fixtures/               # corpus, eligibility_corpus, lockfiles, osv-db, projects, SAST rules and trips, adversarial names
    ├── unit/                   # per-module
    ├── meta/                   # AST-denylist, sole-ownership walls, socket guard, public contract + proof map, live_tree marker
    └── integration/            # renamed from conformance/ 2026-09-07: corpus, oracles, determinism, egress, performance
```

### Boundary contracts
- **Internal spine (module boundary):** `ResolvedInventory` is the *only* cross-stage object. Discovery/routing/extract **produce** it; hygiene/vuln **annotate** it; report/sbom/verdict **read** it. No stage reaches around it.
- **Security boundary:** `extract/` is a **no-execution zone** — imports no execution primitive, no `jinja2`, `safe_load` only (AST-denylist meta-test). `engines.py` is the *only* module that spawns subprocesses, always via `_engine_env()`.
- **External contracts (versioned):** `report-schema.json` (`ComplianceReport`, `schema_version`) → stdout/`--output`; CycloneDX 1.6 SBOM → `--sbom-output`; the frozen exit-code enum `{0,1,2,130}`; the `[tool.pyforge-warden]` config-key schema. conda_forge_atlas (FR-16/18, post-v1) consumes the report contract.
- **Trust boundary:** the waiver file + the offline OSV DB + the baseline file are **untrusted/verified inputs** — `waiver.py` validates schema + enforces expiry (integrity delegated to git/CODEOWNERS); the DB's trust-anchor is conda package integrity + build-date staleness.
- **One suppression engine (F8, 2026-07-16; module boundary corrected 2026-07-24):** matching-by-finding-ID + expiry is implemented ONCE — `waiver.py`'s `apply_waivers`, extended (never re-implemented) with a `baseline` parameter in story 6.8, both file formats and the matching core living in `waiver.py` itself (not a separate `baseline.py` — see the Baseline & grandfathering bullet above for why); the tie-break (waiver wins where both match; echoed once, via the 6.1 rung-discriminator) is decided there; pipeline position = policy evaluation, pre-verdict.

### Epic → structure mapping
| Epic | Modules | FRs |
|---|---|---|
| **Manifest bridge** *(delivery: epics.md E1/E2)* | `discovery` · `routing` · `extract/*` · `mapping` · `inventory` | FR1–FR7 |
| **Hygiene axis** *(delivery: E1)* | `engines`(deptry) · `hygiene` | FR8–FR9 |
| **Vulnerability axis** *(delivery: E1/E2)* | `engines`(osv) · `vuln` | FR10–FR13 |
| **Report + gate** *(delivery: E1/E3/E4)* | `report` · `sbom` · `verdict` · `waiver` · `cli` · `config` · `determinism` · `errors` | FR14–FR31 + C0 |
| **Multi-axis expansion** *(delivery: epics.md Epic 6, 2026-07-15/16)* | `license` · `currency` · `feeds` · `baseline` · `actuator` · `engines`(new producers) · `report`(6.1 amendment) · `models` | FR32–FR40 + NFR-S9 |

*(Rows are capability groupings, deliberately un-numbered since 2026-07-16 — the earlier architecture-local E-numbers collided with epics.md's delivery-epic numbers; each row cites its delivery epics inline.)*

### Data flow
`cli` → `config` → `discovery` → `routing` → `extract/*` → **`inventory`** → (`engines`: deptry ‖ osv ‖ license ‖ currency in parallel — all four axes, 2026-07-15) → `hygiene`/`vuln`/`license`/`currency` annotate inventory → `report` + `sbom` (projections) + `verdict` (lattice → status + exit; exit FIXED here) → [`--open-fix-prs`: `cli` invokes `actuator` post-verdict] → `cli` assembles the final report (incl. `actuation`) and emits it (stdout) + exit code. Suppression (`waiver` + `baseline` via the one engine) applies at policy evaluation, pre-verdict. Errors surface as typed `ErrorKind` at the CLI boundary; `--bypass` routes through `waiver`.

## Architecture Validation Results

### Coherence Validation ✅
Decisions cohere: the 7-stage pipeline, the single `ResolvedInventory` spine, the multi-axis verdict (four v1 axes, one lattice), the false-green triad, the library policy, and the non-rendering E1 all fit without contradiction. The one live tension — `indeterminate` vs `not-applicable` masking a clean sibling axis — was resolved by the roundtable (the new state sits above `warn`). Patterns support the decisions (one model, canonical enums, security/determinism invariants as meta-tests); the structure realizes them (extract = no-execution zone; engines = sole subprocess site; verdict = sole exit-code owner).

### Requirements Coverage Validation ✅
- **FR1–FR40** each map to a module (capability→structure table; FR32–FR40 → the multi-axis row). No orphaned FR.
- **NFRs:** C0 → verdict + guard suite; S1–S8 → extract-no-exec / engine-runner / schema-aware serializer boundaries; NFR-R3.2 → `determinism.py` + `--deterministic`; NFR-P2..P4 → parallel axes + offline DB; NFR-S9 → `feeds.py`/bundled-data age provenance (2026-07-15); NFR-I1/I3 → `report-schema.json` + cyclonedx-python-lib + pure-JSON stdout; NFR-U1/U2 → actionable diagnostics + warn-only.
- **The 3 blocking Gaps (A/B/C) are resolved**; the connective-tissue open questions (discovery/routing/reconciliation/coverage-floor) are decided.

### Implementation Readiness Validation ✅
Decisions are documented with the pinned engine contracts + versions; patterns are enforceable (AST-denylist, sort-before-emit, `_engine_env()`); the project tree is complete and specific (extends the real scaffold); module boundaries + data flow are explicit. A parallel dev-agent has a single canonical model + enums + verdict owner to build against.

### Gap Analysis Results
**Critical (blocks implementation):** none.
**Important (first-story work, non-blocking):**
1. **Bundled conda→pypi map asset** (`data/conda_pypi_map.json`) doesn't exist yet — but the atlas already produces the mapping (`export-purls` → conda↔pypi TSVs), so it's a **generate-from-atlas** task, not new research.
2. **Name-mapping confidence threshold** for DEP001-blocks (what counts as "high-confidence" → block vs "ambiguous" → warn) — pick a concrete rule (e.g. exact-map hit vs. multi-spelling guess).
3. **Coverage denominator formula** (`manifests_parsed/found` vs `deps_with_version/total`) — Amelia's flag; emit both as fields, pick the gate default.
4. **Offline-DB provisioning mechanism** — confirm whether an osv-DB conda package exists to depend on, or the tool ships a `download-offline-databases` provisioning step.

**Minor:** the P-warm p95 threshold + `--db-max-age` default need calibration against the reference corpus.

### Validation Issues Addressed
The false-green triad + the Gap-C ecosystem-identity predicate + the E1 non-rendering strategy were the substantive issues, all resolved in § Core Architectural Decisions. One **cross-document caveat**: the architecture revised ~7 PRD-locked decisions (new `indeterminate` state, DEP001-blocks, name-level tier, library policy, kill-symmetric-positioning, etc.) — the **PRD is temporarily inconsistent until a `bmad-correct-course` pass lands those deltas** (the 🚩 list). This is scheduled next; it's why the status below is "with minor gaps," not fully turnkey.

### Architecture Completeness Checklist
**Requirements Analysis** — [x] context analyzed · [x] scale/complexity assessed · [x] constraints identified · [x] cross-cutting concerns mapped
**Architectural Decisions** — [x] critical decisions documented with versions · [x] tech stack fully specified · [x] integration patterns defined · [x] performance addressed (3 budgets; thresholds to calibrate)
**Implementation Patterns** — [x] naming conventions · [x] structure patterns · [x] communication (module/data-flow) · [x] process (error/determinism/security)
**Project Structure** — [x] complete tree · [x] component boundaries · [x] integration points · [x] requirements→structure mapping

### Architecture Readiness Assessment
**Overall Status: READY WITH MINOR GAPS** *(re-affirmed 2026-07-16 post-D12: the multi-axis expansion is additive to the spine — same lattice, same inventory, one sanctioned schema amendment)* — all 16 checklist axes covered and no Critical Gaps; the original 4 bounded first-story items are closed or story-owned (map → 2.1 · confidence threshold → FR18 · denominator → 1.9 · OSV DB → the 1.4 decision record); remaining minor gap = the actuator socket-deny carve-out (story 6.9, reviewed per-epic).
**Confidence: HIGH** — the design was adversarially stress-tested (two roundtable rounds) and the sharpest defect (beachhead false-green) was caught and fixed before ratification.
**Key strengths:** the never-false-green acceptance spine (C0 → triad → guards); the single-model + canonical-enum discipline; the non-rendering-by-construction security posture; the honest coverage contract grounded in real engine + recipe-format facts.
**Future enhancement (re-tiered 2026-07-16 per D12 — KEV/EPSS gates + the baseline ratchet moved INTO v1):** SARIF · registry perimeter · engine-swappability · conda_forge_atlas promotion (backlog) · full conda↔PyPI reconciliation.

### Implementation Handoff
**AI agent guidelines:** follow § Core Architectural Decisions + § Implementation Patterns exactly; use the single `ResolvedInventory` + canonical enums; keep `extract/` execution-free; route all subprocesses through `_engine_env()`; sort before every emit.
**First implementation priority:** complete-the-scaffold — wire E1 (`discovery` → `routing` → `extract/*` → `inventory`) into the `cli.py` stub + stand up the corpus-conformance + differential-oracle harness, then generate `data/conda_pypi_map.json` from the atlas.
**Execution model (2026-07-12 — "Option B"):** stories are driven by **`bmad-dev-auto`** sessions orchestrated by **`bmad-loop`** (`DEV → VERIFY → REVIEW → VERIFY → COMMIT`; policy at `.bmad-loop/policy.toml`), per `docs/specs/bmad-loop-adoption.md`. The deterministic `[verify]` gate is `pixi run -e pyforge-warden pyforge-warden-test` — so the 1.1/1.2 contract tests + C0a/C0c gates mechanically police every later story. Gates graduate: `per-story-spec-approval` (1.1/1.2) → `per-epic` (E2+). The epics' Given/When/Then ACs are the contract dev-auto's spec conversion must preserve verbatim; CRITICAL escalations resolve via `bmad-loop-resolve`; the sprint feed is `sprint-status.yaml` from `bmad-sprint-planning`.

## Currency reconciliation — 2026-08-26

*Cascade from the PRD's 2026-08-26 reconciliation. Grounded in the as-built package
(`src/shared/packages/pyforge-warden/src/pyforge/warden/`, read this pass), the
2026-08-08 technical research, the two 2026-08-22 specs behind Epics 7–8, and the
Unifying Strategy pack. Contract-vs-code divergences are recorded here, not papered
over; the v1 body above is otherwise confirmed accurate against the shipped code.*

### As-built divergences from § Project Structure (recorded, accepted)

- **`determinism.py` was never created.** Canonicalization lives inside `report.py`
  (sorted keys, fixed separators, no wall-clock field), so the report is byte-identical
  by default (the same consolidation precedent as `errors.py` → `models.py`, ratified at
  Story 1.7). No volatile-field pinning was built: `cli.py` parses `--deterministic` and
  nothing reads it, and the SBOM's `serialNumber` and `metadata.timestamp` stay volatile
  (*corrected 2026-11-10, Story 25.2*: this bullet said the pinning lived in `report.py`
  and `cli.py`; the operator ruled the flag stays reserved, row
  DW-warden-cutover-2026-11-10-2). The NFR-R3b discipline itself shipped and is tested
  (twice-run byte-identical report); only the module boundary differs from the tree above.
- **`extract/` ships a different helper set than planned:** no `_jinja.py` and no
  `requirements.py` as named — the shipped submodules are `__init__.py`,
  `recipe_v1.py`, `meta_v0.py`, `environment_yml.py`, `pixi.py`, `pyproject.py`,
  `lockfiles.py`, and `_identity.py` (identity helpers; the Jinja
  neutralize/safe-filter logic lives inside the format modules; PyPI requirements
  handling is delegated per the PyPI path's no-bespoke-parsing rule). The
  no-execution-zone AST-denylist invariant holds over the whole directory as shipped.
- **Post-v1 modules not in the v1 tree** (additive, each behind existing seams):
  `sources.py`, `eligibility.py`, `eligibility_sbom.py` (Epic 7 — SourceContract
  adapters generalizing `feeds.py`'s fetch/cache/provenance shape, the
  provenance-carrying eligibility union, CycloneDX projection); `hooks.py`,
  `scanner_plugins.py` (Epic 9 — see below).

### New architectural surfaces since the v1 close

- **Hook specs + plugins (Epic 9, canopy:FR-44 / WARDEN-CAP-18, landed 2026-08-24).** Warden owns
  the PR-gate hook book, published on the shared `pyforge.core.hooks` registration
  API (never a Warden-only second loader). Today's engines are wrapped — not
  rewritten — as the default plugin bundle (`scanner_plugins.py`); commercial
  scanners (Checkmarx, Sonar, Black Duck, GHAS) are optional plugins. Binding
  invariants from the Unifying Strategy: **Warden's verdict is the only PR
  quality-gate pass/fail on the Golden Path; no plugin publishes a competing
  verdict; the core gate never fails solely because a named scanner plugin is
  absent.** The verdict.py sole-ownership wall is unchanged by the plugin layer.
- **The web face (Epic 8, landed 2026-08-22; relocated 2026-08-24).** A Django app —
  distribution `django-warden`, module `django_warden_fabric` — on the Canopy host at
  `/stations/warden/`, with `/compliance/` as a permanent redirect (steward S-19.1).
  Upload → Celery job → the **existing** engines (keys-not-blobs; blobs never
  transit broker/DB); results render byte-equal to the CLI; progress derives from
  phase position (`_phase_guard`). The portal is a read/projection surface — no
  second write path, no engine reimplementation, no `pyforge.*` imports under
  `src/platform/`.
- **MCP + persona faces (Epic 10 + steward Epic 21, landed 2026-08-25/26).** Host
  ASGI MCP face at `POST /stations/warden/mcp`; portal actions go through
  PortalClient only; the `bmad-agent-warden` persona uses `pyforge warden …` grammar
  and never publishes a second verdict.

### Engine-contract currency (re-pinning the `pinnedEngineContracts` snapshot)

- **deptry**: upstream transferred to `osprey-oss/deptry`; still v0.25.1 (no release
  since 2026-03), so the pinned rule/JSON contract above remains literally accurate.
- **osv-scanner**: v2.5.0 (2026-08-07) migrated scanning/filtering/matching
  end-to-end onto **OSV-Scalibr** — the next in-range bump is a pipeline
  replacement, not a point release. The story-6.6 version-range pin + `--version`
  pre-flight is the designed defense; widen the pin only after a deliberate
  conformance re-run against 2.5.x (the "unrecognized record shape → error"
  fail-closed-hard seam is where Scalibr-era output drift would land).

### Standing debt with architectural weight (open in `deferred-work-ledger.md`)

- **DW-5-2-5** — nothing schedules `pyforge-warden-test-corpus-oracle`; the
  differential-oracle + precision tests sit outside the default gate. The strongest
  honesty check in this document's validation story is currently unexecuted by CI.
- **DW-5-2-7** — all 19 baseline entries expire simultaneously 2027-07-24
  (deterministic future red-day; stagger before the cliff).
- **Family A opportunity (2026-08-08 research):** identity handling is spread across
  `inventory.py` / `mapping.py` / `report._canonical_subject_key` / `cli.py` — an
  "identity sole-ownership" module + meta-test would be the third wall matching the
  two that exist (verdict, subprocess). Candidate future work, not yet scheduled.

## Currency reconciliation — 2026-09-07

*Cascade from the PRD's 2026-09-07 reconciliation (Epic 11 landed since the prior pass).
Grounded in the as-built `tea_advisory.py` and `hooks.py`/`scanner_plugins.py` (unchanged
by Epic 11's own lens registrations) modules.*

**Epic 11 — two advisory lenses beside the gate (both stories `done`, 2026-09-07).**
`bmad-os-review-pr`/`bmad-os-findings-triage` (Story 11.1) and `tea-test-review` (Story
11.2) register as two more entries in the existing `pyforge.core.hooks` plugin bundle
this document already describes (Epic 9, above) — no new architectural surface, no new
seam: the plugin-bundle pattern this doc already accepted for commercial scanners
(Checkmarx, Sonar, Black Duck, GHAS) generalizes to these two advisory lenses without
change. The sole-ownership invariant (Warden's verdict is the only PR quality-gate
pass/fail; a plugin never publishes a competing verdict) is unchanged and holds for both.

**Resolved architectural ambiguity (DW-FU-11-2, 2026-09-07):** `tea_advisory.py`'s
behavior when the AD-9 roster lacks a `tea` entry entirely is now a hard refusal
(`TeaRosterMissingError`, surfaced as a `config-validation` ERROR rung by `cli.py` — the
same escalation shape `select_scanner_plugins`/`PluginError` already used one call site
above it), not a silent fail-open. This is a posture decision inside the existing
plugin-error-handling seam, not a new seam. Fail-open is retained for the narrower case
of a present-but-unreachable-on-PATH `tea` binary. AD-10 (the fleet-wide architecture
decision this implements) lives in steward's lifecycle spine, not this document — no
edit needed here beyond recording that this project's implementation now matches it.


## Currency reconciliation — 2026-09-14

*Chain-currency sweep cascade: the PRD re-dated 2026-09-14 after recording the
`review_required` gap and folding the Spec's 2026-09-11 verification sweep. This section
is the as-built check.*

**The PRD's new gap is an architecture question, and this is where it lands.**
`review_required` — promised by FR9 and the acceptance matrix — exists in no shipped
module (`src/` and `tests/` both return zero occurrences, verified 2026-09-14). The
reason it matters *here* rather than only in the PRD is that the report producer is
**closed at schema version 1.1.0**: exactly one amendment was sanctioned, and the
contract states no other story may widen it. So the field cannot simply be added; either
a second schema amendment is paid deliberately, or FR9 is amended to describe the audit
trail that ships (`status=bypassed` plus the waiver stanza's
`authorized_by`/`reason`/timestamps, which is real and tested). **Not decided here** —
it is a contract change needing its own Dream/Spec. Recorded so the next reader does not
discover the gap a third time.

**Every structural invariant this spine names was re-proved on 2026-09-11, and two were
proved more strongly than the spine asks.**

- **Zero silent egress** was verified with `strace -f -e trace=network` wrapping the full
  `warden scan` process tree — CLI plus every forked engine subprocess — over the real
  corpus, asserting zero internet-family syscalls anywhere in the trace. That is an
  *outside-the-process* observation; the spine only requires an in-process socket guard.
  Where the stronger check exists, it should stay the one that gates.
- **`verdict.py`'s sole ownership** of the seven-rung lattice and its projection onto
  `{0,1,2,130}` holds, enforced by `tests/meta/test_verdict_sole_ownership.py`. The
  `--doctor` path was live-invoked and exited **2**, never 1 — operability, not policy,
  exactly as drawn.

**No module boundary moved.** The only surface change is a 2-path
`surface-drift-exclude:` block for `extract/__init__.py` and `extract/lockfiles.py`,
both also governed by `pyforge-marshal/spec-pyforge-core`; coverage is unchanged and the
extract layer's no-execution rule is untouched.

**No AD added, changed or removed.** `updated:` bumped to record that the cascade ran.


## Fold provenance (2026-09-17)

One-chain warden fold reminted spec-pyforge-warden WARDEN-CAP-1..22. No AD added or changed. Currency stamp only.

## Currency reconciliation — 2026-09-20

*Chain-currency sweep: `spec-pyforge-warden`'s `.memlog.md` moved 2026-09-20 (py-rattler test-oracle floor 0.26.0 → 0.25.0 for the pyforge-foundry-full union solve; surface reconcile) while this document sat at 2026-09-17. `prd→arch` cascade — no AD added, changed or removed. `updated:` bumped to record that the check ran.*

## Currency reconciliation — 2026-09-20 (fleet consistency pass)

*Operator ruling 2026-09-20: every station's PRD, spine and epics are re-stamped in the same pass,
grace period or not, so the whole chain reads current for the foundry cutover. Trigger: the
station Spec's `.memlog.md` gained a 2026-09-20 event — the fleet consistency pass reconciled every
tracked story spec's frontmatter against the sprint ledger, matched each "Ledger status" line,
reconstructed missing Auto Run Results from `main`'s landing commits, fixed invalid frontmatter,
and let `sprint-ledger-sync` roll the epic keys up (`spec→prd→arch` cascade). Bookkeeping only:
no requirement, decision, story or AD changes in this spine. `updated:` bumped to record that the
check ran.*

## Currency reconciliation — 2026-09-27

*Trigger: the PRD's re-stamp for WARDEN-CAP-23 (`prd→arch`).* WARDEN-CAP-23 changes one constant in `tea_advisory` — the base ref
the advisory hands TEA, now `refs/remotes/origin/main` — and a test pinning it. No AD is added, changed or removed:
suite:AD-4 (an advisory contributes a note, never a verdict) and suite:AD-10 (fail-closed when the roster lacks `tea`)
hold as written. Housekeeping in the same pass: this spine's frontmatter carried two `updated:` keys; the first was
dead under YAML last-wins and is removed, its history kept in the surviving key's comment.

## Currency reconciliation — 2026-09-28

*Trigger: the PRD's re-stamp for FR-41..FR-43 / WARDEN-CAP-24..26 (`prd→arch`) — the actuator finishes the fix (Epic 14),
opengrep joins as an optional SAST plugin (Epic 15), and Warden scans the enterprise fleet (Epic 16).* Checked against
every decision above. Most land as written; two boundary decisions are recorded here because the CAPs need them.

**Lands as written:**

- **The false-green triad, the seven-rung lattice and the frozen exit enum.** Nothing new feeds a rung: the actuator
  still runs post-verdict and writes only the `actuation` slot, and the SAST notes ride the `advisory` slot (suite:AD-4,
  the TEA lens's shape). Both slots are already open in `report-schema.json`, so the `ComplianceReport` stays at 1.1.0.
- **`engines.py` is the only module that spawns subprocesses, always via `_engine_env()`** (§ Boundary contracts).
  The two new subprocesses — pixi for the actuator's re-solve and opengrep for SAST — go through that helper too:
  system-temp output, `NO_COLOR=1`, `stdin=DEVNULL`, argv lists, never `shell=True`, never manifest data as a flag.
  Both join the engines' tested-version-range rule.
- **Temp files via `mkstemp`/`mkdtemp`.** The actuator's edit-and-re-solve copy is a `mkdtemp` (`0700`) directory;
  the scanned tree is never written, and the copy is removed on success and on failure.
- **The actuator is the only forge egress in `pyforge.warden`.** The manifest edit and the re-solved lock reach the
  forge through the Git Data endpoints `open_pull_request` already uses (blobs and a tree instead of today's empty
  tree), with `draft: true`.
- **The extractor stays a no-execution zone.** Non-Python lockfiles (Story 16.4) are handed to osv-scanner's own
  parsers, the way PyPI inputs already are (WARDEN-CAP-2); `extract/` gains no parser that executes anything.

**Decision 1 — pixi runs at runtime only inside the actuator's real path.** The spec's Runtime-shape constraint said
the tool never invokes pixi at runtime. WARDEN-CAP-24's "the lowest OSV-fixed release the estate's solver accepts" needs the
solver, so the constraint is narrowed, not dropped: pixi runs only on `--open-fix-prs` (never on
`--fix-prs-dry-run`, which keeps its no-socket promise and reports the solver as not-run), only in the throwaway copy,
and only as an `_engine_env()` subprocess under a tested version range.

**Decision 2 — the fleet lives in `django-warden`, not in `pyforge.warden`.** WARDEN-CAP-26's inventory, clones, per-repo
scans and proposal queue live in `django_warden_fabric` on the `ComplianceJob` pattern (keys-not-blobs Celery tasks,
Django models with a covering Liquibase changeset, canopy:AD-10's one ASGI process plus workers). Each repo's scan is
the existing `warden scan` call, so the verdict per repo is unchanged and there is no fleet verdict. The inventory
listing and the clones are explicit, operator-started egress in the worker, outside `warden scan`'s own process, whose
socket guard still holds. An approved proposal opens through the actuator (Decision 1's path). The inventory is
published as a JSON export that Atlas reads as data (`spec-pyforge-atlas:ATLAS-CAP-61`) — Warden never imports
`pyforge.atlas` and Atlas never imports `pyforge.warden` for it.

**Content changed:** this section, the `canopy:FR-44` qualification on the Epic 9 line in § New architectural surfaces
since the v1 close, and `updated:`. No prior decision reversed.

## Currency reconciliation — 2026-10-03 (Phase 4+5)

*`prd→arch` cascade for the 2026-10-03 Phase 4+5 rulings (Epic 17 / Story 17.1, a `fix`).* Checked
against every AD: each fix lands inside the module that already owns the behaviour, behind the ports and boundaries
the spine already draws; no port, adapter or package boundary moves, and `src/platform/` still imports no
`pyforge.*`.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-07

*Trigger: the PRD's re-stamp for the Spec memlog's 2026-10-03..07 entries (`prd→arch`): Story 17.1 landed, and
Stories 14.1 and 14.2 realize most of FR-41 (WARDEN-CAP-24).* Checked against every decision above. They land as written:

- **Decision 1 (2026-09-28): pixi runs at runtime only inside the actuator's real path.** Story 14.1's solver
  (`fix_solver.py`) and Story 14.2's re-solve (`manifest_fixup.py`) both call `engines.run_pixi_lock`. It runs a fixed
  argv, `pixi lock`, through `_engine_env()` after the Story 6.6 `--version` pre-flight against `PIXI_VERSION_RANGE`.
  The working directory is always the throwaway copy. Under `--fix-prs-dry-run` the actuator returns before either
  runs. Any network pixi needs happens in pixi's own process, a named engine subprocess (NFR-S2).
- **`engines.py` is the only module that spawns subprocesses.** Neither new module imports `subprocess`.
- **Temp files via `mkdtemp` (`0700`).** Both copies are `mkdtemp` directories, removed in a `finally` block. The
  actuator also compares a digest of the scanned tree before and after the edit and fails the outcome if it moved.
- **The extractor stays a no-execution zone.** `manifest_edit.py` sits outside `extract/`, but the same AST denylist
  now covers it (`tests/meta/test_extract_no_execution.py`). The rule gains a module and loses nothing.
- **The actuator is the only forge egress, and it stays post-verdict.** Story 14.2 adds no forge call. The edit plan
  rides in the open `actuation` slot, so the `ComplianceReport` stays at 1.1.0.
- **Story 17.1** fixes `eligibility.py`, `eligibility_sbom.py` and `sources.py` inside their own modules. Its
  merge-by-group-key change was reverted, so identity grouping is still Story 7.2's `PackageIdentity`.

**As-built module additions (recorded, accepted).** `fix_solver.py` (14.1) and `manifest_fixup.py` (14.2) join
`actuator.py` in § Module structure. Story 14.2's surface named only `manifest_edit.py`.

**Sequencing note.** The estate allowlist and the draft-PR commit are Story 14.3 (`backlog`). Until then, the edit and
the re-solve run for whatever repo `GITHUB_REPOSITORY` names, whenever both flags are on (dev and staging) and
`--open-fix-prs` is set. Both flags are off in production.

**One older divergence, recorded and not repaired.** `tea_advisory.py` (Story 11.2, 2026-09-07) calls
`subprocess.run` directly in `_default_runner`, not through `_engine_env()`. That breaks the rule restated above, and
neither § Currency reconciliation — 2026-09-07 nor — 2026-09-28 recorded it. The call uses an argv list and no shell,
and it writes into its own scratch directory. It is not part of this fold.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-10

*Trigger: the PRD's re-stamp above (`prd→arch`). Stories 15.1 and 16.1 move from `blocked` to `backlog`.*

Checked against the spine's decisions. The change is two ledger keys and two story specs, and no module, engine seam,
socket or service boundary moves. When they are built, both stories land on the decisions as written:
- 15.1 on suite:AD-4 (an advisory never gates) and the subprocess rule (`_engine_env()`);
- 16.1 on the 2026-09-28 Decision 2 (the fleet lives in `django-warden` on the `ComplianceJob` pattern).

One fact is recorded for 16.1. Story 16.2 already shipped the `FleetRepo` model and its migration, so 16.1 adds the GHE
listing, the inventory task and the export. It adds a migration only if it changes the model.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-11

*Trigger: the PRD's re-stamp above (`prd→arch`). Story 16.1 is re-scoped and Story 16.5 is minted.*

Checked against the spine's decisions. Both stories land on the 2026-09-28 Decision 2 as written. The fleet lives in
`django-warden`, and the inventory listing is "explicit, operator-started egress in the worker, outside `warden scan`'s
own process, whose socket guard still holds". Three facts are recorded:
- **What the egress reads.** It now reads github.com: REST `GET /orgs/{org}/repos` (16.1), and GraphQL `query`
  documents for the project items (16.5).
- **Where the token comes from.** The worker takes it at run time from the operator's `gh` login
  (`gh auth token --hostname github.com`). That is a second subprocess in `django_warden_fabric/fleet.py`, beside Story
  16.2's `git clone`. The sole-spawn-site rule (`engines.py`, Story 11.3's meta test) covers the `pyforge.warden`
  package and does not reach `django-warden`.
- **Read-only is enforced in the client**: `GET` only, `query` only. The credential's own scopes are not read-only.

No port, adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-25 (Story 19.1)

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-10-25 (Story 19.1).* Six of the PRD's FR arrows
now name the capabilities that realize them (FR-11 and FR-12 read WARDEN-CAP-11, WARDEN-CAP-4; FR-34 and FR-36 WARDEN-CAP-4, WARDEN-CAP-11;
FR33 WARDEN-CAP-5; FR35 WARDEN-CAP-5, WARDEN-CAP-11). No
requirement's text moved, so no AD binding changes. **Content changed:** this section. `updated:` bumped. No AD added,
amended or removed.

## Currency reconciliation — 2026-10-26 (Story 20.1)

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 20.1).* The Spec's capability intents and successes are the pre-fold text again; no requirement or decision moves. **Content changed:** this section. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-26 (Story 20.2)

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 20.2).* The PRD's 23 lettered NFR
lines now cite the capabilities they bound, and by the operator's ruling of 2026-10-26 (option A: re-spell in place)
eight requirement ids are spelled to the CHAIN-STANDARD § 6 grammar: `NFR-R3a` → `NFR-R3.1`, `NFR-R3b` → `NFR-R3.2`,
`NFR-P-warm` / `NFR-P-cold` / `NFR-P-concurrency` → `NFR-P2` / `NFR-P3` / `NFR-P4`, `FR33` / `FR35` → `FR-33` / `FR-35`
(`FR30` was never a second definition: the PRD's traceability note now names `FR-30` after its title). This spine's
live text (§ Project Context Analysis through § Architecture Validation Results) cites the new spellings; its dated
record sections above keep the spellings they were written with. No requirement's text moved, so no AD binding
changes. **Content changed:** eleven citation lines and this section. `updated:` bumped. No AD added, amended or
removed.

## Currency reconciliation — 2026-11-01

*Trigger: the PRD's 2026-11-01 re-stamp (`prd→arch`) for the Spec's re-derive of WARDEN-CAP-23..WARDEN-CAP-26 after the EGM fleet
audit (marshal Story 113.7; `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/egm-audit-2026-11-01.md`: 30 findings, 28 accepted, 2 rejected, 0 deferred).*
Checked against every decision above. The eight fix stories (13.2, 14.4, 15.2, 16.6–16.10, all `done`) land as
written:

- **The false-green triad, the seven-rung lattice and the frozen exit enum.** Nothing new feeds a rung. Story 13.2's
  TEA skip record rides the open `advisory` array (suite:AD-4), and Story 16.8's ecosystem label rides the open
  `actuation` object, so the `ComplianceReport` stays 1.1.0. Story 16.9's npm, Go and Cargo components draw
  `license:unknown` and `currency:unknown`, which the two-mode policy routes to `warn` ungated and `indeterminate`
  gated, never toward `clean`.
- **Decision 1 (2026-09-28): pixi runs at runtime only inside the actuator's real path.** Story 14.4 bounds it. The
  default solver probes each candidate through `manifest_edit.edit_requirement_to_floor`, in a copy without `.pixi/` or
  `.git` (`manifest_fixup.copy_scan_target`). It tries at most 5 candidates within 1800 s per finding and bounds each
  `pixi lock` by the smaller of 600 s and the budget left, pinned to the copy with `--manifest-path`.
  `PIXI_VERSION_RANGE` is `>=0.80.0,<0.82`, its floor held to `pixi.toml`'s `requires-pixi` by a meta test.
- **`engines.py` is the only module that spawns subprocesses.** No fix story adds a spawn site. Story 15.2 pins by test
  the `--disable-version-check` flag and the `SEMGREP_SEND_METRICS=off` / `OPENGREP_ENABLE_VERSION_CHECK=0`
  environment that `engines.py` already passes to opengrep, and moves the planted marker rule out of the shipped rules.
- **Decision 2 (2026-09-28): the fleet lives in `django-warden`.** Stories 16.6–16.10 stay inside it:
  - 16.6: the approve re-clones and re-solves on the fresh clone, then opens through the actuator with a per-call
    `authorized_fleet_repo` that never widens `fix-pr-estate-repos`; an approve with no manifest edit records
    `failed` with no forge write.
  - 16.7: task limits (soft 240 s, hard 300 s), a 120 s timeout on every `git` call of a clone, failed and skipped
    repo counts on `FleetRun` (migration `0004`, Liquibase changeset `python-agent-platform:24`), and an approve-time
    expiry and re-scan.
  - 16.8: per-ecosystem offline databases from `scripts/platform-provision-osv-offline-db.sh`, read through
    `WARDEN_OSV_DB_CACHE_DIRECTORY`; a finding outside PyPI and conda queues no proposal.
  - 16.10: one read-only `GET` per repo for `head_sha`, and no partial export.
- **One live line re-worded, no decision moved.** § Multi-axis reconciliation's fix-PR actuator bullet said
  `actuator.py` is the only module permitted forge-API egress. Since Stories 16.1 and 16.5, `pyforge.warden` also
  ships the fleet's read-only clients (`fleet_github_rest.py`, `fleet_github_graphql.py`), called only from the
  worker. The bullet now carries the Spec's by-process scope (EGM audit WAR-M-C3), which Decision 2 already decided,
  and the module tree's `actuator.py` comment follows.
- **Corrected in place.** § Technical Constraints & Dependencies read pixi ≥ 0.72.2. It now reads 0.80.0, the
  workspace's `requires-pixi`, and names Decision 1's narrowing.

**As-built module addition (recorded, accepted).** `manifest_locations.py` (Story 16.6) is the one builder of
`manifest_locations`, shared by `warden scan` and the fleet approve.

No port, adapter or package boundary moves.

**Content changed:** this section, the § Technical Constraints & Dependencies pixi line, the fix-PR actuator bullet
and its module-tree comment, and `updated:`. No AD added, amended or removed.

## Currency reconciliation — 2026-11-05

*Chain-currency cascade (PRD -> arch), EGM audit, marshal Story 113.18.*

The audit record `_bmad-output/program-pyforge/tickets/initiative-pyforge-warden/research/egm-audit-2026-11-05.md` and the Spec memlog moved on 2026-11-05. No AD moves.

## Currency reconciliation — 2026-11-10

*Trigger: the PRD's re-stamp of the same pass (prd→arch), for the cutover readiness change (warden Epics 25–27; the
station Dream's entry of 2026-11-10 and the operator's rulings of that day). Written by Story 25.2, the change's
closer.*

- **§ Project Structure's tree is re-drawn as built.** It names every module under `src/pyforge/warden/`, the bundled
  data and the package scripts. The v1 tree planned `determinism.py`, `errors.py`, `extract/_jinja.py`,
  `extract/requirements.py` and `tests/conformance/`; none exists. It lacked `interfaces.py`, `license.py`,
  `currency.py`, `feeds.py`, `actuator.py` and `extract/_identity.py`, and every module added since v1: `sources.py`,
  `eligibility.py` and `eligibility_sbom.py` (Epic 7), `hooks.py` and `scanner_plugins.py` (Epic 9),
  `tea_advisory.py` (Epic 11), `fix_solver.py`, `manifest_edit.py` and `manifest_fixup.py` (Epic 14), `sast.py`
  (Epic 15), and `native_lockfiles.py`, `fleet_github_rest.py`, `fleet_github_graphql.py` and
  `manifest_locations.py` (Epic 16). § Implementation Patterns' module list keeps its v1 text; where it and the tree
  differ, the tree is authoritative, as that list already says.
- **The two Python floor lines** (§ Technical Constraints & Dependencies, § Selected Starter) read ≥ 3.14, the
  package's `requires-python` (decision D6 of the cutover readiness plan; the source uses PEP 758's unparenthesised
  `except A, B:`).
- **The 2026-08-26 `determinism.py` bullet is corrected.** It said the `--deterministic` volatile-field pinning lived
  in `report.py` and `cli.py`. No pinning was built: `report.py` renders a canonical report that is byte-identical by
  default, `cli.py` parses `--deterministic` and nothing reads it, and the SBOM's `serialNumber` and
  `metadata.timestamp` stay volatile. The operator ruled on 2026-11-10 that the flag stays reserved (row
  DW-warden-cutover-2026-11-10-2), and the Spec's *Determinism discipline* Constraint says the same. § Smaller
  resolutions' *Determinism* bullet and § Determinism discipline above record the v1 plan, not what shipped.
- **No AD moves.** The change adds no module, port, adapter or package boundary. The contract and proof-map tests
  (`tests/meta/test_public_contract.py`, `tests/meta/test_contract_surface.py`,
  `tests/meta/test_capability_proof_map.py`) and the `live_tree` split (`tests/meta/test_live_tree_marker.py`) are
  tests. WARDEN-CAP-26's split into its kernel half and WARDEN-CAP-29, the portal half, is the 2026-09-28 Decision 2 as written: the
  fleet lives in `django-warden`. The spine still has no numbered AD-n (row DW-warden-cutover-2026-11-10-7).

**Content changed:** this section, § Project Structure's tree, the two Python floor lines, the 2026-08-26
`determinism.py` bullet and `updated:`. No AD added, amended or removed.

## Currency reconciliation — 2026-11-26 (the tag rule reaches station source)

*Chain-currency cascade (PRD -> arch).* 2026-11-26: the station Spec's memlog gained a surface-reconcile entry for Epic 31 / Story 31.1 (the citation detector reads station source; a tag of another spine is written qualified), under the chain standard of `spec-one-chain-per-station` (its capability 9, realized with no text change). No capability, requirement or decision of this station moves. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-11-29 (warden discovers the PyPI manifests)

*Chain-currency cascade (PRD -> arch).* 2026-11-29: the PRD's re-stamp of the same pass, for Epic 36 / Story 36.1. The new module `pypi_manifests.py` hands `requirements.txt` and the PyPI lockfiles to osv-scanner's own parser outside `extract/`, the shape the line "The extractor stays a no-execution zone" already gives non-Python lockfiles, through the one subprocess seam; its empty offline-database directory follows the `mkdtemp` rule. No AD added, amended or removed. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-12-18 (warden's requirement lines in EARS form)

*Chain-currency cascade (PRD -> arch).* 2026-12-18: the PRD's re-stamp of the same pass, for warden Story 39.1. The PRD
changes no FR text, and this spine cites no requirement line's wording (it names no `WARDEN-REQ` id), so no module, seam
or decision here moves. No AD added, amended or removed. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-12-18 (the PRD-derived lines and the capability lines, rulings (dl) and (dm))

*Chain-currency cascade (PRD -> arch), the second pass of warden Story 39.1.* The PRD's second section of 2026-12-18
changes no FR text. This spine cites capabilities by id (`WARDEN-CAP-n`), never by their wording; their former text now
sits in the initiative's `capabilities-pyforge-warden/capabilities-pyforge-warden.md`, and each id names the same
capability. No module, seam or decision moves. No AD added, amended or removed. **Content changed:** this section.

## Currency reconciliation — 2026-12-24 (the TEA advisory runs the skill)

*Chain-currency cascade (PRD -> arch).* 2026-12-24: the PRD registered FR-51 for `WARDEN-REQ-51`, by the operator's
ruling of that date, "Run it through the skill". The optional scanner keeps its place and its fail-open contract in this
spine; what it runs, when the operator has enabled it and named a runner, is the skill `bmad-tea-test-review` in place
of the command that left the estate's lock. How the runner is named is Story 40.1's to state. No module, seam or
decision moves. No AD added, amended or removed. **Content changed:** this section.
