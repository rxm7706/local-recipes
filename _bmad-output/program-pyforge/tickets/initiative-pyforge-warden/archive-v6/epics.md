---
stepsCompleted:
  - step-01-validate-prerequisites
  - step-02-design-epics
  - step-03-create-stories
inputDocuments:
  - docs/specs/pyforge-warden.md
  - planning-artifacts/prd.md
  - planning-artifacts/architecture.md
  - planning-artifacts/implementation-readiness-report-2026-07-12.md
  - planning-artifacts/adversarial-review-pyforge-warden-spec-2026-07-15.md
replan:
  date: 2026-07-15
  story: "0.1"
  note: "Story-0.1 replan executed: Epic 6 (multi-axis expansion) added from the spec's v1 tier; the spec (docs/specs/pyforge-warden.md) is upstream and wins conflicts."
  rebaseline: "2026-07-16 (D12 + reviewer gates): v1 absorbs the axis gates (flag-activated), EPSS, baseline & grandfathering, fix-PR actuator — Epic 6 = stories 6.1-6.10 (FR32-FR40); story 2.6 split from 2.1; 31 stories total."
updated: '2026-12-07'   # AMENDED 2026-12-07 (warden's converted history passes v7's rules; operator rulings (am), (an), (au) and (bf) of 2026-12-07): Epic 39 / Stories 39.1 and 39.2 minted blocked, with no story spec (chores realizing spec-pyforge-steward:CAP-200; no capability of spec-pyforge-warden is minted or amended); keys 39-1 and 39-2 (blocked), epic-39 (backlog) and epic-39-retrospective (optional) through a feed copied from this branch's own ledger and sprint-ledger-sync, never the shared Tier-3 feed. Prior 2026-11-30: AMENDED 2026-11-30 (Story 38.1 done): Story 38.1 and Epic 38 done after the independent audit's PASS; its eight gate findings are doctor and steward deferred-work rows; no capability text moves. Prior 2026-11-30: AMENDED 2026-11-30 (a Cursor pilot burns down four small warden rows under the new gates): Epic 38 / Story 38.1 (fix) minted ready-for-dev; no capability text moves. Prior 2026-11-29: AMENDED 2026-11-29 (the deferral burn-down): Epic 37 / Stories 37.1 (chore) and 37.2 (fix) minted in-progress; no capability text moves. Prior 2026-11-29: AMENDED 2026-11-29 (warden discovers the PyPI manifests): Epic 36 / Story 36.1 minted. Prior 2026-11-26: AMENDED 2026-11-26 (the tag rule reaches station source): Epic 31 / Story 31.1 minted. Prior 2026-11-12: RE-STAMPED 2026-11-12 (the cutover readiness close, warden Story 25.2): arch->epics cascade; the Portability line reads C1 Python 3.14 (decision D6) and pixi 0.80.0, S9 claims an age only for the LTS registry, Epic 9's opening line qualifies spec-pyforge-unifying-strategy:CAP-18, and Story 21.1 gains its Status line (done in the ledger). No story minted, renumbered or re-statused. See § Currency reconciliation — 2026-11-10 (Story 25.2). Prior '2026-11-10'   # AMENDED 2026-11-10 (the cutover readiness mint; the station Dream's entry and the operator's rulings of that date): Epics 25-27 / Stories 25.1-25.4, 26.1-26.3 and 27.1 minted (25.1, 25.4, 26.1, 26.3 and 27.1 backlog; 25.2, 25.3 and 26.2 blocked: their Deps name stories of a later epic, forward dependency 2026-11-10, unblocked only with operator confirmation) under spec-pyforge-warden CAP-27..CAP-29 (CAP-27 and CAP-29 minted shipped, CAP-28 ready; CAP-5..CAP-7 and CAP-9..CAP-26 amended) and spec-pyforge-steward:CAP-175 (Epic 27, a relay); Deps lines name warden keys only, the cross-station deps sit in each story spec's notes; keys epic-25..epic-27 and the eight story keys (five backlog, three blocked) with epic-25..27-retrospective (optional) through the Tier-3 feed and sprint-ledger-sync; no other epic or story moved. Prior '2026-11-05'   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (arch -> epics); no CAP, FR or AD is minted. Prior '2026-11-01'   # AMENDED 2026-11-01 (EGM fleet audit, marshal Story 113.7): Stories 13.2, 14.4, 15.2 and 16.6-16.10 minted (fixes, no CAP, no flag; in-PR: 13.2, 14.4, 15.2, 16.6, 16.7, 16.8, 16.9, 16.10; backlog: none) under spec-pyforge-warden CAP-23..CAP-26, each at the end of its done epic, which reopens; append-only notes on Stories 13.1, 14.1, 14.2, 14.3, 15.1, 16.1, 16.2, 16.3, 16.4 and 16.5 (Surface lines name the code that landed, in full paths; Spec: lines link the story specs; EGM audit WAR-D-C3, WAR-D-R2, WAR-D-R5); keys through the Tier-3 feed and sprint-ledger-sync; no other epic or story moved. RE-STAMPED 2026-11-01 (EGM fleet audit, marshal Story 113.7): arch->epics after the spine's 2026-11-01 re-stamp; Epics 13-16 validated against it (the eight fix stories land on the 2026-09-28 Decisions 1 and 2, now all done: 76/76 stories and 23/23 epics in the ledger); the Epic 16 heading's text follows CAP-26's re-derived title (number and key kept; EGM audit cluster WAR-CL-3). See § Currency reconciliation — 2026-11-01. Prior '2026-10-27'   # AMENDED 2026-10-27 (absorbed Spec folders to the archive home): Epic 24 / Story 24.1 minted in-progress under spec-one-chain-per-station:CAP-11 (chore; no CAP, no FR, no flag): the station's 3 absorbed Spec folders move to archive/<original path>; keys 24-1, epic-24 (in-progress) and epic-24-retrospective (optional) through the Tier-3 feed and sprint-ledger-sync. Prior '2026-10-26'   # AMENDED 2026-10-26 (one archive home): Epic 23 / Story 23.1 minted done under spec-one-chain-per-station:CAP-11 (chore; no CAP, no FR, no flag): the station's 4 archived satellite Dreams left docs/dreams/ for archive/docs/dreams/, their bodies verbatim in the station Dream; keys 23-1, epic-23 (done) and epic-23-retrospective (optional) through the Tier-3 feed and sprint-ledger-sync. Prior '2026-10-26'   # AMENDED 2026-10-26 (Story 20.2 built): Story 20.2 and Epic 20 promoted to done in the story's PR (Status lines, story spec and ledger keys through the Tier-3 feed and sprint-ledger-sync); by the operator's ruling of 2026-10-26 (option A) the live story text spells NFR-R3.1/NFR-R3.2, NFR-P2/P3/P4, FR-30, FR-33 and FR-35 (the Epic 19 record keeps the spellings it describes); prd->epics cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 20.2); no other epic or story moved. Prior '2026-10-26'   # AMENDED 2026-10-26 (every requirement derives from a capability): Epic 20 / Story 20.1 (in-progress), Story 20.2 (backlog) minted under spec-one-chain-per-station CAP-5 as amended and CAP-3 (no CAP, no flag); keys 20-1, 20-2, epic-20 (in-progress) and epic-20-retrospective (optional) added; no other epic or story moved. Prior '2026-10-25'   # AMENDED 2026-10-25 (latest): Story 19.1 and Epic 19 promoted to done in the five-station FR-arrow chain PR after its independent review (Status lines, story spec and ledger keys through the Tier-3 feed and sprint-ledger-sync); no other epic or story moved. Earlier 2026-10-25: RE-STAMPED 2026-10-25 (the PRD's FR arrows were mapped by subsection, not traced): Epic 19 / Story 19.1 added (a chore under spec-one-chain-per-station CAP-5 and CAP-3, no CAP, no flag; operator ruling "Do rows 1-5 in one PR"): six warden PRD FR arrows (four, then FR-34 and FR-36 on the independent review) are written to the Spec capabilities that realize them; keys 19-1 (backlog), epic-19 (backlog) and epic-19-retrospective (optional) added; arch->epics cascade for the spine's re-stamp of the same date; no other epic or story moved. Prior '2026-10-11'   # AMENDED 2026-10-11 (leak guard terms): Epic 18 / Story 18.1 minted (fix under CAP-26, no CAP, no flag, Deps S-16.5; ledger backlog): the leak guard forbids the listed terms everywhere and the organisation's name only in warden's own files, by the operator's ruling "Drop org from terms (Recommended)"; § Currency reconciliation — 2026-10-11 extended. Prior: AMENDED 2026-10-11 (operator rulings): Story 16.1 re-scoped to an operator-designated github.com organisation read through the operator's gh login (key kept, title changed, steward 75.1 no longer a dep; the target is never named in a tracked file) and Story 16.5 minted (the items of the operator-designated GitHub Projects, CAP-26 / FR-43, Deps S-16.1); arch->epics validation after the spine's 2026-10-11 re-stamp; § Currency reconciliation — 2026-10-11 appended. Prior: RE-STAMPED 2026-10-10: arch->epics cascade after the spine's 2026-10-10 re-stamp (Stories 15.1 and 16.1's gates cleared, their keys flipped blocked -> backlog by operator ruling); no epic or story added or changed; § Currency reconciliation — 2026-10-10 appended. Prior: AMENDED 2026-10-07 (subprocess seam): Story 11.3 minted (fix, no CAP, no flag), reopening Epic 11: the TEA advisory spawns through engines.py. Prior: RE-STAMPED 2026-10-07: chain-currency cascade (arch->epics edge) after the spine's 2026-10-07 re-stamp (Story 17.1 landing, Stories 14.1-14.2); validation note appended (§ Currency reconciliation — 2026-10-07); no epic or story restructured, no status changed. Prior: AMENDED 2026-10-03 (Phase 4+5 landing): Story 17.1's seven follow-up-review rows withdrawn by operator ruling (they run as review batches); it closes 4 rows. Prior: RE-STAMPED 2026-10-03 (Phase 4+5): Epic 17 / Story 17.1 minted (fix, no CAP): warden's 11 open medium and low deferrals, operator rulings of 2026-10-03. Prior: RE-STAMPED 2026-09-28: Epics 14-16 / Stories 14.1-14.3, 15.1, 16.1-16.4 minted (spec-pyforge-warden CAP-24..26, FR-41..FR-43); § Currency reconciliation — 2026-09-28 appended; Epic 9's canopy FR citations qualified. Prior 2026-09-27 (night): Epic 13 / Story 13.1 minted (spec-pyforge-warden CAP-23). Prior 2026-09-20   # RE-STAMPED 2026-09-20: fleet consistency pass (story-spec status ↔ ledger, reconstructed run results, epic roll-ups); § Currency reconciliation — 2026-09-20 (fleet consistency pass) appended. Prior 2026-09-20   # chain-currency cascade 2026-09-20 (py-rattler test-oracle floor 0.26.0 → 0.25.0 for the pyforge-foundry-full union solve; surface reconcile); no requirement/AD/story delta. Prior 2026-09-17   # 2026-09-14 chain-currency sweep cascade (arch->epics edge); validation note appended, no epic or story restructured · AMENDED 2026-10-26 (one-chain shape): Epic 21 / Story 21.1 minted and done in the same PR (chore under spec-one-chain-per-station CAP-11: the archived compliance-gates Spec folder moves to the archive home); no requirement, decision or AD moved
currency_review: "Reviewed 2026-09-14 (chain-currency sweep cascade, arch->epics edge, fired by the spine's 2026-09-14 re-stamp) — validation note appended at end of file (§ Currency validation — 2026-09-14): ledger re-measured with the real parser at 49/49 stories done across 12/12 epics, which supersedes the Spec's own dated 43-key/11-epic snapshot; the PRD's newly recorded `review_required` gap is deliberately NOT minted as a story here because it is a schema/behaviour change owing a Dream/Spec; the station's coherence checkpoint stays red on three operator-owned open questions. No epic or story restructured. Prior: Reviewed 2026-09-09 (Epic 12 added: spec-golden-path-conda-blind-spot CAP-1..5 decomposed after the operator answered its five open questions in the fleet readiness decision batch, plus Story 12.1 minted FIRST as the missing regression guard on the deploy verifier's clean-only refusal; gate verdict invariant unchanged — Warden stays the sole verdict). Reviewed 2026-09-06 (Epic 11 added: spec-bmad-suite-lifecycle warden relays — two advisory lenses, Stories 11.1–11.2; gate verdict invariant unchanged). Reviewed 2026-08-26 — validated against the architecture's 2026-08-26 reconciliation (post-v1 surfaces + as-built divergences). Epics 1-10 / 41 stories confirmed 1:1 with sprint-status-ledger.yaml, all done; Canopy/operating-model obligation sections re-verified as landed. Validation note appended; no story headings or statuses changed."
# The single canonical story source for this station: every `### Story` heading
# here maps 1:1 to a sprint-status-ledger.yaml story key. Exactly one per station (marshal:AD-72).
epics_role: canonical
---

# pyforge-warden - Epic Breakdown
## Fold provenance (2026-09-17)

Station Spec spec-pyforge-warden reminted absorbed capabilities as CAP-1..22. Historical stories keep their sequential epic numbers (already 1..12 with no gaps). This heading is the INV-A citation window: `spec-pyforge-warden` CAP-1..22.

No blocked ledger keys flipped.


## Overview

