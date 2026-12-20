---
name: pyforge-doctor
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: facade over existing instruments (pipes-and-filters gather → normalize →
  rank)
scope: pyforge-doctor v1 — the doctor CLI (check/monitor/diagnose verbs) as an in-repo
  pixi workspace member consolidating pyforge-warden + cf_atlas
status: final
created: '2026-07-25'
updated: '2026-12-19'   # RE-STAMPED 2026-12-19 (chain-currency cascade (PRD -> arch) after doctor Story 84.1: the PRD's section of that date records the rewrite of the requirement lines as EARS clauses; no AD added, amended or removed in meaning; see § Currency reconciliation — 2026-12-19). Prior '2026-12-17'   # RE-STAMPED 2026-12-17 (the chain-currency sweep on the BMAD v7 tree: prd->arch cascade for the PRD's section of that date; AD-11's artifact sentence and test cite and AD-13's test path restated in place; no AD added or removed, none changes its decision; see § Currency reconciliation — 2026-12-17). Prior 2026-12-10: RE-STAMPED 2026-12-10 (the gates wait on eighteen rewrite Stories; Epic 84): chain-currency cascade (PRD -> arch) for FR-40's one restated clause; no AD added, amended or removed. See § Currency reconciliation — 2026-12-10 (the gates wait on eighteen rewrite Stories). Prior '2026-12-07'   # RE-STAMPED 2026-12-07 (the operator's answers reach doctor's part of the move to BMAD v7; Epics 83 and 84): chain-currency cascade (PRD -> arch) for FR-40 and the restated FR-37 to FR-39; no AD added, amended or removed. See § Currency reconciliation — 2026-12-07 (the operator's answers reach doctor's part of the move to BMAD v7). Prior '2026-12-06'   # RE-STAMPED 2026-12-06, later (doctor's detectors read the v7 ticket tree; Epic 83): chain-currency cascade (PRD -> arch) for FR-37 to FR-39; no AD added, amended or removed. See § Currency reconciliation — 2026-12-06 (doctor's detectors read the v7 ticket tree). Prior '2026-12-06'   # RE-STAMPED 2026-12-06 (the pixi-currency staleness check retires; Story 21.17): chain-currency cascade (PRD -> arch) for CAP-69's retirement; one module leaves behind the dispatcher; no AD moves. See § Currency reconciliation — 2026-12-06. Prior '2026-11-30'   # AMENDED 2026-11-30 (the Cursor pilot's audit closes doctor's four gate gaps; Epic 78): chain-currency cascade (PRD -> arch) for FR-36 (<- CAP-103), FR-35's restated consequences and CAP-29's amendment; AD-15 amended by one clause (`--fail-unevaluable`, for `hunk-survival` in a blocking CI step only); no AD added or removed; see § Currency reconciliation — 2026-11-30. Prior '2026-11-29'   # RE-STAMPED 2026-11-29 (a resolved row carries its proof, and its fix survives the branch; Epic 77): chain-currency cascade (PRD -> arch) for FR-35 (<- CAP-102) and CAP-29's amendment; no AD added, amended or removed; see § Currency reconciliation — 2026-11-29. Prior '2026-11-28'   # RE-STAMPED 2026-11-28 (herald's outputs state the present and stay current; Epic 74): chain-currency cascade (PRD -> arch); CAP-101 lands on the ADs as written; no AD added, amended or removed. Prior '2026-11-26'   # RE-STAMPED 2026-11-26 (the tag rule reaches station source): chain-currency cascade (PRD -> arch); no AD added, amended or removed. Prior 2026-11-17: RE-STAMPED 2026-11-17 (the full documentation refresh; Epic 59): CAP-84 amended lands on the ADs as written; no AD added or changed; see § Currency reconciliation — 2026-11-17. Prior '2026-11-10'   # AMENDED 2026-11-10 (the cutover readiness audit, the mint of Epics 56-58): AD-15 added (a source that cannot measure its subject says so; the aggregate reads it unmeasured, never pass); see § Currency reconciliation — 2026-11-10. Prior '2026-11-05'   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (PRD -> arch); no CAP, FR or AD is minted. Prior '2026-11-01'   # RE-STAMPED 2026-11-01 (EGM fleet audit, marshal Story 113.7): prd->arch cascade after the PRD's re-stamp of the same date (_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/research/egm-audit-2026-11-01.md, the CAP-89..CAP-93 re-derive, fix Stories 45.4, 48.3 and 50.2 done); every fix lands on AD-1, AD-2, AD-3, AD-5, AD-6, AD-12 and AD-14 as written; no AD added, amended or removed. See § Currency reconciliation — 2026-11-01. Prior '2026-10-27'   # RE-STAMPED 2026-10-27 (chain currency, behind-code): prd->arch cascade after the PRD's re-stamp of the same date; no decision changes. Prior '2026-10-26'   # RE-STAMPED 2026-10-26 (CAP-7 retrofit, Epic 51): prd->arch cascade; no decision changes. Prior '2026-10-26'   # RE-STAMPED 2026-10-26 (Story 50.1): prd->arch cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 50.1): FR-14/FR-15 arrows and FR-16's heading; the upgraded fr-without-cap lands on AD-1 (library, not subprocess) and the one_chain source as built; no AD added, amended or removed. See § Currency reconciliation — 2026-10-26 (Story 50.1). Prior '2026-10-24'   # RE-STAMPED 2026-10-24: prd→arch cascade for the PRD's 2026-10-24 re-stamp (Story 30.4, a fix under FR-17: the docs, Dream and planning warn backlog); no AD added or amended. See § Currency reconciliation — 2026-10-24. Prior '2026-10-22'   # RE-STAMPED 2026-10-22: prd→arch cascade for the PRD's 2026-10-22 re-stamp (Story 45.3, a test-only fix under FR-22: the fleet-picture probe guard in CFE's meta-test); no AD added or amended. See § Currency reconciliation — 2026-10-22. Prior '2026-10-17'   # RE-STAMPED 2026-10-17: prd→arch cascade for the PRD's 2026-10-17 re-stamp (Story 49.1, a fix under FR-15: the detector registry's task match); no AD added or amended. See § Currency reconciliation — 2026-10-17. Prior '2026-10-14'   # RE-STAMPED 2026-10-14 (Pages site): prd→arch cascade for FR-23 / CAP-90 and FR-24 / CAP-91 (Epic 48, the Pages site registry and the pages-liveness source); AD-14 added (docs/map.yaml is the one registry of the published site; Doctor owns the registry, never a renderer); no AD amended. See § Currency reconciliation — 2026-10-14 (Pages site). Prior '2026-10-14'   # RE-STAMPED 2026-10-14: prd→arch cascade for FR-22 / CAP-89 (Epic 45, the ci-pause-drift source); no AD amended. See § Currency reconciliation — 2026-10-14. Prior '2026-10-13'   # RE-STAMPED 2026-10-13: chain-currency cascade (spec -> PRD -> arch) for Stories 42.1, 43.1, 44.1 and 46.1 as landed; no AD change. See § Currency reconciliation — 2026-10-13. Prior '2026-10-10'   # RE-STAMPED 2026-10-10: prd→arch cascade for the PRD's 2026-10-10 re-stamp (Stories 33.1 and 37.1 move blocked -> backlog; fix Stories 6.13 and 34.6 minted 2026-10-07); no AD amended; § Currency reconciliation — 2026-10-10 appended. Prior: RE-STAMPED 2026-10-07: prd→arch cascade for the PRD's 2026-10-07 re-stamp (Stories 41.2, 41.3, 41.4, 41.6, 6.12, 40.2, 34.3, 27.6 and co-governor regenerations); lands on AD-2, AD-3, AD-5, AD-6, AD-7, AD-11 and AD-12 as written, no AD amended; § Currency reconciliation — 2026-10-07 appended. Prior: RE-STAMPED 2026-10-04: prd→arch cascade for Story 41.5 (Epic 41), a fix under FR-15 / CAP-78; lands on AD-2 and AD-11 as written, no AD amended; § Currency reconciliation — 2026-10-04 appended. Prior: RE-STAMPED 2026-10-01: prd→arch cascade for FR-21 / CAP-88 (Epic 38). Prior: RE-STAMPED 2026-09-28 (night): prd→arch cascade for FR-20 / CAP-87 (Epic 35); § Currency reconciliation — 2026-09-28 (night) appended. No AD amended. Prior: RE-STAMPED 2026-09-28: prd→arch cascade for FR-19 / CAP-86 (Epic 33); § Currency reconciliation — 2026-09-28 appended. No AD amended. Prior: RE-STAMPED 2026-09-27 (late): prd→arch cascade for FR-18 / CAP-85 (Epic 31); § Currency reconciliation — 2026-09-27 appended. No AD amended. Prior: RE-STAMPED 2026-09-24: prd→arch cascade (doctor Story 30.3 landing, spec-pyforge-doctor CAP-84 realized in full); § Currency reconciliation — 2026-09-24 appended. Prior 2026-09-20
currency_review: 'Reviewed 2026-09-24 — prd→arch cascade (doctor Story 30.3 landing;
  the PRD re-dated 2026-09-24 reconciling against spec-pyforge-doctor''s 2026-09-24T06:55
  memlog move). No AD added or changed — the five reference-page generators are
  facade/pipes-and-filters instruments over existing tree sources, exactly this
  spine''s existing paradigm; no new component crosses a station boundary. Reviewed
  2026-09-17 (prd→arch cascade after the one-chain doctor
  fold). No AD added or changed. Reviewed 2026-09-14 — chain-currency sweep cascade
  (the PRD re-dated 2026-09-14 after reconciling against spec-pyforge-doctor''s 2026-09-12
  SPEC.md + 2026-09-14 memlog). Appended § Currency reconciliation — 2026-09-14: the
  as-built sources/ divergence bullet was found STALE against live code and corrected
  (20 modules, 22 dispatcher entries); the four new sources named by the Spec delta
  (capability_ledger, capability_effect, general_docs_consistency, status_body_consistency,
  pixi_currency, platform_policy, frozen_path, bmad_config) are all one-module-behind-the-dispatcher
  additions — no module boundary moved, no AD reopened. Prior: Reviewed 2026-08-29
  — chain-currency sweep cascade (the PRD re-dated 2026-08-29 after its own spec-pyforge-doctor
  reconciliation, five bookkeeping entries, no new capability). Appended § Currency
  reconciliation — 2026-08-29: the four sources/ modules named (chain.py, marshal.py,
  factory.py, board.py) are already in the as-built inventory below; PRs #903/#904/#906/#907
  are bug fixes inside them, no module boundary moved, no AD reopened. No content
  change required. Prior: Reviewed 2026-08-26 — chain-currency sweep cascade (the
  PRD re-dated after reconciling against SPEC-doctor + the 2026-08-08 research refresh).
  Appended § Currency reconciliation — 2026-08-26: as-built module inventory vs. the
  Structural Seed (normalize.py and a standalone cli.py never shipped as drawn; sources/
  grew to a 13-module conformance-verdict home with its own dispatcher), AD-1..AD-6
  verified held, AD-11..AD-13''s standing confirmed, Epic 17 hooks + Epic 18 Canopy
  tiers recorded. AD-11..AD-13 were appended 2026-08-08/2026-08-21 without a frontmatter
  bump at the time — this stamp covers them. Prior: Reviewed 2026-08-02 — the PRD''s
  2026-08-02 dream-consolidation pass added §4.5 (FR-10..FR-13); added the Frontier
  section (AD-7..AD-10).'