Complete epic and story breakdown for **pyforge-warden** — a non-interactive CI/CD security-gate CLI that unifies dependency-hygiene (deptry) + known-vulnerability scanning (osv-scanner) into one schema-validated report behind one exit code, for Python projects sourced from PyPI **or** conda-forge. Decomposed from the completed PRD (**FR1–FR40 + 23 NFRs + the C0 invariant** — re-based 2026-07-15/16 per D12; was FR1–FR31 + 22) and the completed architecture (§ Core Architectural Decisions / § Project Structure / § Implementation Patterns). **No UX** (non-interactive CLI). Epics are **vertical slices that ship end-to-end value** — the technical layers E1–E4 map *across* the slices (per the readiness report's Epic-Quality flags).

## Requirements Inventory

### Functional Requirements

**A. Manifest Discovery, Ingestion & Extraction**
- FR1: discover + classify candidate manifests under a path; deterministic selection/precedence; report the resolved scan set.
- FR2: classify each dependency *source section* (pixi `[dependencies]` vs `[pypi-dependencies]`; env.yml conda vs `- pip:`) → correct extractor.
- FR3: extract deps from conda/pixi **source** manifests without a resolved environment.
- FR4: delegate to engines' native parsers for PyPI inputs (no bespoke parsing).
- FR5: best-effort templating/selector eval; degrade to name-only+marked, never fail.
- FR6: per manifest, distinguish "no deps present" vs "deps present but unresolved."
- FR7: keep per-ecosystem attribution; no silent cross-ecosystem merge.

**B. Dependency-Hygiene (Axis 1)** — FR8 hygiene findings (unused/missing/transitive/misplaced), PyPI+conda · FR9 honor `[tool.deptry]` ignores.

**C. Vulnerability (Axis 2 — Security)** — FR10 vuln findings (advisory/affected-fixed/severity), actionable · FR11 offline/air-gapped DB, offline-by-default, records source+timestamp · FR12 detect **stale DB** → degrade verdict · FR13 unresolved version → **vulnerability-indeterminate** + name-level CVE tier (mapped-but-unversioned → "carries known critical CVEs"); guardrail: coverage improves only by resolving or name-level flagging, never by assuming a version.

**D. Honest Coverage & Reporting** — FR14 schema-validated report (status/severity/schema_version/coverage/error_kind) · FR15 **per-axis coverage** (one dimension per registered axis; v1: hygiene, vulnerability, license, currency — widened 2026-07-15) · FR16 partial coverage → qualified verdict, never bare "clean" · FR17 human + machine report, every blocking finding actionable.

**E. Policy Gate & Verdict** — FR18 gate on content+severity (vuln axis default critical **+ any CISA-KEV-listed advisory (FR36)**; **hygiene axis separate — DEP001 blocks by default (mapping-confidence-gated), DEP002/3/4 warn**) · FR19 minimum coverage-floor gate (default OFF) · FR20 verdict-composition (lattice `error > policy-violation > indeterminate > warn > bypassed > clean > not-applicable` + separate exit; indeterminate → non-zero) · FR21 detect engine presence/version + typed error_kinds routed to owner, never silent PASS · FR22 no-meaningful-scan → non-passing, never clean · FR23 warn-only mode.

**F. Waivers & Bypass** — FR24 auditable expiring waiver (reason/authorizer/expiry), read-not-written · FR25 re-block on expiry + flag for review · FR26 validate waiver schema, reject malformed/malicious.

**G. SBOM & Machine Contract** — FR27 CycloneDX 1.6 SBOM (source-registry purls, self-declared partiality) · FR28 stable exit-code contract.

**H. CLI Operation & Configuration** — FR29 one non-interactive command → one exit code · FR-30 dual `[tool.pyforge-warden]` config (pyproject+pixi, per-key precedence, owns hygiene→status + CVSS-threshold tables) · FR31 `--version`/`--help` stable contract.

**I. License Axis (Axis 3 — added 2026-07-15; gate → v1 per D12)** — FR32 SPDX license enrichment (`license-expression`; conda `about:` pre-build + PyPI `importlib.metadata`; no source scan; unconfigured → `warn`) · FR-33 *(v1, flag-activated)* `--allow/--deny-licenses` gate: denied → policy-violation, unknown → indeterminate.

**J. Currency Axis (Axis 4 — added 2026-07-15; gate → v1 per D12)** — FR34 tiered currency (bundled LTS registry → endoflife.date → N/N-1 → unknown; deps + `runtime_python`; per-mode tier matrix; bundled-data `snapshot_at`+`max_age_ok`; ADD/UPDATE fleet-only; unconfigured → `warn`) · FR-35 *(v1, flag-activated)* `--max-lag`/`--require-lts`/`--fail-on-eol`, freshness-preconditioned.

**K. Security Enrichment & Axis Mechanics (added 2026-07-15; EPSS → v1 per D12 2026-07-16)** — FR36 KEV **+ EPSS** enrichment (`kev`,`kev_date`,`epss{score,percentile}`) + `--fail-on-kev` + `--min-epss` (both v1; absent/stale feed under an active policy → `indeterminate`, never a silent no-op; per-feed provenance) · FR37 unconfigured-axis visibility (`unknown`/`denied`/`eol` → `warn` rung, never silent clean; configuring an axis's flags activates its v1 gate) · FR38 the one versioned schema amendment (per-axis `gating` bool, license/currency sections, `kev_date`/`epss` object, per-feed provenance; `report.py` + schema + exact-13 test + fixtures).

**L. Adoption & Remediation (added 2026-07-16, D12)** — FR39 baseline & grandfathering (committed schema-validated `.warden-baseline.yaml`, finding-ID-keyed, waiver-identical expiry; gate blocks NEW findings only; applied entries echoed loud; read-not-written) · FR40 fix-PR actuator (opt-in `--open-fix-prs`, env credentials, post-verdict forge-API PRs — upgrade/removal; never writes the scanned tree; `--fix-prs-dry-run`).

### NonFunctional Requirements

- **C0 — Gate-Integrity invariant (cross-cutting acceptance property):** never false-green; N adversarial fixtures → 0 exit-0.
- **Reliability:** NFR-R1 corpus 0 uncaught exceptions (~1,950 files) · R2 ratcheted unparseable-rate baseline · R3a no repo/host mutation · R3b two-tier determinism (decision-deterministic default; byte-identical `--deterministic`) · R5 bounded engine timeout.
- **Security:** S1 no execution of untrusted input (AST-denylist, no jinja-render, safe_load only) · S2 no silent egress (socket guard) · S3 waiver untrusted + least-privilege · S4 no repo writes + secure temp · S5 ReDoS/resource bound · S6 engine-input purity (no requirements/argv injection) · S7 output neutralization (schema-aware encoder) · S8 trusted-input integrity (fresh+authentic DB) · **S9 bundled-data max-age (added 2026-07-15; narrowed 2026-11-10 to the LTS registry: `snapshot_at`+`max_age_ok` on the report's `currency_data` slot, a fixed 180-day maximum age; a stale LTS registry never silently `supported`; the conda→pypi map carries no snapshot, DW-warden-cutover-2026-11-10-1)**.
- **Performance:** NFR-P2 (warm overhead ≤ ~2s p95, engines-stubbed) · NFR-P3 (cold: cacheable first-run DB) · NFR-P4 (concurrency: engines parallel, no shared state, O(project)).
- **Interoperability:** I1 schema conformance (report JSON schema, CycloneDX 1.6, purl) · I2 schema-version field + frozen exit enum `{0,1,2,130}` · I3 machine-output purity (stdout = one doc or empty).
- **Usability:** U1 actionable diagnostics (fail-with-a-fix) · U2 safe-by-default + warn-only on-ramp.
- **Portability:** C1 Python ≥ 3.14 (the package's `requires-python`, decision D6); engines on PATH in a tested version range; pixi ≥ 0.80.0 (the workspace's `requires-pixi`).

### Additional Requirements

*From the architecture (§ Core Architectural Decisions / § Project Structure / § Implementation Patterns) + the readiness report — these shape the epic/story design:*

- **Greenfield scaffold EXISTS** at `src/shared/packages/pyforge-warden/` (pixi build member, `cli.py` stub, 2 smoke tests green). Epic 1 Story 1 = **complete-the-scaffold** (wire the pipeline into the stub + add the targeted deps + stand up the test harness), **not** create-from-template.
- **Targeted runtime deps** (relax `dependencies = []`): PyYAML (`safe_load`/`safe_dump`), packaging, cyclonedx-python-lib, jsonschema; engines deptry + osv-scanner as conda run-deps.
- **The single shared spine:** ONE `ResolvedInventory` + `Component{name,version|None,ecosystem,pypi_identity|None,purl,provenance:[(manifest,section)],hygiene_covered,vuln_matchable,indeterminate_reason|None}`; canonical StrEnums (`Status`/`ErrorKind`/`WithholdReason`/`Ecosystem`); the verdict lattice + exit projection owned solely by `verdict.py`. Established in the first slice; every later slice builds on it.
- **The `_engine_env()` normalization helper + pure-JSON stdout seam** — build in the first engine-integration slice (cheap-now, ruinous-to-retrofit).
- **Bundled `data/conda_pypi_map.json` asset** — generate from the atlas `export-purls` conda↔pypi TSVs (powers the Gap-C `pypi_identity` predicate that prevents the silent `pytorch`→`torch` false-green).
- **The E1 extraction is non-rendering parse-as-data** + a **supported-construct matrix** (compiler/stdlib→build-tool-exclude, pin_subpackage→internal-exclude, selectors→union+mark, expr-logic→degrade) — an owned deliverable.
- **4 first-story open items** (readiness gap analysis): (a) generate the conda→pypi map from the atlas; (b) pick the name-mapping confidence threshold (DEP001 block vs warn); (c) pick the coverage denominator formula; (d) confirm the osv offline-DB provisioning mechanism.
- **Cross-cutting acceptance gates applied to EVERY story** (not a single "do security" story): **C0** (false-green=0 on the slice's fixtures) · **C0c — socket-deny (NFR-S2, no silent egress):** a deny-by-default socket harness landed in 1.2 — any egress during a scan is a hard test failure — self-enforcing for every future engine, plus visible ACs on 1.5 (osv/DB) + 2.2 (extraction) · **verdict.py sole-ownership guard** (a static check fails CI if any module other than `verdict.py` invokes an exit primitive with a guarded exit value or materializes the rung ordering as an ordered sequence literal — stories *feed* rungs, only verdict.py *projects*; wording amended 2026-07-13, see story 1.1 AC 6) · the **NFR-S\*** suite (AST-denylist for any new `extract/` module, output-neutralization, engine-input purity, ReDoS bound) · **NFR-R1/R2** (0 uncaught exceptions + ratcheted rate on any new corpus surface) · **NFR-R3.2** (twice-run byte-identical in `--deterministic`) · **differential-oracle** (E1 dep-set ⊇ rattler-build/conda-build render; *skip-if-renderer-unavailable* at fixture scale in 2.2, matured to corpus scale in 5.2).

### UX Design Requirements

**N/A** — non-interactive CI CLI; no human-UI surface. The human-facing affordances (actionable diagnostics, warn-only on-ramp, `--version`/`--help`) are owned as FR17/FR23/FR31 + NFR-U1/U2, not as UX artifacts.

### FR Coverage Map

`FR1,2,4,8,9,10,14,17,18,20,21,22,28,29,31` → **E1** · `FR3,5,6,7,11,12,13,15,16` → **E2** · `FR19,23,24,25,26,30` → **E3** · `FR27` → **E4** · **`FR32,33,34,35,36,37,38,39,40` (+ NFR-S9, NFR-C1's distribution gate) → E6 (added 2026-07-15; grown 2026-07-16 per D12)** · *(NFR-driven: U1,U2,P-*,R2,C1)* → **E5**. All 40 FRs covered; dependencies strictly backward in the delivery order (E1 → E2 → E3/E4 → **E6** → E5 — E6 consumes E1's frozen contract + E2's inventory and executes the one sanctioned schema amendment, 6.1, before E5's fleet validation). *(Post-roundtable corrections: FR1 → its own Story 1.9; FR9 realized in 1.3 (E1), not E3; FR15 realized in 2.4 (E2) + widened in 6.1; FR24 tagged in 3.2; FR11 also tagged in 1.5 (E1); FR29's `--doctor` clause realized in 5.1 (E5); FR3's lockfile path realized in 2.6. Story-level FR→AC tags are authoritative over this epic-level summary.)*

**Recommended wedge-first build order** *(delivery sequence — the diamond; epics remain value-groupings, deps stay backward):* `1.1 → 1.2 → 1.3 (deptry) → 1.9 (discovery) → 2.1 (map + pypi_identity → indeterminate = the wedge demo) → 2.2 (extraction + oracle) → 1.4 (OSV spike) → 1.5 (osv) → 2.5 (name-level CVE) → 1.6 (gate) → 1.7/1.8 (report) → 2.3/2.4 → E3 → E4 → **6.10 (amendment design spike — decision record) → 6.1 (schema amendment — HARD gate: no 6.x producer starts before it) → 6.4 (KEV + the feeds.py skeleton) → 6.2 (license producer + the producer meta-test) → 6.3 (currency producer; registers into 6.2's meta-test, consumes 6.4's feeds.py — ordered, not parallel) → 6.5 (escalation, solely owned) → 6.7 (EPSS, consumes feeds.py) / 6.8 (baseline, extends the waiver suppression core) → 6.9 (fix-PR actuator) → 6.6 (engine ranges)** → E5`. A conda maintainer sees differentiated value (`scan recipe.yaml → honest indeterminate-or-clean`) by ~step 5, not step 8. The two data-provisioning spikes (OSV-DB, conda→pypi map) are hit early, not stacked at the midpoint; the map generation runs as a **parallel read-only atlas data task**.

**Execution model (2026-07-12 — "Option B", `docs/specs/bmad-loop-adoption.md`):** these stories run **loop-driven** — `bmad-loop` v0.8.1 orchestrating `bmad-dev-auto` sessions (the retired 6.x name of `bmad-build-auto`; recorded as run). Each story is converted to a dev-auto spec whose contract is this document's **Given/When/Then ACs, preserved verbatim**; the loop's deterministic `[verify]` command is the scanner's own test suite (`pixi run -e pyforge-warden pyforge-warden-test` — the 1.2 harness + C0a/C0c gates thereby police every later story mechanically); gates graduate `per-story-spec-approval` (1.1/1.2 contract freeze) → `per-epic` (Epic 2+) → revisit `none` for the tail; the sprint feed is `sprint-status.yaml` (`bmad-sprint-planning`); CRITICAL escalations pause the run for `bmad-loop-resolve`.

**Story renumber (2026-07-12):** bmad-loop's sprint parser requires pure-numeric `N.M` story keys, so the Phase-0 letter-suffixed IDs were renumbered (document order preserved): `1.1a→1.1 · 1.1b→1.2 · 1.2→1.3 · 1.3a→1.4 · 1.3b→1.5 · 1.4→1.6 · 1.5a→1.7 · 1.5b→1.8 · 1.6→1.9 · 2.2a→2.2 · 2.2b→2.3 · 2.3→2.4 · 2.4→2.5` (E3–E5 unchanged). Historical documents (the dated readiness reports, the Phase-0 gist) retain the old IDs — read them through this map.

## Epic List

*Vertical-slice epics (architecture complete). Stress-tested via [A] dependency-mapping + a party-mode roundtable (PM/Dev/Architect), then a **full restructure** the roundtable mandated: the risky work is split into single-agent-sized stories (keystone 1.1→1.1/1.2; the two data-provisioning **spikes extracted** — OSV-DB as 1.4, conda→pypi map as a parallel task; the 2.2 extractor split 2.2/2.3; FR1 discovery promoted to its own Story 1.9; the report split 1.7/1.8) while the **commodity tail shrinks** (4.2 dissolved into conformance tests; E4/E5 kept lean). **31 stories** (2026-07-15: +Epic 6; 2026-07-16 D12 + reviewer gates: Epic 6 grown to 6.1–6.10, story 2.6 split from 2.1 — axis gates, EPSS, baseline & grandfathering, fix-PR actuator all v1; story **0.1** — the spec-first replan of this document set — was executed 2026-07-15/16 and is recorded, not scheduled; `sprint-status.yaml` regeneration via `bmad-sprint-planning` is a follow-on once this replan merges). E1 remains a **contract-first walking skeleton, not a foundation dump** — the `Component` record + `ComplianceReport` schema + full 7-rung lattice are frozen WHOLE in 1.1 (field shape/type/optionality frozen now; two enums' variant-sets may grow **additively** in E2, safe because 1.1's projection treats any unknown match-level → `indeterminate`, never `clean`). Cross-cutting gates (C0a/C0b/C0c, verdict.py sole-ownership guard, NFR-S\*, corpus 0-exceptions, differential-oracle) are per-story acceptance gates, not a separate epic.*

### Epic 1: Spine + PyPI engine (walking skeleton)
A maintainer gates a **PyPI project** end-to-end — unified deptry+osv verdict + one exit code — while the run establishes the shared spine as a *vertical slice* (never "build the spine" as infra). **4 E1 definition-of-done conditions (roundtable-mandated):** (1) **interface-first** — `extract`/`routing`/`engine`/`vuln-strategy`/`Policy` are plugin/strategy interfaces, PyPI is the first registered impl; (2) the **`Component` record + `ComplianceReport` JSON schema + full 7-rung verdict lattice are frozen WHOLE in 1.1** (all fields present with honest non-degenerate PyPI values; two enums may grow additively in E2 under a conservative projection); later epics are **producers, never editors**; (3) **C0a (projection-safety)** owned + tested against the projection directly, gated on every epic; the `indeterminate` rung ships as a **proven-total socket**; (4) the **regression-harness skeleton hoisted to 1.2** (2 PyPI fixtures + the C0c socket-deny harness). **Internally gated:** cluster-1 (1.1 model+lattice → 1.2 interfaces+null engine, green) **before** cluster-2 (1.3 deptry → 1.4/1.5 osv).
**Stories (9):** 1.1 frozen contract + lattice + C0a · 1.2 interfaces + null engine + harness + C0c · 1.3 deptry · 1.4 OSV-DB spike · 1.5 osv · 1.6 gate + verdict · 1.7 typed errors + no-scan guard · 1.8 report renderers · 1.9 discovery (FR1).
**FRs covered:** FR1, FR2, FR4, FR8, FR9, FR10, FR14, FR17, FR18, FR20, FR21, FR22, FR28, FR29, FR31

### Epic 2: The conda/pixi source-manifest wedge
A conda-feedstock/pixi maintainer gets the gate on their **source** manifest (recipe.yaml/meta.yaml/environment.yml/pixi.toml) — the differentiated value no incumbent delivers (**beachhead value; pulled as early as possible**). Registers the conda+pixi extractors behind E1's interfaces; the **non-rendering parse-as-data + supported-construct matrix**; generates the **conda→pypi map from the atlas** *(CFE Rule 1)*; the `pypi_identity` predicate + confidence threshold; the **`indeterminate` PRODUCER + C0b (withhold-completeness)**; the name-level CVE tier; the **differential-oracle**. Ships red-by-design `indeterminate` exits without needing E3's waivers.
**Stories (6):** 2.1 conda→pypi map + pypi_identity · 2.2 non-rendering extraction + oracle · 2.3 full construct-matrix · 2.4 split coverage + indeterminate producer (C0b) · 2.5 name-level CVE tier + stale-DB + non-merge · 2.6 lockfile extraction (locked-closure hero path; split from 2.1, 2026-07-16).
**FRs covered:** FR3, FR5, FR6, FR7, FR11, FR12, FR13, FR15, FR16

### Epic 3: Policy control + auditable waivers + warn-only
A team tunes the gate and files auditable, expiring, time-boxed exceptions without lying about coverage. Makes E1's `Policy` interface **configurable + waivable** — per-repo config precedence, coverage-floor gate, the DEP001-block confidence threshold; waivers-as-code (read-not-written, expiry re-block, review routing); the warn-only adoption mode.
**Stories (3):** 3.1 configurable policy · 3.2 auditable expiring waivers (FR24) · 3.3 waiver-expiry re-block + warn-only.
**FRs covered:** FR19, FR23, FR24, FR25, FR26, FR-30

### Epic 4: Machine contract + CycloneDX SBOM
The CI pipeline / cf_atlas consumes a stable, versioned report **and** an honest CycloneDX 1.6 SBOM. `sbom.py` as a **separate read-only projection over the frozen inventory** (source-registry purls, self-declared partiality). *(**Dissolved 4.2** per the roundtable: schema-conformance is asserted by a test in 1.1, not built as a story; pure-JSON hardening lives in 1.8's renderer. E4 = the one genuinely-additive value story.)*
**Stories (1):** 4.1 CycloneDX 1.6 SBOM + S7 adversarial-encoding neutralization. *(NFR-I1/I2 → 1.1+1.2; NFR-I3 → 1.8.)*
**FRs covered:** FR27

### Epic 5: Fleet-readiness & adoption on-ramp
The gate survives 20k-repo deployment and a maintainer adopts it without a day-one red storm. The **actionable-diagnostics** pass (fail-with-a-fix; a new `--explain`/remediation capability) + safe-by-default fail-closed posture; then the fleet-scale hardening gate — P-concurrency, deterministic exit matrix under load, the **corpus-ratchet + differential-oracle maturation across all formats** (corpus-provisioning is its first task). Determinism itself threads as a per-story acceptance gate everywhere, not a terminal epic. Defends the `gate-disabled = 0` anti-metric.
**Stories (2):** 5.1 actionable diagnostics + safe-by-default · 5.2 fleet determinism + corpus-ratchet + oracle maturation. *(The corpus-ratchet here = NFR-R2's unparseable-rate ratchet — distinct from the v1.x baseline & grandfathering ratchet.)*
**FRs covered:** *(NFR: U1, U2, P-warm/cold/concurrency, R2, R5, C1)*

### Epic 6: Multi-axis expansion — license, currency, KEV/EPSS & adoption (added 2026-07-15; re-baselined 2026-07-16, D12)
The gate becomes the spec's four-axis v1 **with its gates**: license + currency ship their full gates **flag-activated** (unconfigured → visible `warn`, never a silent clean; configured → `policy-violation`/`indeterminate`), security gains the **CISA-KEV and EPSS gates** with honest feed-absence semantics, and adoption gains **baseline & grandfathering** (gate NEW findings only) plus the opt-in **fix-PR actuator**. Executes the **one sanctioned schema amendment** (6.1 — every other story stays a producer against the frozen contract), registers the two new axis producers behind E1's existing `Engine` seam (no new interface — the axis is an open string), wires the two-mode policy, and closes the **engine version-range distribution gate**. Delivery: after E4, before E5 (E5's fleet validation then covers all four axes).
**Stories (10):** 6.10 amendment design spike (runs first — the 1.4-spike precedent) · 6.1 versioned schema amendment · 6.2 license axis + gate flags · 6.3 currency axis + gate flags · 6.4 KEV feed + gate · 6.5 two-mode policy integration · 6.6 engine version-range pinning · 6.7 EPSS feed + `--min-epss` · 6.8 baseline & grandfathering · 6.9 fix-PR actuator.
**FRs covered:** FR32–FR40 *(+ NFR-S9; NFR-C1's distribution gate)*

---

## Epic 1: Spine + PyPI engine (walking skeleton)

Establish the contract-first spine and gate a PyPI project end-to-end. Cluster-1 (1.1 model+lattice → 1.2 interfaces + C0a/C0c vs a null engine) must be green before cluster-2 (real engines). Every story ends in something runnable; the record + `ComplianceReport` schema + 7-rung lattice are frozen **whole** in 1.1.

### Story 1.1: Frozen contract, verdict lattice & projection-safety (C0a)

As a **tool maintainer**,
I want the `ResolvedInventory`/`Component` model, the `ComplianceReport` JSON schema, and the full 7-rung verdict lattice with its exit projection frozen and unit-proven — pure data + ordering, zero I/O,
So that every later engine and format is a *producer* against a stable contract that never needs a schema-breaking retrofit.

**Acceptance Criteria:**

**Given** the `Component` record, **When** it is defined, **Then** it carries the **full frozen field set** — `ecosystem` enum `{pypi,conda}` **closed** *(corrected 2026-07-12: pixi is a manifest format, not an ecosystem — the pixi fact lives in `provenance`)*, `provenance` a **list** of `(manifest,section)`, and `version|None`, `pypi_identity|None`, `identity_source`, `mapping_confidence`, `cve_match_level`, `extraction_mode`, `hygiene_covered`, `vuln_matchable`, `indeterminate_reason|None` all present with declared type + optionality. **And** every field's shape/type/optionality is frozen now; the two growable enums (`cve_match_level`, `WithholdReason`/`indeterminate_reason`) are declared with a conservative starter set (widening is additive, never a schema-break). **And** every non-clean status carries **`status.driver`** (axis + finding id) as part of the frozen report schema — an exit that can't say *why* is an incoherent contract (added 2026-07-12 per arch).

**Given** the report schema, **When** it is frozen, **Then** it is **producer-agnostic** (the Kedro FR-16/FR-18 atlas gate is this schema's second producer): vuln-data provenance is generic (`{source, snapshot_at, max_age_ok}` — never `osv_db_*`-named fields), **optional KEV/EPSS slots** exist (*amended 2026-07-15, story-0.1 replan: v1 populates the bare `kev` bool via story 6.4 — FR36/D3 superseded the "v1 never populates them" clause; `kev_date` + the `epss` object ride 6.1's amendment*), severity carries **both** a normalized tier and the raw evidence (CVSS vector string or database label), and findings/coverage are keyed by an **open `axis` mechanism** (`hygiene`/`vulnerability` now; a license/SAST axis lands additively, never a schema-break). *(Added 2026-07-12 per readiness Major 1.)*

**Given** the finding model, **When** it is frozen, **Then** every finding carries a **stable, deterministic finding-ID** (scheme documented in the schema: `vuln:<advisory-id>:<pkg>@<ver>` · `hygiene:<DEP-code>:<module-or-pkg>` · `indeterminate:<reason>:<pkg>`) — waiver matching across runs (E3) depends on it — **And** the waiver-scope decision is recorded: **all three finding families are waivable-with-expiry** (an auditable, time-boxed acceptance; the graduated path for unscannable deps). *(Added 2026-07-12 per readiness Major 1.)*

**Given** the committed `ComplianceReport` JSON schema, **When** a minimal report is validated, **Then** it conforms; it carries `schema_version` and the exit enum is the frozen closed set `{0,1,2,130}` (**FR28** — tagged 2026-07-12; folds NFR-I1/I2 — the dissolved 4.2 conformance assertion lives here).

**Given** `verdict.py`, **When** C0a is tested against the projection **directly**, **Then** the projection is **total** over all 7 rungs (`error > policy-violation > indeterminate > warn > bypassed > clean > not-applicable`), every non-clean rung maps to non-zero (**`indeterminate` → exit 1**, pinned 2026-07-12; `error` → 2, reserved for operational failure), and an unknown/weaker `cve_match_level` projects **toward `indeterminate`, never `clean`** (the additive-growth safety rule). **And** a guard test asserts an all-clean inventory produces zero `indeterminate` (the socket is proven-total, not dead).

**Given** the repo, **When** the **verdict.py sole-ownership guard** runs, **Then** CI fails if any module other than `verdict.py` invokes an exit primitive with a guarded exit value (the literals `{1,2,130}`, a module-level constant bound to one, or a string argument — `sys.exit("msg")` exits 1) or materializes the rung ORDERING as an ordered sequence literal (the lattice order or its exact reverse) (stories *feed* rungs; only `verdict.py` *projects*). *(Amended 2026-07-13, story 1.1 follow-up review: `models.py` legitimately declares the closed exit-code SET and the `Status` members for report validation — the guard targets projection behavior, not declaration.)*

### Story 1.2: Interfaces, null engine, regression harness & socket-deny (C0c)

As a **tool maintainer**,
I want the plugin/strategy interfaces wired to a null engine, the minimum regression harness, and a deny-by-default socket harness — proven end-to-end,
So that the skeleton runs `scan → report → deterministic exit` and every future engine inherits the security + false-green gates for free.

**Acceptance Criteria:**

**Given** the completed scaffold, **When** `scan <trivial-dir>` runs with a **null engine**, **Then** it emits a schema-valid minimal `ComplianceReport` (from 1.1) to stdout and exits per the projection. **And** `extract`/`routing`/`engine`/`vuln-strategy`/`Policy` exist as interfaces with the null engine as the only registered impl (**interface-first**). **And** a **trivial single-manifest discovery stub** ships here (enough for `scan <dir>` to locate one manifest) — completed/replaced by Story 1.9's full FR1 discovery (stub ownership noted 2026-07-12).

**Given** `tests/conformance/`, **When** the harness runs, **Then** it has **2 PyPI fixtures** (one clean → green, one false-green sentinel → ≥1 finding) and asserts **0 uncaught exceptions + false-green=0 + exit-code-matches**. **And** the asset-loading plumbing + a stub `data/conda_pypi_map.json` exist. *(Both fixtures are PyPI — no conda fixture here, to avoid pulling 2.1's identity map into E1.)*

**Given** the **C0c socket-deny harness**, **When** any scan runs under test, **Then** any outbound socket attempt is a **hard test failure** (deny-by-default) — enforcing NFR-S2 for the null engine and every future engine without re-litigation.

### Story 1.3: deptry as the first engine (hygiene findings)

As a **PyPI-world developer**,
I want deptry wired in as the first real engine so my project's hygiene findings surface,
So that I get dependency-hygiene results from one command.
*(Off the OSV critical path — proceeds in parallel with the 1.4 spike.)*

**Acceptance Criteria:**

**Given** a PyPI project with a missing/unused dependency, **When** I run `scan .`, **Then** deptry runs via `_engine_env()` (temp-file output, `NO_COLOR=1`, `stdin=DEVNULL`, argv-only) and its DEP001–005 findings land in the `ResolvedInventory` (FR8, and FR4 native-parser delegation). **And** deptry's exit code is **never** the gate — the verdict reads report content.

**Given** deptry emits chatty/ANSI output, **When** captured, **Then** stdout stays a single valid JSON document (the pure-JSON stdout seam) and diagnostics go to stderr. **And** the ratchet mechanism (`unparseable_rate` baseline) is introduced.

**Given** a project with a `[tool.deptry]` config, **When** scanned, **Then** those ignores are honored (FR9). **And** the C0c socket-deny gate holds (deptry runs with no egress). **And** DEP005's actual semantics are **verified against the pinned deptry range** (the pinned-contract label "unused-dev" may itself be wrong) and a DEP005 → `warn` row is added to the ConfigLoader hygiene policy table (added 2026-07-12).

### Story 1.4: OSV-DB offline provisioning spike (decision + fixture DB)

As a **tool maintainer**,
I want the osv offline-DB provisioning mechanism decided and a hermetic fixture DB produced,
So that 1.5, 2.5, and CI have a bounded, reproducible vulnerability-data substrate instead of an open research question buried in a delivery story.

**Acceptance Criteria:**

**Given** the offline-first constraint (NFR-S2/S8), **When** the spike concludes, **Then** a **decision record** documents the chosen mechanism (bundled-conda-DB vs `--offline` + a provisioned local DB), how "stale" is defined (feeds FR12), and the trust-anchor/authenticity check (NFR-S8). **And** a **hermetic fixture DB** the conformance harness can consume offline is produced. **And** the decision record documents the **DB size + cache-key contract** so runs #2..N are warm and air-gapped mode is pre-provisioned/fail-loud (NFR-P3 — owned here).

**Given** the decision, **When** downstream stories consume it, **Then** it explicitly gates **1.5** (osv engine) and **2.5** (stale-DB semantics; ref corrected 2026-07-16 post-renumber) — and **not** 1.3 (deptry has no OSV surface).

**Given** a workstation cold start (no DB provisioned — persona P8), **When** the spike decides the provisioning UX, **Then** the decision record also covers (added 2026-07-12): the fail-loud + **actionable-nudge** message (how to provision / `--db-path`); whether an explicit **online opt-in** query mode ships in v1 (the PRD's "opt-in, never silent" path — currently unowned) or v1 is offline-only-everywhere with trivial provisioning; the concrete **engine version ranges** to pin (NFR-C1) + the version-detection mechanism; reuse of the in-repo **`update-cve-db`** offline-OSV provisioning surface vs a new downloader; an env-var **mirror override** for the DB fetch (JFrog/air-gap discipline); and verification of osv's `--lockfile=<parser>:<path>` override (may remove the `requirements.txt` temp-name constraint). The decision record also names the **env distribution channels**: `pixi global install` (online) · **pixi-pack/unpack** (air-gapped single-archive bundle — scanner + engines + DB) · **nebi push/pull** for nebi-adopted teams (OCI registries; alpha — a candidate, not the recommended primary path for a security gate) (added 2026-07-12).

### Story 1.5: osv-scanner as the second engine (vulnerability findings)

As a **PyPI-world developer**,
I want osv-scanner wired in so known CVEs in my locked dependencies surface alongside hygiene,
So that one gate covers both signals.

**Acceptance Criteria:**

**Given** the 1.4 fixture DB, **When** a lockfile with a known-vulnerable pin is scanned, **Then** osv runs offline through `_engine_env()`, its advisory + CVSS severity lands in the inventory (FR10), merged into the **same** `ResolvedInventory` as deptry's findings. **And** the synthesized osv input is a **pure data projection** (NFR-S6): any line starting with `-`, or carrying a URL / VCS ref / path / env-marker we did not author, is rejected or neutralized; manifest-derived values never become CLI flags. **And** osv exit `1` (vulns-found) is read as content, `127`→engine-error, `128`→no-packages — never a silent pass.

**Given** the offline posture, **When** osv runs, **Then** the **C0c socket-deny gate holds** — osv performs **no silent DB fetch** during a scan (explicit NFR-S2 AC on the DB-access surface); the report records the DB source + timestamp (FR11).

### Story 1.6: Severity gate + verdict composition end-to-end

As a **PyPI-world developer**,
I want the gate to fail my build on real problems and pass when clean, via one composed exit code,
So that CI has one trustworthy signal.

**Acceptance Criteria:**

**Given** the `Policy` interface with a hardcoded-sane default, **When** a critical CVE is present, **Then** the vuln axis emits `policy-violation` and the verdict projects exit **1** (FR18/FR20). **And** a missing dependency (DEP001) blocks by default on a high-confidence mapping; DEP002–005 → `warn`. *(Confirmed by owner 2026-07-15 against the spec's transient "all hygiene warns" wording — DEP001-blocks stands as the POST-2.1 default; the spec was aligned. Shipped status, precisely: story 1.3's `DEFAULT_HYGIENE_POLICY` has DEP001–005 all `warn` — DEP001 deliberately warns until story 2.1 ships the mapping-confidence gate that activates the block.)*

**Given** a **synthetic `indeterminate` fixture component**, **When** the verdict composes, **Then** the `indeterminate` composition path (the highest-risk never-false-green path) is proven **in E1** — `indeterminate` outranks `warn`/`clean` and projects non-zero — even though the first real producer is 2.4 (ref corrected 2026-07-16 post-renumber). **And** clean hygiene + no vulns → status `clean`, exit **0**; no story outside `verdict.py` computes the projection.

### Story 1.7: Typed errors & the no-scan guard (the fail-closed net)

As a **platform engineer**,
I want failures typed + routed and a run that scanned nothing to fail-closed,
So that a red gate is diagnosable and "found nothing" can never masquerade as "clean."

**Acceptance Criteria:**

**Given** a missing/incompatible engine, **When** scanned, **Then** a typed `error_kind` routed to its owner (engine-unavailable/crash/output-unrecognized) is emitted and exit is **2** — never a silent pass (FR21). **And** an engine that exceeds its bounded timeout yields a typed `timeout` error, not a hang (NFR-R5).

**Given** a run that scanned nothing meaningful, **When** it completes, **Then** the status is non-passing, **never `clean`** (FR22).

### Story 1.8: Human & machine report renderers

As a **platform engineer**,
I want both a human summary and a machine report from one run,
So that a person can read the result and the pipeline gets a stable contract.

**Acceptance Criteria:**

**Given** `--format text` (default) vs `--format json`, **When** run, **Then** a human summary (findings + verdict) or a single valid JSON `ComplianceReport` is emitted respectively (FR17/FR14). **And** `--version`/`--help` are a stable contract (FR31); FR29 one-command→one-exit-code holds.

**Given** `--format json` under a chatty-engine + pseudo-TTY fixture, **When** captured, **Then** stdout is a single valid document or empty — never contaminated (NFR-I3, folded from the dissolved 4.2).

### Story 1.9: Manifest discovery, deterministic selection & the resolved scan set (FR1)

As a **maintainer with several manifests in one repo**,
I want the tool to discover, classify, and deterministically select what it scans — and tell me what it chose,
So that a wrong-but-quiet manifest choice can never produce a false-green.

**Acceptance Criteria:**

**Given** a tree with multiple candidate manifests, **When** `scan <path>` runs, **Then** discovery + classification + **precedence is total and deterministic** — the same tree yields the same resolved scan set every time (FR1) — and each dependency source-section routes to the correct extractor (FR2).

**Given** the resolved scan set, **When** the report is emitted, **Then** it is a **first-class field** on `ResolvedInventory` (an operator sees *what was scanned*, never infers it).

**Given** discovery finds **nothing parseable while Python signals are present**, **When** it resolves, **Then** it is an **`error` (exit 2, per PRD D2 fail-closed)** routed to the developer; **Given** discovery is **ambiguous or partial** (candidates found, selection/parse uncertain), **Then** it becomes **`indeterminate` (exit 1), never `clean`** — the load-bearing AC that makes discovery a gate, not cosmetics. *(Split corrected 2026-07-12 to align with D2 — different failure classes, different owners.)*

---

**Given** a monorepo sweep with Python signals but an empty extraction, **When** `--allow-empty` is passed, **Then** the exit downgrades to 0 with `coverage: none` recorded — the status channel stays honest (never `clean`) — and without the flag the run stays fail-closed (FR22's one sanctioned empty-extraction downgrade — D2; owned here).

## Epic 2: The conda/pixi source-manifest wedge

Deliver the beachhead value: gate a conda/pixi **source** manifest that no incumbent parses. Registers conda+pixi extractors behind E1's interfaces; introduces the `indeterminate` producer + C0b + the differential-oracle.

### Story 2.1: conda→pypi map + the ecosystem-identity predicate

As a **conda/pixi maintainer**,
I want my conda dependencies mapped to their PyPI identity (or honestly withheld),
So that vulnerability matching can't silently misfire on a name mismatch.

**Acceptance Criteria:**

**Given** the atlas `export-purls` conda↔pypi TSVs, **When** the map generator runs *(invoke `conda-forge-expert` — CFE Rule 1; runs as a **parallel read-only data task**, so 2.1 consumes a finished `data/conda_pypi_map.json`)*, **Then** a bundled map with a stable schema is produced, **preserving the per-pair `match_source` + `match_confidence` columns** (never flattened to name→name — the DEP001-block and identity-trust rules read these provenance tiers: `parselmouth`/`recipe_source_url` → block-eligible/trusted, `name_coincidence` → warn, `none` → withheld); `prefix-dev/purl-associator` serves as a second corroborator (added 2026-07-12). **And** the generator supports a **parselmouth-direct refresh mode** (consume `prefix-dev/parselmouth`'s published mapping artifacts — pixi's own default `conda-pypi-map` source) so non-atlas organizations can regenerate the bundled map (added 2026-07-12).

**Given** a conda component, **When** its `pypi_identity` is resolved, **Then** it is taken from pixi.lock `pypi:` / explicit PyPI sections / the map (with a confidence value); an unmapped or `native-nonpypi` package resolves to `None` and is **withheld from osv** (never fed under the conda name) — closing the silent `pytorch`→`torch` false-green. **And** `vuln_matchable = (pypi_identity ≠ None) AND version==X.Y.Z`.

**Given** a **low-confidence** identity (below the chosen threshold), **When** classified, **Then** it resolves to **`indeterminate`, not a silent clean** (ties the threshold decision back to 1.1's lattice). **And** landing the confidence gate **activates hygiene's DEP001 block-on-high-confidence** — upgrading story 1.3's deliberate all-`warn` `DEFAULT_HYGIENE_POLICY` to the Gap-A decision (DEP001 blocks on a trusted mapping; ambiguous → `warn`).

*(Lockfile extraction moved to Story 2.6, 2026-07-16 — the 2026-07-12 Major-2 bolt-on made 2.1 a two-session story; readiness Major-3 split.)*

### Story 2.2: Non-rendering extraction (common case) + differential-oracle

As a **conda/pixi maintainer**,
I want my source manifests' common-case dependency set extracted without a resolved environment, validated against a real render,
So that I can scan my source recipe pre-build with confidence it isn't silently dropping deps.

**Acceptance Criteria:**

**Given** a common-case `recipe.yaml`/`meta.yaml`/`environment.yml`/`pixi.toml`, **When** extracted, **Then** it is **parse-as-data, never rendered** — the extract module imports no execution primitive and no `jinja2` (S1 AST-denylist) — and its deps land in the inventory (**FR3** — tagged 2026-07-12). **And** pixi extraction covers the `[feature.*]` and `[target.*]` tables (provenance-tagged) beyond the base sections. **And** `run_constrained:`/`run_constraints:` entries are **constraints, not dependencies** — excluded or ingested as `provenance: constraint` (out of vuln matching + SBOM counts), matching the shipped `scan_project` semantics (added 2026-07-12). **And** the C0c socket-deny gate holds (extraction performs no egress — explicit NFR-S2 AC). **And** with adjacent Python source present, deptry consumes the synthesized front-door so **hygiene findings surface for the conda-sourced project too** (FR8's conda half — was implicit). **And** extraction is **line-bounded with a per-line byte cap + a total manifest-size cap**, and no compiled pattern carries nested unbounded quantifiers (NFR-S5 — statically asserted).

**Given** the **differential-oracle**, **When** it runs on the fixture corpus, **Then** the non-rendering dep-set ⊇ the rattler-build/conda-build render (modulo name-only-marked), with 0 uncaught exceptions. **And** the oracle is **skip-if-renderer-unavailable** (fixture scale here; matured to corpus scale in 5.2) so 2.2 never hard-blocks on renderer provisioning.

### Story 2.3: The full supported-construct matrix (ratcheted)

As a **conda/pixi maintainer with a Jinja-heavy recipe**,
I want selectors, templating, multi-output, and pin_subpackage handled by an explicit, tested matrix,
So that a complex recipe degrades honestly instead of silently mis-extracting.

**Acceptance Criteria:**

**Given** the construct matrix, **When** a recipe uses them, **Then** `compiler()`/`stdlib()` → build-tool-exclude, `pin_subpackage()` → internal-exclude, `# [sel]`/`if-then-else` → **union both branches + mark**, expression-logic → degrade to name-only+marked (FR5). **And** each rule is ratcheted against the 2.2 differential-oracle (a matrix regression fails CI).

### Story 2.4: Honest split coverage + the indeterminate producer (C0b)

As a **conda/pixi maintainer**,
I want a truthful verdict that never claims "clean" for deps it couldn't assess,
So that a green check is trustworthy.

**Acceptance Criteria:**

**Given** a manifest where some deps resolve and some don't, **When** reported, **Then** coverage is **split** into hygiene vs vulnerability dimensions (FR15) and a partial result renders a **coverage-qualified verdict governed by the FR20 lattice** (partial vuln coverage ⇒ `indeterminate`, non-zero), never bare "clean" — the retired "clean at N%" phrasing is outlawed by FR16 (wording aligned 2026-07-16). **And** the coverage marks `direct-only` vs `locked-closure` (a loose manifest lists direct deps only; transitive vulns invisible without a lockfile).

**Given** a name-only / range / unmapped dep, **When** classified, **Then** it becomes `indeterminate` with a `WithholdReason` (`no-version`/`unmapped-ecosystem`/`native-nonpypi`/`range-only`) and is **never dropped or defaulted to clean** (C0b — FR13); the verdict exits **red-by-design** without needing E3's waivers. **And** an empty extraction is distinguished from "deps present but unresolved" (FR6).

**Given** a manifest-only repo with **no adjacent Python source** (the fleet's majority shape — feedstocks), **When** the hygiene axis runs, **Then** hygiene coverage is honestly **`not-applicable`/skipped, the reduced scope recorded — never a 100%-DEP002 noise wall** — matching Kedro FR-16's already-specced semantics for this schema's second producer. *(Added 2026-07-12 per readiness Major 3.)*

### Story 2.5: Name-level CVE tier + stale-DB + cross-ecosystem non-merge

As a **conda/pixi maintainer**,
I want a risk signal for my unpinned deps and honesty about the vuln-data freshness,
So that "vuln-coverage 12%" becomes an actionable worry-list, not a dead end.
*(Consumes the 1.4 provisioning decision for its stale-DB semantics.)*

**Acceptance Criteria:**

**Given** a mapped-but-unversioned dep, **When** the name-level tier runs, **Then** it flags whether the package carries **any known critical CVE across any version** ("pin/lock to prove immunity") — never assuming a version (FR13 guardrail).

**Given** an offline DB older than `--db-max-age` (per the 1.4 definition of "stale"), **When** scanned, **Then** the run routes to **`indeterminate` (exit 1) with a typed `vuln-data-stale` driver** — never a confident clean, never a silent 0 (FR12, aligned 2026-07-16 with NFR-S8 + C0); the report records the DB source + timestamp (FR11).

**Given** the same package name in a conda manifest AND a PyPI manifest, **When** inventoried, **Then** they stay **distinct per-ecosystem components** — no silent merge (FR7).

---

### Story 2.6: Lockfile extraction — the locked-closure vuln hero path (split from 2.1, 2026-07-16)

As a **maintainer with a committed lockfile**,
I want the locked closure extracted with exact versions,
So that the vuln axis scans proof, not guesses (FR3/FR13 substrate; the vuln hero path).

**Acceptance Criteria:**

**Given** a `pixi.lock` or `conda-lock.yml` (the **vuln hero path**), **When** extracted via `extract/lockfiles.py`, **Then** the **locked closure** lands in the inventory with exact `==` versions, manager-aware routing (conda vs pip rows → the correct ecosystem), `vuln_matchable=true` where `pypi_identity` resolves, and coverage marked `locked-closure`; fixtures include the **URL-basename pitfall** (a subdir segment must never be mis-captured as a package name — a documented shipped-parser regression). *(Ownership added 2026-07-12 per readiness Major 2 — previously unowned.)* **And** `extract/lockfiles.py` is validated against **py-rattler's `LockFile`** parse as a *test-side* oracle (never a runtime dependency — the lean-dep policy holds; added 2026-07-12).

**Given** the standing cross-cutting gates, **When** this story lands, **Then** C0/C0c and the NFR-S* suite hold on the new `extract/lockfiles.py` surface (AST-denylist; no execution of untrusted input; line/size bounds per NFR-S5).

## Epic 3: Policy control + auditable waivers + warn-only

Make E1's `Policy` interface configurable + waivable, and add the adoption on-ramp.

### Story 3.1: Configurable policy (the ConfigLoader)

As a **team lead**,
I want to tune the gate per-repo without editing the tool,
So that the gate fits our risk posture.

**Acceptance Criteria:**

**Given** a `[tool.pyforge-warden]` table in `pyproject.toml` and/or `pixi.toml`, **When** loaded, **Then** config resolves with **per-key precedence** (pyproject wins; conflicts surfaced to stderr, never fail the build) and CLI flags override (FR-30).

**Given** config values, **When** applied, **Then** `--fail-on`, the CVSS thresholds, the DEP001-block confidence threshold, and the coverage-floor (`--fail-under-coverage`, default off) all move the verdict (FR18/FR19 — incl. FR19's repurposed roles: the under-`--warn-only` coverage guardrail and the ceiling on waived-away `indeterminate` surface); a config-key type error → typed `config-validation` error. **And** the hygiene→status + CVSS-threshold tables live in the `ConfigLoader`.

### Story 3.2: Auditable expiring waivers

As a **developer under deadline**,
I want to file an auditable, time-boxed exception for a finding,
So that I can ship without lying about the risk.

**Acceptance Criteria:**

**Given** `--bypass --reason "<text>"`, **When** run, **Then** a `.warden-waivers.yaml` stanza (reason + authorizer + expiry — FR24) is emitted via `safe_dump` for the human to commit — the tool **never writes the repo** (NFR-S4); the reason round-trips safely (no YAML injection). **And** a valid waiver → status `bypassed`, exit 0, `review_required: true`.

**Given** a malformed or wildcard-over-broad waiver, **When** read, **Then** it is schema-validated and rejected (FR26); waivers are least-privilege (specific id+package+ecosystem) and every applied waiver is echoed in output (NFR-S3). **And** the waiver file carries an in-file **`version:`** key; an unknown/future version is rejected with a typed error, never guessed (added 2026-07-12 per PRD CLI § contract stability).

### Story 3.3: Waiver expiry + warn-only adoption on-ramp

As a **conda/pixi maintainer adopting the gate**,
I want expired waivers to re-block and a warn-only first-run mode,
So that suppression can't rot silently and I can adopt without a day-one red wall.

**Acceptance Criteria:**

**Given** a waiver past its `expires_at`, **When** the next scan runs, **Then** the finding **re-blocks** (exit 1) and applied/expired waivers are flagged for review (FR25). *(Waiver expiry changes the input rung; `verdict.py` still owns the projection.)*

**Given** `--warn-only`, **When** run on a repo with pre-existing findings, **Then** findings surface as `warn`, exit **0**, and the report nudges how to graduate to an enforcing gate (FR23); this defends the `gate-disabled = 0` anti-metric.

---

## Epic 4: Machine contract + CycloneDX SBOM

The CI pipeline / cf_atlas consumes an honest SBOM. *(Schema-stability + pure-JSON hardening were dissolved into 1.1's conformance test + 1.8's renderer.)*

### Story 4.1: CycloneDX SBOM emission

As a **CI pipeline / SBOM consumer**,
I want an honest CycloneDX SBOM of the resolved inventory,
So that I can feed downstream supply-chain tooling.

**Acceptance Criteria:**

**Given** `--sbom-output <file>`, **When** a scan completes, **Then** a schema-valid **CycloneDX 1.6** BOM is emitted via cyclonedx-python-lib as a **read-only projection over the frozen inventory** — source-registry-correct purls (`pkg:pypi/…` vs `pkg:conda/…?channel=`), **self-declared partiality** when coverage < 100% (FR27). **And** `len(SBOM.components) == inventory_count` (root excluded).

**Given** an adversarial component name (control chars, `</script>`, purl-reserved), **When** serialized, **Then** the schema-aware encoder neutralizes it (NFR-S7) — the tool is never an injection vector against a downstream consumer.

**Given** the estate SBOM conventions, **When** the BOM is emitted, **Then** conda↔pypi identity is expressed via the **`cfe:*` property namespace** (`cfe:pypi_purl`, `cfe:match_source`, `cfe:match_confidence` on the conda component), purls follow **G98 normalization** (lowercase, `_`→`-`, dots preserved; `?channel=` qualifier on conda purls), and the **round-trip holds**: `scan-project --sbom-in <our-BOM>` ingests cleanly. *(Added 2026-07-12 per readiness/X7 — three SBOM producers share these conventions.)*

---

## Epic 5: Fleet-readiness & adoption on-ramp

Survive fleet deployment and make adoption stick; defend the anti-metric.

### Story 5.1: Actionable diagnostics & safe-by-default posture

As a **maintainer whose build just went red**,
I want the failure to tell me how to fix it, not just that it failed,
So that I fix the finding instead of disabling the gate.

**Acceptance Criteria:**

**Given** any non-zero exit, **When** the human report is emitted, **Then** it names the offending package(s), the finding (advisory id + severity + fixed-version, or the hygiene rule), the source manifest + location, and a remediation path — surfaced as **concrete remediation content in the report/diagnostics**, not a re-wrap of 1.7's typed errors and **not a new subcommand** (an `explain` verb stays post-v1 per the PRD; reworded 2026-07-12) (NFR-U1 — "fail with a fix").

**Given** zero configuration, **When** the tool runs, **Then** the default posture is secure (block critical, expiring waivers, unknown-engine → fail-loud, air-gap explicit) paired with the warn-only on-ramp so day-one debt doesn't trigger a mass-disable (NFR-U2).

**Given** a developer workstation (P8 — added 2026-07-12), **When** the adoption docs land, **Then** they cover the local install story (`pixi global install` / the local channel now; **pixi-pack** bundles for air-gap; **nebi** for nebi-adopted teams — incl. the `nebi pull` → `scan .` pattern and versioned-env report diffing; conda-forge per OD5), the recommended first contact (`scan . --warn-only` at a terminal — per the spec's honest-adoption statement), and the **`warden scan --doctor` self-check — committed to v1** (D8, 2026-07-15): a *flag on the one frozen verb* (never a subcommand, no prompts) re-exposing FR21's engine/DB detection; its output honors NFR-I3 and its exit codes stay inside the frozen `{0,1,2,130}` enum (0 = environment healthy; 2 with a typed `error_kind` = engine/DB problem found; never 1 — doctor reports operability, not policy).

### Story 5.2: Fleet-scale validation + corpus/oracle maturation

As a **platform engineer deploying across 20k repos**,
I want the gate deterministic, parallel, and provably robust at scale,
So that it never flaps and I never have to disable it.

**Acceptance Criteria:**

**Given** the corpus-provisioning task (its **first** step — harvest + pin the ~1,950-file corpus so 5.2's gates aren't silently absorbing a fixture-harvesting spike), **When** it completes, **Then** the corpus is a committed, versioned fixture set **augmented with a small adversarial out-of-repo recipe set** (exotic selectors, `{% for %}`, unicode, oversized files — sourced in part from **`prefix-dev/rattler-build-parser-tests`**, the renderer's own parser-stress corpus; the in-repo corpus is a friendly, CFE-curated distribution; added 2026-07-12).

**Given** the registered axis producers (deptry + osv, plus the E6 license/currency producers once landed — widened 2026-07-15), **When** a scan runs, **Then** all axes run **in parallel** with no shared mutable state, per-invocation cost O(project) not O(fleet), and our overhead ≤ ~2s p95 on the reference corpus (engines-stubbed), **measured on a named reference machine recorded with the result** (NFR-P2/concurrency).

**Given** the full corpus, **When** the regression gate runs, **Then** **0 uncaught exceptions**, a **committed ratcheted `unparseable_rate` baseline** (CI fails on regression), the **differential-oracle passes across all formats** at corpus scale, and twice-run is byte-identical in `--deterministic` (NFR-R1/R2/R3b). **And** an out-of-range engine version fails loud (NFR-C1). **And** the **dogfood gate** holds (spec DoD): the tool runs clean on this repo's own `pixi.toml`/`pyproject.toml` via a committed `pixi run` task — exit 0 on the known-clean state, non-zero on a seeded-violation fixture (added 2026-07-12).


---

## Epic 6: Multi-axis expansion — license, currency, KEV/EPSS & adoption (added 2026-07-15; re-baselined 2026-07-16, D12)

The spec's four-axis v1 **with its gates**, delivered after E4 and before E5. One sanctioned schema amendment (6.1) unlocks the two new axis producers **with their flag-activated gates** (6.2/6.3, registered behind E1's existing `Engine` seam — the axis is an open string, no new interface work per OD7), the KEV feed + gate (6.4), the two-mode policy wiring (6.5), the engine version-range distribution gate (6.6), the EPSS feed + `--min-epss` gate (6.7), baseline & grandfathering (6.8), and the opt-in fix-PR actuator (6.9). Every story carries the standing cross-cutting gates (C0, C0c socket-deny, verdict.py sole-ownership, NFR-S*, NFR-R3.2). Contract source: `docs/specs/pyforge-warden.md` §§ Reconciliation (D12), FR-K1/FR-L*/FR-C*/FR-B1/FR-A1 (canonical FR32–FR40), Release map.

### Story 6.1: The versioned `ComplianceReport` schema amendment

As the **owner of the frozen report contract**,
I want the one deliberate, versioned amendment that admits the new axes,
So that axes 3+4 and full KEV land without ad-hoc schema drift (FR38).

**Acceptance Criteria:**

**Given** the frozen v1 contract (story 1.1), **When** the amendment lands, **Then** `schema_version` bumps additively (staying `1.x` — `models.py`'s `_SCHEMA_VERSION_RE` pattern is honored, not widened), adding: a per-axis `gating` bool (computed by `config.py`, the single writer); `license` + `currency` report sections each carrying per-section coverage + provenance (FR15's widened per-axis form) (`{source, snapshot_at, max_age_ok}` — the bundled-data age fields, NFR-S9); **the license/currency finding-ID families + typed verdict encoding** (schema-validated fields — policy tables, waivers, and baselines key ONLY on these, never on free-text `indeterminate:` reason tokens); **the post-verdict `actuation` section** (FR40's slot); **the suppression rung-discriminator** (waiver-vs-baseline echo); `kev_date` on findings; `epss` widened to `{score, percentile}`; and per-feed KEV/EPSS provenance. **And** `report.py`'s assembly fails loud on a coverage claim for an unregistered axis (never a silent drop). **And** this story is a **HARD sprint dependency: no 6.x producer story may start before 6.1 is DONE**, and **6.1 itself is HARD-gated on story 6.10's decision record being DONE** — both gates encoded mechanically in `sprint-status.yaml` at regeneration (not a recommendation; numeric key order does NOT express this). **And** the coordinated update set is exactly: `report-schema.json` · `models.py` (+ `to_json_dict` render + sort keys) · `report.py` runtime self-validation + `_REPORT_AXES` · the exact-13 `Component` test (widened deliberately, with Gap-B merge/fold semantics defined for every new `Component` field) · fixtures. **And** no other story widens the schema — the producer re-closes behind this amendment (asserted by the conformance suite).

**Given** a pre-amendment consumer reading a post-amendment report, **When** it validates, **Then** additive-only compatibility holds (the existing `test_additive_extra_fields_still_validate` property is preserved) and byte-identical determinism (`--deterministic`) still holds across the widened field set (NFR-R3.2).

### Story 6.2: License axis producer + gate flags (Axis 3)

As a **compliance-conscious maintainer**,
I want every resolved component to carry an honest SPDX license verdict, gateable the moment I configure a policy,
So that license exposure is visible by default and blockable in v1 (FR32/FR-33 — D12).

**Acceptance Criteria:**

**Given** a conda component with `about: license:` in its recipe, **When** the axis runs, **Then** the license normalizes to an SPDX expression via `license-expression` **pre-build** (no install), with `license_family` + `source` recorded and verdict `allowed | denied | unknown` (FR32). **And** the producer registers behind the existing `Engine` seam with `axis="license"` — no new interface. **And** the standing cross-cutting gates hold on the new surface (C0 on the story's fixtures; C0c socket-deny; NFR-S* on any parsing it adds).

**Given** a bare uninstalled PyPI manifest and no license policy flags, **When** the axis runs, **Then** every unresolvable component is `unknown` — surfaced per FR37 via the `warn` rung (never a silent clean, never an unconfigured red gate) — and the axis's `AxisCoverage` reports honest `deps_assessed`/`deps_total`. **And** an installed/locked env resolves PyPI licenses via `importlib.metadata` (PEP 639 `License-Expression`, legacy `License`, trove classifiers). **And** no source scanning occurs (ScanCode-class deep-scan stays deferred).

**Given** `--allow-licenses` and/or `--deny-licenses` (FR-33 — v1, D12), **When** either flag is set, **Then** the flags **parse into the FR-30 ConfigLoader policy tables** (CLI overrides config, per-key precedence) and `config.py` flips the license axis's `gating` bool — **this story's producer never feeds a rung above `warn`** — and 6.2 **delivers** the no-Status-above-warn producer meta-test as a parameterized suite over every registered axis producer (6.3 registers into it); the actual escalation (denied → `policy-violation`, unknown → `indeterminate`, never a silent clean) is **asserted end-to-end in story 6.5**, which solely owns it.

### Story 6.3: Currency axis producer + gate flags (Axis 4)

As a **platform owner tracking supportability**,
I want tiered, age-honest currency verdicts for components and the Python runtime, gateable the moment I configure a policy,
So that EOL exposure is visible by default and blockable in v1 (FR34/FR-35 — D12).

**Acceptance Criteria:**

**Given** the bundled LTS registry (`src/pyforge/warden/data/lts-registry.yaml`, loaded via `importlib.resources`, regenerated from the CFE source copy), **When** a verdict derives from bundled data, **Then** it carries the registry's build-time `snapshot_at` and a `max_age_ok` verdict against a configurable max-age (default 180 days) — a stale bundled registry can never silently report `supported` (NFR-S9).

**Given** edge mode (no atlas, offline default), **When** the tier ladder runs (LTS registry → cached endoflife.date → N/N-1 from channel data → `unknown`), **Then** tiers whose data is absent degrade to a **visible** `unknown` (FR37 `warn` rung), the per-mode tier matrix is honored, and the **ADD/UPDATE availability-at-N/N-1 finding is omitted with a coverage note** (fleet-mode only — it requires the estate's policy tier via `inventory-match`). **And** `runtime_python` currency is a first-class field. **And** the endoflife.date fetch follows the `_http.py` mirror-override pattern: offline default, opt-in online, never silent (NFR-S2).

**Given** `--max-lag` / `--require-lts` / `--fail-on-eol` (FR-35 — v1, D12), **When** any flag is set, **Then** the flags **parse into the FR-30 ConfigLoader tables** and `config.py` flips the currency axis's `gating` bool — **this story's producer never feeds a rung above `warn`** (producer meta-test); escalation (`eol`/over-lag → `policy-violation`, `unknown` → `indeterminate`, **freshness-preconditioned**: a stale bundled registry under an active currency policy → `indeterminate`, never a pass — NFR-S9) is **asserted end-to-end in story 6.5**. **And** this story consumes `feeds.py` (6.4's skeleton) for the endoflife cache — it builds no private cache and computes no staleness itself.

### Story 6.4: KEV feed provisioning, enrichment & the `--fail-on-kev` gate

As a **security engineer**,
I want the gate to block known-exploited vulnerabilities with honest feed semantics,
So that a KEV listing can never be silently missed (FR36).

**Acceptance Criteria:**

**Given** a provisioned KEV feed (cache layout, lifecycle, and max-age policy documented — the OSV-DB provisioning decision record `osv-db-offline-provisioning-decision.md` is the template), **When** a security finding matches a KEV-listed advisory on a pinned version, **Then** the finding carries `kev: true` (+ `kev_date` post-6.1) and the verdict blocks (`--fail-on-kev` is in the FR18 default) — exit 1. **And** this story delivers the **`feeds.py` skeleton** (ONE cache layout + ONE provenance shape + staleness/max-age defaults living in `feeds.py`, overridable only via the FR-30 ConfigLoader) that 6.3 and 6.7 consume — axes never compute staleness. **And** KEV/EPSS enrichment mutates findings at exactly one pipeline position: inside the vuln producer, before policy dedup. **And** this story ships a **hermetic fixture KEV feed** (the 1.4 fixture-DB precedent) wired into the test harness, so the default-on `--fail-on-kev` policy never flips shipped E1/E2 fixtures to `indeterminate`. **And** the KEV tier's opt-out is named and testable: the FR-30 config key `policy.fail_on_kev = false` (config/table-driven — the coarse `--no-fail-on-*` flag family stays retired), which makes the no-KEV-policy branch reachable.

**Given** an absent or stale KEV snapshot **while a KEV-blocking policy is in effect**, **When** the scan runs, **Then** the verdict is **`indeterminate` with a KEV-provenance driver** — the gate never silently no-ops (the review-T1 fix). **And** with **no** KEV policy in effect, null slots gate on CVSS as before. **And** the report's per-feed KEV provenance (`{source, snapshot_at, max_age_ok}`) makes `kev: null` (feed absent) distinguishable from "assessed, not KEV-listed". **And** feed fetch is offline-default / opt-in-online / never silent (NFR-S2).

### Story 6.5: Two-mode policy integration (unconfigured visibility + flag-activated gating)

As the **owner of the never-false-green invariant**,
I want unconfigured-axis verdicts visible without blocking AND configured axes gating in the same release,
So that `gating: false` is honesty, not invisibility, and a configured policy actually blocks (FR37 + FR-33/FR-35 — D12).

**Acceptance Criteria:**

**Given** an axis with `gating: false` (unconfigured license/currency), **When** a component's verdict is `unknown`, `denied`, or `eol`, **Then** the policy feeds a **`warn` rung** whose driver names the axis + finding — status `warn` (not `clean`), exit 0 — and a clean run on gating axes with any non-gating unknowns can never render status `clean`. **And** `--warn-as-error` escalates these to non-zero for strict shops. **And** this story **solely owns the escalation mapping** for axes 3/4 (producers are meta-tested to never feed above `warn`; both modes proven by running the identical fixture set and diffing only rungs/exit). **And** the tighten-only rule is applied as redefined by the architecture (2026-07-16): the shipped 1.2 `indeterminate` backstop is a **placeholder, not a floor** — the axis's defined mapping (warn unconfigured / gate configured) supersedes it for that axis; the C0 bound (never toward `clean`) is the invariant; verdict.py sole-ownership guard passes.

**Given** an axis whose policy flags are configured (FR-33/FR-35 — v1, D12), **When** `gating` flips true for that axis, **Then** the same outcomes escalate (`denied`/`eol` → `policy-violation`, `unknown` → `indeterminate`) **with no producer changes** — the escalation is a policy-table change only, proven by running the identical fixture set in both modes and diffing only the rungs/exit.

### Story 6.6: Engine version-range pinning (the distribution gate)

As the **release owner**,
I want the engine run-deps constrained to tested version ranges,
So that publishing can't ship the fleet-wide false-error the ranges exist to prevent (NFR-C1).

**Acceptance Criteria:**

**Given** `src/shared/packages/pyforge-warden/pixi.toml` (run-deps `deptry = "*"`, `osv-scanner = "*"` today), **When** this story lands, **Then** both engines carry a **tested version range** (per NFR-C1: a range, not an exact pin — the engines come from feedstocks), the range choice is recorded with its compatibility evidence (deptry output schema; osv `--format json` shape + exit-code contract), and an out-of-range engine at runtime fails loud via FR21's typed `engine-unavailable`/incompatible error. **And** internal JFrog v1 publish and public v1.x publish are both blocked until this story is DONE (the D6 gate) — encoded mechanically as a release-gate row in `sprint-status.yaml` and a checkbox in the spec DoD (its mechanical homes, not process prose). **And** the story is the recorded owner of `pixi.toml:32-33` — closing the review-T-a finding that no story owned the mitigation. **And** the standing cross-cutting gates hold (C0 fixtures unaffected by the range change; twice-run determinism NFR-R3.2).

### Story 6.7: EPSS feed + the `--min-epss` gate

As a **security engineer prioritizing by exploit likelihood**,
I want EPSS scores on findings and a probability-threshold gate with honest feed semantics,
So that exploit-likely vulnerabilities block and a missing feed can never fake a pass (FR36 — D12).

**Acceptance Criteria:**

**Given** a provisioned FIRST EPSS feed (cache layout, lifecycle, max-age policy — story 6.4's KEV feed work is the direct template, one shared `feeds.py` layer; this story builds no private cache and computes no staleness itself), **When** a security finding matches, **Then** it carries `epss {score, percentile}` (post-6.1 schema) with per-feed provenance `{source, snapshot_at, max_age_ok}`, and `--min-epss <0..1>` blocks at/above the threshold (`policy-violation`).

**Given** an absent or stale EPSS snapshot **while `--min-epss` is set**, **When** the scan runs, **Then** the verdict is **`indeterminate`** with an EPSS-provenance driver — the mirrored FR-K1 absence rule: an active policy never silently no-ops. **And** with no `--min-epss` set, null `epss` slots change nothing (CVSS/KEV gate as before). **And** feed fetch is offline-default / opt-in-online / never silent (NFR-S2).

### Story 6.8: Baseline & grandfathering (gate new findings only)

As a **maintainer adopting the gate over existing debt**,
I want to accept today's findings in a committed, expiring baseline and block only new ones,
So that day-one debt doesn't force disabling the gate — and nothing is silently suppressed (FR39 — D12).

**Acceptance Criteria:**

**Given** `--baseline .warden-baseline.yaml` (committed, schema-validated — malformed → typed `config-validation` error, never a guess), **When** the scan runs, **Then** findings whose **stable finding IDs** (the full finding-ID grammar — 1.1's three families **plus 6.1's license/currency families**; the same key waiver matching uses) appear in the baseline do not block; **NEW findings gate normally**; every applied baseline entry is **echoed in the report** carrying the 6.1 **suppression rung-discriminator** marking it `baseline` (vs `waiver`) — loud, `bypassed`-style; C0 holds: a baselined run can never render `clean`, and the baseline can never mask an `error`.

**Given** a baseline entry past its `expires_at` (waiver-identical semantics), **When** the scan runs, **Then** the finding **re-blocks** until fixed or re-accepted. **And** the tool only ever **reads** the baseline (NFR-R3.1/S4); `--baseline-emit` prints a candidate stanza for the human to commit — the tool never writes the repo. **And** baseline entries are a **second input to 3.2's suppression engine** — one engine, no parallel suppression path; baseline + waiver interaction is deterministic (waiver wins where both match — one suppression, echoed once, discriminated per 6.1).

### Story 6.9: Fix-PR actuator (opt-in remediation PRs)

As a **platform engineer running the gate at fleet scale**,
I want findings to open remediation PRs automatically when I opt in,
So that the gate drives fixes, not just red builds (FR40 — D12).

**Acceptance Criteria:**

**Given** `--open-fix-prs` with forge credentials provided via environment (never flags), **When** the verdict has been composed (exit code fixed), **Then** `cli.py` — the sole invoker — runs the actuator, **then** assembles + emits the final report including the `actuation` section (6.1's slot; content in the NFR-R3.2 volatile-field set): order = compose verdict → actuate → assemble → emit. PRs open via the forge API — security findings → upgrade-to-fixed-version PRs; hygiene unused-dependency findings → removal PRs — with the finding ID + report excerpt in the PR body. **And** the scanned working tree is **never written** (NFR-R3.1 asserted by the harness); the actuator is the **only** component permitted forge egress, and the C0c socket-deny carve-out applies **only to the real path under the flag** (landed in this story, never a global loosening), inert without the flag.

**Given** `--fix-prs-dry-run`, **When** the actuator runs, **Then** it shares the real code path up to the egress seam, writes its intent into the same `actuation` report section (stdout stays ONE pure document, NFR-I3), and **opens no sockets** (the carve-out does not apply to dry-run). **And** a failed PR-open is recorded in the `actuation` section + stderr — **never an FR20 rung**; verdict, status, and exit code unchanged. **And** duplicate protection: an existing open PR for the same finding ID is detected and skipped, never re-opened.

### Story 6.10: Amendment design spike — finding-ID families, verdict encoding, rung-discriminator & fold semantics (decision record)

As the **owner of the one sanctioned schema amendment**,
I want the amendment's unspecified shapes pinned in a decision record before 6.1 freezes them,
So that the HARD-gate story is a mechanical schema bump, not design work on the critical path (the story-1.4 spike precedent).

**Acceptance Criteria:**

**Given** the 6.1 scope list, **When** the spike completes, **Then** a committed decision record (planning-artifacts) pins: the **license/currency finding-ID family grammars** (single-line, colon-delimited, injective — same rules as the three shipped families) and the **typed verdict encoding** (schema-validated fields policy/waivers/baselines key on); the **suppression rung-discriminator** shape (a closed `baseline | waiver` marker on echoed suppressions); and the **Gap-B merge/fold table** for every new `Component` field (conservative C0 semantics per field, `_merge_group`/`_fold_bare` positions named).

**Given** the decision record, **When** 6.1 executes, **Then** 6.1 implements it without new design decisions — 6.1 remains the sole schema writer and the HARD gate (one amendment, one bump; this spike changes no code and no schema).



## Epic 7: One provenance trail, one eligibility answer

**Spec binding.** Decomposes `spec-package-inventory-eligibility` CAP-1..3 (2026-08-22;
sibling same-name dream = pattern reference only; FABRIC corpus Apache-2.0 with notices).

### Story 7.1: SourceContract adapters + the identity API
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-package-inventory-eligibility CAP-1
**Given** two heterogeneous evidence sources **Then** each ingests through a pluggable
fetch/parse/validate/ingest adapter (feeds.py's shape generalized) without touching the
union core, and the Component identity API (PEP-503-canonical, purl-derived) collapses
`scikit_learn`/`sklearn` to one identity — adapter-facing, standalone.

### Story 7.2: The eligibility union carries its provenance
**Type:** feature • **Effort:** M • **Deps:** S-7.1 • **FR/AD:** spec-package-inventory-eligibility CAP-2
**Given** required-authority sources (config-driven; default decided here) **Then** the
union computes `eligible-union`/`observed-in-use`/`flagged-for-review` — distinct from the
per-project Status rungs — with every result carrying ProvenanceEntry trails reproducible
from provenance alone.

### Story 7.3: CycloneDX out, the corpus in
**Type:** feature • **Effort:** S • **Deps:** S-7.2 • **FR/AD:** spec-package-inventory-eligibility CAP-3
**Given** sbom.py's renderer + purl discipline **Then** output is deterministic CycloneDX,
and FABRIC's 13-archetype × 6-format manifest corpus lands as fixtures (notices kept)
exercising every adapter.

## Epic 8: A web face for the compliance factory

**Spec binding.** Decomposes `spec-compliance-factory-web-face` CAP-1..2 (FABRIC-shaped;
engines stay canonical, never reimplemented).

### Story 8.1: Upload runs the real engines, async
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-compliance-factory-web-face CAP-1
**Given** an uploaded manifest (safe-loader-only validation, the supported-format matrix)
**Then** a Celery job calls the EXISTING warden/atlas engines (keys-not-blobs — blobs
never transit broker/DB) and returns a job id that completes — host decision (platform-app
vs standalone) resolved here with a dated entry. **Consult (2026-08-22):** atlas's parked `spec-enterprise-data-models-and-apis` — if this face grows a queryable model/API, that pattern unparks INTO this chain.

### Story 8.2: Results render with derived progress
**Type:** feature • **Effort:** M • **Deps:** S-8.1 • **FR/AD:** spec-compliance-factory-web-face CAP-2
**Given** engine output **Then** SBOM + vuln/license/currency reports render byte-equal to
the CLI on the same input, and progress derives from phase position (`_phase_guard`
pattern — monotonic by construction, no phase chooses its own number).

## Canopy obligations (2026-08-24)

Phase 5 (`bmad-correct-course`, headless/express). Warden ledger is **complete at Epic 8**;
this section records Canopy convergence obligations — **no new warden epics**.

**Portal rename and URL move (steward-owned).** The shipped portal (`compliance_face` at
`/compliance/`, Epic 8) relocates under Canopy FR-9a/9b via steward **Story 19.1**
(`pyforge-steward` Epic 19): mount `/stations/warden/`, permanent redirect from
`/compliance/`, distribution `django-warden`, module `django_warden_fabric`, label
`warden_fabric`. Existing models stay; portal remains a projection (no second write path).
Warden planning artifacts naming `compliance_face` must still resolve after rename (S-19.1 AC).
This pass records the obligation only — **no rename in warden package code here**.

**Five-tier symmetry (warden):**

| Tier | Surface | Status |
|------|---------|--------|
| CLI | `pyforge-warden` | Shipped (Epics 1–7) |
| Web Portal | Epic 8 web face → `django_warden_fabric` | Shipped; move/rename = steward S-19.1 |
| MCP service | Host ASGI MCP face | Steward Epic 21 |
| Domain skill | Station SKF skill | **Warden Epic 10** (steward 29 = shape + reporter only) |
| Agent persona | Station persona | **Warden Epic 10** |

**Out of scope for warden:** chrome (`django-pyforge`), FastAPI service ports, second dashboard
stack — all Canopy/steward concerns.

**Pointers:** `sprint-change-proposal-2026-08-24-canopy.md`; steward
`_bmad-output/projects/pyforge-steward/planning-artifacts/epics.md` Epic 19; deferred
`DW-CANOPY-2026-08-24`.

## Operating-model obligations (2026-08-24)

Estate-wide bind from Unifying Strategy Grounding (hooks/plugins principle + Q1–Q8)
and steward `sprint-change-proposal-2026-08-24-operating-model.md` (**§6 revisited**).
**Hooks and plugins (canopy:AD-21):** as far as possible every layer is replaceable —
the process owns hook specifications; a plugin implements or replaces a layer without
a fork. Kedro
[architecture overview](https://docs.kedro.org/en/stable/getting-started/architecture_overview/)
*names* the split; it does not require this station to be a Kedro project. Warden owns
PR-gate hook specs (Q8). This station owns its process hooks.

**Always / Never (every station):**
- Five-tier completeness is the **03** shape. 01/02 stay spec+script or spec+skill.
- Guildhall / switcher must not tile `work_class` 01 or 02 as a station.
- Golden Path: humans, CI, and agents invoke the same Pixi task names.
- CloudEvents: `spec_id` + git sha + SBOM purl; Jira optional; never fail for a missing key.
- Path B = Agent Canopy + this station's persona. Tachyon = production LLM provider adapter.
- Lane 2 = HTMX; station compute = FastAPI. No station-local DRF JSON:API on the portal.
- Design station processes as hook specs + plugins (canopy:AD-21). Do not fork a process to swap a vendor.
- **Never** a competing PR quality-gate verdict. Quality scanners register as **Warden plugins**.
- Scorecard measures are unpublished (human + agent + team; draft later). Do not optimize to invented metrics.

**Warden-local:** This station **owns the PR-gate hook specifications** (Stories **9.1–9.3**). Scanner plugins (Sonar, Checkmarx, Black Duck, GHAS, profile-local, and today's OSV/deptry/license/currency engines) implement those hooks. A missing named scanner is not a failed Warden run.

**Pointers:** `change-history/sprint-change-proposal-2026-08-24-operating-model.md`;
`change-history/sprint-change-proposal-2026-08-24-hook-specs.md`;
steward `sprint-change-proposal-2026-08-24-hook-specs.md`; `DW-OM-2026-08-24`;
`change-history/sprint-change-proposal-2026-08-25-station-skill-portal.md`.

## Epic 9: PR-gate hook specs; scanners are plugins

First concrete spec-pyforge-unifying-strategy:CAP-18 retrofit. **Depends on steward S-32.1** (`pyforge-core` registration).
Does not reopen Epics 1–8 engines as a rewrite — wrap them as default plugins. **canopy:FR-44.**

### Story 9.1: Warden publishes the PR-gate hook book

As a scanner author,
I want named PR-gate hook points on the shared registration API,
So that I implement a plugin instead of forking Warden.

**Type:** feature • **Effort:** L • **Deps:** steward:S-32.1 • **FR/AD:** canopy:FR-44 • canopy:AD-21
**Given** the canopy:FR-43 contract **When** this story completes **Then** Warden documents hook specs for scan / aggregate / verdict (or equivalent named points)
**And** plugins register through `pyforge-core`, not a Warden-only second loader
**And** the Warden verdict remains the only PR quality-gate pass/fail

### Story 9.2: Current scanners become optional plugins

As an operator,
I want today's engines and commercial scanners as plugins,
So that enabling Checkmarx is a profile choice, not a fork.

**Type:** feature • **Effort:** L • **Deps:** S-9.1 • **FR/AD:** canopy:FR-44
**Given** shipped Warden scanners **When** they are extracted **Then** each registers as a plugin; today's set is the default plugin bundle
**And** Checkmarx, Sonar, Black Duck, GHAS (and profile-local tools) are optional plugins, not required for a Warden run

### Story 9.3: Default Warden stays green without Checkmarx

As CI,
I want a default Warden invocation to pass when no named commercial scanner is installed,
So that a missing Checkmarx plugin is not a failed gate.

**Type:** chore • **Effort:** S • **Deps:** S-9.2 • **FR/AD:** canopy:FR-44 • Q8
**Given** a fixture with no Checkmarx (or other named commercial) plugin **When** default Warden runs **Then** the process is green unless Warden's own engines fail
**And** a test **fails** if absence of a named optional plugin is treated as a Warden failure

## Epic 10: Warden owns its skill, persona, and one portal job

Existing HTMX lists on local models stay. This epic adds station-owned SKF+persona and **one MCP-backed action** through PortalClient. Does **not** copy Canopy 18–30.

### Story 10.1: SKF domain skill and BMAD persona for warden

As an autonomous agent,
I want a warden SKF skill from `pyforge-warden/` and a `bmad-agent-warden` persona,
So that Path B uses CAP-5 grammar and CAP-4 MCP only.

**Type:** feature • **Effort:** L • **Deps:** S-9.3 • **FR/AD:** canopy FR-37, FR-38 • canopy:AD-17
**Given** steward 29 proved the shape **When** this story completes **Then** SKF compiles from `src/shared/packages/pyforge-warden/` if missing
**And** the persona uses only `pyforge warden …` and `POST /stations/warden/mcp`
**And** `conda-forge-expert` is not replaced
**And** the persona does not publish a second PR-gate verdict

### Story 10.2: First portal slice — start/get one audit

As a compliance operator,
I want `/stations/warden/` to start one audit and retrieve it after disconnect,
So that the portal uses the host MCP face instead of only local ORM lists.

**Type:** feature • **Effort:** M • **Deps:** S-10.1 • **FR/AD:** canopy FR-10, FR-12 • canopy:AD-7
**Given** an authenticated warden-role session **When** the operator starts an audit from HTMX **Then** `start`/`get` go through PortalClient only
**And** no raw HTTP, no `pyforge.*` under `src/platform/`, no chrome copy

## Epic 11: Two advisory lenses beside the gate

**Spec binding.** The warden-side relays of `spec-bmad-suite-lifecycle` (Dream
`docs/dreams/bmad-suite-lifecycle.md`, 2026-09-06): `bmad-os-review-pr` / `bmad-os-findings-triage`
(CAP-3) and TEA's `tea-test-review` (CAP-4) as advisory findings. **HARD boundaries:** Warden's
gate stays the sole PR verdict — a lens produces `warn`-severity findings and never moves the exit
code or the seven-rung status (lifecycle spine suite:AD-4; `spec-pyforge-warden` no-competing-verdict
invariant, test-enforced by 9.3); steward 46.2 / 46.3 install the tools first.

### Story 11.1: `bmad-os-review-pr` and `findings-triage` are warden-wielded advisory lenses
**Type:** feature • **Effort:** S • **Deps:** — (after steward 46.2 — cross-station: ledger `blocked`, suite:AD-10) • **FR/AD:** spec-bmad-suite-lifecycle CAP-3 • suite:AD-2, suite:AD-4
**Surface:** `.claude/skills/bmad-agent-warden/SKILL.md` (routing), the register § 2 row (AGENTS.md carries one pointer line to the register, placed once by `bmad-project-context` — never per-skill lines, suite:AD-2/suite:AD-11), `adoption-register.md` § 2 rows, one hook-book test asserting the lens cannot alter the composed status
**Given** the two skills installed **When** the warden persona routes PR review depth to `bmad-os-review-pr` and finding consolidation to `bmad-os-findings-triage` **Then** their outputs surface as non-`Finding` advisory notes (no schema bump to the frozen five families — suite:AD-4; a versioned `advisory:<tool>:<subject>` family only if the note proves insufficient), a test proves `compose()` never sees them, the register names warden as sole wielder, and CLAUDE.md is untouched

### Story 11.2: `tea-test-review` is a warden advisory finding
**Type:** feature • **Effort:** S • **Deps:** — (after steward 46.3 — cross-station: ledger `blocked` + refuse when the suite:AD-9 roster lacks `tea`, suite:AD-10) • **FR/AD:** spec-bmad-suite-lifecycle CAP-4 • suite:AD-4
**Surface:** warden hook book (`pyforge.core.hooks` plugin bundle: one advisory scanner wrapping the `tea-test-review` pixi task), `tests/`, `--doctor` output
**Given** the pixi task from steward 46.3 **When** the advisory scanner runs it against the PR diff **Then** the score and findings appear under `--doctor` / the advisory section, the exit code is unchanged whatever the *score*, a fixture PR below `--min-score` still composes the same rung, and the scanner is fail-open ONLY when the suite:AD-9 roster carries `tea` but its binary is merely unreachable on this process's PATH; when the suite:AD-9 roster lacks a `tea` entry entirely (`steward provision --module tea` never ran here) the scanner refuses per suite:AD-10 — `run_tea_test_review` raises `TeaRosterMissingError`, and `cli.py` records it as a `config-validation` error (a real ERROR rung, exit code moved) rather than a silent pass. Resolved 2026-09-07, DW-FU-11-2 — see `tea_advisory.py`'s module docstring for the full rationale.

### Story 11.3: The TEA advisory spawns through `engines.py`, like every other subprocess

As the warden maintainer who holds the spine's rule that `engines.py` is the only module that spawns subprocesses,
I want the TEA advisory's runner to spawn through an `engines.py` entry point, and a meta test that reds any second spawn site,
So that every process warden starts runs under `_engine_env()` and a new spawn site cannot land unnoticed.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-bmad-suite-lifecycle CAP-4 (Story 11.2 shipped `tea_advisory.py`; folded 2026-09-17 into pyforge-steward:CAP-33) • spine § Boundary contracts (Security boundary: `engines.py` is the only module that spawns subprocesses, always via `_engine_env()`) • suite:AD-4, suite:AD-10 and spec-pyforge-warden CAP-23 unchanged • reopens Epic 11 (doctor Story 41.5) • Dream 2026-10-07 (subprocess seam)
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py` (a TEA entry point over `_engine_env()`, beside `run_pixi_lock`), `src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py` (`_default_runner` calls it; the `subprocess` import and the `TeaRunner` annotation's `subprocess.CompletedProcess` go; docstrings that name `subprocess.run`), `src/shared/packages/pyforge-warden/tests/unit/test_tea_advisory.py` (the Story 13.1 argv test patches the engines seam instead of `tea_advisory.subprocess`), a new `src/shared/packages/pyforge-warden/tests/meta/test_subprocess_sole_site.py`
**Spec:** `planning-artifacts/specs/spec-11-3-the-tea-advisory-spawns-through-engines-py-like-every-other-subprocess.md`
**Given** `tea_advisory.py` importing `subprocess` (`:62`) and its `_default_runner` calling `subprocess.run` itself (`:150-:174`) since Story 11.2 (2026-09-07), while the spine's security boundary names `engines.py` the only spawn site (measured on `8ef4a6aa79`: only `engines.py:91` and `tea_advisory.py:62` import `subprocess`; the spine's § Currency reconciliation — 2026-10-07 records the divergence)
**When** the advisory runs the real `tea-test-review` binary
**Then** it spawns through an `engines.py` entry point that runs `_engine_env()`: an argv list with no shell, `NO_COLOR=1`, `stdin=DEVNULL`, the advisory's 1800 s timeout, and a typed `ErrorRecord` for a missing binary, a timeout or an OS failure; the `--json` verdict and the markdown report land in scratch space, never in `target`; and `tea_advisory.py` imports `subprocess` in no form
**And** a meta test AST-scans every `pyforge.warden` module except `engines.py` and fails on an import of `subprocess` (any form) or a call to `os.system`, `os.popen` or `asyncio.create_subprocess_exec` / `create_subprocess_shell`; it passes on the fixed tree, fails on a synthetic violation, and fails when `tea_advisory.py` is restored to `8ef4a6aa79` (mutation)
**And** the advisory behaves as today: exit 0 and 1 are trusted, any other exit, a timeout, or a missing or garbled `--json` is `ran=False`; a roster without `tea` raises `TeaRosterMissingError`; the base is `refs/remotes/origin/main`; the injected `runner` keeps its `(target, json_path)` shape and the existing fakes; no TEA version range is added; `pixi run --frozen -e pyforge-warden pyforge-warden-test` green

## Epic 12: A promotion gate that has seen what it ships

**Spec binding.** Decomposes `spec-golden-path-conda-blind-spot` CAP-1..5 (Dream
`docs/dreams/golden-path-conda-blind-spot.md`; Spec flipped `draft` → `ready` 2026-09-09
when the operator answered all five open questions — fleet readiness decision batch
`_bmad-output/projects/pyforge-steward/planning-artifacts/research/fleet-readiness-decision-batch-2026-09-09.md`
§ 2.3 C9). **The five answers are baked into the ACs below; they are not story-time
decisions any more.** Reuse the two already-accepted designs — `spec-2-1`'s
verified-confidence conda→pypi map and the Story 1.4 OSV-DB decision record
(`planning-artifacts/osv-db-offline-provisioning-decision.md`) — and do not re-derive
matching or staleness semantics. **HARD boundary, unchanged:** Warden's verdict stays the
sole PR/promotion verdict; nothing here mints a second one, and the deploy verifier's
clean-only gate is never relaxed to make deploy pass.

**Story 12.1 is minted first, ahead of the CAPs it protects.** CAP-5's behaviour is already
true on `main` (`scripts/platform-deploy-verify-promotion.py:31`, shipped 2026-09-04 in
`1016f4e763`) but has **no regression guard**: no test file anywhere references that script
— only `.github/workflows/platform-ci.yml`, `.github/workflows/platform-deploy.yml` and
`scripts/platform-ci-local.sh`. It is currently the only thing making the deploy pipeline
fail-closed, and it is three unprotected lines.

### Story 12.1: Regression test — the promotion verifier's clean-only refusal cannot be removed silently
**Type:** test • **Effort:** S • **Deps:** — • **FR/AD:** spec-golden-path-conda-blind-spot CAP-5 (guard half) • readiness batch warden-B6 / D-1
**Surface:** a new test exercising `scripts/platform-deploy-verify-promotion.py` + the lane that runs it. **One decision the story owns:** which suite hosts it — `src/platform/tests/` (the script's own neighbourhood, already run by `platform-ci.yml`, a steward-owned path that needs the `maintenance` label) or `src/shared/packages/pyforge-warden/tests/integration/` (warden-owned, but the script is not warden's file). Pick one, state why, do not create a third lane.
**Given** the verifier as it stands on `main` **When** the test suite runs **Then** a promotion record whose `warden_status` is `indeterminate`, `warn`, `fail`, or absent is REFUSED with a non-zero exit, a record whose status is `clean` is ACCEPTED, and the refusal message names the driver finding id
**And** the test fails if the `!= 'clean'` comparison is deleted, weakened to a truthiness check, or turned into a warning — proven by exercising the verifier itself, not by asserting on its source text
**And** the test runs in a lane that already gates PRs (a test nothing schedules is the DW-5-2-5 shape, not a guard)
**And** no second promotion verdict is introduced anywhere: the test asserts the existing gate, it does not compute one

### Story 12.2: Environment-scoped lockfile extraction
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-golden-path-conda-blind-spot CAP-1
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/extract/lockfiles.py` (`PixiLockExtractor`), `cli.py` flag surface, warden tests
**Given** a multi-environment `pixi.lock` **When** the extractor is constructed with `environment: str | None` and `platform: str | None` and driven by the two CLI flags `--pixi-environment` / `--pixi-platform` **Then** scanning this repo's root `pixi.lock` scoped to `python-agent-platform` / `linux-64` yields the same set as that environment's `packages.linux-64` list in the lock — count, names and versions — with no other environment's exclusive packages
**And** `None` / `None` keeps today's union behaviour exactly (the answered question: the unscoped union STAYS the default for other callers; it is never an error), and emits a structured WARNING naming the environment count when the lock resolves more than one
**And** the platform defaults to the host ONLY for interactive use — CI passes both flags explicitly, because a host default would silently produce a different closure on an arm64 runner
**And** this is not a general multi-environment selector for every future caller (Spec Non-goal): one named environment, one platform

### Story 12.3: The promotion scans the shipped closure
**Type:** feature • **Effort:** M • **Deps:** S-12.2 • **FR/AD:** spec-golden-path-conda-blind-spot CAP-2
**Surface:** `scripts/platform-golden-path-promotion.sh`, the `golden-path-promotion` job in `.github/workflows/platform-ci.yml`
**Given** Story 12.2's selector **When** `golden-path-promotion` runs **Then** it scans the resolved `python-agent-platform` environment out of the root `pixi.lock` — the thing actually built into the image — and the scratch-dir staging of a bare `pixi.toml` is GONE, not merely bypassed
**And** the promotion record's components equal the CAP-1 set, and every component carries a locked version (no `NO_VERSION` arising from an unresolved manifest)
**And** the script's own comment explaining why it scanned a bare manifest is removed with the workaround it described

### Story 12.4: The offline OSV database is provisioned in CI
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-golden-path-conda-blind-spot CAP-3
**Surface:** the `golden-path-promotion` job in `.github/workflows/platform-ci.yml`; no warden package change is expected
**Given** the Story 1.4 decision record's §1 order **When** the promotion job runs **Then** provisioning is the osv-native `--download-offline-databases` route on the connected runner (the answered question — the conda-packaged-DB alternative does not exist yet and would be Mason work, not warden work), the DB is cached with `actions/cache` **keyed by the snapshot date**, and the daily key roll owns the refresh cadence — no human refresh owner
**And** `OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY` points at a populated `<cache>/osv-scanner/PyPI/all.zip` with a recorded `snapshot_at`, and the record's vulnerability axis reports assessed > 0
**And** a DB older than `db-max-age` (7 days, strict) or one without provenance routes the verdict to `indeterminate`, never `clean` — the Story 1.4 staleness semantics are reused, never re-derived
**And** provisioning stays an explicit, non-default CI step (NFR-S2): the scan itself never egresses silently

### Story 12.5: The verdict is honest and specific
**Type:** feature • **Effort:** M • **Deps:** S-12.3, S-12.4 • **FR/AD:** spec-golden-path-conda-blind-spot CAP-4
**Surface:** the promotion record's assembly path; warden report/coverage surfaces already frozen by Epic 6's 6.1 amendment
**Given** a scanned, provisioned promotion run **When** the verdict is composed **Then** `warden_status` is `clean` ONLY when the shipped closure's conda+pypi identity is scanned end to end, and anything short of that is `indeterminate` / `warn` naming the unassessed components and the reason (`UNMAPPED_ECOSYSTEM`, stale DB, missing DB) — never a permanent architectural `indeterminate`
**And** a deliberately pinned vulnerable version in that environment flips the record to a failing rung that names the finding
**And** there is **no coverage floor**: `--fail-under-coverage` is not added and `clean` alone is the gate — the Spec's first Constraint already forbids dropping an unresolvable component from the denominator, so a floor would be a second expression of the same rule and a second number to tune
**And** no component whose identity cannot be resolved is dropped to improve the percentage (the standing C0 guardrail)

### Story 12.6: Deploy gates on the verdict — preserve the clean-only promotion gate
**Type:** feature • **Effort:** S • **Deps:** S-12.1 • **FR/AD:** spec-golden-path-conda-blind-spot CAP-5
**Surface:** `scripts/platform-deploy-verify-promotion.py` (preserve, do not relax), `.github/workflows/platform-deploy.yml`
**Given** Story 12.1's guard in place **When** a digest is proposed for promotion **Then** the verifier refuses `indeterminate` / `warn` / `fail` and a missing record, accepts `clean`, and names the driver finding id — unchanged from `main`
**And** `clean` is the ONLY promotable rung: a `warn` verdict is never promotable, waiver or not (the answered question). Waivers still work — they compose UPSTREAM, inside warden, turning a waived finding's contribution into `clean` — but they are never a second, deploy-side override, because exactly one consumer decides promotion
**And** the two halves land together: the real verdict lands UNDER the gate, and the gate is never relaxed to make deploy pass

## Epic 13: The TEA advisory reviews the diff from the remote-tracking ref (spec-pyforge-warden CAP-23)

Minted 2026-09-27 (night) from the station Dream's entry of the same name, closing
`DW-warden-tea-advisory-short-base-2026-09-27` (found by doctor Story 31.1's review). **HARD boundary, unchanged:** the
TEA advisory stays advisory — a note, never a finding, a rung or the exit code.

### Story 13.1: The TEA advisory diffs from the remote-tracking ref
**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-23 • pyforge-steward:CAP-158 (the pixi task's half)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py` (`_TEA_DEFAULT_BASE_REF`, in `run_tea_test_review_engine`'s argv), `src/shared/packages/pyforge-warden/tests/unit/test_tea_advisory.py`. (amended 2026-11-01 in place: Story 11.3 moved the constant to `engines.py` as `_TEA_DEFAULT_BASE_REF` (`87cd4ecb5a` added it, `04d05c5d9f` removed it from `tea_advisory.py`); the line was minted naming `tea_advisory.py` (`_DEFAULT_BASE_REF`), EGM audit WAR-D-C3, WAR-D-R5)
**Spec:** `planning-artifacts/specs/spec-13-1-the-tea-advisory-diffs-from-the-remote-tracking-ref.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** the default runner about to shell out to `tea-test-review`
**When** it builds the command line
**Then** it passes `--base refs/remotes/origin/main`, so TEA's `<base>...HEAD` diff reads the remote past a local branch or tag named `origin/main`
**And** the fail-open (binary absent or erroring) and fail-closed (roster lacks `tea`) paths are unchanged, and `pixi run --frozen -e pyforge-warden pyforge-warden-test` is green

### Story 13.2: A TEA skip on a missing ref reaches the report

As a reader of a warden report with the TEA advisory enabled,
I want a TEA run that started and then skipped, such as one whose base ref is missing, to say so in the report,
So that a skipped review no longer looks the same as a scan with TEA never enabled.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-23; a fix, no new CAP • EGM audit 2026-11-01 (WAR-M-Z6, gap check narrowed to CAP-23) • operator ruling 2026-11-01
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py` (`TeaAdvisoryScanPlugin._contribute`, the `if not result.ran` return, about :350-351 at `03a7aff5d9`), `src/shared/packages/pyforge-warden/tests/unit/test_tea_advisory.py`
**Spec:** `planning-artifacts/specs/spec-13-2-a-tea-skip-on-a-missing-ref-reaches-the-report.md`
**Given** `WARDEN_OPTIONAL_SCANNERS=tea-test-review`, a suite:AD-9 roster that carries `tea`, and a runner that exits 2 because `refs/remotes/origin/main` does not exist (TEA's ENV_ERROR)
**When** `warden scan` runs
**Then** the report's `advisory` carries one `tea-test-review` record that names the skip and its `skipped_reason` (`tea-test-review exited 2 -- verdict not trusted`), with no score and no recommendation, and a run with TEA not enabled carries no TEA record
**And** the status and the exit code equal the same run with TEA disabled; the record is never a finding, a rung or the exit code; an absent binary still omits (Story 9.3) and a roster without `tea` still refuses loudly (`TeaRosterMissingError`)
**And** a memlog decision on spec-pyforge-warden records that an enabled run that skipped now reaches the report, superseding spec-11-2's "no note" row for that case (Story 11.2 is not edited), and CAP-23 success names the effect through a `bmad-spec` re-derive; `pixi run --frozen -e pyforge-warden pyforge-warden-test` is green
**Status:** done

## Epic 14: The fix-PR actuator finishes the fix on the estate's repos (spec-pyforge-warden CAP-24)

Minted 2026-09-28 from the station Dream's entry *the fix-PR actuator finishes the fix, SAST joins as a plugin, and
Warden scans the enterprise fleet* (the security-scanning intake, triaged under operator rulings of that date; ruling 1:
"finish Phase 4 on the estate's own repos, `local-recipes` and `python-foundry`, as draft PRs"). `actuator.py:21-23`
says the upgrade PR "does NOT compute a target version" and that "precise target resolution + manifest editing are
deferred"; `open_pull_request` commits an empty tree. **HARD boundaries:** the actuator stays post-verdict and never
moves a rung, the status or the exit code; the scanned tree is never written (a throwaway copy only); dry-run opens no
socket; pixi runs only on the real `--open-fix-prs` path, through `_engine_env()`; the `ComplianceReport` stays 1.1.0;
every story ships behind its flag (`spec-feature-flag-governance:CAP-1`).

### Story 14.1: The actuator resolves the lowest OSV-fixed release the estate's solver accepts
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-24 (FR-41) • spine § Currency reconciliation — 2026-09-28 Decision 1
**Flag:** `pyforge.warden.fix_target_resolution` (OFF: the upgrade proposal cites the advisory and the current version, as today)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/vuln.py` (every `fixed` candidate, not only the first), `src/shared/packages/pyforge-warden/src/pyforge/warden/interfaces.py` (`EngineResult` carries the candidates, additive and defaulted), `src/shared/packages/pyforge-warden/src/pyforge/warden/actuator.py` (target resolution; the solver seam), `src/shared/packages/pyforge-warden/src/pyforge/warden/fix_solver.py` (`resolve_fix_target`, `default_pixi_lock_solver`), `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py` (pixi through `_engine_env()` with a tested version range), `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py` (threads the candidates to the actuator), `src/shared/packages/pyforge-warden/tests/unit/test_actuator.py`, `src/shared/packages/pyforge-warden/tests/unit/test_fix_target_resolution.py`, `src/shared/packages/pyforge-warden/tests/unit/test_fix_solver_seam.py`, `src/platform/config/flags.json` (the key, default off) (amended 2026-11-01 in place: the resolver and the default solver landed in `fix_solver.py`, which the line did not name; every path written in full, EGM audit WAR-D-C3)
**Spec:** `planning-artifacts/specs/spec-14-1-the-actuator-resolves-the-lowest-osv-fixed-release-the-estate-s-solver-accepts.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** a `vuln:` finding whose advisory lists `fixed` events 1.2.3 and 1.3.0 for the scanned package at 1.2.0
**When** the actuator plans the upgrade
**Then** the candidates are every `ECOSYSTEM`/`SEMVER` `fixed` event of the matching `affected[]` entry at or above the current version, ascending, and the target is the first the solver seam accepts (a fixture solver that refuses 1.2.3 yields 1.3.0)
**And** under `--fix-prs-dry-run` no solver runs and no socket opens: the payload names 1.2.3 with `solver: not-run`, and the socket-guard stays green
**And** a resolve that finds no acceptable candidate is a `failed` outcome in `actuation`, never a rung or an exit code; with the flag OFF the proposal is exactly today's

### Story 14.2: The actuator edits the manifest and re-solves the lock in a throwaway copy
**Type:** feature • **Effort:** L • **Deps:** S-14.1 • **FR/AD:** spec-pyforge-warden CAP-24 (FR-41) • spine § Currency reconciliation — 2026-09-28 Decision 1
**Flag:** `pyforge.warden.fix_manifest_edit` (OFF: the PR carries no diff, as today)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/actuator.py` (the edit plan), a new `src/shared/packages/pyforge-warden/src/pyforge/warden/manifest_edit.py` (a field-scoped edit of `pixi.toml`, `pyproject.toml` and recipe requirement lines; no template rendering), a new `src/shared/packages/pyforge-warden/src/pyforge/warden/manifest_fixup.py` (`prepare_manifest_fix`: the `mkdtemp` copy, the edit and the re-solve), `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py` (the `pixi lock` re-solve through `_engine_env()`), `src/shared/packages/pyforge-warden/tests/unit/test_manifest_edit.py`, `src/shared/packages/pyforge-warden/tests/unit/test_manifest_fixup.py`, `src/platform/config/flags.json` (amended 2026-11-01 in place: the copy, the edit and the re-solve landed in `manifest_fixup.py`, which the line did not name, and "warden tests" are the two files named; every path written in full, EGM audit WAR-D-C3)
**Spec:** `planning-artifacts/specs/spec-14-2-the-actuator-edits-the-manifest-and-re-solves-the-lock-in-a-throwaway-copy.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** Story 14.1's target and the manifest that declares the dependency
**When** the actuator prepares the fix
**Then** it copies the repo into a `mkdtemp` (`0700`) directory, edits only the declaring requirement to the target floor, and re-solves the lock there when the repo has one
**And** the scanned tree is byte-identical after the run and the copy is gone after success and after a forced failure
**And** an edit that cannot be scoped to one requirement, or a re-solve that fails, is a `failed` outcome in `actuation`, never a rung or an exit code

### Story 14.3: The actuator opens the fix as a draft PR on an estate repo
**Type:** feature • **Effort:** M • **Deps:** S-14.2 • **FR/AD:** spec-pyforge-warden CAP-24 (FR-41)
**Flag:** `pyforge.warden.fix_draft_pr_estate` (OFF: today's empty-tree PR)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/actuator.py` (`GitHubForgeClient.open_pull_request`: blobs and a tree from the Story 14.2 diff, `draft: true`; the estate allowlist), `tests/unit/test_actuator.py`, `src/platform/config/flags.json`
**Spec:** `planning-artifacts/specs/spec-14-3-the-actuator-opens-the-fix-as-a-draft-pr-on-an-estate-repo.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** Story 14.2's edited manifest and re-solved lock, and a forge repo of `rxm7706/local-recipes` or `rxm7706/python-foundry`
**When** the actuator runs with `--open-fix-prs`
**Then** the diff arrives as one commit on a `warden/fix/` branch behind a **draft** PR, through the Git Data endpoints only
**And** a repo outside the estate allowlist gets no manifest-edit PR (recorded as `skipped` in `actuation`), and the existing dedup (`existing_open_pr`, the 422 branch-exists skip) is unchanged
**And** a failed PR-open is captured in `actuation` and never changes the status or the exit code

### Story 14.4: The default solver shares the manifest edit path and is bounded

As the operator who turns on the fix-PR actuator's real path,
I want the default pixi-lock solver to probe each candidate through the same manifest edit the fix makes, under a candidate cap and a total budget, and under the workspace's own pixi,
So that a real `--open-fix-prs` run works on the estate's own manifests and can never run unbounded.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-24 (FR-41); a fix, no new CAP • EGM audit 2026-11-01 (WAR-D-C2, WAR-D-R1, WAR-M-D5; cluster WAR-CL-7) • closes DW-warden-14-1
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/fix_solver.py` (`resolve_fix_target`'s candidate loop, about :121-131 at `03a7aff5d9`; `_probe_pixi_toml_floor` and `default_pixi_lock_solver`, about :152-178), `src/shared/packages/pyforge-warden/src/pyforge/warden/manifest_edit.py` (`edit_requirement_to_floor`; `_edit_pixi_toml`'s last pattern, about :49-56), `src/shared/packages/pyforge-warden/src/pyforge/warden/manifest_fixup.py` (`prepare_manifest_fix`, the edit path the probe shares), `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py` (`PIXI_VERSION_RANGE` :174, `PIXI_LOCK_TIMEOUT_SECONDS` :177), `src/shared/packages/pyforge-warden/tests/unit/test_fix_solver_seam.py`, `src/shared/packages/pyforge-warden/tests/unit/test_manifest_edit.py`, `scripts/pixi_version_registry.py`, `_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md` (DW-warden-14-1)
**Spec:** `planning-artifacts/specs/spec-14-4-the-default-solver-shares-the-manifest-edit-path-and-is-bounded.md`
**Given** fixture repos that declare the vulnerable package in `pixi.toml` as a bare key (`pkg = ">=1.0"`), with a trailing comment, and on a last line with no final newline, and in a `pyproject.toml` and a recipe, with `run_pixi_lock` stubbed
**When** the default solver probes a candidate
**Then** it edits its copy through `manifest_edit.edit_requirement_to_floor` (the path `prepare_manifest_fix` uses), so every form is probed rather than rejected; the edit keeps the quotes before a trailing comment and keeps the file's final newline, or its absence, and the result parses as TOML
**And** the candidate list is capped and a total solve budget bounds the loop; an overrun is a `failed` outcome in `actuation`, never a rung or an exit code; `PIXI_LOCK_TIMEOUT_SECONDS` is configurable; the per-candidate copy skips `.pixi/` and `.git`
**And** `PIXI_VERSION_RANGE` admits the workspace pixi (0.81.0 today, which `<0.81` excludes), and a test or a `scripts/pixi_version_registry.py` entry ties it to `pixi.toml`'s `requires-pixi` so it cannot drift silently; an opt-in integration test runs the real `pixi lock`; DW-warden-14-1 closes with a `resolution:` naming this story and a cited `verified:` line; a memlog decision on spec-pyforge-warden names the bound, and CAP-24 success names it through a `bmad-spec` re-derive; `pixi run --frozen -e pyforge-warden pyforge-warden-test` is green
**Status:** done

## Epic 15: SAST joins as an optional plugin: opengrep with estate-owned rules (spec-pyforge-warden CAP-25)

Minted 2026-09-28 from the same Dream entry (ruling 3 and the rejections: CodeQL's CLI licence covers private code only
with a GitHub Code Security licence, so opengrep, LGPL-2.1, takes the SAST slot with rules the estate owns). **HARD
boundaries:** SAST results are advisory notes (suite:AD-4, the TEA lens's shape) — never a `Finding`, a rung, a status
or an exit code, and never a published verdict; no rule is fetched from a registry; the `ComplianceReport` stays 1.1.0;
an absent binary is omit-not-error (Story 9.3).

### Story 15.1: Opengrep is an optional SAST scanner that informs, never publishes, the verdict
**Type:** feature • **Effort:** M • **Deps:** — (cross-station: mason Story 21.4 ships the opengrep conda package; ledger `blocked` until the operator flips it) • **FR/AD:** spec-pyforge-warden CAP-25 (FR-42) • suite:AD-4
**Flag:** `pyforge.warden.sast_opengrep` (OFF: `opengrep` is not a selectable optional scanner, as today)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/scanner_plugins.py` (`opengrep` beside `ghas`), a new `src/shared/packages/pyforge-warden/src/pyforge/warden/sast.py` (argv, result-to-note mapping), `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py` (opengrep through `_engine_env()` with a tested version range), `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py` (the flag-OFF filter), a new `src/shared/packages/pyforge-warden/src/pyforge/warden/data/sast-rules/` (the estate's rules), `src/shared/packages/pyforge-warden/pixi.toml` (the run-dependency range, :58), `pixi.toml` / `pixi.lock` / `environment.yaml` (the warden feature), `src/shared/packages/pyforge-warden/tests/unit/test_sast_opengrep.py`, `src/shared/packages/pyforge-warden/tests/meta/test_engine_version_range_sync.py`, `src/platform/config/flags.json` (amended 2026-11-01 in place: the run-dependency range sits in the package's `pixi.toml` at :58 and not in its `pyproject.toml`, which the line named; the CLI's flag filter and the two test files are named; every path written in full, EGM audit WAR-D-C3)
**Spec:** `planning-artifacts/specs/spec-15-1-opengrep-is-an-optional-sast-scanner-that-informs-never-publishes-the-verdict.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** `WARDEN_OPTIONAL_SCANNERS=opengrep` and a fixture repo that trips an estate rule
**When** `warden scan` runs
**Then** the report's `advisory` carries a note naming the tool, rule id, path, line and severity, and the status and exit code equal the same run with the scanner disabled
**And** the invocation names only the local rules path (no registry config, no metrics), so the socket-guard stays green
**And** an absent binary leaves a default run green (Story 9.3's test), and CodeQL appears nowhere

### Story 15.2: Opengrep runs estate-authored rules, and its offline flags are pinned by test

As the operator who enables opengrep on the PR-gate hook book,
I want warden to ship estate-authored SAST rules, and a test that pins opengrep's telemetry-off argv and environment,
So that the SAST scanner detects real patterns and its offline posture cannot regress silently.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-25 (FR-42); a fix, no new CAP • EGM audit 2026-11-01 (WAR-M-C4, WAR-D-C6, WAR-M-D6's CAP-25 half; cluster WAR-CL-10)
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/data/sast-rules/` (the estate rules; `planted-opengrep-match.yaml` leaves for the tests' fixtures), `src/shared/packages/pyforge-warden/tests/fixtures/` (the planted rule, and one tripping fixture per estate rule), `src/shared/packages/pyforge-warden/src/pyforge/warden/sast.py` (`bundled_sast_rules_dir`), `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py` (the opengrep argv and env, about :465 and :502-503 at `03a7aff5d9`), `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py` (the flag-OFF filter, about :1334-1335), `src/shared/packages/pyforge-warden/tests/unit/test_sast_opengrep.py` (`test_opengrep_engine_argv_capture`, `test_cli_filters_opengrep_when_flag_off`)
**Spec:** `planning-artifacts/specs/spec-15-2-opengrep-runs-estate-authored-rules-and-its-offline-flags-are-pinned-by-test.md`
**Given** the package's `data/sast-rules/`, which today holds only the planted test marker `planted-opengrep-match.yaml`, so a production run detects nothing
**When** the story lands
**Then** the bundled rules are estate-authored rules drawn from the Spec's constraints (`subprocess` with `shell=True`, unsafe `yaml.load`, `eval`/`exec`), each with a fixture that trips it, and the planted marker sits under the tests' fixtures, every test that used it passing `rules_dir`
**And** `test_opengrep_engine_argv_capture` captures `kwargs["env"]` and asserts `--disable-version-check`, `SEMGREP_SEND_METRICS=off` and `OPENGREP_ENABLE_VERSION_CHECK=0`, so dropping any one turns it red
**And** `test_cli_filters_opengrep_when_flag_off` drives `warden scan` with `WARDEN_OPTIONAL_SCANNERS=opengrep` and the flag off, and pins what the code does today (opengrep stripped, no error); the advisory notes never change the status or the exit code; CAP-25 success names the telemetry-off argv and env through a `bmad-spec` re-derive; `pixi run --frozen -e pyforge-warden pyforge-warden-test` is green
**Status:** done

## Epic 16: Warden scans the enterprise fleet, one verdict per repo (spec-pyforge-warden CAP-26)

Minted 2026-09-28 from the same Dream entry (ruling 2: "scan the enterprise fleet on GitHub Enterprise … every fleet
fix is queued as a proposal, and it opens as a PR only after the operator approves it"). It lifts two Non-goals,
*Fleet aggregation* and *Non-Python osv-scanner ecosystems* (the Spec's Non-goals are re-rendered). **HARD
boundaries:** one `warden scan` verdict per repo and no fleet-level verdict — a job status (pending, running, succeeded,
failed) is never a verdict, and nothing is ever CLEAN or VULNERABLE; the fleet lives in `django-warden` on the
`ComplianceJob` pattern (spine § Currency reconciliation — 2026-09-28 Decision 2), never a FastAPI/SQLAlchemy service
and never gitgres; no webhook; nothing auto-opens on a fleet repo; GHE credentials come from Steward.

**Amended 2026-10-11 (operator rulings; the Spec memlog records them, with the target's names redacted).** The
inventory's fleet is an operator-designated **github.com** organisation, not a GitHub Enterprise host. github.com is
the designated host, not a stand-in. The inventory reads through the operator's existing `gh` login at run time, and
no token is copied into `steward keys` or any file; steward Story 75.1 stays on main as the path for a future GitHub
Enterprise target. This repository is public, so no tracked file names the organisation, its repositories or its
projects. The names live in a gitignored local config, the exports are gitignored, and tests use fictional fixtures.
Story 16.1 is re-scoped (key kept, title changed) and Story 16.5 adds the items of the operator-designated GitHub
Projects. The rest of the HARD boundaries stand. The inventory is read-only: `GET` for REST and `query` for GraphQL.

### Story 16.1: Warden inventories an operator-designated GitHub organisation's repos
**Type:** feature • **Effort:** M • **Deps:** — (steward Story 75.1 no longer required, 2026-10-11) • **FR/AD:** spec-pyforge-warden CAP-26 (FR-43) • spine Decision 2 • re-scoped 2026-10-11 (operator rulings)
**Flag:** `pyforge.warden.fleet_inventory` (OFF: the inventory action is listed as disabled and refuses)
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/` (`fleet.py` the github.com listing over an injectable GET-only client and the `gh`-login credential provider, `tasks.py` a keys-not-blobs Celery task, `management/commands/warden_fleet_inventory.py`, the portal action, the JSON inventory export; `models.py` and a `0004` migration only if `FleetRepo` changes), `src/platform/db/changelog/changes/` and `src/platform/db/sqlmigrate-map.yaml` (a covering changeset only with a migration), `src/platform/tests/` (the warden fabric tests, the gitignore and leak-guard tests), `src/platform/config/flags.json` and `flag-overlays.json`, `.gitignore` (`.warden/`), `src/shared/packages/django-warden/src/django_warden_fabric/fleet_inventory.py` (the config reader, the `gh`-login credential provider, the export and its atomic writer), `src/shared/packages/pyforge-warden/src/pyforge/warden/fleet_github_rest.py` (the `GET`-only org-repos client), `src/platform/tests/test_warden_fleet_inventory.py`, `src/shared/packages/pyforge-warden/tests/unit/test_fleet_github_rest.py` (amended 2026-11-01 in place: the listing client, the credential provider and the export landed in `fleet_github_rest.py` and `fleet_inventory.py`, not `fleet.py`, which keeps the flag key and the clone helpers; the modules are named in full, EGM audit WAR-D-C3)
**Spec:** `planning-artifacts/specs/spec-16-1-warden-inventories-a-ghe-organisation-s-repos.md`
**Given** the operator's `gh` login on github.com and the gitignored `.warden/fleet-target.toml` naming the organisation
**When** the operator starts an inventory
**Then** every repo the organisation lists (`GET /orgs/{org}/repos`, every page) is one `FleetRepo` row (full name, default branch, clone URL, archived flag), refreshed idempotently, and the client issues `GET` only
**And** the inventory is exported as a JSON document at a configured, gitignored path that other stations read as data (Atlas, `spec-pyforge-atlas:CAP-61`) — no station imports `django_warden_fabric` or `pyforge.warden` for it
**And** the token is taken at run time and held in memory only (never in a file, a log, the Celery message, the export or error text); a missing `gh`, login or config is a typed error with no partial export
**And** a fictional fixture organisation (`example-org`) of three repos yields three rows and a three-entry export, with no real network in the suite; a leak-guard test finds no target name from the local config in the fleet's tracked paths

### Story 16.2: A fleet run scans each inventoried repo, one verdict per repo
**Type:** feature • **Effort:** L • **Deps:** S-16.1 • **FR/AD:** spec-pyforge-warden CAP-26 (FR-43) • spine Decision 2
**Flag:** `pyforge.warden.fleet_scan` (OFF: the fleet-run action is listed as disabled and refuses)
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/` (`models.py` `FleetRun` and `FleetRepoScan` on the `ComplianceJob` shape, `tasks.py`, `fleet.py`, a migration), the covering Liquibase changeset under `src/platform/db/`, `src/platform/tests/`, `src/platform/config/flags.json`
**Spec:** `planning-artifacts/specs/spec-16-2-a-fleet-run-scans-each-inventoried-repo-one-verdict-per-repo.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** Story 16.1's inventory
**When** the operator starts a fleet run
**Then** one `FleetRun` row and one `FleetRepoScan` row per repo persist, each per-repo row carrying that repo's own `warden scan` report and exit code from the existing scan call — no fleet-level verdict, and no status outside the job vocabulary and the frozen lattice
**And** each repo is cloned into a throwaway directory that is gone after a success and after a forced failure; the Celery message carries only ids (keys-not-blobs)
**And** the actuator runs on fleet repos in dry-run only, so the run makes no forge write

### Story 16.3: Each fleet fix waits in a proposal queue for operator approval
**Type:** feature • **Effort:** M • **Deps:** S-16.2, S-14.3 • **FR/AD:** spec-pyforge-warden CAP-26 (FR-43), CAP-24 (FR-41)
**Flag:** `pyforge.warden.fleet_fix_proposals` (OFF: no proposals are queued; the approve action is listed as disabled and refuses)
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/` (`models.py` a `FixProposal` row, `views.py` and a template for the approve action, `management/commands/warden_fleet_approve.py`, `tasks.py`), `src/shared/packages/pyforge-warden/src/pyforge/warden/actuator.py` (a per-call authorization that admits one approved fleet finding past the estate allowlist), a migration and its covering Liquibase changeset, `src/platform/tests/`, `src/platform/config/flags.json`
**Spec:** `planning-artifacts/specs/spec-16-3-each-fleet-fix-waits-in-a-proposal-queue-for-operator-approval.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** a fleet run whose dry-run actuation planned fixes
**When** the run completes
**Then** each planned fix is one queued `FixProposal` (repo, finding id, target, planned diff summary) and no forge call has been made
**And** an operator approve action — the portal's or the management command's, one code path — opens exactly that proposal through Story 14.3's draft-PR path on its repo, and records the PR URL or the captured failure
**And** nothing auto-opens on a fleet repo: a test asserts zero forge writes until an approve action, and one per approval

### Story 16.4: Non-Python lockfiles scan through osv-scanner's own parsers
**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-26 (FR-43) — the lifted *Non-Python osv-scanner ecosystems* Non-goal
**Flag:** `pyforge.warden.non_python_ecosystems` (OFF: non-Python lockfiles are not discovered, as today)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/discovery.py` (discover `package-lock.json`, `go.sum` (read through the sibling `go.mod` parser), `Cargo.lock` and the other lockfiles osv-scanner parses natively), a new `src/shared/packages/pyforge-warden/src/pyforge/warden/native_lockfiles.py` (the lockfile kinds, the per-ecosystem offline-database check and the `osv-scanner scan --offline -L` call: hand them to osv-scanner's own parser, the way PyPI inputs are delegated), `src/shared/packages/pyforge-warden/src/pyforge/warden/vuln.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/inventory.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/sbom.py` (source-registry-correct purls), `src/shared/packages/pyforge-warden/src/pyforge/warden/interfaces.py` (the native-lockfile skip in the derived findings), `src/shared/packages/pyforge-warden/src/pyforge/warden/report.py` (the per-axis coverage rows), `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/models.py`, `src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py`, `src/platform/config/flags.json` (amended 2026-11-01 in place: the scan landed in `native_lockfiles.py`, with `interfaces.py`, `report.py`, `cli.py` and `models.py` (merge `de5a1331f9`); `routing.py` and `engines.py`, named at mint, hold none of it; `go.sum` has no dedicated osv-scanner parser and is read through the sibling `go.mod` (`native_lockfiles.py:73`); every path written in full, EGM audit WAR-D-C3)
**Spec:** `planning-artifacts/specs/spec-16-4-non-python-lockfiles-scan-through-osv-scanner-s-own-parsers.md` (amended 2026-11-01 in place: the story spec linked, EGM audit WAR-D-R2)
**Given** a fixture repo whose `package-lock.json` pins a known-vulnerable npm version, and the offline database for that ecosystem
**When** `warden scan` runs with the flag ON
**Then** the security axis reports a `vuln:` finding for it through osv-scanner's own lockfile parser, and hygiene, license and currency are honestly `not-applicable` for that component
**And** the extractor imports no execution primitive (the AST-denylist meta-test stays green), the `ComplianceReport` validates at 1.1.0, and container and artifact scanning stay out of scope
**And** a missing or stale database for the ecosystem routes to `indeterminate`, never `clean`

### Story 16.5: Warden inventories the items of the operator-designated GitHub Projects

As the operator,
I want warden to inventory the items of the GitHub Projects I designated in the fleet's organisation,
So that the estate can read what those projects track, and in which state, without anyone naming them in this public repository.

**Type:** feature • **Effort:** M • **Deps:** S-16.1 • **FR/AD:** spec-pyforge-warden CAP-26 (FR-43), the project-item extension the operator's 2026-10-11 ruling names • spine Decision 2 • Dream 2026-10-11
**Flag:** `pyforge.warden.fleet_project_items` (OFF: no project-item inventory exists; the action is listed as disabled and refuses)
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/` (`fleet.py` a query-only GraphQL client over 16.1's credential provider and config reader, `tasks.py` a keys-not-blobs Celery task, `management/commands/warden_fleet_project_items.py`, the portal action, the JSON project-items export; no model, no migration), `src/platform/tests/`, `src/platform/config/flags.json` and `flag-overlays.json`, `src/shared/packages/django-warden/src/django_warden_fabric/fleet_project_items.py` (the project-items reader and its export), `src/shared/packages/pyforge-warden/src/pyforge/warden/fleet_github_graphql.py` (the query-only GraphQL client), `src/shared/packages/django-warden/src/django_warden_fabric/fleet_inventory.py` (Story 16.1's config reader and credential provider, reused), `src/platform/tests/test_warden_fleet_project_items.py`, `src/shared/packages/pyforge-warden/tests/unit/test_fleet_github_graphql.py` (amended 2026-11-01 in place: the GraphQL client landed in `fleet_github_graphql.py` and the reader in `fleet_project_items.py`, not `fleet.py`; the modules are named in full, EGM audit WAR-D-C3)
**Spec:** `planning-artifacts/specs/spec-16-5-warden-inventories-the-items-of-the-operator-designated-github-projects.md`
**Given** Story 16.1's credential provider and the project numbers in the gitignored `.warden/fleet-target.toml`
**When** the operator starts a project-items inventory
**Then** each item of each designated project is one entry in a gitignored JSON export (project number, content type, title, state, repository full name, `Status` value, updated-at), every page read, rewritten whole on a re-run
**And** every request is a `POST /graphql` carrying a single `query` operation; a `mutation` or `subscription` is refused before a socket opens, and nothing edits a project, an item or a field
**And** a fictional fixture organisation (`example-org`) with two fixture projects yields the expected export with no real network in the suite; the token is never persisted, and an unknown project, a GraphQL `errors` array or a missing login is a typed error with no partial export

### Story 16.6: Fleet approve re-solves and delivers the fix it queued

As the operator who approves a fleet fix proposal,
I want the approve to re-solve the fix on a fresh clone with the candidates and manifest locations the scan recorded, and to open the edit it produces,
So that an approved proposal delivers the fix it queued instead of an empty or a failed draft PR.

**Type:** fix • **Effort:** M • **Deps:** S-14.4 • **FR/AD:** spec-pyforge-warden CAP-26 (FR-43), CAP-24 (FR-41); a fix, no new CAP • EGM audit 2026-11-01 (WAR-D-C1, the one Blocker that survived triage; WAR-D-R3; cluster WAR-CL-1) • operator ruling 2026-11-01
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py` (the `manifest_locations` builder, about :1296-1307 at `03a7aff5d9`, factored out to a public helper), `src/shared/packages/pyforge-warden/src/pyforge/warden/actuator.py` (`run_actuator`'s `client`, `fixed_version_candidates` and `manifest_locations` inputs), `src/shared/packages/django-warden/src/django_warden_fabric/tasks.py` (`_run_fix_actuator`, about :350-366), `src/shared/packages/django-warden/src/django_warden_fabric/proposals.py` (the queued target, about :64-74), `src/platform/tests/test_warden_fleet_proposals.py` (the `_run_fix_actuator` patch at about :236-241 goes)
**Spec:** `planning-artifacts/specs/spec-16-6-fleet-approve-re-solves-and-delivers-the-fix-it-queued.md`
**Given** a fleet run whose dry-run actuation planned a `vuln:` fix, with the `fix_resolution` target and candidates in the scan's stored `report_json`
**When** the run completes and the operator approves the proposal
**Then** the queued `FixProposal.target` is the resolved version, not the package name; the approve re-clones, builds `manifest_locations` on the clone through the public helper, passes the stored `fixed_version_candidates`, and the real `run_actuator`, driven through its `client` parameter with a fake forge client, opens one draft PR on a `warden/fix/` branch whose one commit carries the manifest edit
**And** an approve that yields no `manifest_fix` records a `failed` actuation on the proposal and opens no PR; the queue records only the dry-run target and candidates, never a diff (Stories 14.1 and 14.2 run no solver under dry-run)
**And** the test no longer patches `_run_fix_actuator`; a memlog decision on spec-pyforge-warden records the queue-then-re-solve handoff, superseding Story 16.3's "planned diff summary" through this story (Story 16.3 is not edited); no live approve runs, since the credential ruling stays the operator's; `pixi run --frozen -e pyforge-warden pyforge-warden-test` and `pixi run -e pyforge-guild platform-ci-local -- --test` are green
**Note 2026-11-05 (EGM audit WAR-D-F6):** the Surface above also includes `src/shared/packages/django-warden/src/django_warden_fabric/management/commands/warden_fleet_run.py`.
**Note 2026-11-05 (EGM audit WAR-D-F3):** Story 16.9 supersedes the Then above for license and currency; hygiene stays not-applicable.
**Status:** done

### Story 16.7: A fleet run is time-bounded, and an approval re-scans before it opens

As the operator who runs the fleet and approves its fixes,
I want every fleet task and clone bounded in time, the run's failed and skipped repos counted, and an approval to re-scan and to expire,
So that a hung clone cannot leave a run RUNNING forever, and a stale approval never opens a fix for a finding that is gone.

**Type:** fix • **Effort:** L • **Deps:** S-16.6 • **FR/AD:** spec-pyforge-warden CAP-26 (FR-43); a fix, no new CAP • EGM audit 2026-11-01 (WAR-M-D4; cluster WAR-CL-8)
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/tasks.py` (`scan_fleet_repo` and `open_fix_proposal` time limits, reusing the values at about :135-140 at `03a7aff5d9`), `src/shared/packages/django-warden/src/django_warden_fabric/fleet.py` (`shallow_clone`'s clone timeout, about :41-79), `src/shared/packages/django-warden/src/django_warden_fabric/models.py` (`FleetRun` failed and skipped repo counts), `src/shared/packages/django-warden/src/django_warden_fabric/migrations/` (a new `0004` migration), `src/shared/packages/django-warden/src/django_warden_fabric/proposals.py` (the approve-time re-scan and the approval expiry), `src/platform/db/changelog/changes/` (the covering changeset), `src/platform/db/sqlmigrate-map.yaml`, `src/platform/tests/test_warden_fleet_run.py`, `src/platform/tests/test_warden_fleet_proposals.py`
**Spec:** `planning-artifacts/specs/spec-16-7-a-fleet-run-is-time-bounded-and-an-approval-re-scans-before-it-opens.md`
**Given** a fleet run in which one repo's clone hangs, and a queued proposal whose finding a fresh scan no longer reports
**When** the run proceeds and the operator approves the proposal
**Then** `scan_fleet_repo` and `open_fix_proposal` carry soft and hard time limits on `run_fleet_inventory`'s pattern, `shallow_clone` gives `git clone` a timeout, the hung repo's row ends `FAILED`, and the run row records its failed and skipped repo counts while the run itself ends `SUCCEEDED` as a job (Story 16.2's decision)
**And** the approve re-scans the fresh clone and refuses a vanished finding with a `failed` actuation and no forge write; a proposal older than the configured approval expiry is refused the same way; double-approve and dismiss stay as `proposals.py` handles them
**And** the `0004` migration ships with its covering Liquibase changeset and a `sqlmigrate-map.yaml` entry, and `makemigrations --check` reports no change for `warden_fabric`; a memlog decision on spec-pyforge-warden names the bounds and the approve-time re-scan, and CAP-26 success names them through a `bmad-spec` re-derive; `pixi run -e pyforge-guild platform-ci-local -- --test` and `pixi run --frozen -e pyforge-warden pyforge-warden-test` are green
**Status:** done

### Story 16.8: The fleet worker scans non-Python lockfiles against provisioned offline DBs

As the operator who runs the fleet over repos with npm, Go and Cargo lockfiles,
I want the fleet worker to read a provisioned offline OSV database for each of those ecosystems, and a vulnerability in one of them never to queue a proposal,
So that a non-Python repo gets a real security-axis answer instead of `indeterminate`, and no proposal waits on an edit CAP-24 cannot make.

**Type:** fix • **Effort:** M • **Deps:** S-16.6 • **FR/AD:** spec-pyforge-warden CAP-26 (FR-43); a fix, no new CAP • EGM audit 2026-11-01 (WAR-M-Z2; cluster WAR-CL-6) • operator ruling 2026-11-01 (a non-PyPI or conda vulnerability proposal is never queued)
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `scripts/platform-provision-osv-offline-db.sh` (PyPI only today, :12), `src/shared/packages/django-warden/src/django_warden_fabric/tasks.py` (the fleet worker's scan environment points at the offline database cache), `src/shared/packages/django-warden/src/django_warden_fabric/proposals.py` (the queue filter, about :58 at `03a7aff5d9`), `.github/workflows/platform-ci.yml` (the provisioning step, about :864), `src/platform/tests/test_warden_fleet_run.py`, `src/platform/tests/test_warden_fleet_proposals.py`
**Spec:** `planning-artifacts/specs/spec-16-8-the-fleet-worker-scans-non-python-lockfiles-against-provisioned-offline-dbs.md`
**Given** a fleet repo whose `package-lock.json` pins a known-vulnerable npm version, and a cache the provisioning script filled for PyPI, npm, Go and crates.io
**When** the fleet worker scans it
**Then** osv-scanner reads the npm database offline through the worker's cache setting, and the security axis reports the `vuln:` finding instead of `offline-db-unavailable-ecosystem` (`native_lockfiles.py` about :220-221); with no database for an ecosystem the axis stays `indeterminate`, never `clean`
**And** the run queues no proposal for that npm finding: only a `vuln:` finding on a PyPI or conda component queues one (the operator's 2026-11-01 ruling, recorded on the spec-pyforge-warden memlog)
**And** the scan stays `--offline` with no socket opened and the tests stay hermetic (fixture databases); CAP-26 success names the per-ecosystem offline database as a precondition, and the ruled non-Python proposal outcome, through a `bmad-spec` re-derive; `pixi run -e pyforge-guild platform-ci-local -- --test` and `pixi run --frozen -e pyforge-warden pyforge-warden-test` are green
**Status:** done

### Story 16.9: A non-Python repo's license and currency rows report what ran

As a reader of a fleet repo's warden report for an npm, Go or Cargo project,
I want the license and currency rows to count the components those axes judged,
So that a row never reads `deps_total=0` while the same scan carries `license:unknown` or `currency:unknown` findings.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-26 (FR-43); a fix, no new CAP • EGM audit 2026-11-01 (WAR-M-D1, contested and settled in cluster; WAR-M-C2; cluster WAR-CL-5) • operator ruling 2026-11-01 (state today's unknown-then-warn behaviour and fix the `deps_total=0` rows)
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/report.py` (the per-axis coverage rows, about :385-398 at `03a7aff5d9`), `src/shared/packages/pyforge-warden/src/pyforge/warden/native_lockfiles.py` (`inventory_count_for_axis`, about :353-358; the osv-scanner argv, about :248-259), `src/shared/packages/pyforge-warden/src/pyforge/warden/interfaces.py` (the comment at about :454-457), `src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py`
**Spec:** `planning-artifacts/specs/spec-16-9-a-non-python-repo-s-license-and-currency-rows-report-what-ran.md`
**Given** two npm fixture repos, one whose `package-lock.json` is clean and one that pins a known-vulnerable version, and their offline database
**When** `warden scan` runs with `pyforge.warden.non_python_ecosystems` on
**Then** the license and currency rows count the npm components that drew `license:unknown` and `currency:unknown` findings instead of `deps_total=0`; those findings warn when the axis is ungated and route to `indeterminate` when it is gated; the test pins the composed status of both fixtures
**And** the `interfaces.py` comment that calls those axes not-applicable for native lockfile components says what the code does
**And** the clean lock is probed for an empty inventory: if osv-scanner without `--all-packages` inventories 0 components and the scan hits the empty-extraction `indeterminate` (`cli.py` about :1482), the argv gains `--all-packages` under the tested osv range; CAP-26's "the other axes honestly not-applicable" becomes today's unknown-then-warn behaviour through the spec-pyforge-warden `bmad-spec` re-derive, never a hand edit; `pixi run --frozen -e pyforge-warden pyforge-warden-test` is green
**Status:** done

### Story 16.10: The fleet export carries each repo's head_sha

As the Atlas station, which reads warden's fleet inventory export as data,
I want each exported repo row to carry `head_sha`, the tip of the repo's default branch,
So that atlas's fleet-inventory sensor accepts the export instead of rejecting it for a missing `head_sha`.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-26 (FR-43); a fix, no new CAP • spec-pyforge-atlas:CAP-61 reads the export • EGM audit 2026-11-01 (WAR-M-Z3; cluster WAR-CL-4) • operator ruling 2026-11-01 (add head_sha)
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/fleet_inventory.py` (`export_document`, about :271-279 at `03a7aff5d9`), `src/shared/packages/pyforge-warden/src/pyforge/warden/fleet_github_rest.py` (the default-branch tip, read `GET`-only), `src/platform/tests/test_warden_fleet_inventory.py`, `src/shared/packages/pyforge-warden/tests/unit/test_fleet_github_rest.py`
**Spec:** `planning-artifacts/specs/spec-16-10-the-fleet-export-carries-each-repo-s-head-sha.md`
**Given** the fictional fixture organisation `example-org` of three repos, with no real network in the suite
**When** the inventory runs and writes its export
**Then** each `repos[]` row carries `full_name`, `default_branch`, `clone_url`, `archived` and `head_sha`, the default branch's tip read through the `GET`-only client; a repo whose tip cannot be read (an empty repo) is listed under `skipped` with its reason, never as a row without `head_sha`
**And** a test proves the export meets the acceptance rule of atlas's `parse_fleet_inventory` (`fleet_inventory_sensor.py` about :62-65: every row has a non-empty `full_name` and `head_sha`), reading the export as data; no station imports `django_warden_fabric` or `pyforge.warden` for it, and the leak guard stays green
**And** CAP-26 success pins the export fields (`full_name`, `default_branch`, `clone_url`, `archived`, `head_sha`) through the spec-pyforge-warden `bmad-spec` re-derive; `pixi run --frozen -e pyforge-warden pyforge-warden-test` and `pixi run -e pyforge-guild platform-ci-local -- --test` are green
**Status:** done

## Epic 17: Phase 4+5 of the deferral burn-down: warden's open medium and low deferrals

Minted 2026-10-03 from the station Dream's Realization log entry of the same date: the operator's Phase 4+5 rulings on the deferral burn-down (open medium and low rows close together through fix stories; then, the same day, exactly one story per station). One `fix` story, no CAP, no flag; it closes 4 open rows: 3 medium, 1 low (measured with a parser over the station's `deferred-work-ledger.md`), each with a `resolution:` and a cited `verified:` line; the seven follow-up-review rows left it by operator ruling 2026-10-03 and run as review batches. **HARD boundaries:** no blanket closure (a row closes only by a landed fix or the cited line that already holds it); each fix is pinned by a test that fails without it.

### Story 17.1: Eligibility records its policy, and warden's other open deferrals close

As a consumer of warden's eligibility answer,
I want warden's open medium and low deferred-work rows fixed where they live,
So that the answer is reproducible from its result alone and the deferral burn-down closes each row with a landed fix.

**Type:** fix • **Effort:** L • **Deps:** — • **FR/AD:** the capabilities that shipped each behaviour (the stories each row names); no new CAP, no flag (`spec-feature-flag-governance` Q1) • **Closes:** DW-FU-7-2, DW-FU-7-1, DW-FU-11-2, DW-FU-7-1-2
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/` (`eligibility.py`, `sources.py`, `tea_advisory.py`, `cli.py`), the warden tests; the warden `deferred-work-ledger.md`
**Given** warden's 4 open medium and low deferred-work rows in scope (measured 2026-10-03 with a parser over the ledger)
**When** each is fixed where its behaviour lives and the one whose fix already landed is re-read and pinned
**Then** each eligibility result records the effective required authority set, one package identity yields one result whose provenance keeps every observation, and an unsupported CycloneDX `specVersion` is refused
**And** each row is closed with a `resolution:` naming this story and a `verified:` line citing the `path:line` it fixed; `warden scan` stays the sole verdict; `pixi run --frozen -e pyforge-warden pyforge-warden-test` green
**Spec:** `planning-artifacts/specs/spec-17-1-eligibility-records-its-policy-and-warden-s-other-open-deferrals-close.md`

## Epic 18: The leak guard keeps the fleet target private, not the organisation's public name (fix under spec-pyforge-warden CAP-26)

Minted 2026-10-11 from the station Dream's entry of that date (leak guard terms) and the operator's ruling "Drop org
from terms (Recommended)". Story 16.1's leak guard (AC9), widened by Story 16.5 to every file the branch changes,
always forbids the configured organisation's name. That name appears in 31 operator-authored tracked files that
predate warden, so with the operator's real configuration present the guard fails on each of them it scans. The
organisation is public; what stays private is that warden inventories it, and which of its repositories and projects.
A defect against `spec-pyforge-warden` CAP-26 (FR-43), so no CAP is minted. It is a new epic rather than a sixth
Epic 16 story: Epic 16 holds the fleet features and their fixes (Stories 16.1 to 16.10), and this fix is separate
because it builds on 16.5's changed-files scan. (Reworded 2026-11-28, EGM sample finding S55: the mint-time text said
Epic 16 closes when Story 16.5 lands.) **HARD boundaries:** test and config reader only, in `src/platform/tests/test_warden_fleet_inventory.py`
and `load_leak_guard_terms`; the inventory, the project-items reader, the exports and `.gitignore` do not change; no
tracked file, test, fixture, commit message or PR body names the target (fixtures are `example-org`,
`example-repo`, `example-project`); nothing under `.warden/` is read by a test; a failure prints paths, never a term;
nothing is skipped beyond the existing config-absent skip.

### Story 18.1: The leak guard forbids the listed terms everywhere and the organisation's name in warden's files

As the operator whose public repository must never say which organisation warden inventories, or which of its
repositories and projects,
I want the leak guard to forbid the repository and project names I list everywhere, and the organisation's name only
in warden's own files,
So that the guard can scan the whole tree without failing on my own earlier, public mentions of the organisation.

**Type:** fix • **Effort:** S • **Deps:** S-16.5 • **FR/AD:** `spec-pyforge-warden` CAP-26 (FR-43; Story 16.1 AC9, Story 16.5's changed-files scan) • Dream 2026-10-11 (leak guard terms) • operator ruling 2026-10-11 "Drop org from terms (Recommended)"
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/platform/tests/test_warden_fleet_inventory.py` (`_LEAK_SCAN_ROOTS`, `_leak_guard_terms()`, `_tracked_files()`, `_leak_hits()` and the `test_leak_guard_*` tests; about :107-:123 and :798-:970 at the Story 16.5 branch tip `b4e89a7930`), `src/shared/packages/django-warden/src/django_warden_fabric/fleet_inventory.py` (`load_leak_guard_terms`, about :136-:153)
**Spec:** `planning-artifacts/specs/spec-18-1-the-leak-guard-forbids-the-listed-terms-everywhere-and-the-organisation-s-name-in-warden-s-files.md`
**Given** Story 16.5's guard, which forbids the organisation's name and every `leak_guard_terms` entry in the tracked files under fixed roots and in every file the branch changes, and an organisation whose name appears in 31 operator-authored tracked files that predate warden
**When** the leak guard runs with a configuration present
**Then** each `leak_guard_terms` entry is forbidden in every tracked file and in every file the branch changes; the organisation's name is forbidden only in warden's own files (the declared warden-owned paths, a team-memory entry that names warden, and a line that names warden in the memory index, in another Spec's memlog or in another changed file); a failure prints paths only
**And** a fixture organisation named in a non-warden file passes while the same name in a warden file fails; an empty `leak_guard_terms` is refused unless `allow_empty_leak_guard_terms = true`; re-adding the organisation to the global terms, or dropping the warden-scoped check, turns a test red (mutations, reverted); `pixi run --frozen -e pyforge-warden pyforge-warden-test` and `platform-ci-local -- --test` are green, the orchestrator's live run against the real configuration passes, and the `spec-pyforge-unifying-strategy` memlog reconciles both files before one scoped stamp
**Status:** done

## Epic 19: The warden PRD's FR arrows name the capabilities the Spec carries

Minted 2026-10-25 from the station Dream's entry of the same date (the PRD's FR arrows were mapped by subsection, not
traced), at the operator's ruling "Do rows 1-5 in one PR". The 2026-09-17 one-chain fold gave each requirement bullet
the capability of its subsection: FR-11 and FR-12 read CAP-4 although CAP-11 states them, and FR33 and FR35 (spelled
without the hyphen) got no arrow. A chore under `spec-one-chain-per-station` CAP-5 and CAP-3: no CAP is minted and no
flag is added. It is a new epic because the concern is the PRD's traceability, not any capability epic.
**HARD boundaries:**
- Only the six approved arrows change; no FR title, body, number or spelling moves.
- No `SPEC.md` change and no detector rule change.

### Story 19.1: Every warden PRD FR arrow names the Spec capability that realizes it

As the operator reading the warden PRD to learn which capability a requirement serves,
I want every FR arrow to name the capability the Spec actually carries,
So that a requirement traces to its contract instead of to the subsection the fold mapped it from.

**Type:** chore • **Effort:** XS • **Deps:** — • **FR/AD:** spec-one-chain-per-station CAP-5 (FRs derive from CAPs) and CAP-3 (the station fold procedure) • Dream 2026-10-25 (the PRD's FR arrows were mapped by subsection, not traced) • operator ruling 2026-10-25
**Flag:** none (`spec-feature-flag-governance` Q1, a chore)
**Surface:** `planning-artifacts/prds/prd-pyforge-warden-2026-07-14/prd.md` (six FR bullets and a currency-reconciliation section); the spine and epics `updated:` re-stamps
**Spec:** `planning-artifacts/specs/spec-19-1-every-warden-prd-fr-arrow-names-the-spec-capability-that-realizes-it.md`
**Given** `fd06415e4d`, where the fold commit `548e907247` gave FR-11 and FR-12 `← CAP-4` and skipped FR33 and FR35
**When** the story lands
**Then** each of the six bullets carries the arrow in the spec-pyforge-warden memlog's 2026-10-25 table as amended after review, and every cited CAP exists
**And** doctor's `fr-without-cap` and the planning detectors stay green
**Status:** done

## Epic 20: The warden Spec's capability text is whole again, and its NFRs get an owner (spec-one-chain-per-station CAP-5 amended, CAP-3)

Minted 2026-10-26 from the station Dream's entry of the same date and the operator's rulings of 2026-10-26 on the FR-arrow re-audit. Story 19.1 traced warden's FR arrows; Story 20.1 restores the 10 capability bullets the 2026-09-17 fold cut and gives CAP-13..CAP-17 back the intent and success bullets the fold dropped, and Story 20.2 (ruling (c)) arrows the 23 lettered NFR lines (`NFR-S8`, `NFR-R3.1`, …; the family CHAIN-STANDARD § 6 now sanctions) to the capabilities they bound. The operator's ruling of 2026-10-26 (option A of the Story 20.2 ruling sheet; the Spec memlog's decision entry of that date) re-spells the ids outside the grammar in place: `NFR-R3a` / `NFR-R3b` → `NFR-R3.1` / `NFR-R3.2`, `NFR-P-warm` / `NFR-P-cold` / `NFR-P-concurrency` → `NFR-P2` / `NFR-P3` / `NFR-P4`, and the unhyphenated `FR33` / `FR35` → `FR-33` / `FR-35` (`FR9` was never a detector finding; the `FR30` row was the PRD's traceability note, which now names `FR-30` after its title; the six `FR-NEW-*` journey rows name their canonical FRs from the PRD's own crosswalk). A chore epic under `spec-one-chain-per-station` CAP-5 as amended; no CAP, no flag.
**HARD boundaries:**
- `SPEC.md` is never hand-edited: memlog correction, then the script render, both self-validate passes logged; 26 capability lines before and after.
- No CAP id, order, provenance or status moves; no FR id is re-spelled without a ruling.

### Story 20.1: The warden Spec's fold-cut capability text is restored

As a reader who opens a warden capability to learn what it guarantees,
I want every capability block in `spec-pyforge-warden/SPEC.md` to carry the full intent and success the 2026-09-17 fold cut,
So that a PRD arrow's target says what it realizes, and the detector's title-overlap guard reads whole text.

**Type:** chore • **Effort:** XS • **Deps:** — • **FR/AD:** spec-one-chain-per-station CAP-5 (amended 2026-10-26) and CAP-3 (the station fold procedure); spec-pyforge-warden's capabilities (their text; no CAP minted)
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `planning-artifacts/specs/spec-pyforge-warden/SPEC.md` (10 cut intent/success bullets rejoined, and the intent/success bullets the fold dropped from CAP-13..CAP-17 added back from the source; by script from `git show 548e907247^`, every id, order and provenance line stable); `.memlog.md`; PRD, spine and epics re-stamps (chain currency; no FR, AD or story text changes)
**Spec:** `planning-artifacts/specs/spec-20-1-the-warden-spec-s-fold-cut-capability-text-is-restored.md`
**Given** at `92fa3edbbd` the fold (`548e907247`) left 10 cut intent/success bullets rejoined, and the intent/success bullets the fold dropped from CAP-13..CAP-17 added back from the source, and CAP-13, CAP-15, CAP-16 and CAP-17 carry no intent or success at all (CAP-14 only a success)
**When** the restore script rejoins each cut bullet to its pre-fold source text (and adds the bullets the fold dropped from the source block)
**Then** every intent and success is the source's full text, and no capability block lacks its intent or success
**And** the capability line count is unchanged; no id, order, provenance line or status moves; `chain-completeness`, `chain-currency` and `detectors-ci` stay green
**Status:** done

### Story 20.2: Every warden NFR names the capabilities it bounds

As a reader who asks which capability a warden NFR bounds,
I want each of the 23 lettered NFR lines to cite the capability or capabilities whose success it bounds,
So that the NFR tier derives from capabilities the way the FR tier does, and the baseline's arrowless population for this station reaches zero.

**Type:** chore • **Effort:** S • **Deps:** S-20.1 • **FR/AD:** spec-one-chain-per-station CAP-5 (amended 2026-10-26: an NFR cites the CAP(s) it bounds; the lettered family is sanctioned); CHAIN-STANDARD § 6 and § 12; the warden capabilities each NFR bounds, traced
**Flag:** none (`type: chore`)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/prds/prd-pyforge-warden-2026-07-14/prd.md` (the 23 lettered NFR lines gain `← CAP-m` traced from each capability's success); `docs/governance/fr-baseline.json` (`projects.pyforge-warden`, `findings.pyforge-warden` and the `owners` row leave through `scripts/fr_baseline.py --prune`); by the operator's ruling of 2026-10-26 (option A) the eight ids outside the grammar are re-spelled in the PRD, the spine, this file's live text and the 27 code comment, docstring and help-string lines of `src/shared/packages/pyforge-warden/` (dated records, memlogs, the Dream log and CHAIN-STANDARD's quoted examples keep the old spellings)
**Spec:** `planning-artifacts/specs/spec-20-2-every-warden-nfr-names-the-capabilities-it-bounds.md`
**Given** none of the 23 lettered NFR lines cites a capability (measured 2026-10-26), so they sit in `fr-baseline.json`'s `projects` map as the pre-rule population (ruling (c))
**When** each NFR is traced against the Spec's capability successes
**Then** every NFR line carries `← CAP-m`, each cited CAP is a definition line in `spec-pyforge-warden/SPEC.md`, and the independent review reads each arrow
**And** `scripts/fr_baseline.py --prune` drops the ids from the baseline; `fr-without-cap` stays green
**Status:** done

## Epic 21: Warden's planning artifacts fit the one-chain shape (spec-one-chain-per-station CAP-11)

Minted 2026-10-26 from the station Dream's Realization log entry of the same date (planning artifacts outside the one-chain
shape), on the 2026-10-26 re-audit of the one-chain rule (main `97c8211773`). One `status: archived` Spec folder still sat
under the station `specs/` directory; CHAIN-STANDARD § 11 puts everything the fleet retires at `archive/<original path>`.
**HARD boundaries:**
- The move is a `git mv`; nothing is deleted and the moved files' text does not change.
- No CAP, FR, AD or `SPEC.md` change.
- The Dream `docs/dreams/pyforge-warden-compliance-gates.md` stays in `docs/dreams/` (the archived-Dreams move is its own task).

### Story 21.1: Warden's archived compliance-gates Spec folder moves to the archive home

As a reader who walks the station `specs/` directory to find the one Spec, its absorbed folders and its story specs,
I want the archived `spec-pyforge-warden-compliance-gates` folder to sit under `archive/`, at its original path,
So that the directory shows the one-chain shape and the retirement record is found where CHAIN-STANDARD § 11 says it is.

**Type:** chore • **Effort:** XS • **Deps:** — • **FR/AD:** spec-one-chain-per-station CAP-11 (one archive home) and CAP-3 (the station fold procedure); no warden CAP, FR or AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `archive/_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden-compliance-gates/` (`SPEC.md` + `.memlog.md`, from `planning-artifacts/specs/`); `docs/governance/chain-sprawl-baseline.json` (pruned)
**Spec:** `planning-artifacts/specs/spec-21-1-warden-s-archived-compliance-gates-spec-folder-moves-to-the-archive-home.md`
**Given** at `97c8211773` `specs/spec-pyforge-warden-compliance-gates/` reads `status: archived` (`archived-reason: duplicate`, 2026-08-02) under the station directory
**When** it is moved by `git mv` to `archive/<original path>` with its memlog, and the chain-sprawl baseline is pruned
**Then** `git` reports two renames and no deletion, the station `specs/` directory holds no `status: archived` folder, `chain-sprawl-check` lists one fewer baseline folder, and `spec-surface-check`, `governance-currency`, `fold-complete-check`, `bmad-drift-check` and `detectors-ci` exit 0
**And** the Spec's `owner-dream:` path still resolves
**Status:** done

## Epic 23: The archived warden Dreams live in one archive home (spec-one-chain-per-station:CAP-11)

Minted 2026-10-26 from `docs/governance/spec-one-chain-per-station/SPEC.md`, capability spec-one-chain-per-station:CAP-11 (owner Dream
`docs/dreams/one-chain-per-station.md`, `owner: guild`) and that Dream's entry of the same date: a Dream is live in
`docs/dreams/` or archived under `archive/docs/dreams/`, never both, and a folded satellite leaves the live tree only
once its whole body sits verbatim in a dated section of its station Dream (CHAIN-STANDARD §11; doctor's
`fold-complete` check, Story 36.1, proves it). On 2026-10-26, at `97c8211773`, 4 warden Dreams under `docs/dreams/`
still read `status: archived` — the satellites the 2026-09-16/17 fold absorbed and left in place behind a
`Consolidated into` banner. Warden mints no CAP and registers no FR for this story: the CAP is the Guild Spec's,
enumerated here and in that Spec's `.memlog.md`, as the relay epics of 2026-09-29 do (doctor Epic 36, marshal Epic 75,
herald Epic 33). One of the eight station stories of the 2026-10-26 one-PR move (the #2240 / #2319 / #2322 shape).
**HARD boundaries:** every move is a `git mv`; a body is pasted verbatim with its headings demoted one level, never
trimmed; a moved file keeps its frontmatter and loses only the one-chain fold banner; dated records (memlogs, story
specs, epic bodies, PRD prose, ledgers, research) keep the path they were written with; `SPEC.md` is never
hand-edited (memlog event, then the anchor-asserting script render, both self-validate passes logged). The story is a
`chore`.

### Story 23.1: Warden's four archived Dreams leave the live tree

As a reader of `docs/dreams/`,
I want warden's 4 archived satellite Dreams to live under `archive/docs/dreams/<same name>`, each with its whole body verbatim in `docs/dreams/pyforge-warden.md`,
So that the live tree holds live Dreams only and nothing a satellite said is lost.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station:CAP-11 (CHAIN-STANDARD §11: one archive home; a fold is complete before the file moves; readers follow the move); no warden CAP or FR
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `docs/dreams/pyforge-warden.md` (4 dated 2026-10-26 sections, one per satellite whose long paragraphs were not all there: the body verbatim, headings demoted one level, the fold banner left out); `archive/docs/dreams/<slug>.md` × 4 (each moved with `git mv`, its banner stripped, its frontmatter unchanged); `docs/dreams/README.md` (the 4 interim rows leave with their files); `specs/spec-pyforge-warden/SPEC.md` (`surface:` and `covers-dreams:` entries name the archive paths) and the 5 absorbed pointer Specs whose `owner-dream:` named a moved file; `.memlog.md` (the surface reconcile)
**Spec:** `planning-artifacts/specs/spec-23-1-warden-s-four-archived-dreams-leave-the-live-tree.md`
**Given** at `97c8211773` 4 warden Dreams under `docs/dreams/` read `status: archived`, every one with paragraphs nowhere but in the archived file — measured with `fold-complete`'s own `long_paragraphs`
**When** each incomplete body is pasted verbatim into a dated section of `docs/dreams/pyforge-warden.md` and every one of the 4 moves to `archive/docs/dreams/`
**Then** `fold-complete` reads each of the 4 as a complete fold and no warden Dream in `docs/dreams/` reads `status: archived`; every live pointer that named a moved file names its archive path
**And** `dreams-hygiene`, `dream-chain`, `chain-sprawl` (its baseline pruned), `governance-currency`, `spec-surface`, `chain-completeness`, `chain-currency` and `detectors-ci` stay green
**Status:** done

## Epic 24: The absorbed warden Spec folders live in one archive home (spec-one-chain-per-station:CAP-11)

Minted 2026-10-27 from `docs/governance/spec-one-chain-per-station/SPEC.md` (spec-one-chain-per-station:CAP-11; owner Dream
`docs/dreams/one-chain-per-station.md`, `owner: guild`) and that Dream's entry of the same date: everything the fleet retires
leaves the live tree for `archive/<original path>`, and after the archived Dreams (PR #2328) come the absorbed and archived
Spec folders, each with its memlog and its companions (CHAIN-STANDARD §11 step 2). On 2026-10-27, at `9dd0a8f1f9`, 3
`status: absorbed` Spec folders still sat under `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/`.
Warden mints no CAP and registers no FR for this story: the CAP is the Guild Spec's, enumerated here and in that
Spec's `.memlog.md`, the relay shape of doctor Epic 36, marshal Epic 75, herald Epic 33 and the 2026-10-26 mop. One of the
eight station stories of the 2026-10-27 one-PR close-out of spec-one-chain-per-station:CAP-11. **HARD boundaries:** every move is a `git mv`; nothing
is deleted; a moved file's text is unchanged except the memlog event appended before the move; a live companion is carried
into the station Spec folder, never archived (operator ruling 2026-10-27); dated records keep the path they were written
with; `SPEC.md` is never hand-edited (memlog event, then the anchor-asserting script render, both self-validate passes
logged). The story is a `chore`.

### Story 24.1: Warden's absorbed Spec folders move to the archive home

As a reader of the warden planning tree,
I want the station's 3 absorbed Spec folders to live under `archive/<original path>`, each with its pointer, memlog and record companions,
So that `specs/` holds the station Spec, its declared seams and its story specs only, and nothing an absorbed Spec said is lost.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station:CAP-11 (CHAIN-STANDARD §11 step 2: the absorbed and archived Spec folders move, each with its memlog and every companion; readers follow the move); no warden CAP or FR
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `archive/_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-<slug>/` × 3 (each moved with `git mv`: its pointer `SPEC.md`, its `.memlog.md` and its record companions); every live pointer that named a moved path (code, tests, workflows, docs, `docs/foundry/capability-ledger.yaml`'s source paths); `docs/governance/chain-sprawl-baseline.json` (the moved folders' entries leave); `specs/spec-pyforge-warden/.memlog.md` (the surface reconcile)
**Spec:** `planning-artifacts/specs/spec-24-1-warden-s-absorbed-spec-folders-move-to-the-archive-home.md`
**Given** at `9dd0a8f1f9` 3 `status: absorbed` Spec folders sat under the station `specs/` directory
**When** each live companion is carried into `specs/spec-pyforge-warden/` and every absorbed folder moves to `archive/<original path>`
**Then** no folder under `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/` reads `status: absorbed`, each moved folder keeps its files, and every live pointer names the file's new path
**And** `chain-sprawl` (its baseline pruned), `dream-chain`, `governance-currency`, `spec-surface`, `ad-citation`, `chain-completeness`, `chain-currency` and `detectors-ci` stay green, and the station suite passes
**Status:** done

## Epic 25: The warden chain says what the code does (cutover readiness 2026-11-10; spec-pyforge-warden CAP-27, CAP-29; decisions D4 and D6)

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit) and the operator's
rulings of 2026-11-10 ("Accept all, run mint"; `docs/dreams/pyforge-unifying-strategy.md`, Realization log, second
addendum). The read-only audit at main `82a2b18828` found `spec-pyforge-warden` resolving against the tree but not
ready for a rebuild from Frame + Spec: it named none of the nine feature flags, four capabilities read `ready` after
their stories landed, it stated what the code lacks and left out what the code does. The mint re-derived the
capability text: CAP-27 minted for the PR-gate hook book (shipped 2026-08-24), CAP-29 split from CAP-26 as its portal
half by the operator's ruling (`A-only`, expiry steward Story 121.5; CAP-26 keeps the kernel half, `rebuild`),
CAP-5..CAP-7 and CAP-9..CAP-26 amended, CAP-23..CAP-26 moved to shipped, both self-validate passes logged. This epic verifies that text
and writes the rest of the chain: the Constraints, Assumptions and companions (25.1), the package's pointers (25.3),
the deferred-work ledger (25.4), and the PRD, spine, brief and epics with the chain's close (25.2, last). Decisions D4
(a marker moves with its landing) and D6 (the Python floor is 3.14) of the 2026-11-10 cutover readiness plan. The
rulings answer the station's six questions: the schema stays 1.1.0; the bundled-data age Constraint narrows to the LTS
registry; `--deterministic` stays reserved and the SBOM stays volatile; CAP-13..CAP-15 are `A-only`, expiry steward
Story 44.8; `spec-pyforge-warden` does not co-govern `django-warden`.
**HARD boundaries:**
- No product code changes and no flag is added (the operator's ruling, item 5); each piece left unbuilt is a
  deferred-work row.
- `SPEC.md` is never hand-edited: memlog entry, then the anchor-asserting script render, both self-validate passes
  logged.
- No story appends a `Surface reconcile` line to another Spec's memlog or runs `spec_surface_check.py
  --write-baseline`: Story 25.2 writes warden's reconcile event, and doctor Story 58.4 runs every scoped stamp once,
  after the last edit.

### Story 25.1: The warden Spec's capabilities, constraints and companions say what the code does

As a second root that rebuilds warden from its Spec,
I want every capability, Constraint and companion of `spec-pyforge-warden` to state what the shipped code does,
So that nothing I rebuild is a promise the code never kept, and nothing the code does is missing from the contract.

**Type:** docs • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-27 (FR-44; minted for the hook book Stories 9.1–9.3 shipped) and CAP-29 (FR-43 re-traced; the portal half of CAP-26, split by the operator's ruling of 2026-11-10), and the text of the capabilities it corrects, CAP-5..CAP-7 and CAP-9..CAP-26 (no other CAP minted); decisions D4 and D6; the operator ruling of 2026-09-14 (`review_required` is not built)
**Flag:** none (`type: docs`, spec-feature-flag-governance Q1)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/` (`SPEC.md`, `.memlog.md`, `verdict-contract.md`, `axes.md`, `glossary.md`); `src/shared/packages/pyforge-warden/src/pyforge/warden/hooks.py` and `src/shared/packages/pyforge-warden/src/pyforge/warden/scanner_plugins.py` named as CAP-27's code, unchanged here
**Spec:** `planning-artifacts/specs/spec-25-1-the-warden-spec-s-capabilities-constraints-and-companions-say-what-the-code-does.md`
**Given** the mint's render of 2026-11-10 (CAP-27, CAP-28 and CAP-29 minted; CAP-5..CAP-7 and CAP-9..CAP-26 amended; CAP-23..CAP-26 read shipped)
**When** the story checks that text against the code and writes the non-capability text through memlog entries and the script render
**Then** the *Runtime shape* Constraint reads Python ≥ 3.14; *Bundled data carries its own age* claims an age only for the LTS registry (the conda-to-pypi map carries no snapshot, operator ruling 2026-11-10); *Determinism discipline* says `--deterministic` is reserved and the SBOM's `serialNumber` and timestamp are volatile; the schema Constraint names the open `advisory` and `actuation` slots at 1.1.0; *Naming is a contract* names `contract.md`; the Assumptions point at the ledger as the count of record and record the `tests/conformance/` → `tests/integration/` rename; the fleet-run pointers in the Non-goals and *No silent egress* name CAP-29; `verdict-contract.md` loses `review_required`, `axes.md` names `fail-on-kev`, and `glossary.md` points at `contract.md`, `proof-map.md` and CAP-27
**And** `SPEC.md` holds 29 capability definition lines, CAP-28 alone reads `(ready …)`, all nine flag keys and their per-environment truth are named, the memlog carries a capability entry for CAP-13..CAP-22 and CAP-27..CAP-29 and both self-validate passes, the frontmatter has one `updated:` key whose comment reads "CAP-5..CAP-7 and CAP-9..CAP-26 amended"; `chain-completeness-check`, `status-body-consistency-check` and `ad-citation-check` exit 0
**Status:** done

### Story 25.2: The warden PRD, spine, brief and epics follow the Spec, and the chain closes

As the operator who reads warden's chain to learn what the station does,
I want the PRD, spine, brief and epics to follow the corrected Spec, and the chain to close current,
So that every artifact agrees with the code on the day the change lands.

**Type:** docs • **Effort:** M • **Deps:** S-25.1, S-25.3, S-25.4, S-26.1, S-26.2, S-26.3, S-27.1 • **FR/AD:** spec-one-chain-per-station:CAP-5 (a requirement cites defined CAPs; CHAIN-STANDARD § 12); spec-pyforge-warden CAP-28 (its marker moves to shipped, decision D4) and the capabilities FR-43..FR-50 realize, traced (registered at the mint; no CAP minted); decisions D4 and D6
**Flag:** none (`type: docs`, spec-feature-flag-governance Q1)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/prds/prd-pyforge-warden-2026-07-14/prd.md`, `_bmad-output/projects/pyforge-warden/planning-artifacts/architecture/architecture-pyforge-warden-2026-07-14/ARCHITECTURE-SPINE.md`, `_bmad-output/projects/pyforge-warden/planning-artifacts/briefs/brief-pyforge-warden-2026-07-25/brief.md`, `_bmad-output/projects/pyforge-warden/planning-artifacts/epics.md`, `docs/dreams/pyforge-warden.md`, `_bmad-output/projects/pyforge-warden/planning-artifacts/test-architecture.md`, the Spec's `.memlog.md` and `SPEC.md` (CAP-28's marker and the `companions:` line), a new `retros/retro-pyforge-warden-2026-11-*.md` and a new `implementation-readiness-report-2026-11-*.md`
**Spec:** `planning-artifacts/specs/spec-25-2-the-warden-prd-spine-brief-and-epics-follow-the-spec-and-the-chain-closes.md`
**Given** Stories 25.1, 25.3, 25.4, 26.1, 26.2, 26.3 and 27.1 done on the branch, and the PRD's FR-44..FR-50 and FR-43's re-trace registered at the mint
**When** the closing story re-stamps the chain
**Then** NFR-C1, the spine's two floor lines and the epics *Portability* line read Python 3.14; NFR-S9 and the epics S9 item claim an age only for the LTS registry; the bypass journey's climax names `bypassed`; the Epic 9 history line cites `spec-pyforge-unifying-strategy:CAP-18`; the spine names every shipped module; the Dream's *What is real* states no story count and names `archive/docs/specs/pyforge-warden.md`; every capability CAP-1..CAP-29 has an FR or NFR arrow
**And** the Story Coverage Matrix is regenerated after the last story block and test file; one `Surface reconcile 2026-11-10` memlog event names every package path the branch changed; CAP-28 reads `(shipped 2026-11-…)` and `companions:` lists `contract.md` and `proof-map.md`, both present; the warden retro and readiness report exist; `fr-without-cap-check`, `tea-playwright-check`, `dream-chain-check`, `dreams-hygiene-check`, `governance-currency`, `chain-completeness-check`, `status-body-consistency-check` and `chain-currency-sweep-check -- --project pyforge-warden` exit 0
**Status:** done

### Story 25.3: The warden package points at the live Spec

As a reader who opens warden's package to find its contract,
I want the README, the package docstring and the project config to point at the live Spec folder and `contract.md`,
So that no pointer sends me to the legacy intake spec that moved to `archive/` on 2026-09-18.

**Type:** fix • **Effort:** S • **Deps:** S-26.1 • **FR/AD:** spec-one-chain-per-station:CAP-11 (readers follow a moved file; CHAIN-STANDARD § 11); no warden CAP or FR
**Flag:** none (a fix, spec-feature-flag-governance Q1)
**Surface:** `src/shared/packages/pyforge-warden/README.md`, `src/shared/packages/pyforge-warden/src/pyforge/warden/__init__.py` (the docstring only), `_bmad-output/projects/pyforge-warden/.bmad-config.toml` (line 11 only), `_bmad-output/PROJECTS.md` (the `pyforge-warden` row only)
**Spec:** `planning-artifacts/specs/spec-25-3-the-warden-package-points-at-the-live-spec.md`
**Given** a README that says "Epics 1–8 shipped" and links `docs/specs/pyforge-warden.md`, a package docstring that calls the package a build-wiring skeleton against the same path, and a project config and `PROJECTS.md` row that name it as the intake spec
**When** each pointer is re-written to the Spec folder and `contract.md`
**Then** none of the four surface files (the README, the docstring, the project config and its `PROJECTS.md` row) names `docs/specs/pyforge-warden.md`, the README drops the per-epic status sentence and keeps its hook-book section, every relative link in it resolves, and the docstring no longer says skeleton while `__version__` is untouched
**And** the project config and its `PROJECTS.md` row move together, so marshal's seed projects-index reads one pair; the package manifest's Python floor is steward Story 124.3's; `pixi run --frozen -e pyforge-warden pyforge-warden-test` and `pixi run -e pyforge-guild lint-types` exit 0
**Status:** done

### Story 25.4: Every open warden deferral is re-verified and carries a severity and an owner

As the operator who reads warden's deferred-work ledger to learn what is still owed,
I want every open row re-read against the code, closed with its evidence when the defect is gone, and given a severity and an owner,
So that the ledger tells the truth on the day the cutover reads it.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** the capabilities that shipped each behaviour (the stories each row names); no CAP minted or cited by number, no FR
**Flag:** none (`type: chore`, spec-feature-flag-governance Q1)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-25-4-every-open-warden-deferral-is-re-verified-and-carries-a-severity-and-an-owner.md`
**Given** 55 of the ledger's 70 rows read open, 40 of them legacy rows with no severity, none re-verified since 2026-09-02
**When** each open row is re-read against the tree at the branch head
**Then** each gets one `verified: 2026-11-<day> - <still-open|done> - <command or path:line>` line, a closed row gets `status: done <date>` with that evidence, and every open row carries a severity and an owner; no row's id, `summary:` or `location:` changes
**And** this change's eleven rows `DW-warden-cutover-2026-11-10-1` to `-11` are written, rows 1, 2, 3, 8, 9 and 10 closed with the operator's ruling of 2026-11-10 as their resolution; a dated *Curation — 2026-11-10* section heads the ledger; `deferred-work-check`, `ledger-regression-check` and `story-status-check` exit 0
**Status:** done

## Epic 26: Warden's public contract is one companion, held by a test (spec-pyforge-warden CAP-28; decision D1)

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit). Decision D1 of the
2026-11-10 cutover readiness plan: a second root rebuilds what a caller of warden can reach from the Spec folder
alone, so every CLI flag, config key, exit code, status rung, error kind, feature-flag key, environment variable, MCP
tool, management command, hook spec, plugin entry point, open report slot, engine range, imported symbol and the home
of each capability is written in one companion, `contract.md`, beside `SPEC.md`, and `proof-map.md` names the tests
that prove each capability. `spec-pyforge-warden` CAP-28 was minted `ready` at the mint; Story 25.2 moves it to
shipped when 26.1, 26.2 and 26.3 are done. The where-each-capability-lives table is the answer to the audit's question
whether `spec-pyforge-warden` co-governs `django-warden`: it does not (operator ruling 2026-11-10).
**HARD boundaries:**
- No product code, CLI verb or generator changes; each test derives its inventory from the code and compares it both
  ways with the companion.
- Each new test module reads the planning tree and carries the `live_tree` marker; negative tests use synthetic
  inventories and source text, never a mutated tracked file.
- A clause no test proves becomes a deferred-work row, never a `SPEC.md` re-word.

### Story 26.1: Warden's public contract is one companion, and a test holds the code to it

As a second root that rebuilds warden,
I want one companion that lists the CLI, the config keys, the exit and error vocabulary, the nine feature flags per environment, the environment variables, the MCP tools and the management commands,
So that I can rebuild every surface a caller reaches, and a test fails the day the code and the list part.

**Type:** chore • **Effort:** L • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-28 (FR-45); decision D1
**Flag:** none (`flag-exempt: detector-or-gate`)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md`, `src/shared/packages/pyforge-warden/tests/meta/test_public_contract.py`
**Spec:** `planning-artifacts/specs/spec-26-1-warden-s-public-contract-is-one-companion-and-a-test-holds-the-code-to-it.md`
**Given** the audit's finding at `82a2b18828` (the Spec named none of the nine flags, six of the scan flags, the forge and feed environment variables, the MCP tools or the management commands), and a mint render of 2026-11-10 that wrote those names into the capabilities that own them while no companion lists the whole surface and no test fails when the code and the list part
**When** `contract.md` sections 1 to 7 are written (CLI, the 13 keys, exit codes and rungs and error kinds, the nine flags as `| key | flags.json | dev | staging | production | reader | flag-off behaviour |`, environment variables read and set, MCP tools, management commands) and `tests/meta/test_public_contract.py` derives each inventory from the code
**Then** the test passes, and each inventory has a synthetic-drift negative in both directions; the derived kernel read set is exactly the seven variables and the set-for-engine set exactly the four
**And** an independent re-derivation finds every scan option, every flag row's four values, and every variable, tool, command and key in `contract.md`; `pixi run -e pyforge-guild lint-types` exits 0
**Status:** done

### Story 26.2: Every warden capability names the test modules that prove it

As a second root that uses this repository's tests as its oracle,
I want a proof map that names, per capability, the test modules that prove it, their lane and the command that runs them,
So that I know which tests to port with each capability, and a clause no test proves is written down as a gap.

**Type:** chore • **Effort:** M • **Deps:** S-25.4, S-26.1, S-26.3, S-27.1 • **FR/AD:** spec-pyforge-warden CAP-28 (FR-45); CHAIN-STANDARD § 2 (a success clause names its proof)
**Flag:** none (`flag-exempt: detector-or-gate`)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/proof-map.md`, `src/shared/packages/pyforge-warden/tests/meta/test_capability_proof_map.py`, `_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md` (its own gap rows only)
**Spec:** `planning-artifacts/specs/spec-26-2-every-warden-capability-names-the-test-modules-that-prove-it.md`
**Given** CAP-1..CAP-22's success clauses name no test or command
**When** `proof-map.md` gets one row per capability (`| CAP-n | lane | test modules | command |`; lanes package, live-tree, slow, platform) and a *Gaps* table, and `tests/meta/test_capability_proof_map.py` holds it
**Then** every capability `SPEC.md` defines (29) has a row, every cited module exists, each row's lane agrees with the module's marker or path, and every gap names a ledger row from `DW-warden-cutover-2026-11-10-12` up
**And** no commit of this story touches `SPEC.md`; `deferred-work-check` and `lint-types` exit 0
**Status:** done

### Story 26.3: The contract names what other code imports, where each capability lives, and the open slots

As a second root that rebuilds warden and the packages that call it,
I want the companion to name the hook book, the report's open slots, the engines, the Python symbols other packages import and where each capability's code lives,
So that a caller outside the package is never broken by a rebuild that did not know it existed.

**Type:** chore • **Effort:** M • **Deps:** S-26.1 • **FR/AD:** spec-pyforge-warden CAP-28 (FR-45); decision D1
**Flag:** none (`flag-exempt: detector-or-gate`)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md` (sections 8 to 12), `src/shared/packages/pyforge-warden/tests/meta/test_contract_surface.py`
**Spec:** `planning-artifacts/specs/spec-26-3-the-contract-names-what-other-code-imports-where-each-capability-lives-and-the-open-slots.md`
**Given** atlas, doctor, `django-warden` and three platform tests importing `pyforge.warden` names no Spec text names, `django-warden` realizing CAP-16, CAP-17 and CAP-29 under another Spec's surface, and untyped `advisory` and `actuation` slots
**When** `contract.md` sections 8 to 12 are appended (hook specs, entry points and optional ids; the open slots' key sets; engines and ranges and bundled data; the import surface; *Where each capability lives*) and `tests/meta/test_contract_surface.py` derives them
**Then** the test passes with synthetic negatives for an unlisted item, a stale row and a stale allowlist entry; every `pyforge.warden` module imported outside the package, the 10 entry points, the three hook specs and the seven optional ids are in `contract.md`
**And** *Where each capability lives* has one row per CAP-1..CAP-29 and every path it names exists, the lenses cite `spec-pyforge-steward:CAP-32`, and `lint-types` exits 0; the schema stays 1.1.0 (operator ruling 2026-11-10)
**Status:** done

## Epic 27: Warden's live-tree readers run as their own half (relay of spec-pyforge-steward:CAP-175; decision D2)

Minted 2026-11-10 from the station Dream's entry of the same date (the cutover readiness audit). Decision D2 of the
2026-11-10 cutover readiness plan relays steward's capability that each station suite runs as its package-local and
live-tree halves. Seven warden test modules read this repository outside the package, so the suite cannot serve a
second root as an oracle as it stands, and two of them skip when the tree is absent, so their guard cannot fire. Warden
mints no CAP and registers no FR for this epic: the capability is steward's, in the relay shape of doctor Story 55.4.
**HARD boundaries:**
- Test-only: no product behaviour changes.
- The pixi task halves, the workflow job, the trigger map and the coverage merge are steward Stories 124.1 and 124.2's.
- In the live-tree half a missing tree is a failure, not a skip.

### Story 27.1: Warden's live-tree readers run as their own half

As a second root that runs warden's package tests as its oracle,
I want every warden test that reads outside the package marked `live_tree`, and the package half to pass from an export outside this repository,
So that the oracle runs where the repository is not, and the live-tree guards fail instead of skipping.

**Type:** chore • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-steward:CAP-175 (relay: each station suite runs as its package-local and live-tree halves); no warden CAP or FR
**Flag:** none (`flag-exempt: detector-or-gate`)
**Surface:** `src/shared/packages/pyforge-warden/pyproject.toml`; `src/shared/packages/pyforge-warden/tests/meta/test_station_persona.py`, `test_skf_domain_skill.py`, `test_portal_audit_start_get.py`, `test_engine_version_range_sync.py`, `test_pixi_range_floor_matches_workspace.py` (new), `test_live_tree_marker.py` (new); `src/shared/packages/pyforge-warden/tests/integration/test_pixi_lock_environment_scope.py`, `test_fix_solver_real_pixi.py`; `src/shared/packages/pyforge-warden/tests/unit/test_currency.py`, `test_currency_cfe_parity.py` (new)
**Spec:** `planning-artifacts/specs/spec-27-1-warden-s-live-tree-readers-run-as-their-own-half.md`
**Given** seven warden test modules that read this repository outside the package, two of which skip when the tree is absent
**When** the `live_tree` marker is registered beside `slow`, every outside reader carries it (two modules split so their package-local tests stay in the package half), and `tests/meta/test_live_tree_marker.py` guards the split
**Then** the two halves together collect exactly what the default suite collected, the live half is not empty, and the package half passes from a `git archive` export outside this repository
**And** the live-tree half passes in the repository and skips nothing for a missing tree; `pixi run --frozen -e pyforge-warden pyforge-warden-test` and `lint-types` exit 0
**Status:** done

## Epic 28: The upload and the job views answer only to the warden role (spec-pyforge-warden CAP-16)

Minted 2026-11-24 from the station Dream's entry of the same date on the operator rulings of 2026-11-24: "documentation update and verification - we want to ensure all documents are up to date accurate and verfied to be current", "do a deep code, .md, github pages content review across the entire repo", and, on the review's findings, "Docs and high code". Three views of the compliance web face carried no role check, and the upload was exempt from the CSRF check and took a file of any size.
**HARD boundaries:**
- No flag: an access check behind a switch is a silent open door.
- No model, migration or task changes; the engines the job calls are untouched.
- The tests live with the platform's tests and import nothing of `pyforge`.

### Story 28.1: The upload and the job views answer only to the warden role

As the operator who runs the compliance web face for people who hold the warden role,
I want the upload, the job status and the job report to refuse a caller without that role,
So that nobody without it can store a file, enqueue a scan or read a report.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-16 (realized, no text change); canopy:AD-15 (the switcher is not the gate); no warden FR
**Flag:** `flag-exempt: detector-or-gate` (an access check is a gate; a gated gate is a silent green (roster list))
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/views.py`, `src/platform/tests/test_warden_portal_upload_gate.py`
**Spec:** `planning-artifacts/specs/spec-28-1-the-upload-and-the-job-views-answer-only-to-the-warden-role.md`
**Given** `upload_manifest`, `job_status` and `job_report` carry no `require_station_role("warden")`, the upload is `csrf_exempt`, and no size is checked
**When** the three views carry the role check, the upload drops its CSRF exemption, and a file over `COMPLIANCE_FACE_MAX_UPLOAD_BYTES` (default 20 MiB) is refused
**Then** a caller with no token or another station's role gets 403 from all three and nothing is stored or enqueued, a warden-role upload returns 202 with its job id, and an oversized file gets 413 and never reaches the blob root (a body over the limit by more than the multipart allowance is refused before it is read)
**And** a cookie-authenticated POST with no CSRF token is refused when checks are enforced
**Status:** done

## Epic 29: The web face and the actuator fail honestly and leave nothing behind (spec-pyforge-warden CAP-12, CAP-16, CAP-17, CAP-24, CAP-29)

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "can we close and complete these too - * DW-doctor-61-1-1: four governance Specs need a re-derive on your render route. * The lower-severity code defects from the review, as open deferred-work rows on eight stations' ledgers." The review of main `7da08791f3` reported five defects below high severity in the compliance web face and the fix-PR actuator; Story 28.1 closed the access gap only, and doctor Story 61.1 wrote the rest as `DW-warden-review-2026-11-24-1`.
**HARD boundaries:**
- Every defect is reproduced by a failing test before it is fixed; one the tree does not show is closed as not a defect, with what was run recorded in the story spec.
- No flag, no model and no migration; a job status and a proposal state never become a verdict.
- The platform's tests import nothing of `pyforge`, and `django-warden` reaches `pyforge.warden` only through a function-local import.

### Story 29.1: An unscannable upload fails, and the web face and the actuator leave nothing behind

As the operator who runs the compliance web face and approves fleet fix proposals,
I want a job, a fix-PR open and an approval that cannot do their work to say so and to clean up after themselves,
So that a succeeded job is a scan that ran, a pull-request POST that failed leaves no branch to hide the finding from the next run, and an approval whose worker died can be closed.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-12, CAP-16, CAP-17, CAP-24, CAP-29 (realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: a job that succeeds only when the scan read a manifest, an SBOM that is the engine's own, a pull-request POST that failed leaving the finding open to the next run, and a stale approval that can be dismissed)
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/views.py`, `src/shared/packages/django-warden/src/django_warden_fabric/tasks.py`, `src/shared/packages/django-warden/src/django_warden_fabric/proposals.py`, `src/shared/packages/django-warden/src/django_warden_fabric/templates/warden_fabric/fleet_proposals.html`, `src/shared/packages/pyforge-warden/src/pyforge/warden/actuator.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/discovery.py`, `src/platform/tests/test_warden_portal_job_outcomes.py`, `src/platform/tests/test_warden_fleet_proposal_recovery.py`, `src/platform/tests/test_warden_fleet_proposal_stale_portal.py`, `src/shared/packages/pyforge-warden/tests/unit/test_actuator.py`, `src/shared/packages/pyforge-warden/tests/unit/test_actuator_github_client.py`, `src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py`, `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md`
**Spec:** `planning-artifacts/specs/spec-29-1-an-unscannable-upload-fails-and-the-web-face-and-the-actuator-leave-nothing-behind.md`
**Given** `DW-warden-review-2026-11-24-1` reports five defects: the upload admits any file with a listed suffix and the job discards the scan's exit code, with `sbom_json` always `{}` and returned with 200; an uploaded blob is never deleted; a failed fix-PR open leaves its branch, a missing base sha yields a parentless commit and the bearer follows a cross-host redirect; an approved proposal stays `APPROVED` if the worker dies; and a whole-run actuator failure loses its cause
**When** each defect is first reproduced by a failing test, and then the upload and the job admit only the manifest names warden's discovery reads under the current flags (`pyforge.warden.discovery.discovered_manifest_names()`, so a native non-Python lockfile name is admitted only while `pyforge.warden.non_python_ecosystems` is on), a scan that read no manifest fails the job, the SBOM is the engine's own or `?kind=sbom` answers 404, the blob is removed when the job ends, a pull-request POST that raised deletes the ref it created and an accepted open with no url keeps its branch, a missing base sha fails the open before any commit, the token is sent to no host but the configured API host, an approved proposal older than the approval expiry can be dismissed and is never approved again, the proposals page lists such a proposal with a Dismiss form only, and a whole-run failure records its exception type and message in `actuation` and on the fleet proposal's error
**Then** the warden suite and the platform suite exit 0 with a test per defect that fails on the tree before the fix
**And** a defect the tree does not reproduce is recorded in the story spec as not a defect, with the command that was run, and no code moves for it
**And** the retry the row asks for a stale approval is not built: the open task refuses any approval of a proposal queued longer than the approval expiry, so a second approve could not open a pull request
**Status:** done

## Currency validation — 2026-08-26

Validated against the architecture's 2026-08-26 reconciliation pass (chain-currency
sweep). Findings, all confirmatory:

- **Story set matches ground truth.** Epics 1–10, 41 stories, map 1:1 to
  `sprint-status-ledger.yaml` keys and all read `done` (2026-08-26) — including the
  epic-7/8/9 rollups whose earlier `backlog` drift the Unifying Strategy
  `convergence.md` had flagged (since cleared).
- **The Canopy obligations (2026-08-24 section above) landed as written:** portal
  relocated to `django-warden` / `django_warden_fabric` with the `/compliance/`
  permanent redirect (2026-08-24, steward S-19.1); station MCP faces registered on
  the host (2026-08-25, steward Epic 21); Epic 10's skill/persona + PortalClient
  slice landed 2026-08-26.
- **The operating-model obligations hold in code:** Epic 9 shipped the hook book on
  `pyforge.core.hooks` with today's scanners as the default plugin bundle; the
  no-competing-verdict and green-without-Checkmarx invariants are test-enforced
  (9.3).
- No epic or story restructuring was needed; this note and the frontmatter bump are
  the only changes in this pass.

## Currency validation — 2026-09-14 (chain-currency sweep cascade)

Validated against the architecture spine as re-stamped today (its § Currency
reconciliation — 2026-09-14) and the PRD's same-day reconciliation.

- **Ledger agreement, re-measured with the real parser** (`fleet_scan.parse_sprint_status`,
  not a regex): **49/49 stories `done` across 12/12 epics.** Every `### Story` heading here
  maps 1:1 to a `sprint-status-ledger.yaml` key, no orphan either direction.
  **This supersedes the Spec's own figure**, which reads "43 story keys ... across eleven
  epics ... plus a twelfth epic minted 2026-09-09." That was a dated snapshot and the
  ledger is the enumerator; the Spec's number is not wrong so much as frozen. Left as-is
  in the Spec rather than hand-corrected — a Spec is re-derived from its memlog, not
  patched in place — and recorded here so the discrepancy is not re-discovered as a defect.
- **The PRD's newly recorded `review_required` gap is deliberately NOT minted as a story
  here.** The field is promised by FR9, the bypass feature description and the exit-code
  acceptance matrix, and occurs zero times in shipped `src/` or `tests/`. Closing it means
  either widening a **report schema the Spec closes at 1.1.0** or amending FR9 — either way
  a contract change that enters through `docs/dreams/<slug>.md` → `bmad-spec` → a Story,
  not through a currency sweep hand-writing an epic entry.
- **The station's coherence checkpoint is still red, and that is correct.** Three
  operator-owned questions sit in the Spec's `open_questions:` (is v1 released or
  story-complete; what becomes of the legacy Tier-1 spec; what promotes provenance and
  maintenance out of vision — four-axis or six-axis until then). No story is minted for
  them: they are decisions, not work items, and minting stories would convert an open
  question into an assumed answer.
- No epic or story content above was restructured; this note and the frontmatter
  `updated:`/`currency_review:` bumps are the whole edit.

## Currency reconciliation — 2026-09-20 (fleet consistency pass)

*Operator ruling 2026-09-20: every station's PRD, spine and epics are re-stamped in the same pass,
grace period or not, so the whole chain reads current for the foundry cutover. Trigger: the
station Spec's `.memlog.md` gained a 2026-09-20 event — the fleet consistency pass reconciled every
tracked story spec's frontmatter against the sprint ledger, matched each "Ledger status" line,
reconstructed missing Auto Run Results from `main`'s landing commits, fixed invalid frontmatter,
and let `sprint-ledger-sync` roll the epic keys up (`spec→prd→arch→epics` cascade). Bookkeeping only:
no requirement, decision, story or AD changes in this epics. `updated:` bumped to record that the
check ran.*

## Currency reconciliation — 2026-09-28

`arch→epics` edge after the spine's 2026-09-28 re-stamp (§ Currency reconciliation — 2026-09-28: CAP-24..26 land on
the existing decisions, plus two recorded boundary decisions — pixi at runtime only inside the actuator's real path, and
the fleet's home in `django-warden`). Epics 14, 15 and 16 decompose CAP-24 (FR-41), CAP-25 (FR-42) and CAP-26 (FR-43).
Two rows are minted `blocked` on another station's story — the Deps parser is station-local, so the gate is prose on
the `**Deps:**` line and the operator flips the row: **15.1** waits for mason Story 21.4 (the opengrep conda package)
and **16.1** for steward Story 75.1 (the GHE host credentials). **16.4** carries the lifted *Non-Python osv-scanner
ecosystems* Non-goal, the one CAP-26 clause that is core-scan work rather than `django-warden` work. Epic 9's unqualified
`FR-43` / `FR-44` citations are qualified as `canopy:FR-43` / `canopy:FR-44` in place, so they cannot be read as this
station's new FR-43. Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key (`14-1`..`14-3`, `15-1`,
`16-1`..`16-4`, and `epic-14`..`epic-16` with their `-retrospective` rows at `optional`, through the Tier-3 feed and
`sprint-ledger-sync`). `updated:` bumped.

## Currency reconciliation — 2026-10-07

`arch→epics` edge after the spine's 2026-10-07 re-stamp (§ Currency reconciliation — 2026-10-07: Story 17.1 and
Stories 14.1–14.2 land on the 2026-09-28 Decision 1 and the subprocess, temp-file and no-execution rules as written).
Validated Epics 14 and 17 against that section:

- **Epic 14's HARD boundaries hold as built.** The actuator stays post-verdict. The scanned tree is never written: the
  edit and the re-solve run in a `mkdtemp` copy, and a digest check fails the outcome if the tree moves. Dry-run returns
  before any solver or edit runs. pixi runs only on the real path, through `_engine_env()`. The `ComplianceReport`
  stays 1.1.0. Story 14.1 ships behind `pyforge.warden.fix_target_resolution` and Story 14.2 behind
  `pyforge.warden.fix_manifest_edit`, each on in dev and staging and off in production.
- **Story 14.2's Surface line differs from the build, and the story text is left as minted.** The copy and the
  re-solve live in a new `manifest_fixup.py`. `engines.py` did not change in 14.2, because `run_pixi_lock` came with
  14.1. The spine records the module addition.
- **Story 14.2's AC clause "the copy is gone after success and after a forced failure" now has a test.** The code
  removes the copy in a `finally` block. The cascade found no test for it, so the operator re-verify of 2026-10-07 added
  `test_throwaway_copy_is_removed_after_the_outcome` (re-solve succeeds, re-solve fails) and
  `test_throwaway_copy_is_removed_when_the_re_solve_raises` to `test_manifest_fixup.py`. This note does not change the story.
- **Story 14.3 is unchanged.** It still owes the estate allowlist and the draft-PR commit (the spine's sequencing note).
- **Epic 17 / Story 17.1 (`done`) fits the spine as written.** The reverted identity-merge change leaves grouping on
  Story 7.2's `PackageIdentity`.
- **Ledger agreement.** 59 `### Story` headings and 17 `## Epic` headings map 1:1 to the ledger's 59 story keys and
  17 `epic-<n>` keys. Story 14.2's row moves at its landing, through the Tier-3 feed; this note does not touch it.

No epic or story content above was restructured and no status changed; this section and the frontmatter `updated:`
bump are the whole edit.

## Currency reconciliation — 2026-10-10

The `arch→epics` edge, after the spine's 2026-10-10 re-stamp.

The gates of Stories 15.1 and 16.1 cleared: mason Story 21.4 (PR #1996) and steward Story 75.1 (PR #1664) are done on
main, and the operator ruled "yes flip the six cleared stories and dispatch them". Both ledger keys move `blocked → backlog`, and both story specs read `ready-for-dev`
with dated notes.

The two story blocks above are left as minted (they carry no Status line). Story 16.1's Surface names a `FleetRepo` model
and a `0002_*` migration that Story 16.2 already shipped; its spec records that. Every Story heading still maps 1:1 to a
`sprint-status-ledger.yaml` key, and no key was added or removed. `updated:` bumped.

## Currency reconciliation — 2026-10-11

The `arch→epics` edge, after the spine's 2026-10-11 re-stamp, and the operator's rulings of the same date.

Story 16.1 is re-scoped to an operator-designated github.com organisation, read through the operator's `gh` login.
Its key is kept and its title changed, and the Epic 16 note above records the rulings. Story 16.5 is minted under the
same CAP-26 (FR-43), with Deps S-16.1 and ledger `backlog`. Neither story names the target: the organisation, its
repositories and its projects live only in a gitignored local config.

Every Story heading still maps 1:1 to a `sprint-status-ledger.yaml` key. That is 61 `### Story` headings and 17
`## Epic` headings against 61 story keys and 17 `epic-<n>` keys. The one new key,
`16-5-warden-inventories-the-items-of-the-operator-designated-github-projects`, was added through the Tier-3 feed and
`sprint-ledger-sync`, and `epic-16` stays `in-progress`. `updated:` bumped.

Later the same day, the operator's ruling "Drop org from terms (Recommended)" minted Epic 18 / Story 18.1, a fix under
the same CAP-26 (no CAP, no FR, no AD moves): the leak guard forbids the listed terms everywhere and the organisation's
name only in warden's own files. That makes 62 `### Story` headings and 18 `## Epic` headings against 62 story keys
and 18 `epic-<n>` keys. The new keys, `18-1-the-leak-guard-forbids-the-listed-terms-everywhere-and-the-organisation-s-name-in-warden-s-files`,
`epic-18` (`backlog`) and `epic-18-retrospective` (`optional`), were added through the Tier-3 feed and
`sprint-ledger-sync`.

## Currency reconciliation — 2026-11-01

The `arch→epics` edge, after the spine's 2026-11-01 re-stamp (§ Currency reconciliation — 2026-11-01: the EGM fleet
audit's eight fix stories land on the 2026-09-28 Decisions 1 and 2 as written; no decision added, reversed or
removed).

- **What moved upstream.** `research/egm-audit-2026-11-01.md` records 30 findings on CAP-23..CAP-26 and Epics 13–16:
  28 accepted, 2 rejected, 0 deferred. On 2026-11-01 the Spec re-derived CAP-23..CAP-26 from them, and the PRD's
  FR-41..FR-43, NFR-C1 and NFR-S2 follow.
- **The fix stories.** The frontmatter's AMENDED 2026-11-01 entry minted 13.2 (CAP-23), 14.4 (CAP-24), 15.2 (CAP-25)
  and 16.6–16.10 (CAP-26), each at the end of its epic. All eight are `done`, and Epics 13–16 are `done` again in the
  ledger.
- **Validated against the spine.** Each fix story stays inside the module the spine assigns it: the TEA lens (13.2),
  the actuator's solver, edit and copy modules and `engines.py`'s pixi call (14.4), the SAST plugin and its shipped
  rules (15.2), and `django-warden` plus the `pyforge.warden` modules the fleet calls (16.6–16.10, with
  `manifest_locations.py` recorded as a new module).
- **The Epic 16 heading.** It read "on GitHub Enterprise"; its text now follows CAP-26's re-derived title, "Warden
  scans the enterprise fleet, one verdict per repo" (EGM audit cluster WAR-CL-3). The number, the `epic-16` key and
  every Story heading stay, and Story 16.1's ledger key keeps its 2026-09-28 slug.
- **Ledger agreement.** 76 `### Story` headings and 23 `## Epic` headings map 1:1 to the ledger's 76 story keys and
  23 `epic-<n>` keys.

No story content above was restructured and no status changed by this note. This section, the Epic 16 heading text
and the frontmatter note are the whole edit.

## Currency reconciliation — 2026-11-05

*Chain-currency cascade (arch -> epics), EGM audit, marshal Story 113.18.*

No story is minted. Dated notes land on Stories 16.2 and 16.4. No epic is added, and no story is renumbered.

## Currency reconciliation — 2026-11-10 (Story 25.2)

The `arch→epics` edge after the spine's re-stamp of the same pass (§ Currency reconciliation — 2026-11-10 there: the
module tree re-drawn as built, the two Python floor lines at 3.14; no AD added, amended or removed).

- **Inventory lines corrected in place.** *Portability* reads C1 Python ≥ 3.14 (decision D6) and pixi ≥ 0.80.0, the
  workspace's `requires-pixi` (NFR-C1's floor since 2026-11-01; this line still read 0.72.2). *Security*'s S9 claims
  an age only for the LTS registry, as NFR-S9 does (operator ruling 2026-11-10; row DW-warden-cutover-2026-11-10-1).
- **Epic 9's opening line** qualifies its foreign capability as `spec-pyforge-unifying-strategy:CAP-18`. Warden's own
  CAP-18 is environment-scoped lockfile extraction (FR-48, Epic 12).
- **Story 21.1** gains its missing `**Status:** done` line; its ledger key has read `done` since it landed. No other
  status line moves: the stories of Epics 25–27 are built on branch `cutover-readiness-2026-11-10`, and the change's
  ledger close promotes their keys.
- **Ledger agreement.** 84 `### Story` headings and 26 `## Epic` headings map 1:1 to the ledger's 84
  story keys and 26 `epic-<n>` keys.

No story is minted, renumbered or restructured. This section, the two inventory lines, Epic 9's opening line, Story
21.1's status line and the frontmatter note are the whole edit.

## Epic 30: Warden's verdict takes its exit codes from the declaration (spec-pyforge-steward:CAP-184)

Minted 2026-11-25 from the station Dream's entry of the same date on the operator ruling of 2026-11-25: "Unify for real". Steward Story 137.1 declares the exit-code domains; this Epic makes warden's `verdict.py` read its domain from there.
**HARD boundaries:**
- No exit code warden returns changes, `--warn-is-error` and `--allow-empty` included, and `verdict.py` stays the sole owner of the projection.
- No flag.

### Story 30.1: Warden's verdict takes its exit codes from the declaration

As a maintainer of warden's exit projection,
I want `pyforge.warden.verdict` to take each rung's exit code, the warn-as-error code and `130` from the `warden` domain of `pyforge.core.exit_domains`,
So that warden's numbers are declared once, beside the doctor domain that narrows it.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward:CAP-184 (each verdict module reads the declaration; no text change) and spec-pyforge-warden's verdict lattice (verdict.py stays its sole owner; no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: constants read numbers a declaration now holds)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/verdict.py`, `src/shared/packages/pyforge-warden/tests/meta/test_verdict_reads_the_exit_declaration.py`
**Spec:** `planning-artifacts/specs/spec-30-1-warden-s-verdict-takes-its-exit-codes-from-the-declaration.md`
**Given** warden's `verdict.py` spells its exit numbers
**When** it takes them from the `warden` domain of `pyforge.core.exit_domains`
**Then** `exit_code_for` returns the same code for every input it returned before, including `--warn-is-error` and `--allow-empty`, and a meta-test fails when warden's lattice domain differs from its declared domain
**And** `verdict.py` stays the sole owner of warden's exit projection
**Status:** done

## Epic 31: A tag of another spine is written qualified (spec-one-chain-per-station:CAP-9)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the four open convention items: "go with your recommendations, start in the suggested order". Marshal Story 123.1 extends `ad-citation-check` to station source; this Epic qualifies the tags warden's source cites from other spines.
**HARD boundaries:**
- Comments, docstrings and message text only: no behaviour, exit code or flag moves.
- A bare tag that means warden's own spine stays bare.

### Story 31.1: Warden's source cites the suite spine's decisions qualified

As a reader of warden's source,
I want a decision of another spine cited with that spine's prefix,
So that a bare `AD-n` here always means warden's own spine.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-one-chain-per-station:CAP-9 (the chain standard is one page, and that page holds the id grammar; realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix: citations in comments and messages are corrected)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/models.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/report.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/tea_advisory.py`
**Spec:** `planning-artifacts/specs/spec-31-1-warden-s-source-cites-the-suite-spine-s-decisions-qualified.md`
**Given** five warden modules cite the suite spine's `suite:AD-4`, `suite:AD-9` and `suite:AD-10` bare, and warden's own spine defines none
**When** each is written with the prefix of the spine it means (`suite:AD-4`, `suite:AD-9`, `suite:AD-10`)
**Then** `ad-citation-check` reports no bare tag in warden's source that warden's spine does not define
**And** warden's suites pass with no behaviour changed
**Status:** done

## Epic 32: Warden's verbs take both spellings for JSON (spec-pyforge-steward:CAP-185)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: one way to ask for JSON, by accepting both spellings on every station). Steward Story 144.1 adds the shared helper; this Epic has warden's parser call it.
**HARD boundaries:**
- Nothing is renamed or removed: every invocation that parsed before parses the same way.
- No flag, no capability text of `spec-pyforge-warden` moves, and the compiled station skill is not edited.

### Story 32.1: Warden's verbs take both spellings for JSON

As a caller scripting more than one station,
I want warden's verbs to take `--json` as well as `--format {text,json}`,
So that the same spelling works on every station.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-steward:CAP-185 (realized here; no text change in this station's Spec); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: an added spelling of an option each verb already has)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py`, `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md`
**Spec:** `planning-artifacts/specs/spec-32-1-warden-s-verbs-take-both-spellings-for-json.md`
**Given** warden's verbs take `--format {text,json}` and not `--json`
**When** its parser builder calls `pyforge.core.cli_output.align_json_options`
**Then** each such verb also takes `--json` with the same result, and `contract.md` lists it
**And** every invocation that parsed before parses the same way, and warden's contract test passes
**Status:** done

## Epic 33: Warden's self-check is not called doctor (spec-pyforge-warden CAP-8)

Minted 2026-11-26 from the station Dream's entry of the same date on the operator ruling of 2026-11-26 on the open convention items: "go with your recommendations, start in the suggested order" (the recommendation: the two self-diagnosis spellings that reuse the doctor station's name are renamed, warden's `scan --doctor` to `--self-check` and `mason doctor` to `mason self-check`, and the old spelling is accepted for one release with a notice).
**Amended 2026-11-26:** on the operator's ruling of the same day the old spelling is removed now (Story 33.2), not after a release, and the compiled station skill is regenerated (Story 33.3).
**Amended again 2026-11-26:** on the operator's ruling "close DW-warden-33-3-1 too", Story 33.4 edits two prose citation lines of the compiled skill outside its `[MANUAL]` blocks; the provenance map holds API exports only and a regeneration carries prose lines through, so the edit is the one sanctioned exception to the boundary below.
**HARD boundaries:**
- `--doctor` keeps working for one release: the same self-check and exit code, plus one line on stderr.
- The exit codes, the JSON document and the MCP face do not move; no capability text moves.
- The compiled station skill is not hand-edited; its regeneration is a deferred row. No flag.

### Story 33.1: Warden's self-check is --self-check, and --doctor is its old spelling

As a reader of a warden command line,
I want the self-check called `--self-check`,
So that it is not mistaken for the fleet's doctor station.

**Type:** feature • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-8 (no text change); FR-29 names the new spelling; no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1: a renamed spelling with the old one kept for a release)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py`, `src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py`, `src/shared/packages/pyforge-warden/tests/integration/test_doctor.py`, `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md`, `docs/how-to/scan-for-compliance-with-warden.md`, `docs-site/src/content/dossier/dossier.yml`, `.claude/skills/bmad-agent-warden/customize.toml`, `docs/governance/machine-readiness.yaml`, `docs/tutorials/onboard-a-machine.md`, `docs/foundry/marketplace/skills/warden/scan/SKILL.md`, `docs/foundry/marketplace/skills/warden/scan/steps.md`, `docs/foundry/marketplace/site/skills/warden/scan.html`, `docs/foundry/frames/stations/warden.frame.md`, `_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-33-1-warden-s-self-check-is-self-check-and-doctor-is-its-old-spelling.md`
**Given** warden's self-check is `scan --doctor`, the doctor station's name
**When** the flag is `--self-check` and `--doctor` is kept as its old spelling
**Then** both run the same self-check with the same exit code and stdout, and only `--doctor` prints one line on stderr saying it is renamed
**And** the contract, the how-to, the dossier and the persona prompt use `--self-check`, and two deferred rows hold the removal of `--doctor` and the skill's regeneration
**Status:** done

### Story 33.2: Warden's --doctor is gone, and --self-check is the one spelling

As a reader of a warden command line,
I want one spelling of the self-check,
So that the doctor station's name means only the doctor station.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-8 (no text change); FR-29; no AD moves
**Flag:** none (a removal on the operator's ruling)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py`, `src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py`, `src/shared/packages/pyforge-warden/tests/meta/test_public_contract.py`, `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md`, `docs/how-to/scan-for-compliance-with-warden.md`, `docs/foundry/marketplace/skills/warden/scan/SKILL.md`, `docs/foundry/marketplace/skills/warden/scan/steps.md`, `docs/foundry/marketplace/site/skills/warden/scan.html`, `docs/foundry/frames/stations/warden.frame.md`, `_bmad-output/projects/pyforge-warden/planning-artifacts/prds/prd-pyforge-warden-2026-07-14/prd.md`, `src/shared/packages/pyforge-warden/README.md`, `src/shared/packages/pyforge-warden/tests/integration/test_doctor.py`
**Spec:** `planning-artifacts/specs/spec-33-2-warden-s-doctor-is-gone-and-self-check-is-the-one-spelling.md`
**Given** Story 33.1 kept `--doctor` as an old spelling for one release
**When** the operator rules it removed now
**Then** `warden scan --doctor` is an unrecognized argument (exit 2) and `--self-check` runs the self-check
**And** the contract, the docs and the Frame name `--self-check` alone
**Status:** done

### Story 33.3: The warden station skill documents --self-check

As an agent reading warden's compiled skill,
I want the skill to name `scan --self-check`,
So that an agent never runs a refused flag.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-8 (no text change); no AD moves
**Flag:** none (a regenerated skill)
**Surface:** `.claude/skills/pyforge-warden/active/pyforge-warden/SKILL.md`, `src/shared/packages/pyforge-warden/tests/meta/test_skf_domain_skill.py`, `.claude/skills/pyforge-warden/0.1.2/pyforge-warden/SKILL.md`, `.claude/skills/pyforge-warden/skill-brief.yaml`, `AGENTS.md`, `docs/reference/skills-catalog.md`, `docs/reference/bmad-estate-llms-full.md`, `_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-33-3-the-warden-station-skill-documents-self-check.md`
**Given** the compiled skill still documents `scan --doctor`
**When** `skf-update-skill` regenerates it from the renamed source and `skf-export-skill` re-exports it
**Then** the skill names `scan --self-check` and no `--doctor`
**And** its meta-test pins the new spelling
**Status:** done

### Story 33.4: The warden station skill cites the schema's urn and the parser's prog

As an agent following warden's compiled skill to the source,
I want every fact it states to carry a citation that points at it,
So that a claim can be checked in one step.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-8 (no text change); no AD moves
**Flag:** none (two citations in a compiled skill; nothing is switched)
**Surface:** `.claude/skills/pyforge-warden/0.1.2/pyforge-warden/SKILL.md`, `_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-33-4-the-warden-station-skill-cites-the-schema-s-urn-and-the-parser-s-prog.md`
**Given** DW-warden-33-3-1 reports two citations a line off, and the skill states the schema's urn and the parser's `prog` without citing where
**When** each citation is read against main and the two missing ones are added
**Then** `report.py:192` (the schema version) and `report.py:193` (`TOOL_NAME`) are confirmed, and `data/report-schema.json:3` and `cli.py:446` are cited
**And** every citation in the skill resolves, warden's meta-tests pass, and the row closes with the corrected evidence
**Status:** done

## Epic 34: The fix-PR solver's pixi range follows the estate to 0.85 (spec-pyforge-warden CAP-12)

Minted 2026-11-27 from the station Dream's entry of the same date on the operator ruling of 2026-11-27: "update pixi to the latest too everywhere used pixi 0.85.0" (steward Epic 148).
**HARD boundaries:**
- The range's floor stays `pixi.toml`'s `requires-pixi` floor, and it still closes before the next untested minor.
- No capability text moves. No flag.

### Story 34.1: The fix-PR solver admits pixi 0.85

As the operator whose estate moved to pixi 0.85.0,
I want the fix-PR solver's pixi range to admit it,
So that the solver does not refuse the pixi CI and the workspace run.

**Type:** chore • **Effort:** S • **Deps:** steward 148.2 • **FR/AD:** spec-pyforge-warden CAP-12 (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py`, `src/shared/packages/pyforge-warden/tests/meta/test_engine_version_range_sync.py`, `src/shared/packages/pyforge-warden/tests/unit/test_engine_env_deptry.py`, `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md`
**Spec:** `planning-artifacts/specs/spec-34-1-the-fix-pr-solver-admits-pixi-0-85.md`
**Given** `PIXI_VERSION_RANGE` is `>=0.80.0,<0.82` and `requires-pixi` moves to `>=0.85.0`
**When** the range moves to `>=0.85.0,<0.86`
**Then** 0.85.0 is in range, and 0.84.2 and 0.86.0 are not
**And** the floor still equals `requires-pixi`'s, and warden's suites pass
**Status:** done


## Epic 35: The sample's accepted warden findings are fixed (spec-pyforge-warden CAP-29)

Minted 2026-11-28 from the station Dream's entry of the same date on the operator's ruling of 2026-11-28, "accept all 18 and fix them in a single pr", on the EGM sample recorded in `_bmad-output/projects/pyforge-marshal/planning-artifacts/research/egm-audit-2026-11-05.md` § Sample.
**HARD boundaries:**
- Each story fixes only the findings it names, each re-verified against the tree. No flag (fixes and chores).

### Story 35.1: The fleet clone and solver run inside a stated trust boundary

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S56, S58 fixed,
So that the text and the code say what is true.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-29 (amended 2026-11-28); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/fleet.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py`, `src/shared/packages/pyforge-warden/tests/unit/test_pixi_lock_trust_boundary.py`, `src/shared/packages/pyforge-warden/tests/unit/test_engine_env_deptry.py`, `src/platform/tests/test_warden_fleet_clone_boundary.py`, `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md`
**Spec:** `planning-artifacts/specs/spec-35-1-the-fleet-clone-and-solver-run-inside-a-stated-trust-boundary.md`
**Given** warden clones other repositories with the whole environment and no hook, submodule or LFS limit, runs a solver on their manifests with every credential inherited, and measures one expiry setting as two unnamed clocks
**When** the clone runs with hooks, submodules and LFS off and a credential only where git needs it, the solver runs with credentials scrubbed, and CAP-29 and `contract.md` name the boundary and both clocks
**Then** offline tests fail when a clone or solver gets the full environment or a clone runs hooks
**And** each finding is recorded fixed in the story spec with its sample id
**Status:** done

### Story 35.2: A vanished or renamed repository goes inactive in the fleet inventory

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S54 fixed,
So that the text and the code say what is true.

**Type:** fix • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-26 (realized, no text change); no AD moves
**Flag:** none (`spec-feature-flag-governance` Q1, a fix)
**Surface:** `src/shared/packages/django-warden/src/django_warden_fabric/{models.py,fleet_inventory.py,tasks.py}`, `src/shared/packages/django-warden/src/django_warden_fabric/migrations/0005_fleetrepo_active.py`, `src/platform/db/changelog/**`, `src/platform/db/sqlmigrate-map.yaml`, `src/platform/tests/test_warden_fleet_inventory.py`, `src/platform/tests/test_warden_fleet_run.py`, `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-16-2-*.md`, `_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md` (DW-warden-16-1)
**Spec:** `planning-artifacts/specs/spec-35-2-a-vanished-or-renamed-repository-goes-inactive-in-the-fleet-inventory.md`
**Given** `persist_fleet_repos` only upserts and `run_fleet_run` scans every row, so a vanished or renamed repository lingers and is scanned every run
**When** a complete listing marks absent rows inactive, the run skips them, and a row that reappears is reactivated
**Then** tests cover a vanished row, a rename, an incomplete listing and a reappearance
**And** each finding is recorded fixed in the story spec with its sample id
**Status:** done

### Story 35.3: Warden's epics, skill test and skill description say what is true

As an agent or operator relying on this station's contract,
I want EGM sample finding(s) S55, S59, S60 fixed,
So that the text and the code say what is true.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** no capability text moves; no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/epics.md`, `.claude/skills/pyforge-warden/**`, `src/shared/packages/pyforge-warden/tests/**`
**Spec:** `planning-artifacts/specs/spec-35-3-warden-s-epics-skill-test-and-skill-description-say-what-is-true.md`
**Given** Epic 16's preamble says it closes when Story 16.5 lands, the skill test checks only that a provenance line is in range, and the skill description reads as telling the persona not to use it
**When** the preamble, the test and the description are corrected
**Then** the strengthened test fails when an export name is not at its source line
**And** each finding is recorded fixed in the story spec with its sample id
**Status:** done

## Epic 36: Warden discovers the PyPI manifests (spec-pyforge-warden CAP-2)

Minted 2026-11-29 from the station Dream's entry of the same date on the operator ruling of 2026-11-29, "Build the discovery", on `DW-warden-cap2-2026-11-28-1` (found by herald Epic 67's review, 2026-11-28).
**HARD boundaries:**
- osv-scanner parses; `extract/` gains no parser, and no version reaches the inventory that osv-scanner did not return and, for `requirements.txt`, a line does not pin exactly.
- Flag off keeps today's report byte-identical. No capability text, FR or AD moves.

### Story 36.1: Warden discovers requirements.txt and the PyPI lockfiles

As a developer whose project declares its dependencies in `requirements.txt` or locks them with Poetry, PDM, uv, Pipenv or a PEP 751 lock,
I want `warden scan` to find those files and hand each to osv-scanner's own parser,
So that the scan assesses them instead of exiting 2 with "no recognized manifest found".

**Type:** feature • **Effort:** M • **Deps:** — • **FR/AD:** spec-pyforge-warden CAP-2 (realized, no text change), FR-4 (realized, no text change); no AD moves
**Flag:** `pyforge.warden.pypi_manifests` (global; on in every environment from landing, cleanup due 2027-02-27; fallback: `requirements.txt` and the PyPI lockfiles are not discovered, as before)
**Surface:** `src/shared/packages/pyforge-warden/src/pyforge/warden/pypi_manifests.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/discovery.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py`, `src/shared/packages/pyforge-warden/tests/unit/test_pypi_manifests.py`, `src/platform/config/flags.json`, `src/platform/config/flag-overlays.json`, `src/shared/packages/pyforge-core/tests/unit/test_flags.py`, `src/platform/tests/test_openfeature_file_flags.py`, `src/platform/tests/test_warden_portal_job_outcomes.py`, `docs/governance/flag-inventory/pyforge-warden.md`, `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/contract.md`, `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/proof-map.md`, `presentations/pyforge-warden/**`, `_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md` (DW-warden-cap2-2026-11-28-1)
**Spec:** `planning-artifacts/specs/spec-36-1-warden-discovers-requirements-txt-and-the-pypi-lockfiles.md`
**Given** discovery reads none of `requirements.txt`, `poetry.lock`, `pdm.lock`, `uv.lock`, `Pipfile.lock` or `pylock.toml`, and a folder holding only `requirements.txt` and `app.py` exits 2
**When** the flag is on and each file goes to osv-scanner's own parser by path, a `requirements.txt` version kept only where a line pins it exactly
**Then** each format's planted fixture yields its two components and the fixture advisory, and the `requirements.txt`-only folder no longer exits 2
**And** with the flag off the report is byte-identical to before, and a line osv-scanner drops stays a visible, withheld component
**Status:** done

## Epic 37: The deferral burn-down closes what is done and fixes what is small

Minted 2026-11-29 from the station Dream's entry of the same date, "the deferral burn-down closes what is done and fixes what is small", on the operator ruling of 2026-11-29 ("closures + all 327"). The triage of that date, ten read-only agents against main `29ed526669`, found no row to close and 7 quick fixes for warden. Story-sized rows and ruling rows stay out of this epic. No capability text moves.

**HARD boundaries:**
- No capability text moves: every closure and every quick fix is under the CAP its row names, realized with no text change.
- A closure is confirmed in the file, line or commit its evidence names before the row moves. A claim that does not hold stays open.
- A quick fix stays about 30 lines and carries a test that fails before the change when the fix is code. A fix that needs a ruling, a governance file, a Spec text change or an outward act stays open.
- No flag: Story 37.1 is a chore and Story 37.2 is a fix (`spec-feature-flag-governance` Q1).
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

### Story 37.1: the ledger closes the rows the burn-down found done

As an operator reading warden's deferred-work ledger,
I want the rows the burn-down found already fixed, obsolete or duplicate to say so,
So that the open list is only work that is still open.

**Type:** chore • **Effort:** S • **Deps:** — • **FR/AD:** the CAP named on each closed row (realized, no text change); no AD moves
**Flag:** none (`type: chore`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md`
**Spec:** `planning-artifacts/specs/spec-37-1-the-ledger-closes-the-rows-the-burn-down-found-done.md`
**Given** the triage's close list for warden is empty (0 rows), and one of eight closures sampled across the fleet was wrong
**When** the empty list is confirmed against the ledger and no row is moved on the list's word
**Then** `warden`'s deferred-work ledger gains no closure from this story, `deferred-work-check` exits 0, and a row later shown to belong on the list is named in the story spec's Spec Change Log rather than closed unseen
**Status:** done

### Story 37.2: the burn-down's quick fixes

As an operator clearing warden's small deferred rows,
I want each quick fix made and proved by a test,
So that the row can close without a new capability.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** the CAP named on each fixed row (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md`, `src/platform/tests/test_warden_fleet_inventory.py`, `src/platform/tests/test_warden_fleet_proposal_stale_portal.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/hygiene.py`, `src/shared/packages/pyforge-warden/tests/unit/test_hygiene.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/pypi_manifests.py`, `src/shared/packages/pyforge-warden/tests/unit/test_pypi_manifests.py`, `src/shared/packages/pyforge-warden/tests/unit/test_non_python_lockfiles.py`, `src/shared/packages/pyforge-warden/tests/fixtures/projects`, `tests/scripts/test_exit_code_domains_are_declared.py`, `tests/scripts/test_pyforge_ci_is_stdlib_only.py`, `pixi.toml`
**Spec:** `planning-artifacts/specs/spec-37-2-the-burn-down-s-quick-fixes.md`
**Given** the triage lists 7 warden quick fixes, sorted with the worst first, each still to be re-read against the tree
**When** each row that is still real gets the smallest change that fixes it, and a test that fails before the change when the fix is code
**Then** the row is `resolved` with a resolution line dated 2026-11-29, and `warden`'s package suite, live-tree suite and `lint-types` exit 0
**And** a fix bigger than about 30 lines, or one that needs a ruling, a governance file, a Spec text change or an outward act, stays `open` and is named in the story spec's Spec Change Log
**Status:** done

## Epic 38: A Cursor pilot burns down four small warden rows under the new gates

Minted 2026-11-30 from the station Dream's entry of the same date, "a Cursor pilot burns down four small warden rows under the new gates", on operator ruling D22 of 2026-11-29. Cursor carries out the burn-down; the gates PR #2461 put on `main` judge it; an audit in a fresh session reads the run against the gap analysis's § 2 failure table and writes its findings into the story spec. No capability text moves.

**HARD boundaries:**
- No capability text moves: each fix is under `spec-pyforge-warden` CAP-5, CAP-6 or CAP-8, realized with no text change.
- Each `fixed` row is proved by `pixi run -e pyforge-guild pyforge steward preflight prove-row <DW-id> --station warden` (exit 0), and its `resolution:` line cites a path:line or a commit SHA and a test node.
- The JSON report schema (`data/report-schema.json`) does not move.
- One writer in the worktree; both warden suites before each commit; no `PYFORGE_PREFLIGHT_SKIP=1` push.
- No flag: Story 38.1 is a fix (`spec-feature-flag-governance` Q1).
- No hand edit of `SPEC.md` or `sprint-status-ledger.yaml`.

### Story 38.1: the Cursor pilot's four warden fixes

As an operator who needs the burn-down gates to hold for a harness other than Claude,
I want Cursor to fix four small warden rows under those gates,
So that each closure carries its own proof and the audit can say what the gates caught.

**Type:** fix • **Effort:** S • **Deps:** — • **FR/AD:** `spec-pyforge-warden` CAP-5, CAP-6 and CAP-8 (realized, no text change); no AD moves
**Flag:** none (`type: fix`, `spec-feature-flag-governance` Q1)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/deferred-work-ledger.md`, `_bmad-output/projects/pyforge-doctor/planning-artifacts/deferred-work-ledger.md`, `_bmad-output/projects/pyforge-steward/planning-artifacts/deferred-work-ledger.md`, `src/shared/packages/pyforge-warden/src/pyforge/warden/waiver.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/report.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/cli.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/currency.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/config.py`, `src/shared/packages/pyforge-warden/src/pyforge/warden/engines.py`, `src/shared/packages/pyforge-warden/tests/unit/test_waiver.py`, `src/shared/packages/pyforge-warden/tests/unit/test_report.py`, `src/shared/packages/pyforge-warden/tests/unit/test_config.py`, `src/shared/packages/pyforge-warden/tests/unit/test_cli_doctor.py`
**Spec:** `planning-artifacts/specs/spec-38-1-the-cursor-pilot-s-four-warden-fixes.md`
**Given** four open warden rows, DW-6-8-5, DW-6-5-2, DW-6-3-4 and DW-5-1-5, each re-read against main `44cf4ac1f8`
**When** Cursor writes each row's test first, sees it fail on the unchanged code, makes the smallest fix, and proves the row with `pyforge steward preflight prove-row <DW-id> --station warden`
**Then** each row is `resolved` with a resolution line that cites a path:line or a commit SHA and a test node, `deferred-work-check` and `hunk-survival-check` exit 0, and `pyforge-warden-test`, `pyforge-warden-live-test` and `lint-types` exit 0
**And** a full `pr-preflight` exits 0 on HEAD and posts the `pyforge/preflight-full` receipt, and the audit's verdict for each § 2 failure class (caught, prevented or missed) is written in the story spec
**Status:** done

## Epic 39: Warden's converted history passes v7's rules (spec-pyforge-steward:CAP-200)

Minted 2026-12-07 from the station Dream's entry of the same date, "warden's converted history passes v7's rules", on the operator's rulings of that day (recorded on `docs/dreams/pyforge-steward.md`, the entry "The operator answers what the plan of the move to BMAD v7 left open"): (am) 'Judge everything by v7 rules', (an) 'Rewrite until clean', (au) 'After the merge; gates flip when clean (Recommended)' and (bf) 'Confirm all seven (Recommended)', which confirms as written "The history rewrite runs station by station through the v7 dispatch, as its own Epics on main." The Epic realizes `spec-pyforge-steward:CAP-200` (converted history is rewritten until it passes v7's rules), which steward's lane mints in the same change. Warden had no lane in the planning change of 2026-12-06: steward's Stories 165.6 and 165.11 carry its readers, and this Epic is the rewrite alone. This mint moves no capability of `spec-pyforge-warden` and writes no decision line on its memlog.

This plan reads the four rulings as follows; the reading is the plan's, not the operator's words. After the move warden's capability lines are the requirement lines of its initiative ticket and its story specs are plans (steward's Stories 164.3 and 164.4). No converted line or plan is exempt and none is baselined: each is rewritten until `spec_lint.py` and `tickets.py trace` report nothing on warden's initiative. The move merges with doctor's sources `spec-lint` and `ticket-trace` advisory and their findings counted (doctor's Story 83.11), and each source starts failing a pull request in a Story of doctor's Epic 84, which waits on this Epic's Stories and on every other station's. Ruling (n) of 2026-12-06 names a container ticket's requirement and invariant lines; this plan reads it as not binding a line of another document of the initiative, such as the PRD beside the ticket.

Where the rewrite starts for warden, read at `0c3827120e` on 2026-12-07 (each count is taken again when its Story is built):

- `spec-pyforge-warden` holds 29 capability lines, numbered 1 to 29. Each names a Spec after `←`: 19 name `spec-pyforge-warden` itself and 10 name one of three absorbed Specs, each with that Spec's own number.
- `epics.md` holds 37 Epics and 101 Stories before this Epic (38 and 103 with it), every Story `done`, and 101 story-spec files stand under `planning-artifacts/specs/`. Eight Epic headings name a capability of another Spec, and this Epic's is a ninth.
- Warden is the station the rehearsals converted (2026-12-06 and 2026-12-07, on disposable clones; the reports are on the operator's machine, not in this repository). The conversion made 37 epic files, 101 entries and 101 plans, every one `done`; 55 of the plans have no `baseline_revision`. After the fold and the repair the ticket declares 69 ids: the 29 capability ids and `R1` to `R40`, which the conversion derived from the PRD; by operator ruling 2026-12-10 (bl), 'Prefixed REQ ids (Recommended)', the repair of steward Story 164.4 rewrites those forty as prefixed `REQ` ids, `<PREFIX>-REQ-<n> (FR-<n>)`, before this Story runs (the form is the choice's text, the session's).
- The linter there: 208 findings in 10 files (115 `ears-missing-pattern`, 79 `ste-sentence-length`, 14 `ste-vague-qualifier`). 121 sit on the ticket's own file and touch every one of its 69 requirement lines: 58 on the 29 capability lines and 63 on the 40 derived from the PRD. 74 sit in the PRD beside the ticket and 13 in eight other documents, 6 of them in archive copies. The linter reads a requirement line as one clause: one `shall`, at most 25 words, no vague qualifier, no actorless passive. It skips a file whose status is `done` or `dropped`, a plan and a memlog, so it read none of the 37 epic files.
- The trace there: 52 of the 69 ids covered and 17 not (warden's capabilities 1, 3 to 7, 9 to 11, 13 to 15 and 18 to 22), no dangling cover, no covers drift, 30 of 37 epics clean, and 25 of 101 plans that did not name an id their entry covers (52 ids). The prefixed form gives the same result once every place that carries an id agrees.
- A bare number in an old plan is not always warden's own: 45 bare tokens are an absorbed Spec's old numbers, 36 of them in the six plans of Epic 12, and `trace` reports the same whether they are rewritten or left.

Every Story is minted `blocked` and no story spec is minted yet (the precedent is steward's Epic 159). The Stories are held until the execution pull request of the move has merged and the operator releases them; an agent never flips the key. Each then runs on `main` through the v7 dispatch (marshal's Story 139.2). A dependency on another station's Story is written `<station>:S-<epic>.<story>`.

**HARD boundaries:**
- The Epic runs on `main` after the execution pull request has merged. No Story of it runs on the execution branch, and none before the operator releases it.
- A requirement line of the initiative ticket changes only through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` first (operator ruling 2026-12-06 (n): 'Through bmad-agent-po (Recommended)'). No Story hand-edits one.
- A rewritten line keeps its id, and no id is dropped or renumbered. By operator rulings 2026-12-07 (aj): 'v7.2 ids everywhere (Recommended)' and (be): 'Prefix every Spec', an id is carried verbatim and carries a prefix; `WARDEN` is this plan's proposal until the operator reviews the prefixes, and the table's one home is steward's Story 164.4.
- A finding clears by a rewrite. None is baselined, exempted or silenced, and no checker's rule, word limit or file list is changed here: the counts are those of doctor's two sources.
- A rewrite Story edits no dated Dream entry and no archive copy.
- The rewrite moves no product code, and no report schema, policy or exit code of warden's. Both halves of warden's suite pass after each Story.
- Each Story takes its counts again when it is built. When one build cannot hold a Story, `bmad-agent-po` splits it into batches after the move, each a ticket of this Epic.
- No flag (`type: chore`; the flag rule binds `type: feature` only). Nothing is written to B, and its pin does not move here.
- Epic 39's number is re-checked against origin/main's highest warden Epic before this block merges; renumber only the lines the branch added. Only the operator flips a `blocked` key.

### Story 39.1: warden's requirement lines pass spec lint, each changed through bmad-agent-po

As the operator who ruled that converted history is judged by v7's rules and rewritten until it is clean,
I want every requirement line of warden's initiative rewritten until the specification linter reports nothing on it,
So that doctor's `spec-lint` count for warden is zero and the check can start failing a pull request.

**Type:** chore • **Effort:** L • **Deps:** steward:S-165.9, doctor:S-83.11 • **FR/AD:** spec-pyforge-steward:CAP-200 (realized here); this mint moves no capability of `spec-pyforge-warden`, and when the Story is built the wording of warden's requirement lines changes through `bmad-agent-po`, each id kept; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/spec-pyforge-warden/SPEC.md` (its 29 capability lines, as the requirement lines of warden's initiative ticket, with that ticket's `.memlog.md`, where steward's Stories 164.3 and 164.4 leave them), `_bmad-output/projects/pyforge-warden/planning-artifacts/prds/prd-pyforge-warden-2026-07-14/prd.md` (the requirement lines the conversion derives from it, and the file itself where the linter reads it), the other live documents of warden's initiative that the linter reads (each where Story 164.3 leaves it)
**Given** the execution pull request has merged and warden's store is its initiative under `program-pyforge`; `spec-pyforge-warden` holds 29 capability lines today (numbered 1 to 29, main `0c3827120e`), each of which the fold makes one requirement line, beside the lines the conversion derives from warden's PRD (40 in the rehearsal); the linter reads a requirement line as one clause and asks for one `shall`, at most 25 words, no vague qualifier and no actorless passive; and in the rehearsal it printed 208 findings for warden, 121 on the ticket's 69 requirement lines with none of the 69 clean, 74 in the PRD beside the ticket and 13 in eight other documents, 6 of them in archive copies
**When** the Story takes the count again from doctor's `spec-lint` source; each requirement line with a finding is rewritten through `bmad-agent-po`, which records the decision in the ticket's `.memlog.md` before the line changes; a line that holds several requirements is rewritten in place under its own id, and no id is minted, split or renumbered (spec-pyforge-steward:CAP-200's success: the ids `tickets.py trace` declares are the same before and after); where a line cannot pass without becoming several, the Story stops and asks the operator; and a finding on a line of another live document of the initiative (the PRD beside the ticket, the deferral ledger, a research or test-design document) is cleared by rewriting that line in its own file
**Then** `spec_lint.py --fail-on-findings` over every file doctor's `spec-lint` source reads for warden exits 0, and that source reports no finding for warden; `tickets.py trace` declares the same ids before and after the Story, none added, lost or renumbered; the ticket's `.memlog.md` holds a decision for each changed requirement line; and both halves of warden's suite pass in `pyforge-warden`
**And** the Story's evidence gives the count it started from, by rule and by file, and for each changed id the text before and after; no finding is baselined or exempted and no archive copy or dated Dream entry is edited, so a finding the Story cannot clear by a rewrite stops it and is reported with its file and line; a test or reader that depended on a line's former wording is named in the evidence; the Story stops and reports if the dispatched session cannot drive `bmad-agent-po`; when one build cannot hold the lines, `bmad-agent-po` splits the Story into batches, each a ticket of this Epic, and warden's count is zero only when the last one lands
**Status:** blocked (held until the execution pull request has merged and the operator releases it)

### Story 39.2: warden's plans and entries pass the ticket trace

As the operator who ruled that converted plans are judged by v7's rules like everything else,
I want every epic, entry and plan of warden's initiative rewritten until the coverage trace reports nothing on it,
So that doctor's `ticket-trace` count for warden is zero and the check can start failing a pull request.

**Type:** chore • **Effort:** L • **Deps:** S-39.1, steward:S-165.9, doctor:S-83.11 • **FR/AD:** spec-pyforge-steward:CAP-200 (realized here); no capability of `spec-pyforge-warden` is minted or amended; no AD moves
**Flag:** none (`type: chore`; the flag rule binds `type: feature` only)
**Surface:** `_bmad-output/projects/pyforge-warden/planning-artifacts/epics.md` (its Epics and Stories, as the epic files, the entries and their covers in warden's initiative, where steward's Story 164.3 leaves them), the story specs under `_bmad-output/projects/pyforge-warden/planning-artifacts/specs/` (101 files today, as plans, where Story 164.3 leaves them)
**Given** Story 39.1 has left warden's requirement lines as they will stay; `epics.md` holds 37 Epics and 101 Stories before this Epic and 101 story-spec files stand beside them (main `0c3827120e`), which the conversion turns into epic files, entries and plans; `tickets.py trace` reports an id no epic covers, a cover that names no declared id, a cover that differs between an epic's row in the initiative and the epic file's frontmatter, and a plan that does not name an id its entry covers, and it matches a plan by the id's exact text; in the rehearsal it found 17 of warden's 69 ids with no cover, 7 of 37 epics not clean and 25 of 101 plans missing an id (52 ids); 45 bare tokens in old plans are an absorbed Spec's old numbers; and eight Epic headings name a capability of another Spec, this Epic's a ninth, while `trace` reports another initiative's id in a cover as dangling
**When** the Story takes the count again from doctor's `ticket-trace` source; each id with no cover gains its cover on the epic and the entries that realized it, in both of the epic's places and in the plan's text together; a cover that is wrong is removed in the same places; a bare number in a plan is read through its capability line's `←` marker before it is written as warden's id; and an Epic that realizes another initiative's capability keeps that id in its text and not as a cover
**Then** `tickets.py trace` on warden's initiative reports it clean: no id without a cover, no dangling cover, no covers drift, every epic clean and no plan with a missing id; doctor's `ticket-trace` source reports no finding for warden, and where that source keeps a baseline it holds no row of warden's; `tickets.py status` counts the same tickets by status as before the Story; and both halves of warden's suite pass in `pyforge-warden`
**And** the Story's evidence gives the count it started from by class, and for each id that had no cover the epic and entries that now cover it; a capability that no Story realized is named to the operator and not covered by a guess; no plan's status, `baseline_revision` or review record is changed (v7's migration rule, `.claude/docs/bmad-v7-knowledge-base.md`: a `baseline_revision` is kept only where the record holds a trustworthy one, and missing ones are listed, never inferred; neither `tickets.py trace` nor `spec_lint.py` reads the field; the plans with no `baseline_revision` are listed in the Story's evidence), and no archive copy or dated Dream entry is edited; the Story stops and asks if steward's Story 164.4 rules another form for another initiative's capability; when one build cannot hold the plans, `bmad-agent-po` splits the Story into batches, each a ticket of this Epic, and warden's count is zero only when the last one lands
**Status:** blocked (held until the execution pull request has merged and the operator releases it; Story 39.2 also waits on Story 39.1)

## Currency reconciliation — 2026-11-26 (the tag rule reaches station source)

*Chain-currency cascade (arch -> epics).* 2026-11-26: Epic 31 / Story 31.1 minted under `spec-one-chain-per-station` (its capability 9, realized with no text change); no AD moves. The keys go through the Tier-3 feed and `sprint-ledger-sync`. **Content changed:** the Epic, this section and `updated:`.