binds:
- FR-1
- FR-2
- FR-3
- FR-4
- FR-5
- FR-6
- FR-7
- FR-8
- FR-9
- FR-10
- FR-11
- FR-12
- FR-13
sources:
- _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/prd-pyforge-doctor-2026-07-25/prd-pyforge-doctor-2026-07-25.md
- _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/brief-pyforge-doctor-2026-07-25/brief-pyforge-doctor-2026-07-25.md
- _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/domain-preflight-health-diagnostics-tooling-research-2026-07-25/domain-preflight-health-diagnostics-tooling-research-2026-07-25.md
- _bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/technical-pyforge-doctor-cli-architecture-research-2026-07-25/technical-pyforge-doctor-cli-architecture-research-2026-07-25.md
- src/shared/packages/pyforge-warden/src/pyforge/warden/{engines,cli,models,verdict}.py
- src/shared/packages/pyforge-atlas/pyproject.toml
companions: []
title: "Architecture Spine — pyforge-doctor"
---

# Architecture Spine — pyforge-doctor

## Design Paradigm

**Facade over existing instruments**, internally a **pipes-and-filters** pipeline
(gather → normalize → partition/rank) with exactly one narrow subprocess exception.
Doctor's own code is *coordination and ranking*, not detection: it never spawns a
scan engine or a database query that warden or cf_atlas doesn't already own.

- **Facade layer** (`pyforge.doctor.cli`) — the three verbs (`check`/`monitor`/
  `diagnose`), each a thin entrypoint composing the filters below.
- **Gather filters** — one per Source: `doctor.sources.warden` (library call into
  `pyforge.warden.engines.run_doctor_checks`), `doctor.sources.atlas` (MCP tool calls,
  CLI-subprocess fallback), `doctor.checks.env_hygiene` (Doctor's own new AST scan).
  Each filter's *only* job is producing `Finding` objects (§ Consistency Conventions).
  Filters are added by naming a new Source, never by widening an existing one's scope.
- **Normalize filter** — every Source's native output → the closed `Finding` shape
  (§ Consistency Conventions), tagged with its origin Source. This is the seam
  `monitor`/`check` output flows through before rendering or `--json`.
  Diagram of who may depend on whom:

```mermaid
graph LR
    CLI["doctor.cli (check/monitor/diagnose)"] --> GW["doctor.sources.warden"]
    CLI --> GA["doctor.sources.atlas"]
    CLI --> GE["doctor.checks.env_hygiene"]
    GW --> W["pyforge.warden.engines.run_doctor_checks (library call)"]
    GA -->|MCP client| A["cf_atlas MCP tools"]
    GA -->|CLI fallback, no MCP client| AC["cf_atlas CLI subprocess (doctor.cli_bridge)"]
    GW --> N["doctor.normalize -> Finding"]
    GA --> N
    GE --> N
    N --> V["doctor.verdict (own exit-code module)"]
    N --> P["doctor.prescribe (diagnose only: partition + rank)"]
    V --> CLI
    P --> CLI
```

## Invariants & Rules

### AD-1 — `check --engines` calls warden as a library, never a subprocess

- **Binds:** FR-1
- **Prevents:** a second, drift-prone reimplementation of engine-availability
  probing; an unnecessary process spawn on Doctor's hottest path (pre-flight,
  five-second budget per PRD SM-C1).
- **Rule:** `doctor.sources.warden` imports and calls
  `pyforge.warden.engines.run_doctor_checks` (and its `DoctorCheck` result type)
  directly. `pyforge-doctor`'s packaging declares `pyforge-warden` as an optional
  extra (`gate = ["pyforge-warden"]`), mirroring `pyforge-atlas`'s own identical
  edge (`pyproject.toml`: *"the ONLY cross-package code edge — atlas → warden...
  installed by default in the in-repo pixi env; external installs may omit it (the
  gate node then fails with an install hint)"*). No reverse `warden → doctor` import
  may ever exist. This is not a new exception to warden's "sole subprocess site"
  rule — `run_doctor_checks()` still does its own bounded, typed subprocess work
  internally, unchanged; calling it as a plain function does not add a subprocess
  call site anywhere in either package.

### AD-2 — Doctor owns a closed exit-code space that never merges with warden's

- **Binds:** FR-1, FR-2, NFR (operability exit code, PRD §3 Glossary)
- **Prevents:** Doctor's `check`/`monitor` exit code colliding with or silently
  inheriting warden's policy-gate semantics; a caller (Marshal) misreading Doctor's
  exit 1 as "policy violation" when Doctor has no policy-gate concept in v1.
- **Rule:** `pyforge.doctor.verdict` is Doctor's own sole-owned exit-code knob
  (structurally mirrors warden's `verdict.py` pattern, not imported from it). Doctor's
  exit-code domain is `{0 = every check ok, 2 = a fail present, 130 = SIGINT}` —
  deliberately a *subset* of warden's frozen `{0, 1, 2, 130}`, permanently omitting
  `1` (warden's `WARN_AS_ERROR`/policy-gate rung), because Doctor reports
  *operability, not policy* (PRD §3 Glossary — direct carry-over of warden's own
  `--doctor` flag comment). A `warn`-status Finding never changes Doctor's exit code.
  Warden's own exit code (from `run_doctor_checks`, when doctor calls it) is consumed
  as *data* — folded into a Doctor `Finding.status` — and never re-exposed as
  Doctor's own process exit code. The two exit-code spaces are read-only inputs to
  each other, never merged.

### AD-3 — Doctor defines its own closed Finding/Source/Status taxonomy

- **Binds:** FR-1 through FR-9 (every verb's output)
- **Prevents:** importing warden's `ErrorKind` (scoped to *scan-engine operational
  failure*) and silently stretching it to cover Doctor's broader domain
  (engine-missing / feedstock-stale / credential-hygiene), which would make
  `ErrorKind` a shared, driftable vocabulary neither package fully owns.
- **Rule:** `pyforge.doctor.models` defines a closed `DoctorStatus` (`StrEnum`:
  `ok`, `warn`, `fail`), a closed `Source` enum (one member per wrapped instrument —
  `warden-doctor`, `staleness-report`, `cve-watcher`, `behind-upstream`,
  `feedstock-health`, `release-cadence`, `env-hygiene`), and a `Finding` dataclass —
  structurally mirroring warden's `models.py` pattern (`StrEnum` + frozen validation
  set + `__post_init__` validation) but never importing warden's `ErrorKind` directly.
  Resolves PRD §8 Open Question 5.

### AD-4 — `--prescribe` is a pure function over already-gathered Findings

- **Binds:** FR-6, FR-7, FR-8
- **Prevents:** `diagnose --prescribe` becoming a second place that spawns
  subprocesses or MCP calls, duplicating what `check`/`monitor`'s gather filters
  already do.
- **Rule:** `pyforge.doctor.prescribe` takes a `list[Finding]` (already gathered by
  composing AD-1's and FR-4/FR-5's existing gather filters for the named target) and
  returns partitioned, ranked `Prescription` objects. It makes zero subprocess or MCP
  calls of its own — every Finding it ranks was already produced by an existing
  gather filter.

### AD-5 — One narrow, typed subprocess site for Doctor's own CLI-fallback path

- **Binds:** FR-5 (CLI fallback when no MCP client is available)
- **Prevents:** ad hoc `subprocess.run` calls scattered across `doctor.sources.atlas`
  or elsewhere, echoing the exact fragility warden's `engines.py` was built to avoid.
- **Rule:** `pyforge.doctor.cli_bridge` is the *only* module in `pyforge-doctor`
  permitted to spawn a subprocess, reserved for the CLI-fallback branch of AD-6.
  It reuses warden's `_engine_env()` discipline as a convention (argv as a list —
  never a shell string; `NO_COLOR=1`; `stdin=DEVNULL`; bounded timeout; typed failure
  via a `Finding` with `status=fail`, never a raw traceback).

### AD-6 — `monitor --fleet` prefers cf_atlas's MCP tools; CLI is the fallback

- **Binds:** FR-4, FR-5
- **Prevents:** two divergent code paths (MCP vs. CLI) producing different Finding
  shapes for the same underlying atlas signal.
- **Rule:** `doctor.sources.atlas` calls the MCP tool for a Watch axis when an MCP
  client is available in-process (the expected path for Marshal/agent callers);
  otherwise it falls back to the equivalent CLI subprocess via AD-5's
  `cli_bridge`. Both paths normalize into the *same* `Finding` shape before returning
  — the caller (human or agent) cannot tell which path produced a given Finding
  except via its `Source` tag.

## Frontier (v1.x — FR-10..FR-13, deferred)

The PRD's §4.5 scopes these four capabilities for **after** Epics 1-3 (the v1 walking
skeleton) ship and prove themselves — not concurrent with them. Documented here at the
same rigor as the v1 rules so the architecture stays honest about what exists versus
what is designed-but-not-built, per the same discipline the `## Deferred` section
already applies to smaller open questions.

### AD-7 — Health scoring is a pure aggregation over existing Findings, never a fourth instrument

- **Binds:** FR-10
- **Prevents:** `doctor.score` becoming a second gather path that re-queries warden or
  atlas, duplicating AD-1/AD-6's existing filters.
- **Rule:** A new `pyforge.doctor.score` module takes the same `list[Finding]` shape
  AD-4's `prescribe` already consumes and returns a `Grade` (`StrEnum`: `A`–`F`, or
  `incomplete`) via a stable per-axis weighting function. No subprocess or MCP call of
  its own. Deterministic: the same Finding set always produces the same grade. An
  incomplete axis gather returns `incomplete`, never a false `A` (PRD FR-10's testable
  consequence).

### AD-8 — The fleet-health surface is derived output, regenerated idempotently from `monitor --fleet`

- **Binds:** FR-11
- **Prevents:** a second, independent gather path competing with FR-4's existing
  `monitor --fleet`, and an incremental/diff-state model that could drift from the
  underlying Findings.
- **Rule:** The persisted surface is written strictly from `monitor --fleet`'s existing
  Finding/Source output (AD-6's gather path), versioned the same way `DoctorReport`
  already is (`schema_version`, Consistency Conventions). Regenerating from the same
  underlying findings is idempotent — no incremental state to drift. Exact CLI surface
  (flag vs. subcommand) is deferred to epics/stories, mirroring how `## Deferred`
  already defers `check --list`'s flag spelling without blocking the rule it serves.

### AD-9 — Adoption-tracking is a new Source wired through the existing MCP-first/CLI-fallback seam

- **Binds:** FR-12
- **Prevents:** a fifth ad hoc query path bypassing AD-5/AD-6's established
  MCP-first/CLI-fallback seam.
- **Rule:** `doctor.sources.atlas` gains `adoption-stage` and `version-downloads` as
  additional MCP tool calls (CLI fallback per AD-5/AD-6), normalized into the same
  closed `Finding` shape (AD-3) under a new `Source` enum member — AD-3's "closed
  taxonomy extended, never opened" precedent, exact member naming deferred to
  epics/stories. `adoption` is opt-in only: `monitor --fleet`'s default `--watch` set
  (FR-4) is never widened by this addition (PRD FR-12's testable consequence).

### AD-10 — Upgrade-path recommendation stays inside `prescribe`'s pure-function boundary

- **Binds:** FR-13
- **Prevents:** `--prescribe` growing a second, non-pure code path, or crossing into
  the real dependency-graph resolver PRD §5 permanently excludes.
- **Rule:** The existing `Prescription` dataclass (AD-4) gains an optional
  `next_safe_version` field, populated from atlas's `behind-upstream`/version data
  already reachable via AD-6's gather path — no new subprocess or MCP call is added to
  `prescribe` itself, preserving AD-4's pure-function discipline. Single-hop only: the
  field names this package's own next safe version, never a transitively-resolved
  chain. An unrecommendable case states that plainly (e.g. `null`) rather than
  guessing (PRD FR-13's testable consequence).

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| Naming (entities, files, interfaces) | `pyforge.doctor.<area>` modules: `cli`, `sources.warden`, `sources.atlas`, `checks.env_hygiene`, `normalize`, `verdict`, `prescribe`, `models`, `cli_bridge`. CLI verb names match the Dream verbatim: `check`, `monitor`, `diagnose`. |
| Data & formats (envelopes, ids) | One `DoctorReport` JSON envelope per invocation: `{schema_version, verb, generated_at, findings: [Finding], prescriptions: [Prescription]}` (`prescriptions` present only for `diagnose`). `Finding = {source, check, status, message, evidence}` (`evidence` is a Source-specific object, opaque to the envelope). `Prescription = {finding_ref, partition, rank, rank_factors, action, root_cause}` (`rank`/`rank_factors` populated only for `partition=actionable`). `schema_version` starts at `1` — carries warden's `ComplianceReport` precedent (schema-validated, versioned) forward. |
| State & cross-cutting (mutation, exit codes, timeouts) | v1 is read-only everywhere — no module under `pyforge.doctor` may write outside a `tempfile`-scoped path or mutate scanned trees (mirrors warden's NFR-S4 discipline). Exit codes flow only through `doctor.verdict` (AD-2). Any subprocess call is bounded-timeout + typed-failure via `cli_bridge` (AD-5) — no bare `subprocess.run` elsewhere. |

## Stack

| Name | Version |
| --- | --- |
| Python | >=3.14 (matches `pyforge-atlas`'s `requires-python` floor; both are namespace-package siblings of `pyforge.warden` in the same pixi env family) |
| Build backend | hatchling (matches warden + atlas) |
| pytest | >=9.1.1 (matches warden's pinned floor) |
| pyforge-warden | path dependency (optional extra `gate`), in-repo pixi build-workspace member |

## Structural Seed

```text
src/shared/packages/pyforge-doctor/
  pyproject.toml            # dependencies=[] lean core; optional-dependencies.gate=["pyforge-warden"]
  src/pyforge/doctor/
    __main__.py              # `doctor` console-script entrypoint
    cli.py                   # check/monitor/diagnose argument parsing + dispatch
    sources/
      warden.py               # AD-1: run_doctor_checks() library call -> Finding
      atlas.py                 # AD-6: MCP-first, CLI-fallback -> Finding
    checks/
      env_hygiene.py           # FR-3: AST-based credential-hygiene scan -> Finding
    cli_bridge.py             # AD-5: the ONE subprocess site (CLI-fallback only)
    normalize.py               # native source output -> closed Finding shape
    models.py                  # AD-3: DoctorStatus / Source / Finding / Prescription
    verdict.py                  # AD-2: Doctor's own sole-owned exit-code knob
    prescribe.py                # AD-4: partition + rank (pure function over Finding list)
  tests/
    unit/                      # per-module, mocked sources
    meta/                      # structural rules: AD-5 sole-subprocess-site check
                               #   (mirrors warden's tests/meta/test_verdict_sole_ownership.py),
                               #   AD-1 no-reimplementation check (asserts sources/warden.py
                               #   imports, never subprocess-calls, `warden`)
    fixtures/                  # sample warden ComplianceReport + atlas CLI/MCP output fixtures
  scripts/
    dogfood_scan.py            # doctor checks its own package, warden-dogfood precedent
```

## Capability → Architecture Map

| Capability / Area | Lives in | Governed by |
| --- | --- | --- |
| FR-1 (wrap warden self-check) | `doctor.sources.warden` | AD-1, AD-2 |
| FR-2 (tri-state, individually addressable checks) | `doctor.cli` (`--list` introspection), `doctor.models.DoctorStatus` | AD-3, Consistency Conventions |
| FR-3 (credential/env-hygiene check) | `doctor.checks.env_hygiene` | AD-3 (new `Source` member); no subprocess, no `exec`/execution of scanned code |
| FR-4 (fleet watch-axis query) | `doctor.sources.atlas` | AD-6 |
| FR-5 (MCP-first, CLI-fallback) | `doctor.sources.atlas`, `doctor.cli_bridge` | AD-5, AD-6 |
| FR-6 (partition actionable/blocked/accepted-risk) | `doctor.prescribe` | AD-4 |
| FR-7 (rank actionable partition) | `doctor.prescribe` | AD-4 |
| FR-8 (root-cause naming) | `doctor.prescribe` (templated from `Finding.evidence`) | AD-4 |
| FR-9 (`--json` envelope) | `doctor.cli` render path | Consistency Conventions (`DoctorReport` schema) |
| Packaging (pixi workspace member) | `src/shared/packages/pyforge-doctor/`, root `pixi.toml` (future edit, not this run) | Stack, AD-1 |
| FR-10 (health scoring, v1.x) | `doctor.score` (new module, not yet built) | AD-7 |
| FR-11 (persistent fleet-health surface, v1.x) | derived from `doctor.sources.atlas` output (new persistence layer, not yet built) | AD-8 |
| FR-12 (adoption-tracking watch axis, v1.x) | `doctor.sources.atlas` (new Source member, not yet built) | AD-9 |
| FR-13 (safe upgrade-path recommendation, v1.x) | `doctor.prescribe` (`Prescription.next_safe_version`, not yet built) | AD-10 |

## Deferred

- **Exact `pixi.toml` edit.** This run documents the target shape
  (`[feature.pyforge-doctor.*]` mirroring `[feature.pyforge-warden.*]` verbatim:
  path dependency, dedicated pixi env, `doctor-check`/`pyforge-doctor-test`/
  `pyforge-doctor-build-{conda,dist,build}` tasks) but does not apply it — deferred
  to the first implementation story, per this run's explicit scope boundary.
- **`env_hygiene` check's exact severity default** (`warn` vs. `fail` for a detected
  unconditional-injection pattern) — deferred to epics/stories; not architecture-blocking
  since AD-3's `DoctorStatus` already has both rungs available.
- **MCP client wiring detail** (direct FastMCP client import vs. a thinner
  `doctor.atlas_bridge` wrapper module) — deferred to epics/stories; AD-6 fixes the
  MCP-first/CLI-fallback *rule*, not the client library call shape.
- **`check --list` introspection flag's exact CLI shape** — deferred; AD-3/FR-2 fix
  that the capability must exist, not its flag spelling.
- **A real dependency-graph resolver for `--prescribe`** — explicitly and permanently
  out of scope per PRD §5 Non-Goals (not the same thing as FR-13/AD-10's single-hop
  `next_safe_version`, which stays inside `prescribe`'s existing ranking-only
  boundary). AD-4 fixes ranking-only for v1; no AD number is reserved for a resolver
  because none is planned.
- **Waiver-authoring mechanism for the `accepted-risk` partition** — the partition
  exists (AD-4) but nothing populates it in v1; deferred per PRD §6.2.

### AD-11 — The Marshal verdict reads artifacts, never the station (binds FR-14)

**Prevents:** a self-report wearing Doctor's badge; a verdict that fails exactly when
the judged station is broken.
**Rule:** `sources/marshal.py` derives its judgement from the **durable artifacts** —
tracked `sprint-status-ledger.yaml` files and git history (from the cutover, each tracked
build plan's `status` at two revisions, read through the store adapter; see § Currency
reconciliation — 2026-12-17) — and imports no `pyforge.<station>` package, asserted by
`tests/meta/test_source_independence.py` (AST-based, and lazy-import aware because lazy
is exactly how AD-1's warden import legitimately works).
**Why this differs from AD-1.** `sources/warden.py` deliberately DOES import warden
and wraps its `--doctor` self-check — correct, because Doctor is relaying an
instrument's report about its own environment. A durability verdict is the opposite
case: assembled from Marshal's code it would fail precisely when Marshal's machinery
is what broke, which is the only case worth checking. Charter §6 is satisfied
structurally rather than by policy — the check depends on nothing Marshal ships.

### AD-12 — A new subprocess need is satisfied IN `cli_bridge` (extends AD-5)

**Prevents:** a second shell-out site; AD-5 eroding one exception at a time.
**Rule:** `cli_bridge` remains the sole subprocess site. Reading a committed blob
requires `git show`, so the module gained `run_git()` — narrow the same way
`run_cli_json()` is (argv list never `shell=True`, explicit timeout, `NO_COLOR=1`,
`--no-pager`, one typed `CliBridgeError`), differing only in returning **raw text**
because git's payload here is YAML, not JSON.
*Recorded because the first cut of `sources/marshal.py` called `subprocess` directly
and `test_cli_bridge_sole_subprocess.py` caught it — the meta-test worked, and the
fix was to widen the sanctioned site rather than route around it.*

### AD-13 — `sources/deps.py` restates `ACTIONABLE_STATUSES`; a conformance test owns the invariant (binds FR-15, Story 6.7)

**Prevents:** one detector's dependency becoming the whole CLI's dependency; a verdict
about the harness that cannot be produced without the harness.
**Rule:** `sources/deps.py` defines `ACTIONABLE_STATUSES = frozenset({"backlog",
"ready-for-dev"})` locally and imports nothing from `bmad_loop`.
`.agents/skills/conda-forge-expert/tests/meta/test_actionable_statuses_conformance.py`
imports the INSTALLED `bmad_loop.sprintstatus` and asserts **set equality** against the
literal parsed out of `deps.py` by `ast` — never by importing `pyforge.doctor`, which is
not installed in the `local-recipes` environment where that suite runs.

**Why the restatement is safe.** The invariant the original import bought — *derived,
never restated, so the check stays tied to real engine behaviour* — is preserved, but it
moves from **runtime import** to **test-time equality**. The distinction that matters:
the invariant needs to be *checked*, not *imported*. Checking can happen in one fat
environment; importing forces that environment everywhere Doctor runs.

**Three properties the test must keep, or the invariant dies quietly:**
1. It imports `bmad_loop` **unconditionally**. It must FAIL, never skip. This is a
   deliberate deviation from the sibling `test_forward_dependency_check.py`, which uses
   `pytest.importorskip` — under that pattern the assertion evaporates in exactly the
   environment where nobody notices. `unpushed_work_check.py`'s own docstring names this
   failure class: *"a gate reporting success because it is standing somewhere the failure
   cannot occur."*
2. It asserts **set equality**, not membership. A subset check passes when upstream ADDS
   a status — which is precisely the drift worth catching.
3. It reads the literal by `ast`, so it fails when the constant is edited to a
   non-literal (a computed value would defeat the comparison).

**Rejected alternative — add `bmad-loop` to `[feature.pyforge-doctor.dependencies]`.**
It preserves the invariant most directly, and on a strict reading of S-6.10 it is not
even barred: `bmad_loop` is an upstream harness Marshal *wraps*, not the `pyforge.marshal`
package. Rejected on three counts. (a) It contradicts AD-11's own rationale, which is
about *machinery*, not package names: a verdict assembled from the judged station's
machinery fails exactly when that machinery is what broke — the only case worth checking.
(b) It expands a 3.3 MB / 33-module git-pinned harness into a 7-dependency environment
whose contract is a five-second pre-flight (NFR-4) with an explicit counter-metric that
suite runtime must not creep (SM-C1), and converts a single check's dependency into a
whole-CLI dependency: a `bmad-loop` resolution failure would take out `check`, `monitor`
and `diagnose` alike. (c) It would require a second `sources/warden.py`-style allowlist
entry at S-6.10 whose stated reason — *relays an instrument's self-report about its own
environment* — does not transfer, because `deps.py` judges an artifact.

**What this BUYS, measured rather than assumed.** CI's `detectors.yml` runs on plain
`setup-python` with `pip install pyyaml playwright` — no pixi, no `bmad_loop` — so
`forward_dependency_check.py` reports UNKNOWN (`exit 2`) in CI *today*, and would continue
to under the rejected alternative, since CI does not use Doctor's environment either.
Dropping the import makes this the first time the check actually **runs in CI**.

**Known limitation, recorded rather than papered over.** The conformance test itself
cannot run in CI: no workflow runs the meta-suite, and CI has no `bmad_loop` to compare
against. It runs under `pixi run -e local-recipes test`, which the landing protocol
already invokes. This is the same *missing observation plane* the `scope="runtime"`
detectors live with (`dashboard_drift`, `loop_stall`, `unpushed_work`) — a named
condition in this repo, not a new one. Divergence is therefore caught at landing time,
not at push time.

### AD-14 — `docs/map.yaml` is the one registry of the published site; Doctor owns the registry, never a renderer (binds FR-23, DOCTOR-CAP-90)

**Prevents:** two registries feeding one generator (on 2026-10-13 `docs/map.yaml` ordered the four quadrants while
herald's `docsite/content/site.yml` ordered the herald menu, and `docs-site/scripts/sidebar_from_map.py` read both);
a renderer's concern (a label's styling, a template, page content) leaking into the registry; Doctor code rendering a
page of the site and so owning a surface it should only judge.
**Rule:** `docs/map.yaml`, under Doctor's `data/docs-map-schema.json`, is the one place the Pages site's order and
ownership are declared: `pages:` for the four quadrants (DOCTOR-CAP-84) and `sections:` for every non-docs prefix (DOCTOR-CAP-90),
each row `{key, label, href, owner, order}` with optional `entries`. The schema grows only by addition
(`schema_version` stays 1 while every existing map validates). A row is added when its section publishes, by the
station that publishes it, through the same surface reconcile that adds a `pages:` row. Every renderer — the
Starlight sidebar, the top menu, the home tiles — is herald's and reads the registry as data; Doctor validates the
registry's shape and hygiene (`docs-map-hygiene`, `docs-currency`) and renders nothing of the site. `docs/MAP.md`'s
generated Page registry section is the registry's own human render, not a site page, and the rest of `docs/MAP.md` is
hand-authored outside the markers (DOCTOR-CAP-84).
*Recorded because the 2026-10-13 analysis found four separately minted site mechanisms glued by bespoke code, and the
one doctor-owned piece of that glue was a second nav list beside the registry Doctor already owned. The boundary is
the one herald's AD-21 draws for prefixes (one owner per prefix), drawn here for the registry: one owner for the
order, one owner per renderer.*

### AD-15 — A source that cannot measure its subject says so, and the aggregate reads it unmeasured, never pass (binds FR-27, DOCTOR-CAP-93)

**Prevents:** a detector that found no subject (an empty tree, an absent ledger, a missing environment) reading as a
green row: on 2026-11-10, over an empty tree, 27 of the 29 `detectors-ci` Doctor sources exited 0, and
`scripts/detectors.py` read every result without a FAIL as `pass`, so a guard that could not fire looked like a guard
that had passed.
**Rule:** a Doctor source that cannot measure its subject reports one cannot-evaluate WARN (`<source>-unevaluable`,
evidence `unevaluable: true`), never an OK and never nothing; a source returns no finding only after it measured.
One exception, asked by its caller (amended 2026-11-30, doctor Story 78.2): a blocking CI step may run `hunk-survival`
with `--fail-unevaluable`, and its cannot-evaluate finding is then a FAIL with check `hunk-survival-unevaluable` and
evidence `unevaluable: true`. The source's own cannot-evaluate WARN keeps its check and evidence and changes only its
status; a gather that raised, which `degrade_on_exception` leaves as a WARN with check `hunk-survival` and evidence
`{"exception": <class name>}`, becomes that same FAIL and keeps `exception` in its evidence. So a step whose exit code
stands cannot pass on a range it could not read. The aggregate and the `*-check` tasks never pass the flag, so they
keep the WARN and `unmeasured`. The flag runs elsewhere only as that step's own command, in
`tests/scripts/test_detectors_blocking_steps.py`, so `scripts-lib-test` and `pr-preflight`'s scripts lane run it on a
checkout that holds `origin/main`, as CI does.
`models.is_gather_failure` is the one predicate that tells a gather failure (that WARN, a `degrade_on_exception` WARN,
the atlas sentinel) from a finding. `scripts/detectors.py` reads a row whose findings hold no FAIL and are all gather
failures as `unmeasured`, counts it on its summary line, and keeps its exit codes (0 for pass and unmeasured, 1 for
findings, 2 for unknown): `unmeasured` is a warning the merge bar does not fail on (operator ruling of 2026-11-10, the
second addendum). AD-2's "a `warn` never changes the exit code" binds `doctor` and `python -m pyforge.doctor.sources`;
the aggregate's `{0, 1, 2}` belongs to `scripts/detectors.py` and is not Doctor's exit domain.
*Recorded because the 2026-11-10 cutover readiness audit found `frozen-path-changed` answering OK over a ledger file
that never existed, and the aggregate could not tell that row from a measurement. A rebuild that judges itself by
these detectors needs the difference stated once.*

## Currency reconciliation — 2026-08-26

*Chain-currency sweep (CHAIN-CURRENCY-RUNBOOK.md): the PRD re-dated this pass after
reconciling against SPEC-doctor and the 2026-08-08 research refresh, which fires the
`prd→arch` edge. This section is the as-built reconciliation: where the shipped package
diverges from the spine above, this section names it; everything unnamed shipped as drawn.*

**The invariants held.** AD-1 (one sanctioned lazy warden import, meta-test-enforced),
AD-2 (closed `{0, 2, 130}` exit domain via `verdict.py`), AD-3 (own closed taxonomy;
zero `ErrorKind` drift), AD-4 (`prescribe`/`score` purity — zero findings against the
boundary across the whole build), AD-5/AD-12 (`cli_bridge` the sole subprocess site,
widened once, in place, when `sources/marshal.py`'s first cut called `subprocess`
directly and the meta-test caught it), AD-6 (MCP-first/CLI-fallback — designed once,
reused verbatim for cve/abandonment and adoption with zero new exception classes).
The 2026-08-08 technical refresh's scorecard: "the 07-25 report's reuse-don't-invent
program was executed with unusual fidelity."

**Structural Seed vs. as-built — named divergences (not defects):**

- **`normalize.py` never shipped as a standalone module.** Normalization lives inside
  each gather filter (every source returns closed-shape `Finding`s directly); the
  Normalize-filter *rule* holds, its module boundary was unnecessary.
- **`cli.py` never shipped**; verb parsing + dispatch live in `__main__.py`
  (console script `doctor = pyforge.doctor.__main__:main`).
- **`sources/` outgrew the seed by an order of magnitude.** Drawn with two modules
  (warden, atlas); as-built it is the fleet's conformance-verdict home (FR-15/AD-11).
  **Re-counted live 2026-09-14** (the prior count, 12 modules / 14 dispatcher entries,
  was the 2026-08-29 state): 20 source modules — `atlas`, `backlog_intake`,
  `bmad_config`, `bmad_method`, `board`, `capability_effect`, `capability_ledger`,
  `chain`, `deps`, `factory`, `frozen_path`, `general_docs_consistency`, `hygiene`,
  `ledger`, `marshal`, `pixi_currency`, `platform_policy`, `sibling_dreams`,
  `status_body_consistency`, `warden` — plus a `python -m pyforge.doctor.sources`
  dispatcher exposing **22** addressable sources (`bmad-drift`,
  `bmad-method-version-drift`, `bmad-render-config-ambiguity`, `capability-effect`,
  `capability-ledger`, `chain-completeness` [with `--dreams` / `--layers --project`
  audit modes], `check-layout`, `dashboard-drift`, `deferred-work`, `dream-chain`,
  `due-for-verification`, `forward-dependency`, `frozen-path-changed`,
  `general-docs-consistency`, `ledger-direction`, `ledger-regression`,
  `pixi-currency-ledger`, `platform-policy-suite`, `sibling-dreams-drift`,
  `spec-surface`, `status-body-consistency`, `story-status`). Epic 6.9 retired the
  legacy `scripts/` shims onto this dispatcher. **The growth is quantitative, not
  structural** — every addition is one more module behind the same dispatcher, which
  is why this stays a divergence-from-the-seed note rather than an AD.
- **Frontier modules are all real now:** `score.py` (AD-7), `fleet_surface.py` (AD-8),
  the adoption Source (AD-9), `Prescription`'s safe-upgrade pairing (AD-10) — the
  "not yet built" markers in the Capability → Architecture Map are historical.
- **`hooks.py` (Epic 17 / FR-45, canopy:AD-21, post-dating this spine):** gather and
  prescribe are hook specs on the shared `pyforge.core.hooks` contract
  (`GATHER_HOOK_SPEC` / `PRESCRIBE_HOOK_SPEC`, owner `doctor`), with today's
  `atlas`/`warden`/`env_hygiene` gathers and `prescribe.*` as the default plugins — a
  seam *around* the AD-1..AD-6 filters, not a change to them. Plugins never publish a
  verdict: findings stay `Finding`/`Prescription` report data.
- **Canopy tiers (2026-08-24 obligations, steward-owned host):** Doctor's portal
  (`django_doctor_portal`, first slice `/stations/doctor/` rendering the last fleet
  pulse via `PortalClient` only — no `pyforge.*` import under `src/platform/`), the
  MCP service face `POST /stations/doctor/mcp` on the host ASGI, and the SKF skill +
  `bmad-agent-doctor` persona (Epic 18). These are *faces over* this spine's CLI
  contract; they reopen none of AD-1..AD-6/NFR-1..5.

**Estate constraint made explicit (Unifying Strategy):** Doctor findings are advisory
or Warden *inputs* — never a competing PR-gate verdict. AD-2's "operability, not
policy" rule is the local enforcement of that fleet-wide clause.

**Carried debts (technical refresh 2026-08-08 §6, still open as of this pass):** the
shared AST alias-resolution helper for meta-test guards (3 recurrences; the shared
`pyforge-testing-kit` that landed 2026-08-23 covers mock families, not AST guards);
atlas label/JSON-shape coupling guarded by convention rather than a label-subset smoke
assertion; per-call MCP session spawn (deliberate, unmeasured); `_default_repo_root`'s
`parents[8]` fallback.

## Currency reconciliation — 2026-08-29

*Chain-currency sweep cascade: the PRD re-dated 2026-08-29 (its own `spec-pyforge-doctor`
reconciliation, five bookkeeping entries, no new capability), which fires the `prd→arch`
edge. This section is the as-built check: does the spine above still describe the
package after that PRD stamp.*

**No structural divergence.** The four `sources/` modules the PRD's reconciliation named
— `chain.py`, `marshal.py`, `factory.py`, `board.py` — are already listed above in the
as-built `sources/` inventory (the fleet's conformance-verdict home, 14 addressable
dispatcher entries including `deferred-work`, `story-status`, `bmad-drift`,
`chain-completeness`). PRs #903/#904/#906/#907 are bug fixes and one classifier-rule
addition *inside* those already-architected modules — none of AD-1..AD-6/NFR-1..5
reopen, no module boundary moved, nothing to add to the divergence list above.

**No content change required.** `updated:` bumped to record that the cascade ran.

## Currency reconciliation — 2026-09-14

*Chain-currency sweep cascade: the PRD re-dated 2026-09-14 after reconciling against
`spec-pyforge-doctor`'s 2026-09-12 SPEC.md and 2026-09-14 memlog, which fires the
`prd→arch` edge. This section is the as-built check: does the spine above still
describe the package.*

**One real divergence found, and corrected in place.** The as-built `sources/` bullet
above carried the **2026-08-29** count — twelve modules and "14 addressable
dispatcher sources". Read against live code this pass
(`python -m pyforge.doctor.sources --help`, plus the package listing), it is **20
modules and 22 dispatcher entries**. Eight sources had landed since that count
without the bullet following: `bmad_config`, `capability_effect`,
`capability_ledger`, `frozen_path`, `general_docs_consistency`, `pixi_currency`,
`platform_policy`, `status_body_consistency`. The bullet is rewritten above with the
live list and a dated re-count marker. This is the reason this cascade is not a bare
re-stamp: the spine was genuinely describing a smaller package than the one that
exists.

**No AD reopened, and the growth is deliberately still a divergence note rather than
a new AD.** Every one of the eight is the same shape the seed's divergence already
describes — one module registered behind the one dispatcher, returning closed-shape
`Finding`s, normalizing in its own gather filter. AD-1 (no reimplementation of
warden), AD-3 (closed `Source` taxonomy), AD-4 (`prescribe` stays pure), AD-11
(`sources/` is the conformance-verdict home), AD-12 and AD-13 all hold unchanged.
The Spec's own 2026-09-11 `verified:` sweep re-confirmed AD-1 and AD-4 independently
(`tests/meta/test_source_independence.py`, 264/264 meta tests green; `score.py` and
`prescribe`'s `recommend_safe_upgrade()` both free of subprocess/MCP calls).

**Two invariant arms widened inside `board.py`, neither a structural change.** INV-A
gained a delivered-Spec branch and INV-B gained an epic arm — both inside
`chain-completeness`, a source FR-15 already names and this spine already places.
Worth recording as an architectural *observation* rather than a decision: both were
the same defect class — an invariant that filtered out a whole key class in its first
statement and could therefore never fire on it. No structural rule in this spine
prevents that; it is a review property, not an architecture property, and is left
where it belongs (the Spec's guidance and the PRD's reconciliation note) rather than
minted as an AD here.

**No further content change required.** `updated:` bumped to record the cascade and
the re-count.

## Currency reconciliation — 2026-09-20 (fleet consistency pass)

*Operator ruling 2026-09-20: every station's PRD, spine and epics are re-stamped in the same pass,
grace period or not, so the whole chain reads current for the foundry cutover. Trigger: the
station Spec's `.memlog.md` gained a 2026-09-20 event — the fleet consistency pass reconciled every
tracked story spec's frontmatter against the sprint ledger, matched each "Ledger status" line,
reconstructed missing Auto Run Results from `main`'s landing commits, fixed invalid frontmatter,
and let `sprint-ledger-sync` roll the epic keys up (`spec→prd→arch` cascade). Bookkeeping only:
no requirement, decision, story or AD changes in this spine. `updated:` bumped to record that the
check ran.*

## Currency reconciliation — 2026-09-24

*`prd→arch` cascade (CHAIN-CURRENCY-RUNBOOK.md): the PRD re-dated to 2026-09-24 (Story 30.3
landing — the five reference-page generators, `docs_currency.py`'s `generated-page-stale`
check) past this spine's 2026-09-20 stamp, past the 2-day feeds grace window. The generators
are read-only-over-the-tree facade instruments — each reads its own source of truth (`pixi.toml`
task tables, a station CLI's `--help`, `scripts/detectors.py`'s registry, `SKILL.md`
frontmatter, `[environments]`) and writes one page plus a stamp — the same
gather-then-render paradigm this spine already names; no new component, no new station
boundary crossed. No AD added or changed. `updated:` bumped to record the cascade.*

## Currency reconciliation — 2026-09-27

*`prd→arch` cascade for FR-18 / DOCTOR-CAP-85 (Epic 31, Doctor names the refs it judges by their full
refname). A pure `pyforge.doctor.refs` module (`local_branch_ref`, `remote_tracking_ref`, `display_ref`,
`MAIN`, `ORIGIN_MAIN`) is the one source the git-reading sources draw their refs from; it is Doctor's
own, since Doctor imports no station's internals (marshal's `core/refs.py` stays marshal's). No
new component, port or station boundary. No AD added or changed. `updated:` bumped.*

## Currency reconciliation — 2026-09-28

*`prd→arch` cascade for FR-19 / DOCTOR-CAP-86 (Epic 33, a done story's recommended follow-up review is carried, checked on every
PR). The check is one more finding kind in the existing `deferred-work` source (`sources/chain.py`), in the same
gather → normalize pipeline: it reads the tracked story specs' frontmatter the source already parses (Story 25.6) and the
tracked ledger text it already reads, and emits a `Finding` like its siblings. Its predicate is marshal Story 66.2's,
reimplemented in Doctor — Doctor imports no station's internals — and pinned by fixtures. No new component, port or
station boundary; AD-2's exit domain is unchanged (a FAIL is `2`, as for every other deferred-work violation). No AD added
or changed. `updated:` bumped.*

## Currency reconciliation — 2026-09-28 (night)

*`prd→arch` cascade for FR-20 / DOCTOR-CAP-87 (Epic 35, capability-ledger's post-PIN check reads only live Specs). The change
sits inside the existing `capability-ledger` source (`sources/capability_ledger.py`), in the same gather pipeline: the
post-PIN loop reads each added `SPEC.md`'s frontmatter `status` with the reader `iter_live_specs` already uses and skips a
non-live Spec. No new component, port, finding kind or station boundary. AD-2's exit domain is unchanged (the finding is
still a WARN, which never changes the exit code), and the source stays read-only. No AD added or changed. `updated:`
bumped.*

## Currency reconciliation — 2026-10-01

*`prd→arch` cascade for FR-21 / DOCTOR-CAP-88 (Epic 38). Every change sits inside an existing Doctor source or check: 38.1 and
38.2 add finding rules to the `deferred-work` and `spec-surface` gathers in `sources/chain.py`; 38.3 adds an existing,
registered source (`Source.BMAD_OUTPUT_HYGIENE`) to the dispatch table and the detector list; 38.4 narrows the
env-hygiene discovery walk to what git tracks. No new component, port or station boundary. AD-2's exit domain holds: the
new `stale-surface` row and every hygiene row are WARNs, which never change an exit code, and the one new FAIL (38.1) is a
finding inside a source that already fails. No AD added or changed. `updated:` bumped.*

## Currency reconciliation — 2026-10-04

*`prd→arch` cascade for Story 41.5 (Epic 41). Checked against every AD. The change sits inside two existing Doctor
sources, `sources/ledger.py` (`ledger-regression`) and `sources/marshal.py` (`MARSHAL_DURABILITY`). They share one
predicate, `epic_reopened_by_new_story`. **AD-11** holds: both still read only the tracked ledgers, through git or the
working tree, and never ask Marshal. **AD-2** holds: the verdict's exit domain is unchanged, and fewer findings is not a
new exit. No component, port or station boundary moves. No AD added or changed. `updated:` bumped.*

## Currency reconciliation — 2026-10-07

*`prd→arch` cascade for the PRD's 2026-10-07 re-stamp: Stories 41.2, 41.3, 41.4, 41.6, 6.12, 40.2, 34.3 and 27.6,
Story 41.5's review fixes, and four co-governor regenerations.* Checked against every AD and the code under
`src/shared/packages/pyforge-doctor/`. They land as written:

- **AD-5 and AD-12 (one subprocess site).** No module outside `cli_bridge.py` calls `subprocess`. Story 40.2 runs a docs
  generator through `cli_bridge.run_check_script`, and Story 27.6 reads each rekey map's arrival time through
  `run_git`.
- **AD-11 (the verdict reads artifacts, never the station).** Story 41.2's new `sources/feed_status.py` is a pure
  parser of the Tier-3 feed that `ledger.py` and `marshal.py` share; it imports no station. Story 40.2 applies the same
  rule to generators: `docs-currency` runs Doctor's own checkout copy of an allowed `scripts/docs_*.py` in `--check`
  mode, never the judged tree's copy.
- **AD-6 (MCP first, CLI fallback).** Story 41.2's `behind-upstream` axis uses the same `_call_mcp` and `run_cli_json`
  pair as the other axes. It emits `Source.BEHIND_UPSTREAM`, a member AD-3 already lists. The default `--watch` set
  stays `staleness` and `cve`.
- **AD-3 and AD-7 (closed taxonomy; the score never overstates).** Story 41.4 adds no `Source` member. It adds one
  evidence marker, `models.UNEVALUABLE_EVIDENCE_KEY`, and `score.grade` reads a marked axis as `incomplete`.
- **AD-2 (exit domain).** No story touches `verdict.py`; the domain stays `{0, 2, 130}`.

Stories 41.3, 41.5, 41.6, 6.12 and 27.6 change rules inside existing sources, among them `board.py`, `chain.py`,
`factory.py`, `hygiene.py`, `ledger.py` and `marshal.py`. Story 34.3 changes the flag gate under `scripts/`, outside the
package. `feed_status.py` is a helper behind
the dispatcher, not a dispatched source, so the growth the 2026-08-26 section records stays quantitative. No component,
port or station boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-10

*The `prd→arch` cascade for the PRD's 2026-10-10 re-stamp: Stories 33.1 and 37.1 move from `blocked` to `backlog`.*

Checked against every AD. The change is two ledger keys, two story specs and two epics Status lines. No module, port,
source or station boundary moves. The two specs, as written, land on the ADs as written:
- 33.1 adds one finding kind inside `sources/chain.py`. It adds no `Source` member (AD-3), and it reads tracked files
  and imports no station (AD-11).
- 37.1 removes `check_spec_indexed` and the `docs-specs-nonmd` branch from `sources/factory.py`.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-13

*The `prd→arch` cascade for the PRD's 2026-10-13 re-stamp: Stories 42.1, 43.1, 44.1 and 46.1 as landed, plus surface
reconciles.*

Checked against every AD. They land as written:
- **42.1** adds one source module, `sources/frontmatter_duplicate_keys.py`, registered like every other source. It reads
  tracked files and imports no station (AD-11).
- **43.1** changes classification inside `sources/factory.py` and its hand-synced twin `scripts/bmad_drift_check.py`. No
  port or boundary moves.
- **44.1** changes a test only.
- **46.1** changes `checks/env_hygiene.py` internally (one visitor walk, and test-code paths skipped relative to the scan
  target). The check's name, finding shape and read-only, offline contract (NFR-1) are unchanged.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-14

*The `prd→arch` cascade for FR-22 / DOCTOR-CAP-89 (Epic 45, Story 45.1): the `ci-pause-drift` source.*

Checked against every AD. It lands on them as written:
- **AD-3.** One new `Source` member, `CI_PAUSE_DRIFT`, registered like every other source (scope `runtime`, subject
  `steward`, owner `doctor`). The taxonomy is extended, not opened.
- **AD-5 and AD-12.** Its one subprocess call, `pyforge steward ci status --json`, goes through a new narrow helper in
  `cli_bridge` (argv list, bounded timeout, `NO_COLOR=1`, one typed error). `run_cli_json` runs a script path and raises
  on every non-zero exit, and this read must tell steward's partial read (exit 1) from its refusal (exit 3).
- **AD-2.** Every finding is a WARN, including the one that says the report could not be read, so the exit domain
  `{0, 2, 130}` is unchanged.
- **AD-1 and AD-11.** It relays an instrument's report, as AD-1 relays warden's, but through the CLI: Doctor imports
  no station. It is not AD-11's case, which forbids building the Marshal durability verdict from the station it
  judges: this source judges the CI surfaces, and a broken or absent steward reads as `ci-pause-unobserved`, never as a
  clean fleet.
- **AD-6.** `monitor --fleet` gains no `ci` axis; its axes stay cf_atlas Watch axes.
- **NFR-1 and NFR-4.** Read-only, and not in `doctor check`'s default set, so the speed budget does not move.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-14 (Pages site)

*The `prd→arch` cascade for FR-23 / DOCTOR-CAP-90 and FR-24 / DOCTOR-CAP-91 (Epic 48, Stories 48.1 and 48.2): the Pages site
registry and the `pages-liveness` source.*

**AD-14 added** (above, after AD-13): `docs/map.yaml` is the one registry of the published site; Doctor owns the
registry and its hygiene, never a renderer. DOCTOR-CAP-90's `sections:` list, its two warn-first hygiene classes and the
corrected `docs/MAP.md` table land on it; `pyforge-herald:HERALD-CAP-61` (Story 43.7) is the renderer side of the same
boundary.

DOCTOR-CAP-91 checked against every other AD. It lands on them as written:
- **AD-3.** One new `Source` member, `PAGES_LIVENESS`, registered like every other source (scope `runtime`, subject
  `herald`, owner `doctor`). The taxonomy is extended, not opened.
- **AD-5 and AD-12.** Its one subprocess call, `git log` on `refs/remotes/origin/main` over the published-inputs
  pathspecs, goes through the existing `cli_bridge.run_git`; the HTTP request is `urllib.request`, not a subprocess,
  so the sole-subprocess meta-test still names `cli_bridge` alone.
- **AD-2.** Every finding is a WARN, including `pages-liveness-unavailable`, so the exit domain `{0, 2, 130}` is
  unchanged.
- **AD-1 and AD-11.** It reads a public fact about the deploy (the site's `last-modified`) and the repository's own
  history; it imports no station and relays no station's self-report, so AD-11 does not bind it.
- **AD-6.** `monitor --fleet` gains no axis.
- **NFR-1 and NFR-4.** Read-only (no fetch, no write), and not in `doctor check`'s default set, so the speed budget
  does not move.

DOCTOR-CAP-90's `unnamed-top-level` class reads the git index through `cli_bridge.run_git` (AD-5) inside the existing
`docs-map-hygiene` source (AD-3: no new member).

**Content changed:** AD-14 added; this section. `updated:` bumped. No AD amended or removed.

## Currency reconciliation — 2026-10-17

*The `prd→arch` cascade for the PRD's 2026-10-17 re-stamp: Story 49.1, the detector registry's task match.*

Checked against every AD. It lands as written:
- **49.1** changes only `scripts/detectors.py`'s task match (`discover()` and a new `_runs_detector` helper): a task
  is a detector's when its `cmd` runs the detector's repo-relative path. The registry sits at the repo root, outside
  the package, and reads tracked files with `ast` and `tomllib`; it takes no new dependency (stdlib `re` only) and
  spawns no new subprocess, so AD-5 and AD-12 do not move.
- **AD-2 and AD-3.** No exit code, `Finding` shape or `Source` member changes; the registry's own exit codes
  (0 / 1 / 2) are unchanged, and the Doctor-source half (`_DOCTOR_SOURCE_TASKS`, `_run_doctor_sources`) is untouched.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-22

*The `prd→arch` cascade for the PRD's 2026-10-22 re-stamp: Story 45.3, the fleet-picture probe guard.*

Checked against every AD. It lands as written:
- **45.3** changes only a test, `.claude/skills/conda-forge-expert/tests/meta/test_fleet_picture_main_attention.py`,
  which reads `scripts/fleet_picture.py` with stdlib `ast`. No Doctor source, `Finding` shape, exit code or package
  module changes, so AD-2, AD-3, AD-5 and AD-12 do not move. `scripts/fleet_picture.py` itself is unchanged.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-24

*The `prd→arch` cascade for the PRD's 2026-10-24 re-stamp: Story 30.4, the docs, Dream and planning warn backlog.*

Checked against every AD. It lands as written:
- **30.4** changes docs, Dreams, planning records, two Doctor test files' live-tree pins and one new
  `scripts/docs_*.py` generator door; no Doctor source, `Finding` shape, exit code or package module changes, so
  AD-2, AD-3, AD-5, AD-12 and AD-14 (`docs/map.yaml` is the one registry; the door is a page's declared generator,
  as AD-14 expects) do not move.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-26 (Story 50.1)

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 50.1).* FR-14 and FR-15 now cite capabilities (DOCTOR-CAP-9, DOCTOR-CAP-93) and FR-16 has its heading; the upgraded `fr-without-cap` (DOCTOR-CAP-92) stays a `one_chain` source read by `doctor check` in-process (AD-1), reads PRDs and Specs from the tree, and writes nothing but findings; the baseline ratchet is data under `docs/governance/`. **Content changed:** this section. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-26 (DOCTOR-CAP-7 retrofit, Epic 51)

prd->arch cascade after the PRD's re-stamp of the same date. No AD changes: the kill switches read through `pyforge.core.flags` (canopy:AD-11, one tree, no second reader), and no exit-code domain moves.

## Currency reconciliation — 2026-10-27 (behind-code)

prd->arch cascade after the PRD's re-stamp of the same date. Trigger: Story 55.4's marker registration moved the package `pyproject.toml` on 2026-10-27. No AD changes: the live-tree half is a test task and a CI job, not a Doctor source; the exit-code space and `run_git` stay as written.

## Currency reconciliation — 2026-11-01

*The `prd→arch` cascade for the PRD's § Currency reconciliation — 2026-11-01: the EGM fleet audit
(`_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/research/egm-audit-2026-11-01.md`, 30 findings, 24 accepted), the re-derive of DOCTOR-CAP-89..DOCTOR-CAP-93, and fix Stories 45.4,
48.3 and 50.2, all `done`.*

Checked against every AD. Each fix lands as written:
- **45.4 (DOCTOR-CAP-89).** `sources/ci_pause_drift.py` only reorders each finding's message (steward's `detail` after the
  rule, before the switch and owner, on every rule). The stdout-first read of steward's partial report already
  shipped; the re-derive only made DOCTOR-CAP-89 say so. Its one subprocess call is unchanged: `cli_bridge.run_argv` under the
  120-second bound (AD-5, AD-12). `scripts/fleet_picture.py`'s probe now waits 150 seconds; that script is outside
  the package. Every finding stays a WARN (AD-2), `monitor --fleet`
  gains no axis (AD-6), and the source still imports no station (AD-1, AD-11).
- **48.3 (DOCTOR-CAP-91).** `sources/pages_liveness.py` reads `git log -1 --first-parent` through `cli_bridge.run_git` (AD-5)
  and takes an injectable clock; the HTTP read is still `urllib.request`. Only a test reads `.github/workflows/pages.yml`,
  so the source's run-time inputs stay one public URL and the local git log. The registry row is scope `runtime`,
  subject `steward`, owner `doctor`: the 2026-10-14 (Pages site) section above recorded subject `herald`, which the
  2026-10-15 reconcile changed in code, and this section records the change. No `Source` member is added (AD-3).
- **50.2 (DOCTOR-CAP-92).** `sources/one_chain.py` reads `docs/governance/fr-baseline.json` at
  `merge-base(HEAD, refs/remotes/origin/main)` through `cli_bridge.run_git` (AD-5) and adds two finding names,
  `fr-baseline-grown` (FAIL) and `fr-baseline-base-unread` (WARN), inside the existing `fr-without-cap` check; no
  `Source` member is added (AD-3), and the exit domain `{0, 2, 130}` is unchanged (AD-2). `scripts/fr_baseline.py`,
  the one writer of the baseline's `forced` list, sits outside the package. The source still runs in-process (AD-1).
- **DOCTOR-CAP-90 and AD-14.** The re-derive moved DOCTOR-CAP-90's success from retired files to `main` and herald's nav tests.
  AD-14's rule (Doctor owns the registry, herald owns every renderer) is unchanged. Its *Prevents* line describes the
  2026-10-13 tree (`docsite/content/site.yml`, `sidebar_from_map.py`) as history; herald Story 43.7 retired both.
- **DOCTOR-CAP-93.** The owner clause narrows to the `REGISTRY` refusal in `SourceRegistration.__post_init__`, which AD-3's
  closed taxonomy already holds. No AD names the wider promise that was dropped.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-11-05

*Chain-currency cascade (PRD -> arch), EGM audit, marshal Story 113.18.*

The audit record `_bmad-output/program-pyforge/tickets/initiative-pyforge-doctor/research/egm-audit-2026-11-05.md` and the Spec memlog moved on 2026-11-05. No AD moves.

## Currency reconciliation — 2026-11-10

*The `prd→arch` cascade for the PRD's § Currency reconciliation — 2026-11-10: the cutover readiness audit, FR-25 to
FR-33 (DOCTOR-CAP-94 to DOCTOR-CAP-100, DOCTOR-CAP-93, DOCTOR-CAP-87, DOCTOR-CAP-59) and Epics 56 to 58.*

**AD-15 added** (above, after AD-14): a source that cannot measure its subject says so in one cannot-evaluate WARN, and
the aggregate reads such a row `unmeasured`, never `pass`, with its exit codes unchanged. It scopes AD-2's warn rule to
`doctor` and `python -m pyforge.doctor.sources`. FR-27 (DOCTOR-CAP-93) lands on it.

The other capabilities checked against every AD. They land on them as written:
- **AD-1 and AD-11.** `frozen-path-changed`, `capability-ledger` and the new `writer-lock` read the ledger, the roster
  and the flag files as data; `writer-lock` reaches the root of record through `pyforge.core.cutover_root`
  (`spec-pyforge-core:CORE-CAP-13`), the kernel, and imports no station.
- **AD-3.** One new `Source` member, `WRITER_LOCK` (scope `repo`, owner `doctor`), registered like every other source.
- **AD-5 and AD-12.** Each git read (`merge-base`, `show`, `diff --name-only`) goes through `cli_bridge.run_git`; no
  module outside `cli_bridge.py` spawns a subprocess.
- **AD-2.** The sources dispatcher keeps `{0, 2, 130}`; DOCTOR-CAP-95's FAILs and DOCTOR-CAP-100's FAILs exit 2 there.
- **NFR-1.** `doctor flags kill-switch` (DOCTOR-CAP-96) is the one sanctioned write besides the fleet-health surface file;
  Story 57.1 amends NFR-1's text, and no AD moves for it.
- **DOCTOR-CAP-97 and DOCTOR-CAP-59.** `contract.md` is a Spec companion and the oracle meta-tests are tests; `--prune` lives in
  `scripts/spec_surface_check.py`, outside the package. No AD binds either.

**Content changed:** AD-15 added; this section. `updated:` bumped. No AD amended or removed.

## Currency reconciliation — 2026-11-17

*The `prd→arch` cascade for the PRD's § Currency reconciliation — 2026-11-17: the full documentation refresh, DOCTOR-CAP-84
amended, Epic 59.*

No AD added or changed. The amended capability lands on the ADs as written: the registry rule above (`docs/map.yaml`
is the one place order and ownership are declared, and Doctor judges its hygiene and currency) already covers a page
that must carry a stamp; AD-2's severity rule admits the promotion of the currency classes to fail, since the tree
reads green before the change lands; AD-15 keeps a registry that cannot be read at one cannot-evaluate WARN; AD-1
holds, since `docs-currency` reads `pixi.toml` task names as data and imports nothing new.

## Currency reconciliation — 2026-11-26 (the tag rule reaches station source)

*Chain-currency cascade (PRD -> arch).* 2026-11-26: the station Spec's memlog gained a surface-reconcile entry for Epic 64 / Story 64.1 (the citation detector reads station source; a tag of another spine is written qualified), under the chain standard of `spec-one-chain-per-station` (its capability 9, realized with no text change). No capability, requirement or decision of this station moves. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-11-28 (herald's outputs state the present and stay current)

*The `prd→arch` cascade for the PRD's § Currency reconciliation — 2026-11-28: DOCTOR-CAP-101 minted (FR-34), DOCTOR-CAP-84 amended,
Epic 74.*

No AD added or changed. DOCTOR-CAP-101 lands on the ADs as written:
- **AD-3.** One new `Source` member, `DECK_CURRENCY` (scope `repo`, subject `herald`, owner `doctor`), registered like
  every other source. The taxonomy is extended, not opened.
- **AD-5 and AD-12.** Its one subprocess call, herald's deck currency check script, goes through the existing
  `cli_bridge.run_argv` (stdout and stderr apart, because the script prints one JSON report), from
  `locate_checkout_script` and with `--json --root <target>`, so the judged tree is data and the target's copy of the
  script is never run (the pattern of Story 40.2's generator trust, which its meta-test pins for `docs_currency` and
  Story 74.1 extends to the new module). The sole-subprocess meta-test still names `cli_bridge` alone.
- **AD-2.** Every finding is the one OK row or a WARN, `deck-currency-unavailable` included, so the exit domain
  `{0, 2, 130}` is unchanged.
- **AD-15.** A script that cannot run, runs and crashes, or prints a report the source cannot read, reads
  `deck-currency-unavailable` with `unevaluable: true`, never an OK.
- **AD-1 and AD-11.** It relays an instrument's verdict through the exit code of a script that imports nothing of
  herald's package, AD-1's shape reached by a script; it judges herald's outputs (decks and pages), not herald's own
  conformance, so AD-11 does not bind it. Charter §5 is the reason the verdict is Doctor's: herald builds and ships the
  script, Doctor reads it.
- **AD-6.** `monitor --fleet` gains no axis. **NFR-1 and NFR-4.** Read-only, and not in `doctor check`'s default set or
  `detectors-ci`, so the speed budget does not move.
- **AD-14.** DOCTOR-CAP-84's amendment adds rows to the one registry and no renderer: the pages herald writes or documents are
  `kind: authored` rows already, and the roadmap's generated page is one new `kind: generated` row.

**Content changed:** this section and `updated:`. No AD added, amended or removed.

## Currency reconciliation — 2026-11-29 (a resolved row carries its proof, and its fix survives the branch)

*Chain-currency cascade (PRD -> arch), Epic 77.* FR-35 (← DOCTOR-CAP-102) is registered and DOCTOR-CAP-29 is amended. Both land on the
ADs as written:

- **AD-3 (closed taxonomy).** One new `Source` member, `HUNK_SURVIVAL`, registered like every other source (scope
  `repo`); DOCTOR-CAP-29's resolution-line rule adds one check code to the existing `deferred-work` source and no member.
- **AD-2 (exit domain).** No story touches `verdict.py`; the domain stays `{0, 2, 130}`. The CI step that blocks a PR
  on these sources reads that exit code, as the `ledger-regression` step already does; Doctor's report stays advisory.
- **AD-11 (the verdict reads artifacts, never the station).** `hunk-survival` reads tracked ledgers and plain git, and
  imports no station package.

**Content changed:** this section and `updated:`. No AD added, amended or removed.

## Currency reconciliation — 2026-11-30 (the Cursor pilot's audit closes doctor's four gate gaps)

*Chain-currency cascade (PRD -> arch), Epic 78.* FR-36 (← DOCTOR-CAP-103) is registered, FR-35's consequences are restated
from the amended DOCTOR-CAP-102, and DOCTOR-CAP-29 is amended:

- **AD-15 amended by one clause:** `--fail-unevaluable`, for `hunk-survival` only, makes its cannot-evaluate finding a
  FAIL for a blocking CI step; every other caller keeps the WARN (Story 78.2). AD-2 holds: no WARN changes an exit code.
  Reconciled the same day after the Fable review of `5018d3cb6f`: the clause first said the FAIL keeps "the same check
  and evidence", which a raised gather's `degrade_on_exception` WARN (check `hunk-survival`) does not; it now names the
  FAIL's check, `hunk-survival-unevaluable`, and its evidence, as Story 78.2 builds it. Reconciled again on the
  re-review of `ee376d331d` (a 78.x Low): the clause named `pr-preflight` among the callers that never pass the flag,
  but `pr-preflight`'s always-on scripts lane runs the blocking step's own command through
  `tests/scripts/test_detectors_blocking_steps.py`; it now says so.
- **DOCTOR-CAP-103 lands on the ADs as written:** a new `Source` member and registry row (AD-3), read-only (NFR-1), its absent
  subject the unevaluable WARN (AD-15), its exit through `verdict.py` (AD-2). The CI step that blocks a PR on it reads
  that exit code in ruling D1's shape; Doctor's report stays advisory.
- **DOCTOR-CAP-29's and DOCTOR-CAP-102's other amendments land as written:** plain git through `cli_bridge.run_git` (AD-5), no station
  import (AD-1, AD-11).

**Content changed:** this section, AD-15's Rule (one clause) and `updated:`. No AD added or removed.

## Currency reconciliation — 2026-12-06 (the pixi-currency staleness check retires)

*Chain-currency cascade (PRD -> arch), Story 21.17.* DOCTOR-CAP-69 is retired with the campaigns whose ledgers it read, and
its source leaves the package: `sources/pixi_currency.py`, the `pixi-currency-ledger` `Source` member, its registry
row, its dispatcher entry and its `report-schema.json` value.

- **No AD moves.** One module behind the dispatcher leaves, as modules join behind it (the 2026-09-14 divergence
  note): the module boundary, the gather → normalize → rank pipeline and AD-3's closed `Source` taxonomy hold. The
  taxonomy loses one member, and `report-schema.json`'s `source` enum follows it in the same change, as
  `test_schema_source_enum_matches_the_source_taxonomy_exactly` requires.
- **The dated counts stay as written.** The 2026-09-14 re-count above (20 modules, 22 dispatcher entries) and its
  module lists name `pixi_currency` and `pixi-currency-ledger` as they stood that day.

**Content changed:** this section and `updated:`. No AD added, removed or amended.

## Currency reconciliation — 2026-12-06 (doctor's detectors read the v7 ticket tree)

*Chain-currency cascade (PRD -> arch), Epic 83.* FR-37 to FR-39 are registered for the move to BMAD v7: one adapter
through which every source reads the planning store, and upstream's coverage trace and specification linter as two
advisory sources. Twenty-one existing capabilities each gain one sentence, tagged unbuilt, on what they read after the
cutover.

- **No AD moves at the mint.** The adapter sits behind the dispatcher like every other module (the module boundary and
  the gather → normalize → rank pipeline hold). It calls `pyforge-core`'s reader and imports no station package
  (AD-11), and it spawns nothing: a `tickets.py` call is the core reader's or goes through `cli_bridge` (AD-5). The
  two new sources run upstream's scripts as argv and relay their reports, AD-1's shape reached by a script, as the
  deck-currency source does (AD-5, AD-12); every finding of theirs is an OK row or a WARN (AD-2), and a report that
  cannot be read is the cannot-evaluate WARN (AD-15). AD-3's closed `Source` taxonomy gains two members when Story
  83.11 lands, and `report-schema.json`'s `source` enum follows it in the same change.
- **One decision is left to Story 83.1:** whether "a source reaches the planning store only through the adapter" is
  written as an AD when it lands, or stays a capability rule held by its guard. This section does not add it.
- **What the spine names that the move retires.** The `sources/` modules listed in the dated counts above read
  `epics.md`, a `SPEC.md`, a sprint ledger or a story spec today; those counts and lists stay as written, as dated
  record. The Story that moves a module records it in its own reconciliation.
- **Read-only holds (NFR-1).** Neither new source writes; the trace baseline is a tracked data file a Story stamps,
  never a source.

**Content changed:** this section and the `updated:` annotation (the date was already 2026-12-06). No AD added,
removed or amended.

## Currency reconciliation — 2026-12-07 (the operator's answers reach doctor's part of the move to BMAD v7)

*Chain-currency cascade (PRD -> arch), Epics 83 and 84.* FR-40 is registered and FR-37 to FR-39 are restated for the
operator's rulings (s) to (bf) of 2026-12-07 on the move to BMAD v7: nine initiatives, prefixed capability ids, a
skill tree under `.agents/skills/`, and two sources that become gates once converted history is clean.

- **No AD moves at the mint.** The adapter still sits behind the dispatcher and imports no station package (AD-11). It
  now also hands a source a story file's frontmatter and a station's Tier-3 folder, which it takes from
  `pyforge-core`'s resolver. The guild's initiative is one more subject of the same readers, not a new module. In Epic
  83 the two new sources stay as the note of 2026-12-06 describes them: every finding of theirs is an OK row or a WARN
  (AD-2).
- **The gate of Epic 84 follows decisions the spine already holds.** Each source becomes a blocking step of the
  Detectors workflow in the shape of ruling D1 of 2026-11-29, the shape the burn-down audit uses: the step re-runs the
  source after the advisory sweep, and the step's exit code stands. A FAIL finding exits 2, inside Doctor's exit
  domain `{0, 2, 130}` (AD-2). In the blocking step a report the source cannot read fails the step and is never a pass
  (AD-15), as the hunk-survival step runs with `--fail-unevaluable`. `doctor check` and `monitor --fleet` gain neither
  source. AD-3's `Source` taxonomy does not move in Epic 84: the two members arrive with Story 83.11.
- **Two readings the trace source adds, neither an AD.** It compares the number of ids a report declares with the
  requirement lines the ticket holds, and it reads the nine reports together before it calls a cover dangling. Both
  normalise an upstream report inside the source, so the gather → normalize → rank pipeline holds. Story 83.11, which
  builds them, records whether either needs a decision of its own.
- **One repair changes what a warning reports, and no AD.** Story 83.13 makes a memlog question close only on a
  decision that names it, so the open-questions warning reports questions the shipped reader passed over. The finding
  stays a WARN.
- **Two decisions are left to the Stories that build.** Story 83.1 still decides whether the adapter rule is written
  as an AD. The first Story of Epic 84 that makes a source a gate decides whether "a source gates once its count is
  zero" is written as an AD. This section adds neither.
- **Read-only holds (NFR-1).** Neither source writes. The rewrite of converted history is done by the rewrite Stories
  through `bmad-agent-po`, never by a source.

**Content changed:** this section and `updated:`. No AD added, removed or amended.

## Currency reconciliation — 2026-12-10 (the gates wait on eighteen rewrite Stories)

*Chain-currency cascade (PRD -> arch), Epic 84.* FR-40 is restated in one clause: a gate Story stops while any of eighteen rewrite Stories is not `done` (steward's rewrite Epic holds four, two of them for the guild's initiative, and each of the other seven holds two). The shape of the gate does not change, so the note of 2026-12-07 stands as written: a blocking step in the shape of ruling D1 of 2026-11-29, a FAIL finding that exits 2 inside Doctor's exit domain (AD-2), and a report the source cannot read failing the step (AD-15). **Content changed:** this section and `updated:`. No AD added, removed or amended.

## Currency reconciliation — 2026-12-17 (the chain-currency sweep on the BMAD v7 tree)

*Chain-currency cascade (PRD -> arch), run for `chain-currency-sweep-check`.* The PRD's section of this date reads Doctor's
twenty-five contract entries since 2026-12-10 (lines 1348 to 1419 of the initiative's `.memlog.md`) and the Story
landings beside them. Each move read against the ADs:

- **The PRD's second section of 2026-12-10 (the review of the planning change, FR-37's one clause) had no section here.**
  No AD names a requirement line or its id (`grep -n -w 'REQ'` and `grep -n 'R<n>'` found nothing in this file before this
  section), so ruling (bl) moves no AD.
- **AD-11 (binds FR-14): one sentence and one cite restated in place.** Story 83.5 moved `sources/marshal.py` from tracked
  ledgers to each tracked plan's `status` at two revisions, through the store adapter (`sources/marshal.py:78-82`); the
  Rule now says so beside the ledgers it named. Its decision (a durability verdict from artifacts, never from the
  station) is unchanged, and the module's imports name `pyforge.core` and Doctor's own modules only
  (`sources/marshal.py:55-77`). The Rule's test cite, `test_sources_marshal_independence.py`, was folded into
  `tests/meta/test_source_independence.py` by Story 6.10 (commit 96e8c67ed0, 2026-08-10); that registry-driven test maps
  `Source.MARSHAL_DURABILITY` to `marshal.py` (line 104) and is AST-based and lazy-import aware (lines 232 to 243). The
  cite now names it.
- **AD-13 (binds FR-15, Story 6.7): one cite restated in place.** The conformance test was named through
  `.claude/skills/conda-forge-expert/`, a link to the skill's real folder (`ls -la .claude/skills/conda-forge-expert`); it
  reads `.agents/skills/conda-forge-expert/tests/meta/test_actionable_statuses_conformance.py`, a file that exists (`ls`
  exits 0). Story 83.14 (line 1422) moves Doctor's readers, policy lines and contract rows to the real skill path. The
  dated section of 2026-10-22 (Story 45.3) cites its skill test through the link and keeps its path.
- **AD-3, AD-5 and AD-12: the two members the notes of 2026-12-06 and 2026-12-07 foresaw arrived with Story 83.11.**
  `Source.TICKET_TRACE` and `Source.SPEC_LINT` (`models.py:414` and `:418`) each have a REGISTRY row
  (`sources/__init__.py:614` and `:624`), a dispatch entry and a report-schema value (line 1417), and each runs upstream's
  script as argv through `cli_bridge.run_argv` (`sources/ticket_trace.py:272`, `sources/spec_lint.py:102`). The AD-3 text
  lists the v1 members and the dated sections record the later ones, as those of 2026-10-14 and 2026-12-06 do. Neither
  source is a gate (AD-2: the exit domain stays `{0, 2, 130}`).
- **The adapter holds AD-5, AD-11 and AD-15.** `sources/store.py` imports `pyforge.core` and Doctor's models only
  (`store.py:74-77`), spawns nothing (`grep -n subprocess` on it exits 1), and a store it cannot read is one
  `<source>-unevaluable` WARN (line 1387). `tests/meta/test_source_independence.py:355` lists it among the non-source
  modules, and `test_the_store_adapter_imports_no_station_and_spawns_nothing` (line 388) holds it to AD-11. The flag gate
  loads it by a dynamic import and imports no other station module, so no clause moves (line 1390). Story 83.13 (line
  1419) keeps `status-body-open-questions` a WARN, as the note of 2026-12-07 said; no exit code moves.
- **AD-14 is untouched.** Story 83.14 changes a `sources:` value in `docs/map.yaml` (line 342 reads `.agents/skills`), a
  registry value and no key or renderer; the text of AD-14 names no skill path (`grep -n -i 'skill'` on its lines finds
  nothing).
- **The two decisions the notes left to the Stories.** Story 83.1 chose to write no AD for the adapter rule ("No AD", plan
  line 182: DOCTOR-CAP-104 and its guard hold it), and Story 83.11's plan records "AD-2, AD-5, AD-12 and AD-15 hold; no AD
  moves" (line 137). Epic 84's decision, whether "a source gates once its count is zero" is an AD, is not taken: the
  plans of Stories 84.3 and 84.4 read `blocked`.
- **Modules.** Stories 83.2 to 83.11 changed what `sources/chain.py`, `ledger.py`, `marshal.py`,
  `status_body_consistency.py`, `burn_down_audit.py`, `frontmatter_duplicate_keys.py` and `bmad_method.py` read (lines
  1389, 1391 and 1398); none moves a port, an adapter boundary or the gather -> normalize -> rank pipeline. The dated
  counts and lists above (20 modules, 22 dispatcher entries; the modules that read `epics.md` or a ledger) stay as dated
  record, as the section of 2026-12-06 says.

**Content changed:** this section, AD-11's artifact sentence and test cite, AD-13's test path and `updated:`. No AD is added or
removed, and none changes its decision.

## Currency reconciliation — 2026-12-19 (doctor Story 84.1, the history rewrite)

*Chain-currency cascade (PRD -> arch), run for `chain-currency-sweep-check`.* The PRD's section of this date records that the initiative's 40
requirement lines and 107 capability lines were each rewritten as one EARS clause, the capabilities' former text moving to
`capabilities-pyforge-doctor/capabilities-pyforge-doctor.md`. Read against this spine: the Capability → Architecture Map keys each row by FR and AD
ids and by modules, not by a line's wording, and no AD names a requirement line's text. No row, port, adapter or package boundary moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed in meaning.
