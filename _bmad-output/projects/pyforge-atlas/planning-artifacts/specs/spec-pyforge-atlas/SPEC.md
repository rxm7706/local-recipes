---
id: SPEC-pyforge-atlas
spec: pyforge-atlas
status: ready
updated: "2026-12-04"   # AMENDED 2026-12-04 (the estate refresh of that date: CAP-72's success names opengrep alone as resolving from the SelfExplainML channel, git-pkgs and kedro-skills now resolving from conda-forge; no other capability text or AD moves; script-rendered from the memlog change entry of that date, the route the operator approved that day, "Script-render SPEC.md"). Prior 2026-12-03: AMENDED 2026-12-03 (Story 57.1, operator ruling of that date: the kedro-viz prototype mirror is deleted, so the surface drops src/prototype/packages/pyforge-atlas-kedro-viz/**; no capability text or AD moves; script-rendered from the memlog decision, the route approved 2026-09-25). Prior 2026-11-25: AMENDED 2026-11-25 (Story 53.1: the live companions tier-taxonomy.md and complete-export-contract.md are carried into this folder and join companions:; CAP-43, CAP-54 and CAP-55 cite them by name; Dream Realization log entry 2026-11-25, the rows a lapsed blocker held close; operator ruling of that day; rendered from the memlog entry of 2026-11-25, nothing else re-derived). Prior "2026-11-22": AMENDED 2026-11-22 (CAP-63 amended, the static export wears the site's theme, Story 49.1; Dream Realization log entry 2026-11-22; operator rulings of that day; rendered from the memlog entries of 2026-11-22, nothing else re-derived). Earlier: AMENDED 2026-11-12 (Story 48.4, the atlas closer; ruling 6 of the 2026-11-10 second addendum): CAP-73 reads (shipped 2026-11-11), the day the later of Stories 47.1 and 47.2 was built on the branch; no other marker or text moves. Prior "2026-11-10": AMENDED 2026-11-10 (Story 46.2, rendered 2026-11-11): the capabilities describe the code that runs: CAP-1 counts the seven sealed domain pipelines and five governed additions; CAP-35, CAP-36, CAP-69 and CAP-72 name what the package writes and reads, the four data-root resolvers and the SelfExplainML channel; CAP-51 and CAP-52 carry an intent and a success again; six archived companion cites carry their archive/ paths; CAP-59's test path moved; CAP-64 and CAP-65 name the live-sources switch and hold to the story-close figures in live-sources.md; CAP-50 and CAP-69 cite gate-contract.md for the dashboard tasks' env; the exit-code, public-sources and seven-pipelines Constraints and two companions comments amended. Prior "2026-11-10": AMENDED 2026-11-10 (Story 46.1, rendered 2026-11-11): every capability's marker says what is built, open or retired: CAP-18..CAP-31 and CAP-44..CAP-47 retired; CAP-7, CAP-43, CAP-52 and CAP-58..CAP-60 name their open halves; CAP-61..CAP-67 and CAP-69 shipped; the satellite sections and the reconciliation notes lead with their retirement; the stale story counts and the Story 25.3 key corrected. Prior "2026-11-10": AMENDED 2026-11-10 (cutover readiness mint; station Dream entry 2026-11-10; operator rulings of 2026-11-10 in docs/dreams/pyforge-unifying-strategy.md): CAP-73 minted (the public contract written beside the Spec and held to the code; FR-78; Stories 47.1 and 47.2), and `contract.md` joins companions:. The same day's memlog also logs the marker and text amendments of CAP-1, CAP-7, CAP-18..CAP-31, CAP-35, CAP-36, CAP-43..CAP-47, CAP-50..CAP-52, CAP-54..CAP-56, CAP-58..CAP-72 and two Constraints; Stories 46.1 and 46.2 render those at build. Prior "2026-11-05": AMENDED 2026-11-05 (EGM audit, marshal Story 113.18): CAP-70, CAP-71 and CAP-72 re-derived. Prior "2026-11-01": AMENDED 2026-11-01 (EGM fleet audit, marshal Story 113.7): CAP-64 amended (a plain run is __default__; the pass set and its per-row floors live in live-sources.md; the network-blocked run is over a filled root; Stories 34.14 and 34.15), CAP-65 amended (five batched registries; a plain run fills GitLab, Codeberg and the registries; the switch holds on both live_vcs_universe branches, Story 35.5), CAP-66 amended (population ~ the distinct conda names; no code-method names), CAP-67 amended (the identity_source values; the rows a public run gives), CAP-68 amended (its deferral on the CAP; success needs a non-empty, non-fixture estate frame; spec-qualified cite) and CAP-69 amended (boards listed by page id; Stories 37.5-37.10 realized; the data-root precedence); the Constraint 'Public sources live by default' amended; CAP-68's open question noted; live-sources.md gains CAP and Floor columns and the core-sources row; glossary.md companion added. Prior "2026-10-26"   # AMENDED 2026-10-26 (every requirement derives from a capability): CAP-72 minted from the Constraint "Conda-forge-only, pixi-managed, py3.14-floored provisioning" (operator ruling 2026-10-26, reversing the 2026-10-25 "cite the constraint" ruling for FR-15); FR-15 <- CAP-72. Prior "2026-10-25"
owner-dream: docs/dreams/pyforge-atlas.md
covers-dreams:
  - docs/dreams/pyforge-atlas.md
  - archive/docs/dreams/artifactory-download-intelligence.md
  - archive/docs/dreams/atlas-kedro-catalog-expansion.md
  - archive/docs/dreams/atlas-query-dashboards.md
  - archive/docs/dreams/conda-forge-packaging-inventory-operations.md
  - archive/docs/dreams/enterprise-data-models-and-apis.md
  - archive/docs/dreams/kedro-org-tooling-adoption.md
  - archive/docs/dreams/microsoft-org-sweep.md
  - archive/docs/dreams/pyforge-atlas-intelligence-platform.md
  - archive/docs/dreams/unity-data-stack.md
  - archive/docs/dreams/upstream-discovery.md
  - archive/docs/dreams/wagtail-corporate-brain.md
  - archive/docs/dreams/wasm-analytics-stack.md
surface:
  - src/shared/packages/pyforge-atlas/**
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/
  - src/shared/packages/pyforge-atlas/conf/base/catalog.yml
  - src/shared/packages/pyforge-atlas/conf/base/globals.yml
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/**
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/**
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/**
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/core/**
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/**
  - .github/workflows/kedro-viz-publish.yml
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/
  - scripts/dashboard_serve.py
  - scripts/conda-forge-packaging-inventory-operations_metrics.py
  - scripts/tests/test_conda_forge_packaging_inventory_operations_metrics.py
  - scripts/tests/fixtures/inventory_universe/generate_fixtures.py
  - scripts/tests/fixtures/inventory_universe/mini-workbook.xlsx
  - scripts/tests/fixtures/inventory_universe/catalog/derived/inventory_universe/inventory_universe.parquet
  - scripts/tests/fixtures/inventory_universe/catalog/intermediate/core_packages_enumerated/core_packages_enumerated.parquet
  - scripts/tests/fixtures/inventory_universe/catalog/intermediate/pypi_universe/pypi_universe.parquet
  - scripts/tests/fixtures/inventory_universe/catalog/primary/pypi_conda_mapping/pypi_conda_mapping.parquet
  - scripts/tests/fixtures/inventory_universe/catalog/raw/openteams_project_1_board_raw/openteams_project_1_board.parquet
  - scripts/tests/fixtures/inventory_universe/catalog/derived/inventory_verified_packages/inventory_verified_packages.parquet
  - scripts/tests/fixtures/inventory_universe/catalog/derived/inventory_aoss_free_queue/inventory_aoss_free_queue.parquet
  - scripts/tests/fixtures/inventory_universe/expected_report.md.sha256
  - scripts/tests/fixtures/inventory_universe/expected_report.csv.sha256
  - scripts/tests/test_inventory_from_scratch_fixture.py
  - src/shared/packages/pyforge-atlas/tests/unit/pipelines/derived_artifacts/test_derived_artifacts_e2e.py
  - scripts/tests/test_quartet_no_xlsx_surface.py
  - scripts/conda-forge-packaging-inventory-operations_openteams_identity.py
  - scripts/conda-forge-packaging-inventory-operations_priority.py
  - scripts/openteams_identity_dashboards.py
  - conf/conda-forge-packaging-inventory-operations.local.env.example
  - conf/conda-forge-packaging-inventory-operations_curated_groups.json
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/factory/lasuite.py
  - src/shared/packages/pyforge-atlas/tests/unit/factory/test_lasuite.py
  - _bmad-output/projects/pyforge-atlas/planning-artifacts/deferred-work-ledger.md
  - src/shared/packages/pyforge-atlas/tools/lasuite_bringup.py
  - src/shared/packages/pyforge-atlas/tests/unit/factory/test_lasuite_live_rehearsal.py
surface-drift-exclude:
  # 2026-09-12: also governed by the spec(s) named below, which already
  # reconciles each of these files cleanly -- this kernel spec's own
  # memlog does not move for routine story work anymore, so double-
  # claiming them only produced permanent drift-presumed noise here.
  # Coverage is unchanged (still listed under `surface:` above); only
  # this spec's own drift tracking for these specific files is off.
  - src/shared/packages/pyforge-atlas/pixi.toml   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/pyproject.toml   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/__init__.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/src/pyforge/atlas/mcp/parity.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_dryrun.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/tests/meta/test_cli_tool_parity.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/tests/tools/test_live_artifactory_transport.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/tests/unit/catalog/test_no_inline_io.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/tests/unit/singularity/test_duckdb_sole_engine.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_app.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_data.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_factory_status.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_identity_gist.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
  - src/shared/packages/pyforge-atlas/tools/live_artifactory_transport.py   # also governed by pyforge-steward/spec-pyforge-unifying-strategy
companions:
  - signals.md               # the 23 ported phases -> nodes, the 3 additive riders, the Warden boundary on signals
  - catalog-contract.md      # the datasets by pipeline, every declared TTL, the two freshness clocks, identity + join keys
  - degradation-contract.md  # the 3 markers, the fixed policy mapping, the frozen exit projection
  - gate-contract.md         # the gate tasks, what each proves and what they refuse to do
  - constitution-provenance.md  # [Unity satellite, folded in 2026-08-02; retired 2026-11-10, never built: a retired satellite's record] the 14-Article Constitution map + the 8 required amendments
  - live-sources.md          # CAP-64..CAP-68: each live source, the datasets it fills, its legacy phase, parity measure, floor, credential, owning CAP, story
  - catalog-sources.md       # live companion carried 2026-10-27 from spec-atlas-kedro-catalog-expansion (spec-one-chain-per-station:CAP-11)
  - glossary.md              # the station's own terms, one line each, pointing where each is defined; fleet terms: CHAIN-STANDARD § 0
  - tier-taxonomy.md         # live companion carried 2026-11-25 from spec-upstream-discovery (Story 53.1; CHAIN-STANDARD § 11 item 2): the tier labels and the operator surface's parameter table (CAP-54, CAP-55)
  - complete-export-contract.md  # live companion carried 2026-11-25 from spec-atlas-kedro-catalog-expansion (Story 53.1): the complete inventory export's contract (CAP-43)
  - contract.md              # CAP-73: every CLI verb and option, MCP tool, flag key, environment variable and exit code the package has, and what it reads outside itself (written by Story 47.1)
sources:
  - ../../../../../../docs/dreams/pyforge-atlas.md
open_questions: []
---

> **Canonical contract.** This SPEC and the files in `companions:` are the complete, preservation-validated contract for what to build, test, and validate. Source documents listed in frontmatter are for traceability only — consult them only if you need narrative rationale or prose color this contract intentionally omits.

> **Consolidated 2026-08-02** — see
> `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-unity-data-stack/SPEC.md` and
> `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-wasm-analytics-stack/SPEC.md`
> for the original standalone documents (moved there intact, not deleted).
> This Spec now also carries the Unity Data Stack and Wasm
> Analytics Stack Spec contracts, folded in as `Satellite:` subsections
> under each of the five fields below, with `CAP-n` renumbered to continue
> this Spec's sequence (`CAP-18`..`CAP-26` Unity, `CAP-27`..`CAP-31` Wasm)
> and cross-referenced `AD-n` renumbered to match the merged
> `ARCHITECTURE-SPINE.md` (`AD-24`..`AD-46` Unity, `AD-47`..`AD-56` Wasm).
> Each satellite's own `FR-n`/`SM-n` numbering (local to its own PRD) is
> **not** renumbered and stays independent of the primary Spec's `FR-1`..`FR-22`.
>
> **Retired 2026-11-10.** Both satellites were retired by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum), never built: no epic, story or code ever carried them, B does not rebuild them, and every `Satellite:` section below is history that binds nothing.

# Atlas — the intelligence layer an agent workforce can extend

## Why

The Navigator's mandate is *chart the dependencies, map the world, define the floor* — and
the map has to stay drawn by agents, not heroes. The legacy `cf_atlas` orchestrator did ship
real signal for years: 23 cataloged phases building a database over the conda-forge feedstock
population (19,726 at the 2026-07-16 full-population run) — versions, downloads, maintainers,
vulnerabilities, readiness — read through 28 bespoke CLIs and 23 atlas-relevant MCP tools.
Its cost was never acute; it was **chronic and compounding**. Every new phase hand-rolled its
own checkpointing, TTL gating, and backoff. Data lineage lived in one developer's head.
Execution was observable only through stdout. Ad-hoc questions required hand-written SQL
against a single SQLite file. A 1800-second coarse timeout could silently drop a phase and
score the run green.

The load-bearing justification was never performance — it is **agent-maintainability**.
As the factory's workforce shifted from one developer occasionally touching this code to
loop-driven agents adding phase 24 unattended, a ~10,000-line procedural monolith became the
single largest risk to the whole packaging factory's autonomy story. The answer is a
declarative DAG small enough, pure enough, and contract-guarded enough that an agent can add
a signal by writing a node and declaring its datasets, inheriting checkpointing, TTL, backoff,
validation, lineage, and scheduling for free — verified by deterministic fixture gates rather
than tribal knowledge.

The performance story is told honestly and deliberately under-claimed: the cold rebuild is
network-bound, so the win is **incremental re-materialization**, query-time analytics, and
Parquet reads — never an engine-swap cold-start miracle. Atlas is conda-forge-only by name,
serving one operator and one agent workforce; that narrowness is the design, not a gap to
close later.

**2026-08-02 consolidation.** Atlas's project tree also plans two adjacent,
substantial platform initiatives — Unity Data Stack (an enterprise
innersource Python monorepo platform) and Wasm Analytics Stack (a
WASI-sandboxed analytical pipeline for hardened OpenShift) — neither a
capability of the `cf_atlas` pipeline described above, each its own
initiative with its own Why, Capabilities, Constraints, Non-goals, Success
signal, and Assumptions. Both were seeded 2026-07-23 and planned to
PRD + Architecture depth by 2026-07-25; neither has epics/stories or code
yet. Per an explicit user decision on 2026-08-02 (overriding this repo's
default dream-level-only consolidation convention), their full Spec/PRD/
Architecture chains were folded into this station's single Spec/PRD/
Architecture rather than kept as separate chains under the same project
tree. Their content appears below as `Satellite:` subsections under each of
this document's five fields. Neither satellite was ever decomposed or built, and the operator
retired both on 2026-11-10 ("Retire both", `docs/dreams/pyforge-unifying-strategy.md` § Realization
log, the 2026-11-10 addendum): their sections below are history and bind nothing.

## Capabilities
One-chain rebase 2026-09-17. Each reminted CAP keeps provenance `← spec-<old> CAP-m (shipped <date>)`.
- **CAP-1 — the DAG is the orchestrator** ← spec-pyforge-atlas CAP-1 (shipped 2026-09-09)
  - **intent:** Every unit of ingestion or compute is a pure function with declared inputs and outputs, and execution order is resolved from the dependency graph rather than called procedurally.
  - **success:** The 23 legacy phases run as DAG-resolved nodes across the seven sealed domain pipelines (`core`, `pypi_intelligence`, `vulnerability`, `vcs_health`, `universal_sbom`, `seed_gaps`, `derived_artifacts`); five governed additions (`upstream_discovery`, `artifactory_downloads`, `semantic_packages`, `query_plane_cache`, `catalog_index`) are registered beside them, each entered through its own chain (spine AD-3), so twelve are registered (eleven with CAP-13's kill switch `pyforge.atlas.manifest_inventory` off, which drops `universal_sbom`; its default is on) and a plain run's `__default__` runs nine, leaving out `catalog_index` (`AFTER_RUN_PIPELINES`, run after a build) and `query_plane_cache` and `universal_sbom` (`NAMED_RUN_ONLY_PIPELINES`, run by name) in `pipeline_registry.py`; each dataset has exactly one producing pipeline and consumers reference it by catalog name; the former unregistered side-effect (per-version download history) is an explicit node with declared outputs; the legacy per-phase engineering contracts survive the port with their fixtures carried over green; and `pixi run --frozen -e pyforge-atlas pytest src/shared/packages/pyforge-atlas/tests/unit/test_pipeline_inventory.py src/shared/packages/pyforge-atlas/tests/unit/pipelines/test_dag_resolves.py -q` exits 0, pinning both counts and the one-producer rule.
- **CAP-2 — all IO is catalog-declared, all credentials are host-scoped** ← spec-pyforge-atlas CAP-2 (shipped 2026-09-09)
  - **intent:** No node function contains data-access logic, and a credential reaches only the host it belongs to.
  - **success:** Every source and output is an entry in `conf/base/catalog.yml`; a static gate proves no inline IO remains in node bodies; all 20 `resolve_*_urls`-style override points survive as dataset-level endpoint config so an enterprise mirror substitutes without code change; and a non-JFrog host provably never receives the JFrog API header — closing the legacy global-injection defect rather than porting it.
- **CAP-3 — incremental state is a dataset concern, not a node concern** ← spec-pyforge-atlas CAP-3 (shipped 2026-09-09)
  - **intent:** Freshness, resumption, and re-fetch decisions belong to one reusable dataset class, so no node ever re-implements them.
  - **success:** `IncrementalParquetDataset` round-trips `*_fetched_at` TTL state; stale rows re-fetch and fresh rows skip, proven by unit test; TTLs are declared **per dataset** in the catalog (7 d, 30 d, 1 d, 90 d, … — never a global constant); the bespoke `phase_state` checkpoint table is deleted, with resumability supplied by the runner plus persisted intermediate datasets.
- **CAP-4 — one execution plane, orchestrated and budgeted** ← spec-pyforge-atlas CAP-4 (shipped 2026-09-09)
  - **intent:** The operator watches scheduled, retried, per-node-budgeted runs instead of tailing stdout, and every entry point rides identical machinery.
  - **success:** The DAG compiles to a single Dagster repository; schedules encode the operations cadence table; the three bootstrap profiles (`maintainer` / `admin` / `consumer`) exist as named job configurations with explicit run-config beating profile defaults; timeouts and retry budgets are **per node**, so an overrunning node can no longer abort its siblings — the coarse-cap silent-drop class is structurally retired; the highest-cost phase stays admin-config-only behind an explicit enable flag and is never a default schedule; and structural lineage renders in the browser via a dedicated task.
- **CAP-5 — event-driven ingestion on the same plane** ← spec-pyforge-atlas CAP-5 (shipped 2026-09-09)
  - **intent:** Upstream release activity can pull the pipeline forward incrementally instead of waiting for the next scheduled tick.
  - **success:** Sensors watch upstream release feeds and turn a detected event into exactly one run request against the *existing* incremental job — no parallel execution path; no event yields an explicit skip reason; the decision logic is orchestrator-free and unit-testable from a simulated event; and sensors enumerate under the definitions dry-run gate.
- **CAP-6 — one engine for compute, graph, and vector** ← spec-pyforge-atlas CAP-6 (shipped 2026-09-09)
  - **intent:** Analytical compute, graph traversal, and semantic retrieval all run in the same store, over the same canonical files.
  - **success:** Partitioned Parquet is the canonical persistence format and DuckDB the only engine — analytical queries, recursive-CTE graph traversal, and `vss` vector similarity alike; a grep gate proves no SQLite read or write path survives anywhere in the migrated surface; and a similarity query returns ranked results from the same store, with the embedding strategy and offline extension provisioning resolved rather than assumed.
- **CAP-7 — retirement earned by recorded parity, not asserted** ← spec-pyforge-atlas CAP-7 (shipped 2026-09-09; not met: the credentialed parity run, DW-B4-1; not met: the human sign-off and the legacy retirement, DW-B4-2; not met: the recapture of the 15 shape-only seeds from a real legacy run, DW-B4-3)
  - **intent:** The legacy orchestrator is retired only against evidence a human signed.
  - **success:** Shipped: `pixi run --frozen -e pyforge-atlas parity-diff` exits 0 over the fixture snapshots, and the retirement gate refuses fixture-mode evidence (`parity/evidence.py`, `may_retire_legacy`). Open: the credentialed parity run (DW-B4-1), the human sign-off and the legacy retirement (DW-B4-2), and the recapture of the 15 shape-only seeds from a real legacy run (DW-B4-3, DW-B1-1); each needs A's legacy `cf_atlas.db`, so a green `parity-diff` is not legacy parity. The whole clause, of which the open half has not happened: a fixture-based, loop-callable parity harness compares migrated Parquet outputs against the legacy database tables and reports zero material drift on the actionable-package view family (exact row count and value parity; timestamp- and ordering-only differences documented benign); the evidence is recorded with human sign-off at an attended boundary event; and only then are the legacy orchestrator and its checkpoint table marked for retirement.
- **CAP-8 — the read surface is declared once and consumed everywhere** ← spec-pyforge-atlas CAP-8 (shipped 2026-09-09)
  - **intent:** Metric logic lives in exactly one place, and every read surface — page, natural-language query, agent read — translates through it.
  - **success:** Staleness, adoption stage, feedstock health, and maintainer-role facts are declared as semantic-layer dimensions and measures over the catalog (Ibis → DuckDB), with a metric-parity gate proving they answer as the legacy CLIs did; **8 dashboard pages ship** (the live-confirmed core) plus factory-status, each honest about its state — grounded, BSL-wired shell, or no-BSL-model shell — while the **full 28-CLI page inventory is CIS-two-spine deferred** (`DW-D2-1`) *(corrected 2026-07-27, `AUD-ATLAS-041`: this clause previously claimed all 28 were answerable;* ***superseded 2026-09-09****: DW-D2-1 reads `status: closed` and the inventory shipped — `spec-atlas-query-dashboards` CAP-7 carried it to delivery. The exact live page count is itself in dispute and is this Spec's one open question.)*; a natural-language query returns a chart grounded in declared metrics; and its language backend routes through repo model-backend configuration, never a hardcoded public endpoint.
- **CAP-9 — agents trigger and read the pipeline natively** ← spec-pyforge-atlas CAP-9 (shipped 2026-09-09)
  - **intent:** An authoring or execution agent can run a named pipeline and read the resulting dataset without a load-bearing plugin between it and the data.
  - **success:** The atlas-relevant MCP tools are authored directly over session and catalog APIs and work with the third-party MCP plugin absent; a tool call triggers a named pipeline and another reads its output dataset; tool bodies carry dataset passthrough and triggers only — no metric or business logic; and a triggered run inherits the same budgets, hooks, profiles, and lineage as a scheduled one.
- **CAP-10 — one structured channel between agents** ← spec-pyforge-atlas CAP-10 (shipped 2026-09-09)
  - **intent:** Insights, contract violations, and policy breaches move between the analytical agent and the recipe-authoring agent as structured payloads, never as prose.
  - **success:** The analytical agent hands a typed payload to the authoring agent over a single A2A surface whose schemas live in one module — the sole source for both alerts and insights; validation failures and policy breaches raise on that same channel; and payloads that feed authoring decisions carry their build timestamp.
- **CAP-11 — bad data halts before it persists** ← spec-pyforge-atlas CAP-11 (shipped 2026-09-09)
  - **intent:** A malformed upstream payload stops the run rather than quietly landing in the store.
  - **success:** Inline dataframe contracts run behind one validator-agnostic after-node hook; a malformed-payload fixture raises a native exception that propagates to the orchestrator, halts the pipeline, and raises an A2A alert; and swapping or adding a second validator backend requires no node change, proven with a stub validator.
- **CAP-12 — every run is traceable to the API call** ← spec-pyforge-atlas CAP-12 (shipped 2026-09-09)
  - **intent:** A failure or a slow run is diagnosable from recorded lineage and traces rather than reconstructed by reading source.
  - **success:** Every node emits lineage events carrying rows, latency, and cache hits, and participates in an end-to-end trace that resolves down to named API calls; emitted-event and span fixtures are the gate assets that prove it.
- **CAP-13 — any manifest becomes one comparable inventory, behind one exit code** ← spec-pyforge-atlas CAP-13 (shipped 2026-09-09)
  - **intent:** CI consumes one schema-validated artifact and one exit code instead of scraping CLI text.
  - **success:** Every supported manifest format normalizes to CycloneDX preserving the `cfe:*` property namespace and the `?channel=conda-forge` qualifier; a bare requirements file resolves to a full transitive set with resolution depth and fan-out recorded (offline: marked unresolved); the full-universe BOM (~856k components) is a catalog dataset under the freshness contract; a matching run reproduces the six-bucket classification on a fixture inventory; and one terminal node — the single producer — assembles the four-axis compliance report and exits on the frozen convention, halting the orchestrator and alerting on breach.
- **CAP-14 — new signals ride in additively, with their failure modes fixture-pinned** ← spec-pyforge-atlas CAP-14 (shipped 2026-09-09)
  - **intent:** A newly ingested signal reaches the read surface without renegotiating the migration's parity scope, and without repeating a known measurement error.
  - **success:** Conda-native advisories are ingested by batched query with a bounded detail fetch and matched **by package name**, so an advisory tagged with a foreign ecosystem still matches its conda package; `fix_available` is tri-state and unknown never collapses to false; no surface conflates version currency with security currency; packaging velocity derives from the existing join with no new fetch, gated to upstream releases within 90 days and computed against **first availability** of the matched version; and migration readiness is a four-way split driven by upstream category lists, so a new upstream migration needs zero code change and inferred membership is always labeled inferred.
- **CAP-15 — the derived layer regenerates and refuses to go stale** ← spec-pyforge-atlas CAP-15 (shipped 2026-09-09)
  - **intent:** Reports and exports are downstream nodes of the rebuild, and a consumer can never silently read an old one.
  - **success:** Derived datasets (purl exports, universe BOM, freshness reports) re-run after every rebuild and consumers enforce the 14-day dataset-level freshness contract, refusing stale input exactly as the legacy gate did; the four seed-gap suggesters are strictly read-only report nodes whose byte-identical-seed guarantee survives as a pipeline test; and the three separately-built external stores refresh as scheduled assets with retries and observability, never written from anywhere else.
- **CAP-16 — the read surface runs with no backend at all** ← spec-pyforge-atlas CAP-16 (shipped 2026-09-09)
  - **intent:** The intelligence surface is portable to a browser against a static host.
  - **success:** The dashboard and semantic layer load and query client-side over Parquet pulled by HTTP Range from a static host; a headless browser gate loads the built artifact, asserts **zero non-loopback requests**, and fails on an in-page error rather than passing silently; and the emitter is host-agnostic so an enterprise mirror substitutes for the default host.
- **CAP-17 — the knowledge factory maintains itself and never writes back** ← spec-pyforge-atlas CAP-17 (shipped 2026-09-09)
  - **intent:** Agent crews compile, lint, publish, and answer over a wiki built from pipeline outputs, without becoming a second writer into pipeline data.
  - **success:** The three-stage `raw/ → compiled/ → outputs/` tree exists with a layout contract and a traversal guard; the five personas resolve through the customization layers and the workforce stays frozen at five (an overlay may refine, never rename or add); the compile, lint, and question-answer crews run end-to-end on a fixture wiki; source staleness markers are carried forward into compiled output so republication never launders freshness; the CMS sync is idempotent by content hash against a mock API; and the crews are triggered by the same orchestration plane through assets, a weekly schedule, and a new-file sensor.
- **CAP-18 — A platform engineer declares one Workspace root —** ← spec-pyforge-atlas CAP-18 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Unity Data Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** A platform engineer declares one Workspace root — platform matrix, channels, system-requirement floors, and the set of Packages — from which Environments compose from named Features with no inherited bloat, and every Package carries a declared owner.
  - **success:** FR-1–9 hold: adding a Package requires editing exactly one place; no dependency version string is duplicated; a minimal Environment's installed size is measured against a documented ceiling and a regression fails the gate; Stages are modelled separately from Environments so the number of distinct solves is bounded by genuine dependency variation, not Stage naming (AD-27).
- **CAP-19 — The Workspace produces one authoritative Workspace Lock covering** ← spec-pyforge-atlas CAP-19 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Unity Data Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** The Workspace produces one authoritative Workspace Lock covering native and Python packages together, reproducing an Environment offline on every declared platform, with a derived standards-format export and an air-gapped Offline Bundle, and credentials that are host-scoped and never appear in a URL or argument.
  - **success:** FR-10–17 hold: multi-platform coverage is proven by materialization, never assumed (FR-11); the Exported Lock is generated from, and drift-checked against, one pinned Workspace Lock commit SHA, failing the gate on mismatch (FR-12, resolves PRD OQ-1 via AD-25).
- **CAP-20 — A developer runs one command that executes every** ← spec-pyforge-atlas CAP-20 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Unity Data Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. Stories 31.1 and 42.3 cite this id; the mypy lane they built is `spec-pyforge-steward:CAP-153`'s, not this capability's. The intent and success below are history and bind nothing.
  - **intent:** A developer runs one command that executes every check CI executes — lint, format, type checking, coverage thresholds, security scanning, and a tagged behavioural-test tier — with pre-commit mirroring a fast subset.
  - **success:** FR-18–25 hold: a parity check asserts the local and CI check-sets are identical and fails on divergence (AD-32); coverage that decreases relative to the base branch fails the gate.
- **CAP-21 — every Constitution Mandate is classified as a Platform Invariant or a Domain Default** ← spec-pyforge-atlas CAP-21 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Unity Data Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** Every Constitution Mandate is classified, machine-readably, as a Platform Invariant (no override) or a Domain Default (Domain-overridable with a recorded decision); violations name the clause they violate; amendment is a governed, versioned process.
  - **success:** FR-26–32 hold: an unclassified Mandate, or an override with no linked decision record, fails the Quality Gate (AD-31); the Constitution carries semver, ratified/amended/next-review dates; a coverage report distinguishes automatically-enforced Mandates from human-review-only ones.
- **CAP-22 — every Package names a Trusted Committer and a documented path for outside contributions** ← spec-pyforge-atlas CAP-22 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Unity Data Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** Every Package names a Trusted Committer accountable for reviewing outside contributions, an outside contributor finds a documented path to contribute to code they don't own, and branch/commit/merge conventions are enforced automatically.
  - **success:** FR-33–38 hold: a Package with no Trusted Committer fails the gate; a scaffolded Package or Data Product passes the Quality Gate immediately with no manual fixes (FR-37); cross-team contribution rate and an internal-fork counter-signal are both measured (FR-38).
- **CAP-23 — every built artifact carries a versioned SBOM and a build-provenance attestation** ← spec-pyforge-atlas CAP-23 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Unity Data Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** Every built artifact carries a versioned SBOM with a populated dependency graph (runtime-scoped and full variants) and a build-provenance attestation, continuously gated against exploitation-aware vulnerability data through one schema-validated Compliance Report, with baselining/grandfathering and opt-in remediation proposals.
  - **success:** FR-39–47 hold, delivered by **integrating** `pyforge-warden` (already a strict superset of the intake approach) rather than reimplementing it; SBOM generation runs against the built artifact and a test asserts a populated transitive dependency edge (AD-34); an artifact with no provenance attestation cannot be promoted to any Stage whose policy requires approval (AD-35).
- **CAP-24 — Each Domain owns Data Products layered Raw →** ← spec-pyforge-atlas CAP-24 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Unity Data Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** Each Domain owns Data Products layered Raw → Curated → Consumption, with an enforced naming convention, a structured metadata contract, and versioned schema contracts; one reference Domain (`customer`) is implemented end to end as the pattern others follow.
  - **success:** FR-48–54 hold: a schema change that breaks a declared consumer is detected before merge, requiring a version increment and migration note (FR-52, AD-39); the reference Domain exercises all three Layers, publishes a contract, and passes every gate — its structure is exactly what the FR-37 scaffolding templates generate.
- **CAP-25 — every capability available online is available in Air-Gap Mode, or declares why not** ← spec-pyforge-atlas CAP-25 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Unity Data Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** Every capability available with public network access is available in Air-Gap Mode (or declares why not); deployment is declarative and environment-promoted under Stage policy; secrets are never committed and are validated present at service startup; a Stage's Data Classification bounds which datastores and network posture it may be configured against.
  - **success:** FR-55–58 hold: a parity test enumerates capabilities and asserts each works air-gapped, targeting 100% with declared exceptions (SM-6); a secret-shaped string committed to the repository fails an automated check (FR-57).
- **CAP-26 — A developer starts, stops, and inspects the full** ← spec-pyforge-atlas CAP-26 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Unity Data Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** A developer starts, stops, and inspects the full local service stack — aggregate and per-service — with single commands, and the Workspace names a small, stable public task API.
  - **success:** FR-59–60 hold: status reports actual service health, not process existence; removing or renaming a public task is a breaking change requiring a decision record.
- **CAP-27 — A business user uploads an `.xlsx` file via** ← spec-pyforge-atlas CAP-27 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Wasm Analytics Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** A business user uploads an `.xlsx` file via an OIDC-authenticated FastAPI endpoint, and its structure and data quality are checked inside a genuine WASI Preview 2 sandbox before any row reaches ingestion, with row-level failures reported precisely and valid rows queued independently of rejected ones.
  - **success:** FR-1–4 hold: an unauthenticated request receives HTTP 401 before the upload body is read; a structurally-invalid file is rejected in full (zero rows reach Bronze); each rejected row's error names the specific column/rule that failed without blocking rows that passed; no row reaches DuckDB Bronze via `dlt` without having passed validation.
- **CAP-28 — `dbt-duckdb` transforms Bronze into schema-declared Silver and Gold** ← spec-pyforge-atlas CAP-28 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Wasm Analytics Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** `dbt-duckdb` transforms Bronze into schema-declared Silver and Gold models, emits column-level lineage for every model, and a failing `dbt test` blocks promotion of that model's output to the next layer.
  - **success:** FR-5–7 hold: every `dbt run` is traceable to the Bronze table state it consumed; a lineage query for any Gold column returns its full upstream column chain back to Bronze; a `dbt run` with a failing test does not update the corresponding table and the prior good state remains queryable.
- **CAP-29 — one W3C trace ID correlates spans and lineage facets across every pipeline stage** ← spec-pyforge-atlas CAP-29 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Wasm Analytics Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** One W3C trace ID, minted once at the browser/API boundary, correlates OTel spans and OpenLineage facets across every pipeline stage to Marquez via a per-pod Vector sidecar, so a single trace-ID lookup reconstructs the full upload-to-Gold journey with no gaps.
  - **success:** FR-8–11 hold: the trace ID returned to the client at upload time is the same one attached to that upload's eventual Gold-table lineage record; a trace query for any upload returns spans for every stage it passed through with no gap; Marquez returns the full Bronze→Silver→Gold lineage graph; no pipeline container other than the Vector sidecar holds an external telemetry egress path.
- **CAP-30 — An automated, non-hollow gate mechanically proves the WASI** ← spec-pyforge-atlas CAP-30 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Wasm Analytics Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** An automated, non-hollow gate mechanically proves the WASI validation component cannot reach any capability beyond its WIT-declared surface, and a build-time check blocks denylisted imports from ever entering the component's dependency closure.
  - **success:** FR-12–13 hold: the gate fails on any host interaction beyond the component's declared WIT imports; deliberately widening the component's declared capabilities without a corresponding WIT change makes the gate fail, proving it checks something rather than always passing; adding a denylisted import (`numpy`, `pandas`, `pyarrow`, `pydantic`, or any other C-extension-backed or `componentize-py`-unproven package) fails `pixi run build`, not a later runtime error.
- **CAP-31 — One Pixi toolchain builds every artifact the pipeline** ← spec-pyforge-atlas CAP-31 (retired 2026-11-10: never built)
  - **(retired, never built)** Retired 2026-11-10 by the operator's ruling "Retire both" (`docs/dreams/pyforge-unifying-strategy.md` § Realization log, the 2026-11-10 addendum): the Wasm Analytics Stack satellite was never decomposed or built, B does not rebuild it, and the id is never reused. The intent and success below are history and bind nothing.
  - **intent:** One Pixi toolchain builds every artifact the pipeline needs, including the compiled WASI component, and the same security context runs identically under a Podman digital twin and OpenShift Restricted SCC, with DuckDB state persisted via a `ReadWriteOnce` PVC at a consistent mount path.
  - **success:** FR-14–17 hold: a clean checkout plus `pixi install && pixi run build` produces a runnable digital twin with no manual steps outside Pixi; every container starts as non-root UID 1001 with a read-only root filesystem in both the digital twin and OCP; the Helm chart's security context matches Restricted SCC exactly with no `anyuid` or other elevated binding requested; pipeline restarts do not lose previously-ingested Bronze/Silver/Gold data.
- **CAP-32 — An AQL adapter queries an Artifactory instance's own** ← spec-artifactory-download-intelligence CAP-1 (shipped 2026-09-17)
  - **intent:** An AQL adapter queries an Artifactory instance's own telemetry: it resolves virtual-repo topology to the backing repositories and aggregates download counts by package name and version. The client takes an injectable transport (LaSuiteClient shape); with no transport injected it refuses to run rather than reaching for any network default.
  - **success:** Against a mock AQL transport serving canned topology + download responses, the adapter returns backing-repo-resolved, name+version-aggregated download rows; constructing it without a transport fails loudly, and no test path opens a live connection.
- **CAP-33 — Adapter results join into the SAME identity space** ← spec-artifactory-download-intelligence CAP-2 (shipped 2026-09-17)
  - **intent:** Adapter results join into the SAME identity space Phase C/C.5 already maintain — parselmouth's `compressed_mapping.json` plus atlas's source-URL extension — so an Artifactory-observed package resolves to the identical PyPI/conda-forge identity every other atlas signal uses. Enrichment reuses atlas's existing machinery; nothing is re-fetched through a second parallel path.
  - **success:** A mock-served package that exists publicly joins to the same identity row Phase C/C.5 would produce for it (same mapping, same normalization); no new PyPI-metadata or conda-forge-crossref fetch path exists in the diff.
- **CAP-34 — A package pulled from Artifactory with no public** ← spec-artifactory-download-intelligence CAP-3 (shipped 2026-09-17)
  - **intent:** A package pulled from Artifactory with no public PyPI counterpart — absent from Phase D's universe enumeration — is flagged **internal/private**: the one signal a universe-scale public crawl structurally cannot see.
  - **success:** In a mock run containing both a public package and a mock-only package, exactly the mock-only one carries the internal/private flag, and the flag is queryable from the joined output.
- **CAP-35 — The work ships as a new atlas Kedro** ← spec-artifactory-download-intelligence CAP-4 (shipped 2026-09-17)
  - **intent:** The work ships as a new atlas Kedro pipeline, `artifactory_downloads`, following the established phase conventions (per-phase caching, env-var concurrency knobs, structured logging — the rule book is `.claude/skills/conda-forge-expert/reference/atlas-phase-engineering.md`, a conda-forge-expert file on A), and its output composes with atlas's existing surfaces: it writes five Parquet datasets under the data root (`artifactory_downloads_raw`, `artifactory_downloads_joined`, `enterprise_jfrog_names`, `artifactory_consumption_raw`, `enterprise_jfrog_consumption`) and exports one `artifactory_downloads.tsv` partition of `derived_purl_exports` in `export-purls`-shaped form, not a second disconnected report format.
  - **success:** The pipeline registers alongside the existing atlas pipelines and its output is consumable by the existing export surface without a bespoke reader; no parallel report format is introduced.
- **CAP-36 — Kedro self-containment (Phases A–B)** ← spec-atlas-kedro-catalog-expansion CAP-1 (shipped 2026-09-09)
  - **intent:** On the Kedro path a fresh clone runs the documented Kedro bootstrap on `PYFORGE_ATLAS_DATA_ROOT` without `CF_ATLAS_DB` or legacy `.claude/data/`: no Kedro dataset defaults to `cf_atlas.db`. Beyond its data root the package still reads from A: the three catalog seeds under `paths.seed_root` (`lts-registry.yaml`, `cwe_categories_seed.json`, `spdx.schema.json`; default the repo's `.claude/skills/conda-forge-expert/data`, `PYFORGE_ATLAS_SEED_ROOT` overrides); the `recipes/` tree (`paths.local_recipes_dir`, `PYFORGE_ATLAS_LOCAL_RECIPES_DIR` overrides); the `vuln-db` env the vdb refresh runs (`datasets/refresh.py`); `dashboard/scan_submit.py`'s `pixi run -e vuln-db scan-project` and `.claude/scripts/conda-forge-expert/env_inspect.py`; and the legacy `cf_atlas.db` the attended parity run reads (`parity/legacy_surface.py`, CAP-7).
  - **success:** `pixi run -e pyforge-atlas pyforge-atlas-bootstrap` completes green; production dataset code has no default to `cf_atlas.db`; vdb/OSV/mapping stores live under `${paths.data_root}/stores/`; `parity-diff` and `bsl-metric-check` pass.
- **CAP-37 — Public index catalog completeness (Phase C, Tier 0–2)** ← spec-atlas-kedro-catalog-expansion CAP-2 (shipped 2026-09-09)
  - **intent:** Every live source the inventory verification matrix needs is declared in `catalog.yml`, fetched at the dataset layer, and materialized as Parquet the metrics runner reads directly.
  - **success:** `conda-forge-packaging-inventory-operations_metrics.py --live-catalog` produces matching `PyPI_Verified`, `CondaForge_Verified`, Basilisk/AOSS/Anaconda/cross-channel columns from Parquet alone; scale sanity gates fail loudly below order-of-magnitude floors (conda-forge ~30k+).
- **CAP-38 — Identity join in `upstream_discovery` (Phase D)** ← spec-atlas-kedro-catalog-expansion CAP-3 (shipped 2026-09-09)
  - **intent:** PURL Associator ingest, OpenTeams project 1 board ingest, feedstock/staged-PR/local-recipe overlays, and identity export Parquet replace parallel HTTP/GraphQL in `..._openteams_identity.py`.
  - **success:** Export rows match today's `GIST_SCHEMA` identity columns and `lookup_assoc` / `from_inventory` / `from_board_only` parity on a fixed fixture corpus; gist publish reads export + merges ranking from `priority.py` at publish time.
- **CAP-39 — Quartet consumes Atlas exports (thin orchestration)** ← spec-atlas-kedro-catalog-expansion CAP-4 (shipped 2026-09-09)
  - **intent:** Inventory scripts stop owning public-index fetch and identity join; they orchestrate ranking, enterprise JFROG telemetry, dashboard canvases, and optional OpenTeams issue creation.
  - **success:** Metrics and identity scripts have no direct fetch to public verification endpoints when `--live-catalog` is set; Epic 17 constraint (purl-associator stays in quartet) is superseded in inventory spec with a dated memlog cross-reference.
- **CAP-40 — Bootstrap operator Vizro pages (optional follow-on, Story 21.9)** ← spec-atlas-kedro-catalog-expansion CAP-5 (shipped 2026-09-09)
  - **intent:** After bootstrap, operators inspect index health, identity export quality, and live-catalog verification coverage in the existing Vizro dashboard — BSL measures over catalog Parquet only.
  - **success:** Three new pages (`bootstrap-index-health`, `identity-export-snapshot`, `live-catalog-coverage`) render non-empty tables post-bootstrap; `dashboard-dryrun` includes them; no duplicate HTTP fetch in dashboard loaders.
- **CAP-41 — Kedro-Viz publish stays in sync (optional follow-on, Story 21.10)** ← spec-atlas-kedro-catalog-expansion CAP-6 (shipped 2026-09-09; amended 2026-10-14 by CAP-62: the producer hands the export to Pages as a workflow artifact, never as a commit)
  - **intent:** Static Kedro-Viz export republishes when catalog or dataset code changes, not only pipeline Python edits.
  - **success:** `kedro-viz-publish.yml` triggers on `catalog.yml`, `globals.yml`, and `datasets/**`; merged catalog-only PR updates `docs/dashboard/kedro-viz/`.
- **CAP-42 — Vizro parity with identity canvases (Epic 22 follow-on)** ← spec-atlas-kedro-catalog-expansion CAP-7 (shipped 2026-09-09)
  - **intent:** Vizro becomes a **parallel replacement** for the three Cursor Canvas identity views (catalog, ops, workbook) — same ranked data, browser operator surface; canvases stay until parity is proven.
  - **success:** Three Vizro pages (`identity-catalog`, `identity-ops`, `identity-workbook`) match canvas/gist aggregates on a shared fixture; ranked export feeds Vizro (quartet `identity_ranked_export` until Epic 23.5, then `identity_complete_export.parquet` from Atlas); parity gate in `dashboard-dryrun`; canvas deprecation deferred to Story 22.6.
- **CAP-43 — Complete inventory export, zero deferred (Epic 23 closure)** ← spec-atlas-kedro-catalog-expansion CAP-8 (ready 2026-09-09; not met: the one recorded run (Story 24.2), DW-atlas-46-1-8)
  - **intent:** Close the dream with **no data slices left in `scripts/`** — Tier 3 OS indexes, enterprise JFROG telemetry, priority assignment, `Packaging_Candidate_Status`, deliverable A, and gist/dashboard aggregates all materialize as Kedro Parquet under `PYFORGE_ATLAS_DATA_ROOT`; one canonical `identity_complete_export.parquet` supersedes quartet merge passes.
  - **success:** Enterprise builds `enterprise_jfrog_consumption.parquet` per `complete-export-contract.md` (the absorbed Spec's companion, carried into this Spec folder 2026-11-25); bootstrap produces complete export; parity vs frozen inventory corpus; BSL gist markdown matches today's gist files; Epic 22 reads complete export only; `--live-catalog` / `--gist-only` are thin actuators. Not met: the one recorded run of this success is Story 24.2, `blocked` on the credentialed Artifactory path (attended and operator-owned, DW-atlas-46-1-8); it has not happened, so the Epic 23 code landed and the capability stays ready.
- **CAP-44 — The lowest-risk rendering mode ships first: a curated** ← spec-atlas-query-dashboards CAP-1 (retired 2026-09-09: operator decision batch § 2.3 C1; superseded by CAP-50)
  - **(retired 2026-09-09)** Retired by the operator's decision batch § 2.3 C1 and superseded by CAP-50, the Vizro page inventory over BSL, which the query plane (CAP-48) and the composed semantic stores (CAP-49) serve. History: Story 24.1 removed `pyforge/atlas/views/` on 2026-09-10, a baseline-drift recovery re-landed it on 2026-09-18 (PR #1451), and Story 48.3 removes it again. The intent below is history.
  - **intent:** The lowest-risk rendering mode ships first: a curated catalog of views mirroring the existing CLIs (`staleness-report`, `feedstock-health`, `whodepends`, …), each a static query against `cf_atlas.db` rendered as an HTML fragment — no WebSocket, no server session. The query surface is `cf_atlas.db` directly; there is no second data layer.
  - **success:** none (retired). History: Each catalog view emits a self-contained HTML fragment from the live `cf_atlas.db` whose rows agree with its CLI counterpart's output on the same database snapshot; rendering a static view opens zero WebSocket connections.
- **CAP-45 — Genuinely interactive views (filter, drill, re-sort live) layer** ← spec-atlas-query-dashboards CAP-2 (retired 2026-09-09: operator decision batch § 2.3 C1; superseded by CAP-50)
  - **(retired 2026-09-09)** Retired by the operator's decision batch § 2.3 C1 and superseded by CAP-50, the Vizro page inventory over BSL, which the query plane (CAP-48) and the composed semantic stores (CAP-49) serve. History: Story 24.1 removed `pyforge/atlas/views/` on 2026-09-10, a baseline-drift recovery re-landed it on 2026-09-18 (PR #1451), and Story 48.3 removes it again. The intent below is history.
  - **intent:** Genuinely interactive views (filter, drill, re-sort live) layer on Bokeh's WebSocket protocol through whatever ASGI host is chosen at decomposition time — host-agnostic by design ("a Panel/Bokeh dashboard needs an ASGI host, not specifically a CMS"); no dependency on DW-H3/Wagtail being stood up.
  - **success:** none (retired). History: At least one catalog view runs filter/drill/re-sort against `cf_atlas.db` over a live Bokeh WebSocket session on the chosen host; swapping the host touches mounting code only, never a view definition.
- **CAP-46 — Widget TYPES are pluggable behind a small registry** ← spec-atlas-query-dashboards CAP-3 (retired 2026-09-09: operator decision batch § 2.3 C1; superseded by CAP-50)
  - **(retired 2026-09-09)** Retired by the operator's decision batch § 2.3 C1 and superseded by CAP-50, the Vizro page inventory over BSL, which the query plane (CAP-48) and the composed semantic stores (CAP-49) serve. History: Story 24.1 removed `pyforge/atlas/views/` on 2026-09-10, a baseline-drift recovery re-landed it on 2026-09-18 (PR #1451), and Story 48.3 removes it again. The intent below is history.
  - **intent:** Widget TYPES are pluggable behind a small registry, not hard-coded to a Tabulator/chart/pivot set — a view declares its query plus a widget-type name; the registry maps name → renderer for both the static-fragment and WebSocket modes.
  - **success:** none (retired). History: Adding a new widget type is one registry entry plus one renderer, with zero edits to existing view definitions; the seed set is derived from atlas's own query shapes (open question 1), not inherited from the source dream's catalog.
- **CAP-47 — The CDN-URL-rewriting concern for air-gapped deployment is carried** ← spec-atlas-query-dashboards CAP-4 (retired 2026-09-09: operator decision batch § 2.3 C1; superseded by CAP-50)
  - **(retired 2026-09-09)** Retired by the operator's decision batch § 2.3 C1 and superseded by CAP-50, the Vizro page inventory over BSL, which the query plane (CAP-48) and the composed semantic stores (CAP-49) serve. History: Story 24.1 removed `pyforge/atlas/views/` on 2026-09-10, a baseline-drift recovery re-landed it on 2026-09-18 (PR #1451), and Story 48.3 removes it again. The intent below is history.
  - **intent:** The CDN-URL-rewriting concern for air-gapped deployment is carried from day one, for static fragments and WebSocket apps alike: Bokeh/Panel asset URLs resolve to locally-served or mirrored assets, composing with `_http.py`'s runtime-driven enterprise posture (truststore + JFrog/GitHub/.netrc chain, env vars only, never committed config) — the dream flags this as the most directly applicable piece of its source.
  - **success:** none (retired). History: A page rendered under the air-gapped profile contains zero references to external CDN hosts (verifiable by grepping the emitted HTML); the default profile's output is unchanged.
- **CAP-48 — The query plane the views read serves BOTH** ← spec-atlas-query-dashboards CAP-5 (shipped 2026-09-09)
  - **intent:** The query plane the views read serves BOTH faces behind ONE boot script: the in-process library face stays the default for every consumer that can reach the file (AD-16 local-first; DuckDB stays a query face, never a fourth backing store), and the Mosaic `duckdb-server` HTTP/Arrow face is raised by the SAME single, pixi-sourced boot script — only when the platform stack is up. Filesystem-less consumers bind to the HTTP face per CAP-19's success wording ("the plane DSN or HTTP face").
  - **success:** One boot script raises both faces; with the platform stack down it degrades to library-face-only with a structured notice, never a crash; no second boot path exists (grep-verifiable single `duckdb-server` launch site); a parity gate runs an identical query set against both faces and fails on any divergence — parity is part of the face's definition of done.
- **CAP-49 — The composed semantic stores the grounded dashboard pages** ← spec-atlas-query-dashboards CAP-6 (shipped 2026-09-09)
  - **intent:** The composed semantic stores the grounded dashboard pages bind to (DW-D2-2's `semantic_packages` family, plus the `core_feedstock_health` Parquet the 2026-08-26 first visual pass found absent in a fresh checkout) are derived by the NAMED downstream plane pipeline — the opt-in optimization layer: the closed seven pipelines stay sealed and keep producing the canonical datasets untouched; consumers choose per call (canonical datasets direct, or the plane as the fast path); no silent `01_raw` tree.
  - **success:** A single `kedro run --pipeline <named>` materializes the composed stores from the sealed seven's outputs with zero diff inside the seven; `dashboard/data.py`'s "BSL-wired SHELL pages" banner retires; the grounded pages render rows (not honestly-empty shells) in a fresh checkout after that one pipeline run; DW-D2-2 closes citing this capability's story.
- **CAP-50 — The deferred Vizro page inventory completes: the CIS** ← spec-atlas-query-dashboards CAP-7 (shipped 2026-09-09)
  - **intent:** The deferred Vizro page inventory completes: the CIS two-spine specs (`DESIGN.md` + `EXPERIENCE.md`, the DW-D2-1 precondition — still not produced as of 2026-08-27) are produced first, then the remaining 19 of 28 CLI pages port against them, BSL-routed, reading canonical datasets or the plane per CAP-6's per-call choice. The DW-D2-3 residual rides along: the §2.1 semantic-HTML/ARIA browser-agent navigation check and a data-present visual pass through the now-existing serve entrypoint (`scripts/dashboard_serve.py`, evidence-update 2026-08-26).
  - **success:** Both spine files exist under `planning-artifacts/` covering every unshipped page; all 28 pages render with stable ids/titles; the ARIA navigation check and a data-present visual pass via `dashboard-serve` (run in the env `gate-contract.md` records for the task) are recorded; Vizro stays outside the Canopy host and Django imports no Vizro; the page set is NOT expanded past the live-confirmed core before the spine specs land.
- **CAP-51 — the governed from-scratch run** ← spec-conda-forge-packaging-inventory-operations CAP-1 (shipped 2026-09-17)
  - **intent:** On a clean workspace the packaging inventory regenerates from the live indexes and curated feeds atlas materializes as Parquet, with PEP 503 identity, provenance and a timestamped verify per package, and an inspectable ranking (P1-P10, Score 1-100, from `inventory_priority_assignments`); the identity rows publish to the pinned secret gist, edited in place, its id never in git. The code: `derived_artifacts`' `build_inventory_verified_packages` and `build_inventory_aoss_free_queue`, and the actuators `scripts/conda-forge-packaging-inventory-operations_*.py` (`_metrics.py --live-catalog`, `_priority.py`, `_openteams_identity.py`). Restored 2026-11-11 (Story 46.2) from the absorbed Spec's capability entry (line 7 of `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-conda-forge-packaging-inventory-operations/.memlog.md`). History: that entry also read a workbook and wrote dated identity tabs (`identity-YYYY-MM-DD`); Story 23.9 retired both, and `--xlsx` and `--tab-out` exit 2.
  - **success:** `pixi run --frozen -e pyforge-atlas pytest scripts/tests/test_inventory_from_scratch_fixture.py scripts/tests/test_quartet_no_xlsx_surface.py -q` exits 0: the inventory nodes and the metrics actuator reproduce the fixture report byte for byte (its two sha256 snapshots), and no quartet script reads a workbook. Not re-verified: the attended from-scratch run, a clean run over the live sources that reproduces the inventory (the absorbed Spec's memlog, 2026-08-22, Story 16.1 review).
- **CAP-52 — execution-ready handoffs** ← spec-conda-forge-packaging-inventory-operations CAP-2 (shipped 2026-09-17; not met: live-execution verification in the attended run of Story 24.2, DW-atlas-46-1-8)
  - **intent:** Each library in the OpenTeams universe (CDO-ENT-JFROG ∪ CDO-ENT-CONDA) still missing `OpenTeams_Issue_URL` gets one tracking issue on the OpenTeams board (`create_missing_issues` in `scripts/conda-forge-packaging-inventory-operations_openteams_identity.py`: dry-run by default, live only behind `--create-issues`; a `gh` failure for one name never aborts the run); each ranked row carries its Mason handoff as its `Work` bucket (Fix vulnerability, Create recipe, File OpenTeams tracking issue, Already tracked); and the AOSS-Free extra Mason queue, `inventory_aoss_free_queue`, is written as the dated `aoss-free-queue-YYYY-MM-DD.csv` (`_metrics.py`) and never merged into the OpenTeams universe. Restored 2026-11-11 (Story 46.2) from the absorbed Spec's capability entry, the one CAP-51 names. History: that entry wrote the handoff as a dated Mason tab, retired with the workbook by Story 23.9.
  - **success:** `pixi run --frozen -e pyforge-atlas pytest tests/packaging/test_openteams_handoffs.py -q` exits 0 (the handoff tests `pyforge-atlas-test` runs): the dry-run default makes no `gh` call, `--create-issues` creates the issue, adds it to the project and merges its URL, an existing issue is skipped, one name's `gh` failure does not abort the run, the AOSS-Free queue writes the export's rows, and no test starts a real `gh`. Open: live-execution verification in the attended run of Story 24.2 (DW-atlas-46-1-8, the marker's qualifier).
- **CAP-53 — trending ingest** ← spec-upstream-discovery CAP-1 (shipped 2026-09-17)
  - **intent:** The dataflow ingests GitHub-trending Python repos (daily/weekly/monthly) via HTML-scrape-primary + GitHub Search API fallback, and never hard-fails the pipeline on scrape drift.
  - **success:** A run produces a fresh trending snapshot dataset; a scrape-layout-break run leaves the prior snapshot intact and exits non-fatal (WARN), caught by a fixture-pinned parser test.
- **CAP-54 — tier classification** ← spec-upstream-discovery CAP-2 (shipped 2026-09-17)
  - **intent:** A classifier node joins each ingested repo against existing atlas signals (on-conda-forge / feedstock enumeration, PyPI universe, PyPI intelligence: license, `requires_python`, packaging-shape, downloads, readiness) and labels it per the tier taxonomy (see `tier-taxonomy.md`, the absorbed Spec's companion, carried into this Spec folder 2026-11-25) with an explicit reason on every row — never a silent drop.
  - **success:** Every ingested row in a batch carries a tier or an enumerated `skip_reason`; a fixture of hand-labeled repos classifies to the expected tiers, including one already-on-cf skip and one awesome-list skip.
- **CAP-55 — operator surface** ← spec-upstream-discovery CAP-3 (shipped 2026-09-17)
  - **intent:** An operator or agent can query the tiered candidate list read-side, offline-safe, idempotent, filterable per `tier-taxonomy.md`'s parameter table, as both a CLI and an MCP tool mirroring the atlas's existing dataset-passthrough MCP pattern.
  - **success:** The CLI and MCP tool return matching output for the same filters with zero network calls after ingest; JSON output validates against a documented schema.
- **CAP-56 — fixed-source audit track** ← spec-upstream-discovery CAP-4 (shipped 2026-09-17)
  - **intent:** The same discover→triage→tier→wave-package shape generalizes from the moving trending feed to a fixed candidate source (a named org, a curated list), reusing CAP-2's classifier instead of a one-off manual audit. See `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-upstream-discovery/org-audit-precedent.md` for the worked example (June 2026 Microsoft org audit).
  - **success:** A fixed-source batch produces the same tiered/reasoned candidate shape as CAP-1/CAP-2's output, re-verified against live atlas data rather than a precedent's dated package list.
- **CAP-57 — downstream handoff** ← spec-upstream-discovery CAP-5 (shipped 2026-09-17)
  - **intent:** Every surviving candidate (tier 1 or 2) passes a pyforge-doctor-grade health screen (abandonment signal, license clarity) before it is handed to the packaging-factory campaign machinery as a candidate to package — never auto-submitted.
  - **success:** A candidate reaching packaging carries a recorded health-screen verdict; discovery output alone never opens a staged-recipes PR.
- **CAP-58 — a minimal live Wagtail/La Suite instance satisfies `LaSuiteClient`'s** ← spec-wagtail-corporate-brain CAP-1 (shipped 2026-09-17; not met: the attended live session, DW-H3)
  - **intent:** a minimal live Wagtail/La Suite instance satisfies `LaSuiteClient`'s already-defined REST contract — Bearer-token auth plus the four routes the client calls: `POST /api/v1/documents/` (a 2xx body MUST carry `id`; `WikiSyncer._created_id` hard-fails otherwise), `PATCH /api/v1/documents/{id}/`, `GET /api/v1/documents/{id}/`, `GET /api/v1/documents/all/`.
  - **success:** Shipped, against the mock: `pixi run --frozen -e pyforge-atlas pytest src/shared/packages/pyforge-atlas/tests/unit/factory/test_lasuite.py src/shared/packages/pyforge-atlas/tests/unit/factory/test_lasuite_live_rehearsal.py -q` exits 0 (the client, the syncer and the bring-up script). Open, the attended live session (DW-H3): with `LASUITE_BASE_URL` + `LASUITE_API_TOKEN` exported, `resolve_lasuite_config()` returns a config and every route answers per the shapes `MockWagtail` encodes — zero client-side change is needed to talk to the live instance.
- **CAP-59 — a real httpx-backed `Opener` replaces the mock at the module's sole network seam** ← spec-wagtail-corporate-brain CAP-2 (shipped 2026-09-17; not met: the attended live session, DW-H3)
  - **intent:** a real httpx-backed `Opener` replaces the mock at the module's sole network seam — constructed OUTSIDE package code (a bring-up script / the C1 Dagster resource), injected in place of `_unconfigured_opener` exactly as the seam was designed.
  - **success:** Shipped, against the mock: `pixi run --frozen -e pyforge-atlas pytest src/shared/packages/pyforge-atlas/tests/unit/factory/test_lasuite.py src/shared/packages/pyforge-atlas/tests/unit/factory/test_lasuite_live_rehearsal.py -q` exits 0 (the client, the syncer and the bring-up script). Open, the attended live session (DW-H3): `WikiSyncer.sync_all()` runs live through that opener with ZERO edits to `factory/lasuite.py`; the no-inline-IO gate (`tests/unit/catalog/test_no_inline_io.py`) stays green — no HTTP client entered package code (AC-2).
- **CAP-60 — the round-trip + idempotency semantics `test_lasuite.py` already proves** ← spec-wagtail-corporate-brain CAP-3 (shipped 2026-09-17; not met: the attended live session, DW-H3)
  - **intent:** the round-trip + idempotency semantics `test_lasuite.py` already proves against the mock are defined as the live acceptance: first push CREATEs every `outputs/` page; an unchanged re-push makes NO remote call (all-skipped `SyncReport`); a changed page yields exactly ONE update and no duplicate create; a fresh syncer resumes from the persisted `.lasuite_sync.json` mapping without re-creating.
  - **success:** Shipped, against the mock: `pixi run --frozen -e pyforge-atlas pytest src/shared/packages/pyforge-atlas/tests/unit/factory/test_lasuite.py src/shared/packages/pyforge-atlas/tests/unit/factory/test_lasuite_live_rehearsal.py -q` exits 0 (the client, the syncer and the bring-up script). Open, the attended live session (DW-H3): the attended session runs that four-step sequence against the real CMS and each step's report matches the mock-proven expectation; the ledger's DW-H3 entry flips to closed citing this SPEC.
- **CAP-61 — Atlas keeps each scanned repo's dependency history** ← spec-pyforge-atlas CAP-61 (shipped 2026-10-11)
  - **intent:** Atlas holds, for every repo Warden scans, the history of its declared dependencies across commits —
    when each arrived, changed and left, and in which manifest — so Warden's actuator and fleet scan can see when a
    vulnerable dependency arrived and which other repos carry it. A primary-layer Parquet dataset in the `vcs_health`
    pipeline is built per repo from `git pkgs init --no-hooks`, with its database at a throwaway path outside the repo
    and read through DuckDB or git-pkgs' JSON output (never an `sqlite3` import, AD-4), plus an Atlas-native estate
    pixi parser for `pixi.toml` and `pixi.lock`, which git-pkgs does not parse (upstream issue #79). No hook or file is
    ever written into a scanned repo. The repo list is Warden's fleet inventory export (`spec-pyforge-warden:CAP-26`),
    read as a catalog dataset, never an import. A poll-cursor sensor in the `orchestration/event_source.py` pattern —
    no webhook — triggers the refresh when a repo's head moves; the refresh is incremental (AD-5), and an unreachable
    repo keeps its last-good partition marked `stale` (AD-13). Atlas measures and Warden judges: the dataset carries no
    verdict, score or threshold. git-pkgs arrives as a conda package (mason Story 21.1) under a tested version range.
    (Operator ruling 2026-09-28.)
  - **success:** a fixture git repo whose commits add, bump and remove a dependency in `pyproject.toml` and add one in
    `pixi.toml` yields one row per change, with the commit SHA, the epoch-second commit time, the manifest path, the
    ecosystem, the name, the requirement before and after, and a source naming git-pkgs or the estate pixi parser;
    after a build the fixture repo's file listing and `.git/hooks` are unchanged and no `pkgs.sqlite3` remains
    anywhere; no `sqlite3` import exists under `src/pyforge/atlas` (the F1 grep gate); a sensor tick with unchanged
    heads skips and one with a moved head yields one run request and advances the cursor; an unreachable inventory
    repo keeps its last-good partition with a `stale` marker; `kedro-test` and `kedro-catalog-check` green.
- **CAP-62 — the DAG export reaches Pages as a workflow artifact** ← spec-pyforge-atlas CAP-62 (shipped 2026-10-17; amends CAP-41; works with CAP-16; reads `pyforge-steward:CAP-166`; amended 2026-10-17 by Story 32.1: the stub comes from `tools/bootstrap.py`, a failed build fails `viz-build`, and the flag step runs in `-e pyforge-atlas`)
  - **intent:** `.github/workflows/kedro-viz-publish.yml` keeps its path filter (`pipelines/**`, `conf/base/catalog.yml`,
    `conf/base/globals.yml`, `datasets/**`) and `workflow_dispatch`, writes the stub `conf/local/credentials.yml`
    through `tools/bootstrap.py --credentials-only` (every `credentials:` key the catalog names, as `{}`; the
    workflow keeps no key list of its own), runs `viz-publish-stage`, and uploads the staged tree as the workflow artifact `kedro-viz-export` with
    90-day retention instead of calling `steward deploy dashboard`. No step commits or pushes: the re-attach-to-`main`
    and git-identity steps go, and the job's `permissions.contents` drops to `read`. `viz-publish-stage` writes
    `manifest.json` beside `index.html` — `export_commit` (the 40-hex commit the DAG was read from: `GITHUB_SHA` when
    set, else `git rev-parse HEAD`), `export_date` (that commit's committer date, ISO 8601 UTC) and `kedro_viz_version`
    (equal to the `version` field of `build/api/deploy-viz-metadata`); `tools/normalize_viz_build.py` still strips the
    checkout path and the wall-clock timestamp, so two builds of one DAG still agree. `viz-build` fails when `kedro
    viz build` leaves no build (kedro-viz exits 0 on a failed build), so a failed build never reaches staging. The committed
    `docs/dashboard/kedro-viz/` tree leaves git in the same story (`git rm -r --cached`, a `.gitignore` entry for the
    staging path), so no export bytes sit on `main`. The job carries the CI-pause fragment reading
    `vars.PAUSE_KEDRO_VIZ_PUBLISH` in the shape steward Story 99.2 rendered on every other job; the registry row
    `kedro-viz-publish` (steward's, `docs/governance/ci-surfaces.yaml`) names that switch through steward's co-governor
    reconcile, and its move from `paused-manually` to `live` is the operator's, through steward's `ci` duty, once the
    hand-disabled workflow is re-enabled on GitHub. The consumer is steward Story 102.4 on the renamed `pages.yml`
    (steward 102.2): it downloads the newest successful `kedro-viz-export` into `/dashboard/kedro-viz/`, skips the mount
    and hides the tile when none exists, and shows the manifest's `export_commit` and `export_date` on that page, which
    keeps its URL. Flag `pyforge.atlas.viz_export_artifact`, read by a step that runs in `-e pyforge-atlas`; off,
    `viz-publish-stage` stages as today and writes no manifest, and the workflow's upload step is skipped. (Operator ruling 2026-10-13; the placement rule on the herald
    Dream; decisions in `.memlog.md`, 2026-10-14.)
  - **success:** on the story's tree `git ls-files docs/dashboard/kedro-viz | wc -l` prints 0 and `git check-ignore
    docs/dashboard/kedro-viz/index.html` exits 0. `pixi run -e pyforge-atlas viz-publish-stage` with the flag on leaves
    `docs/dashboard/kedro-viz/manifest.json` whose three keys parse: `export_commit` matches `^[0-9a-f]{40}$` and equals
    `git rev-parse HEAD`, `export_date` parses as ISO 8601 UTC, and `kedro_viz_version` equals `deploy-viz-metadata`'s
    `version`; with the flag off no `manifest.json` is written and the staged tree is byte-identical to today's. A
    workflow test reads `kedro-viz-publish.yml` as YAML and asserts one `actions/upload-artifact` step with `name:
    kedro-viz-export`, `retention-days: 90` and the staged path; no step naming `steward deploy dashboard`, `git checkout
    -B main` or `git config user.name`; `permissions.contents` equal to `read`; the path filter and `workflow_dispatch`
    unchanged; the stub-credentials step in its place, writing the stub through `tools/bootstrap.py
    --credentials-only` with no key list of its own, and `tools/bootstrap.py` naming every `credentials:` key the
    catalog files under `conf/base` name; every `pixi run` step that runs an atlas tool naming `-e pyforge-atlas`;
    and the job's `if:` carrying `PAUSE_KEDRO_VIZ_PUBLISH`. `viz-build` exits 1 when `build/api/main`,
    `build/index.html` or `build/api/deploy-viz-metadata` is missing after `kedro viz build`. The registry row
    `kedro-viz-publish` names `switch: PAUSE_KEDRO_VIZ_PUBLISH`. `docs/dashboard/README.md` names the artifact and no
    longer names `steward deploy dashboard`. `kedro-test` and `kedro-catalog-check` green; the flag test runs the key in
    both states with `pyforge.testing_kit.flags.flag_states`.
- **CAP-63 — Vizro boards publish as static exports under `/dashboard/vizro/`** ← spec-pyforge-atlas CAP-63 (shipped 2026-10-24; amended 2026-10-15: runs in `-e pyforge-atlas`, and the vendored `plotly.min.js` is the one exact-file vendored entry, in `docs-site/scripts/pages.mts` since herald Story 43.7; amended 2026-10-19 by operator ruling: the producer builds the public data first, weekly and on push; extends CAP-8, CAP-40, CAP-42, CAP-50 and CAP-62; binds `sld:AD-10` of the steward spine); amended 2026-11-22 (shipped 2026-11-22, Story 49.1: the export's pages wear the site's theme and the index reads as a list of boards; works with `spec-pyforge-herald:CAP-63`)
  - **intent:** a `vizro-static-export` task in `-e pyforge-atlas` (the env that carries vizro and plotly 7.1.0; `pyforge-guild`
    has none; `-e local-recipes` until the 2026-10-15 ruling) builds the same BSL-driven `Dashboard` object `dashboard-dryrun` builds
    (`pyforge.atlas.dashboard.app.build_dashboard`, 34 pages, no server, no `.run()`) and writes one static page per
    board under `docs/dashboard/vizro/<page-id>/index.html` and a board index at `docs/dashboard/vizro/index.html`. Each
    page's declared chart and table are rendered through plotly's `to_html(full_html=False, include_plotlyjs=<relative
    path>)` pointing at ONE vendored `docs/dashboard/vizro/assets/plotly.min.js`, copied from plotly's own
    `package_data/plotly.min.js` in the env, never `'cdn'` (herald AD-21: no third-party origin in the Pages artifact;
    the archived intake workaround's `include_plotlyjs='cdn'` is the thing refused). Controls that submit work (the Run
    buttons of `scan-project` and `env-inspect`, which go through `dashboard.scan_submit`) are not exported: the static
    page shows the latest cached result and says so, and no filter is emulated client-side. `manifest.json` at the
    export root names each board (`id`, `title`, `path`, `data_build_timestamp` — the page's own AD-17 stamp, the one
    `tests/integration/dashboard/test_dashboard_provenance.py` already proves per page) plus `exported_at` and
    `export_commit`. A board that declares an access column is refused before any file is written (`sld:AD-10`, the rule
    `steward deploy static` already applies); no page declares one today, so the refusal is proven on a fixture. The
    producer job (a second job on `kedro-viz-publish.yml`, or its own workflow with its own registry row — the operator's
    call) runs in `-e pyforge-atlas`, is path-filtered on `dashboard/**`, `semantic/**` and `conf/base/catalog.yml`, and
    uploads `docs/dashboard/vizro/` as the workflow artifact `vizro-static-export` (90-day retention); the Pages build
    consumes it as it consumes `kedro-viz-export` (steward 102.4's step; herald CAP-61 (M3) mounts it through
    `publicDir`), and `pages-check` judges every exported page: the one vendored entry under the mount in
    `docs-site/scripts/pages.mts`'s `VENDORED` map (handed to `docs-site/scripts/origin_check.py`; `VENDORED_ROOTS` in
    `docsite/tools/assemble_pages.py` until herald Story 43.7, 2026-10-15) is the exact file
    `dashboard/vizro/assets/plotly.min.js` (herald:AD-21 rule 5, a vendored upstream bundle), never the tree. The live Vizro server and the console stay Lane 1. Flag
    `pyforge.atlas.vizro_static_boards`; off, the task refuses with the flag-off message and writes nothing.
    *(Amended 2026-10-19.)* The producer builds the public atlas data before it exports: the credentials stub, then
    `pyforge atlas run` over the public pipelines with no `PYFORGE_ATLAS_CREDENTIALED` and BigQuery off (AD-11), then
    the export against that data root; it runs weekly on a schedule as well as on its push trigger and
    `workflow_dispatch`. Credentialed and enterprise sources stay empty on Pages; the identity boards show what public
    inputs give them, the purl associator and the tracked inventory *(amended 2026-10-21 by operator ruling)*. Amended 2026-11-22: the export's pages read the site's theme variables with fallbacks of their own, light and dark, so they follow the reader's theme on the site and stay readable opened alone from a file; the index names each board and the day its data was built, marks a board with no data as such and has no path column, with the full stamp kept in `datetime` and on each board's own page; index and board pages fit a 375 px viewport. The site header on these pages is herald's to give at assembly (`spec-pyforge-herald:CAP-63`), never the export's copy of the menu, and Kedro-Viz is not restyled.
  - **success:** `pixi run -e pyforge-atlas vizro-static-export` with the flag on and the fixture data root exits 0 and
    writes `docs/dashboard/vizro/index.html`, one `<page-id>/index.html` per exported page, exactly one
    `assets/plotly.min.js`, and `manifest.json` whose `boards[]` holds one entry per exported page with the four keys and
    whose `exported_at` and `export_commit` parse. `grep -rl cdn.plot.ly docs/dashboard/vizro` prints nothing and every
    `<script src=` in the export resolves to the vendored file. With the export under `docs/dashboard/vizro/`, `pixi run
    -e site pages-check` exits 0 and reports no cross-origin finding under `dashboard/vizro/`, with
    `dashboard/vizro/assets/plotly.min.js` the one vendored entry under the mount. A fixture board with an access column makes the task exit 1 naming the board and write nothing; with the
    flag off the task refuses and writes nothing. A workflow test asserts one `actions/upload-artifact` step with `name:
    vizro-static-export` and `retention-days: 90` and no commit or push step. `dashboard-dryrun`, `kedro-test` and
    `kedro-catalog-check` green; the flag test runs the key in both states with `flag_states`. Amended 2026-11-22: `test_dashboard_static_export.py` fails by name when an exported page sets a colour outside its fallback block, the index prints an ISO stamp as text or lists a path column, or a board with no data renders the same as a stamped one.

- **CAP-64 — a plain run fills every dataset a public source serves** ← spec-pyforge-atlas CAP-64 (shipped 2026-11-01; supersedes DW-B5-2's Dagster-resource injection for public sources; amended 2026-11-01 by the EGM fleet audit and Stories 34.14 and 34.15: a plain run is `__default__`, the pass set and its floors are per row in `live-sources.md`, and the network-blocked run is over a filled root)
  - **intent:** on a fresh data root, `pyforge-atlas-bootstrap` then a plain `pyforge atlas run` fills, live and
    in-package, every dataset whose source is public and unauthenticated: dependencies, feedstock health and
    maintainers from the conda-forge bot's split graph repos (`conda-forge-bot-data-node_attrs`, `-pr_info`,
    `-version_pr_info`, sharded paths); every download table from Anaconda's monthly S3 parquet; the Phase C mapping
    from the bot's `mappings/pypi/name_mapping.yaml`; endoflife.date and the SPDX license list as parsed records; the
    vdb, OSV, five OS-distro, trending, about-maintainers, purl-associator, Anaconda-distribution and AOSS stores
    through refreshers the datasets own; migration status through a driver node; Phase P from the public ClickHouse
    mirror. A plain run is `pyforge atlas run` with no `--pipelines`: it runs `__default__`, every registered pipeline
    except `catalog_index` (run after a build), `query_plane_cache` (until CAP-68's producer lands) and the
    entry-scoped `universal_sbom`, the last two still reachable by name (Story 34.14). Fetches compose
    `kedro_datasets.api.APIDataset` or run a subprocess through `pyforge.core.process`; the no-inline-IO denylist does
    not change. An unreachable endpoint keeps last-good and marks stale (AD-13); the three core sources the
    enumeration reads (the feedstock-outputs archive, conda-forge's `current_repodata.json` per subdir and the PyPI
    simple index) keep `raw/<entry>/last_good.parquet` as the vulnerability feeds do (Stories 34.15 and 34.12).
    The refreshers wired from Story 34.4 on fetch only with `pyforge.atlas.live_public_sources` on, read at the fetch
    by its one reader, `datasets/public_sources.py`: the S3 and ClickHouse downloads, migration status, and the vdb,
    OSV, five OS-distro, trending, about-maintainers, purl-associator, Anaconda-distribution and AOSS stores; with it
    on, the PyPI JSON fan-out takes legacy Phase H's eligible set instead of its bounded rotation (Story 34.10). Its
    states: the tree default is off, the dev and staging overlays set it on (an unset `PYFORGE_ENVIRONMENT` resolves
    to dev, so a plain local run is live), production reads it off, and a missing or unreadable flag tree reads off.
    The fetches wired before it (endoflife.date, SPDX, the bot's name mapping and split graph), the three core
    sources and the CISA KEV, EPSS and CWE feeds do not read it.
    BigQuery stays off. Each source, its datasets, its legacy phase, its parity measure, its floor, its credential and
    the CAP that owns it: `live-sources.md`. CAP-64 owns the rows its CAP column assigns to CAP-64; the GitHub,
    GitLab, Codeberg and registry rows are CAP-65's, the Basilisk rows CAP-66's, the identity row CAP-67's and the
    estate row CAP-68's. Each row's floor is the story-close measurement against the legacy figure of the same day
    (operator ruling 2026-11-01).
  - **success:** `pixi run --frozen -e pyforge-atlas pytest
    src/shared/packages/pyforge-atlas/tests/integration/test_plain_run_fresh_root.py -q` exits 0: `__default__` runs
    to the end over an empty data root with the public fetches served from recorded responses (fixture-scale, so
    runtime params lower the `verification_sets` floors), and a second run over the root the first filled, with every
    fetch refused, exits 0 and every public store keeps its last-good file under a `stale` marker. The file exits 1
    when `query_plane_cache` is put back into `__default__` (Story 34.14 AC6) or the last-good degrade is taken out
    (Story 34.15 AC8). Live and attended (network on, no credentials, AD-11): the bootstrap plus `pyforge atlas run`
    exits 0 and every row `live-sources.md` assigns to CAP-64 meets its floor against the legacy `cf_atlas.db` measure
    of the same day. That measure can be taken only on A, where the legacy `cf_atlas.db` lives: the figures each
    story recorded at its close are in `live-sources.md`, and a root with no legacy database is held to those
    recorded figures and re-measures nothing (operator ruling 4 of the 2026-11-10 second addendum).
    `pixi run --frozen -e pyforge-atlas kedro-test` and `kedro-catalog-check` exit 0 with the
    no-inline-IO scan green, under the suite's socket guard (`tests/conftest.py` refuses every non-loopback connect).
- **CAP-65 — VCS and registry fetches cover the full universe, credentialed on opt-in** ← spec-pyforge-atlas CAP-65 (shipped 2026-11-01; supersedes Story 27.2's identity-derived batches; amended 2026-11-01 by the EGM fleet audit and Story 35.5: five registries are batched, a plain run fills GitLab, Codeberg and the registries, and the switch holds whichever state `pyforge.atlas.live_vcs_universe` reads)
  - **intent:** the GitHub, GitLab, Codeberg and registry fetches draw their population from the actionable
    conda-forge universe (package enumeration joined with the repo, dev and homepage URLs and the registry names
    node_attrs carries), as legacy Phases K, L and N select it, not from the OpenTeams identity subset, with
    `pyforge.atlas.live_vcs_universe` on (the dev overlay; staging and production read it off and keep the
    identity-scoped batches). Five registries are batched, as legacy Phase L batches them: npm, Maven, crates,
    RubyGems and NuGet (NuGet returns 0, as in legacy); CRAN, CPAN and LuaRocks are wired but unbatched, because
    legacy writes no name for them (Story 35.4). Upstream versions come from releases and tags (Phase K), feedstock
    health from the feedstock repos (Phases E.5 and N), each batched. The registries and Codeberg are public and
    GitLab runs unauthenticated, sending `PRIVATE-TOKEN` only under the opt-in, so a plain run fills them; GitHub
    authenticates with a bearer header built from `github_token`, sent to the GitHub host only (AD-2). A request that
    carries a credential runs only when the operator sets `PYFORGE_ATLAS_CREDENTIALED=1` for the run, whichever state
    `pyforge.atlas.live_vcs_universe` reads (Story 35.5); unset, its store keeps last-good and marks stale.
    These fetches do not read `pyforge.atlas.live_public_sources`, the switch CAP-64's later refreshers wait on:
    they fetch when a store's cadence is due or a refresh is forced, `pyforge.atlas.live_vcs_universe` picks the
    population, and `PYFORGE_ATLAS_CREDENTIALED=1` gates every credential.
  - **success:** with the opt-in and a token (attended; operator ruling 2026-10-18), `pyforge atlas run --pipelines
    vcs_health` exits 0 and fills `vcs_upstream_versions`, `vcs_registry_versions`, `vcs_live_health` and
    `vcs_archived_feedstocks`, each meeting the floor its `live-sources.md` row records against legacy K, L, N and E.5
    measured the same day, a measure taken only on A against the legacy `cf_atlas.db` (a root with no legacy
    database is held to the story-close figures `live-sources.md` records and re-measures nothing, operator ruling 4
    of the 2026-11-10 second addendum); a plain run with no opt-in fills `vcs_registry_versions` and the GitLab and Codeberg
    upstream versions, and the credentialed GitHub stores mark stale. `pixi run --frozen -e pyforge-atlas pytest
    src/shared/packages/pyforge-atlas/tests/unit/datasets/test_credentialed_switch.py
    src/shared/packages/pyforge-atlas/tests/unit/pipelines/vcs_health/test_universe_batches.py -q` exits 0: without
    the opt-in a transport fixture proves no request carries a credential with `pyforge.atlas.live_vcs_universe` on or
    off, and the file exits 1 when the switch check is taken out (Story 35.5 AC4); a population test proves the
    batches come from the universe, not from `identity_packages_primary`.
- **CAP-66 — the Basilisk population runs** ← spec-pyforge-atlas CAP-66 (shipped 2026-10-19; amended 2026-10-18 by operator ruling: the advisory endpoints need a bearer token; amended 2026-11-01 by the EGM fleet audit: the population is ≈ the distinct conda names, as the companion reads, and the intent names no code method; operator act open, DW-atlas-36-1-1)
  - **intent:** the public package listing (`/v1/packages`: each package's highest CVSS and coverage) refreshes
    unattended into `discovery_basilisk_packages_raw`. Driver nodes query the advisories for the conda PURL population
    of `core_packages_enumerated` (one PURL per distinct non-null `conda_name`) and fetch the details of the matched
    advisories, with a bearer header built from the token in `PYFORGE_ATLAS_BASILISK_TOKEN` (read at the fetch: a
    catalog `credentials:` key would fail every run whose `credentials.yml` lacks it), sent to the Basilisk host only
    and only under `PYFORGE_ATLAS_CREDENTIALED=1`; unset, those stores keep last-good under `stale`. The undocumented
    Basilisk API degrades per AD-13.
  - **success:** a plain run with network fills `discovery_basilisk_packages_raw`. `pixi run --frozen -e pyforge-atlas
    pytest src/shared/packages/pyforge-atlas/tests/unit/datasets/test_basilisk_population.py -q` exits 0: against a
    recorded Basilisk fixture the drivers fill `vulnerability_basilisk_advisories`, `vulnerability_basilisk_details`
    and `vulnerability_basilisk_rollup`; without the opt-in or the token a transport fixture proves no request carries
    a credential; an unreachable or refusing endpoint keeps last-good under `stale`. Live and attended (AD-11; Story
    36.1's operator-attended clause; no token exists today, `DW-atlas-36-1-1`): with the opt-in and a token, a run's
    population ≈ the distinct non-null `conda_name` count of `core_packages_enumerated`.
- **CAP-67 — the OpenTeams identity sources fill on opt-in** ← spec-pyforge-atlas CAP-67 (shipped 2026-10-21; amended 2026-11-01 by the EGM fleet audit: the `identity_source` values and the rows a public run gives are named)
  - **intent:** the OpenTeams project board (GraphQL) and the staged-recipes PR list (REST) fetch with `github_token`
    under `PYFORGE_ATLAS_CREDENTIALED=1`, beside the public purl-associator and about-maintainers lists (CAP-64), so
    `identity_packages_primary`, the identity exports and the inventory priorities fill. Each
    `identity_packages_primary` row names its `identity_source`: `openteams-board` (the credentialed board),
    `purl-associator` and `inventory` (public), or `none`, which marks an unmapped row and counts toward no source
    (`live-sources.md`).
  - **success:** `pixi run --frozen -e pyforge-atlas pytest
    src/shared/packages/pyforge-atlas/tests/unit/datasets/test_identity_live_sources.py -q` exits 0: the board and PR
    fetches carry the bearer only under the opt-in, and without it the board and PR stores mark stale and no request
    carries a credential. Live and attended (operator ruling 2026-10-18; Story 36.2): with the opt-in and a token,
    `identity_packages_primary` holds rows from each of `openteams-board`, `purl-associator` and `inventory`, and
    `identity_complete_export` and `inventory_priority_assignments` hold rows. A public run, with no opt-in, gives the
    identity datasets and exports the `purl-associator` and `inventory` rows only (operator ruling 2026-10-21).
    The attended success is recorded at Story 36.2's close (its Verification, 'Live, recorded 2026-10-18'):
    `identity_packages_primary` 9,075 rows (8,204 `openteams-board`, 868 `purl-associator`, 3 `inventory`), and
    `identity_complete_export` and `inventory_priority_assignments` 9,075 rows each.
- **CAP-68 — the query-plane estate source has a producer** ← spec-pyforge-atlas CAP-68 (ready 2026-10-18; reads spec-pyforge-unifying-strategy:CAP-19, the `query_plane_estate` cache; deferred 2026-10-18 by operator ruling and kept deferred 2026-11-01: Story 36.3 waits on a steward export through `pyforge.core.station_port` that no steward story owns yet, `DW-steward-egm-2026-11-1`)
  - **intent:** a named atlas node writes `query_plane_estate_source` (declared by steward Story 34.2, read by
    `query_plane_cache`'s `extract_estate_to_cache`, canopy FR-47 Mode B), so the estate cache builds from data rather
    than a test fixture. The producer node, the platform tables it reads and its columns are decided with the steward
    export that carries those tables through `pyforge.core.station_port`; atlas never reads platform OLTP directly.
    Until the producer lands, `query_plane_cache` stays out of a plain run (CAP-64, Story 34.14).
  - **success:** `pyforge atlas run --pipelines query_plane_cache` on a fresh data root exits 0 and writes a non-empty
    `query_plane_estate` built from the steward export's rows, never from a test fixture, an empty frame or the
    `sku`/`units` model in `semantic/models.py`, and the estate semantic model answers its declared measures over it.
    Today that run exits 1 at `query_plane_estate_source`, which no node writes.
- **CAP-69 — the Vizro boards read the datasets the pipelines write** ← spec-pyforge-atlas CAP-69 (shipped 2026-10-24; operator ruling 2026-10-19; extends CAP-8 and CAP-63; amended 2026-11-01 by the EGM fleet audit: the boards are listed by page id, the six new-node boards are realized, and the data-root precedence is stated)
  - **intent:** `dashboard.data.default_data_root` resolves the data root Kedro writes: `PYFORGE_ATLAS_DATA_ROOT` when
    set (a relative value anchored at the member), else the member's `data/`, where the member is the Kedro project
    root, the directory that holds `conf/base/catalog.yml` (an installed layout with none resolves against the
    working directory). Four resolvers read that variable and differ only in how they read a blank value: Kedro's
    `globals.yml` `paths.data_root` through `settings._env_or`, and `tools/bootstrap.py`, read an empty value as
    unset and pass whitespace through; `admission` (whose lock store sits beside the data root) and
    `dashboard/data.py` read an empty or whitespace-only value as unset, deliberately stricter. The query plane is
    not one of them: its default is `<member>/data/plane/atlas.duckdb`, moved only by `--path`, never by the
    variable (Story 48.2). Each board whose content a pipeline produces reads that dataset:
    the four seed-gap boards from `seed_gaps`' derived reports, version-downloads from
    `core_version_download_history`, distribution-breakdown from the three `core_downloads_*_breakdown` tables,
    behind-upstream from `vcs_upstream_versions` against the enumerated latest version, whodepends from
    `core_dependencies`, live-catalog-coverage from the inventory flags of `identity_complete_export` (through
    `derived_live_catalog_coverage`), universe-sbom from `derived_universe_sbom`, which `derived_artifacts`'
    `build_universe_sbom` writes (through `derived_universe_sbom_summary`). A board's dimension names stay; only its
    path and its expressions move. The six boards no pipeline fed (cve-watcher history, release cadence,
    find-alternative, export-purls, mapping-gap, bootstrap-index-health) are realized by Stories 37.5-37.10
    (2026-10-23); the six on-demand boards stay honest-empty until their tool runs. The projected boards read their
    datasets with `pyforge.atlas.board_projections` on: the dev overlay sets it, an unset `PYFORGE_ENVIRONMENT`
    resolves to dev, and staging and production read it off.
  - **success:** the boards, by page id: the 12 wired (adoption-stage, detail-cf-atlas, estate-cache, factory-status,
    feedstock-health, identity-catalog, identity-export-snapshot, identity-ops, identity-workbook, my-feedstocks,
    query-atlas, staleness-report), the 10 rewired (lts-registry-gap, cwe-seed-gap, spdx-schema-gap, license-map-gap,
    version-downloads, distribution-breakdown, behind-upstream, whodepends, live-catalog-coverage, universe-sbom) and
    the 6 of Stories 37.5-37.10 (cve-watcher, release-cadence, find-alternative, export-purls, mapping-gap,
    bootstrap-index-health). `pixi run --frozen -e pyforge-atlas pytest
    src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_data.py
    src/shared/packages/pyforge-atlas/tests/unit/test_board_wiring.py
    src/shared/packages/pyforge-atlas/tests/unit/test_board_projections.py -q` exits 0: `default_data_root` resolves
    the member's `data/` with no override, wherever the process runs, and the override when one is set; each rewired
    and new-node board's loader reads a fixture shaped like its produced dataset; the file set exits 1 when the data
    root walks up to the repo root again or a board reads its old path. With `pyforge.atlas.board_projections` on, on
    a data root a public `pyforge atlas run` wrote, `dashboard-dryrun` (run in the env `gate-contract.md` records
    for the task) exits 0 and every
    listed board renders a non-empty table there and in the static export, except estate-cache, empty until CAP-68,
    and the cve-watcher on a root where no earlier run left a rollup (Story 37.5); the identity boards carry their
    public-derived rows (operator ruling 2026-10-21); the six on-demand boards (scan-project, env-inspect,
    inventory-match, add-handoff, library-futures, recommend-2027) stay honest-empty. The provenance test and
    `kedro-catalog-check` exit 0.
- **CAP-70 — kedro-skills guidance is adopted only after an audit against the architecture invariants** ← spec-kedro-org-tooling-adoption Capability 1 (shipped 2026-08-09; restored 2026-10-25: the 2026-09-17 fold minted no CAP from that Spec's plain-list capabilities)
  - **intent:** `kedro-skills`, pinned at the version evaluated, runs against the real `pyforge-atlas` project, and every
    piece of generated guidance is audited against Atlas's AD-invariants (AD-1's no-inline-IO scan, the injected-fetcher
    seams, the `kedro-catalog-check` invariant, the credential-scoping allowlist) before any of it lands in
    `.claude/skills/`.
  - **success:** the written audit exists (`archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-kedro-org-tooling-adoption/kedro-skills-audit-report.md`); passing
    content is committed reproducibly and version-pinned, contradicting content is excluded with the contradiction
    recorded, a version bump re-triggers the audit, and a "not yet" verdict is a valid final outcome. Realized by atlas
    Story 11.1.
- **CAP-71 — the vscode-kedro adopt-or-defer decision is recorded** ← spec-kedro-org-tooling-adoption Capability 3 (shipped 2026-08-09; restored 2026-10-25: the 2026-09-17 fold minted no CAP from that Spec's plain-list capabilities)
  - **intent:** an explicit adopt-or-defer decision on `vscode-kedro`, with its reason, is committed where the next
    reader finds it.
  - **success:** the decision record exists (`archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-kedro-org-tooling-adoption/vscode-kedro-decision.md`), with an
    optional one-line `.vscode/extensions.json` recommendation if deferred; either outcome closes the capability, and
    silence does not. Realized by atlas Story 11.3.
- **CAP-72 — every atlas component provisions from conda-forge through pixi on the 3.14 floor, air-gapped** ← Constraint "Conda-forge-only, pixi-managed, py3.14-floored provisioning" (shipped 2026-07-17; Epic 2 / Stories 2.1 and 2.2, the spec's Stories A1 and A2, delivered it; minted 2026-10-26 on the operator ruling that a requirement cites capabilities only, reversing the 2026-10-25 "cite the constraint" ruling for FR-15; the Constraint stays, as its provenance; success made checkable 2026-11-05 on the EGM audit, ATL-M-F2)
  - **intent:** an operator or agent provisions the whole atlas stack — every component — from conda-forge through
    `pixi.toml`, scaffolded by `nebi`, with no standalone binary or JVM, on the Python 3.14 floor, and the same
    provisioning works air-gapped through both routing layers: `.pixi/config.toml [pypi-config]` at install, and at
    run time the catalog-level `${env_or:<HOST>_BASE_URL,<default>}` globals in `conf/base/globals.yml`, the successor to
    the legacy `_http.py` convention; the scaffolded project ships its own lean pixi env and the `kedro-test` verify task.
  - **success:** `pixi install --frozen -e pyforge-atlas` exits 0 on Python 3.14 at the locked pins;
    `pixi run -e pyforge-guild llms-full-check` exits 0, with the library catalog (`docs/reference/library-llms-full.md`)
    updated in the same PR as any dependency change; `pixi run --frozen -e pyforge-atlas kedro-test` exits 0 in a worktree
    from that env alone, without the fat `local-recipes` env; `pixi run --frozen -e pyforge-atlas kedro-catalog-check`
    exits 0, and with it `tests/unit/catalog/test_override_points.py::test_catalog_never_hardcodes_a_host` and
    `tests/unit/catalog/test_no_inline_io.py::test_no_inline_io_in_package_code` prove that every URL in `catalog.yml`
    routes through a global and that package code opens no HTTP client inline. That is all the air-gap claim proves:
    `.pixi/config.toml` is an operator file outside the repo, the channel fallback in `datasets/core_sources.py` reads
    `<CHANNEL>_BASE_URL` directly and hard-codes its public defaults, and no network-denied run is part of this success.
    Nor does the lock hold conda-forge alone: in the `pyforge-atlas` env, opengrep resolves from the `SelfExplainML`
    channel; and the WASM read surface's build (`wasm/build.py`) expects Node 22 at
    `/opt/node22/bin` and reaches the npm registry and the DuckDB extension host at build time, with
    `package-lock.json` not tracked.
    Delivered by Stories 2.1 and 2.2 (the spec's Stories A1 and A2, Epic 2, done); FR-15 derives from it.
- **CAP-73 — the public contract is written beside the Spec and held to the code** ← the station Dream `docs/dreams/pyforge-atlas.md`, Realization log entry 2026-11-10, cutover readiness (shipped 2026-11-11; minted from the cutover readiness audit's finding MUST 7 and decision D1; Story 47.1 realizes it and Story 47.2 its catalog and gate half; FR-78 derives from it)
  - **intent:** a reader who has only the Spec folder can name everything atlas exposes. `contract.md` lists every
    CLI verb path and option, every MCP tool, every feature-flag key the package reads with its default per
    environment, every environment variable it reads with its default, and every exit code it defines;
    `catalog-contract.md` lists every catalog dataset and `gate-contract.md` every gate task. `contract.md` also lists
    what the package reads outside itself: the conda-forge-expert seeds and scripts, the legacy `cf_atlas.db`, the
    `vuln-db` env, the `recipes/` tree and the planning tree.
  - **success:**
    `pixi run --frozen -e pyforge-atlas pytest src/shared/packages/pyforge-atlas/tests/meta/test_public_contract.py src/shared/packages/pyforge-atlas/tests/meta/test_catalog_contract.py -q`
    exits 0, and exits 1 when the code has a verb, an option, a tool, a flag key, an environment variable, an exit
    code, a catalog dataset or a gate task that the three files lack: each family has a case that adds one synthetic
    name to the derived set and expects the comparison to fail.

## Constraints

- **Atlas measures; Warden judges.** An upstream-maintenance signal
  (OpenSSF-Scorecard class) is a **Warden axis**, never an Atlas gate — Atlas may
  join and expose it as a feed, but the verdict is not Atlas's to render.
  `pyforge-warden` already names six axes (hygiene · security · license ·
  currency · provenance · **maintenance**), gating the first four in v1. This is
  the Charter's *the hand that builds is never the gate that judges* applied to
  signals: it rules out scoring or thresholding any maintenance metric here.
  *(Resolved 2026-07-25 from the Warden contract; no operator decision required.)*

- **The DAG is the single source of truth; every orchestration and surface plugin is
  replaceable glue.** Pipeline structure, node logic, and dataset declarations live only in the
  Kedro project. The Dagster binding, the MCP plugin, and the semantic-layer binding are thin
  adapters a single story could swap without touching nodes or catalog — the named exit ramps
  are recorded. No node, dataset, hook, or MCP module may import the orchestrator's or the
  plugin's APIs, enforced by an import-direction meta-test shipped with the catalog gate. This
  is why a single-maintainer plugin is an acceptable dependency and not an existential one.
- **One execution plane.** Budgets (per-node timeout and retry), validation hooks, lineage and
  trace instrumentation, and profile definitions are declared in run configuration, so every
  entry point — scheduled job, sensor, MCP trigger, CLI — executes the identical named pipeline
  with identical machinery; an MCP trigger names a profile explicitly or inherits `maintainer`.
  **Run admission IS implemented** *(shipped 2026-07-29, Story 10.6, closing `DW-AD23-1` /
  `AUD-ATLAS-046`; it was correctly recorded as unimplemented between 2026-07-27 and then)*. A
  dataset has one writing run at a time: `pyforge.atlas.admission.RunAdmissionHooks`, registered
  in `settings.HOOKS`, takes one OS file lock per output dataset in `before_pipeline_run` and
  releases in both `after_pipeline_run` and `on_pipeline_error`. Two concurrent triggers of the
  same dataset set — an MCP trigger racing a CLI run, or two MCP triggers — are rejected fast
  with a typed error naming the holder, or retried to a finite deadline if the run explicitly asked for a bounded wait (a poll on the lock — no queue, no ordering or fairness guarantee)
  (`--params admission_wait_seconds=<n>`); they are never interleaved. Granularity is the
  pipeline's declared output set — concretely `pipeline.all_outputs()`, a deliberate superset that
  includes in-run intermediates because over-locking fails safe — so genuinely disjoint pipelines
  still run concurrently. The
  `in_process` executor in `conf/base/dagster.yml` remains what serializes ops *within* a single
  run — a different property, and on the Dagster plane a load-bearing one (`DW-AD23-2`). Four
  boundaries stand: file locks are single-machine (NFS `flock` is unreliable); release on the
  Dagster plane is process-local, and a *failed* Dagster run releases nothing in-process at all
  (its `on_pipeline_error` fires in the daemon, not the run worker); because kedro calls
  `before_pipeline_run` outside its `try` with admission dispatched first, a later before-hook
  that raises leaves the locks held until the process exits — as does a non-`Exception` exit
  from the runner, which kedro's `except Exception` does not catch and which therefore reaches
  neither `on_pipeline_error` nor `after_pipeline_run` — an availability wedge for the
  long-lived MCP server, not a correctness hole; and unlinking a lock file out from under its
  holder does not free that holder's flock, so the next acquirer takes a fresh inode at the
  same path — two writers, silently. That last one is a property of `flock`, not a
  configuration choice, and `DW-AD23-3` removed the routine way to trigger it: the store is
  the data tree's SIBLING (`<data_root>.locks`), not its child, so `rm -rf data/` cannot reach
  it, and a `PYFORGE_ATLAS_LOCK_ROOT` that would put it back inside is refused.
  Admission's first-dispatch position is enforced
  by `@hook_impl(tryfirst=True)`, not by its place in the `settings.HOOKS` tuple, which
  entry-point plugins would otherwise outrank.
- **No data-access logic in a node body, ever.** Sources, outputs, credentials, endpoints, and
  physical layout are catalog concerns; nodes are pure functions taking and returning
  dataframes. Credentials attach to a dataset's destination host only. Nodes carry no retries,
  no backoff, and no checkpointing — those are dataset and orchestrator concerns.
- **Offline degradation is skip-and-mark-stale, never raise.** When its endpoint is
  unreachable, an external-source node skips gracefully, **keeps the last-good dataset intact**
  (it never writes an empty dataset over it), and stamps a machine-readable staleness marker in
  dataset metadata. Consumers surface the marker and apply the freshness contract: data stale
  beyond its bound degrades the affected read or policy axis to `indeterminate`, never a silent
  pass. The consumer profile is fully offline by design. New external sources bind the standard
  rate-limit discipline: concurrency cap, `Retry-After` plus jittered backoff, remaining quota
  surfaced to the schedule.
- **New-signal datasets are additive riders and are excluded from the parity gate.** Parity
  compares legacy-surface outputs only; the conda-native vulnerability, velocity, and
  migration-readiness datasets are never parity-gated, and a parity delay does not block them.
  Their correctness is held instead by fixture-enforced binding guards — one per measured
  failure mode. The three riders and their pinned failure modes: `signals.md`.
- **Velocity qualifies on a 90-day window and computes against first availability.** A
  version-unchanged package whose upstream release is older than 90 days is excluded
  (`release_lag_qualifies = false`) — the guard against the false "half the channel is behind"
  reading. Lag is computed against the **minimum per-build repodata timestamp** for the matched
  version, never the latest upload, so a rebuild of the same version inside the window cannot
  shift the measurement. Both failure modes are fixture-pinned.
- **`version_status.v2.json` is deliberately excluded** from the migration-readiness ingest.
  Readiness is driven by the upstream `status/` category lists plus per-migration detail, so a
  new upstream migration requires zero code change; the aggregate file is not a source, and
  `not-in-tracker` membership is always labeled **inferred**, never reported as confirmed
  tracker status.
- **Seven closed domain pipelines; the producer owns the dataset.** The pipeline set is fixed.
  Each dataset has exactly one producing pipeline; a new signal joins its assigned pipeline,
  never a new ad-hoc one. Two pipelines writing one dataset is the failure this rules out.
  Allocation, every declared TTL, and the two freshness clocks: `catalog-contract.md`.
  *(Amended 2026-11-11, Story 46.2: 'fixed' binds the migration surface, as spine AD-3 reads it. The closed set is
  the seven sealed domain pipelines; five governed additions (`upstream_discovery`, `artifactory_downloads`,
  `semantic_packages`, `query_plane_cache`, `catalog_index`) are registered beside them, each entered through its
  own chain, and each dataset still has one producing pipeline (CAP-1).)*
- **One store, one engine.** Partitioned Parquet is canonical and DuckDB is the only compute,
  graph, and vector engine — no separate graph, vector, or dataframe engine is reintroduced,
  and no dual store survives. Performance claims stay honestly scoped: incremental
  re-materialization is the headline; cold-start is benchmarked, never promised.
- **The legacy behavioral contracts bind the ports.** The shipped, fixture-guarded behaviors
  port intact with their fixtures green — the two-layer query-cost gate, the single-worker
  token bucket, provenance discipline on download sources, the serial gate, dedicated-feedstock
  attribution, no-clobber writeback, the KEV overlay and score-type unwrap, the `cfe:*`
  namespace and channel qualifier (never stripped), percentile normalization, view-validity
  discipline, and the single-write-path property. A story instruction never overrides these.
  The per-phase port map and the four contracts most often misread: `signals.md`.
- **The semantic layer is the single translation interface.** Metrics and dimensions are
  declared once; read surfaces consume them and never write raw SQL against the store. Catalog
  dataset passthrough for agent reads is not a metric surface and computes nothing. MCP tool
  bodies carry no metric or business logic — metric semantics live in exactly one place per era,
  with the parity gate anchoring the handover.
- **Validation is validator-agnostic and version-capped by policy.** Inline dataframe contracts
  are the primary layer; the boundary validator participates only behind the same hook and only
  at its pinned version — the cap is a policy statement, not merely a pin, and no story may
  depend on features above it. The validator-integration plugins are banned. A contract
  violation raises a native exception; the policy gate fails with identical semantics.
- **One frozen exit-code convention, one report producer.** Exit 0 pass / 1 policy-fail / 2
  error over the closed enum `{0, 1, 2, 130}`, with `indeterminate` projecting to 1, everywhere
  a CLI or gate exits. The compliance report is Warden's four-axis schema **unmodified and
  consumed by import** through an optional extra — never a vendored copy, so drift is impossible
  by construction. Exactly one terminal node assembles every report; upstream pipelines produce
  inputs and never assemble. Absent the extra, the gate node fails with an explicit install
  hint while every other pipeline runs.
  *(Amended 2026-11-11, Story 46.2: one exception, attended only. The La Suite bring-up script
  `tools/lasuite_bringup.py` (CAP-58..CAP-60) returns 0 to 4: 0 only after it reached the CMS, 1 not configured,
  2 a CMS failure or an HTTP client it could not build, 3 nothing pushed, 4 an unreadable or unwritable wiki tree;
  `tests/unit/factory/test_lasuite_live_rehearsal.py` pins each.)*
- **Exactly one cross-package code edge, and it points one way.** This project may depend on
  `pyforge-warden` only through the optional gate extra; `pyforge-warden` never imports this
  package. Warden's consumption of atlas *data* is data-level and optional-if-present. Both
  tools install and run independently.
- **Gates are fixtures, never credentials — and are never weakened.** Every wave's first
  deliverable is its own deterministic gate; all gates are fixture-based, non-credentialed, run
  frozen, and live in the tracked test tree, never in the gitignored runtime data directory.
  The verify set grows and never shrinks. Gates are never weakened, removed, or demoted from
  attended to unattended to raise the autonomy share — attended boundary events are features,
  not friction. Credentialed runs are attended-only. The enumerated set — what each gate proves
  and what each refuses to do: `gate-contract.md`.
- **Public sources live by default; credentials only on the operator's opt-in** *(2026-10-18)*. A dataset whose source
  is public and unauthenticated fetches live in a plain run. A request that carries a credential runs only when the
  operator sets `PYFORGE_ATLAS_CREDENTIALED=1` for that run; no gate, loop path or CI job sets it, so with it unset no
  request carries a credential. Gates stay fixture-based and network-free. *(Amended 2026-11-01, Story 35.5 and
  operator ruling 2026-11-01: the rule holds whichever state `pyforge.atlas.live_vcs_universe` reads; a staging or
  production run that means a credentialed request sets the switch explicitly for that run.)*
  *(Amended 2026-11-11, Story 46.2: 'live by default' is the dev default. A public refresher wired from Story 34.4
  on fetches only with `pyforge.atlas.live_public_sources` on: the tree default is off, the dev and staging overlays
  set it on (an unset `PYFORGE_ENVIRONMENT` resolves to dev), production reads it off, and a missing or unreadable
  flag tree reads off. The fetches wired before it, the three core sources, the CISA KEV, EPSS and CWE feeds and
  CAP-65's VCS and registry fetches do not read it (CAP-64, CAP-65).)*
- **Pipeline snapshots are advisory, never authoritative for authoring.** Before acting, the
  recipe-authoring loop re-verifies live; no surface may position its datasets as a substitute
  for that check, and payloads feeding authoring decisions carry their build timestamp.
- **The factory layer consumes; it never writes atlas data.** Wiki and CMS components read
  pipeline outputs through the catalog and semantic layer and write only the wiki tree and the
  CMS; wiki outputs carry their source datasets' staleness markers forward, so republication
  never launders freshness.
- **Scope is closed at the committed source set.** New external data sources beyond the
  committed set are out of the migration's universe; candidate feeds are recorded, never
  committed, and promotion requires measured evidence becoming a requirement and a story.
  Static seeds, template trees, live authoring-time fetches, and user-supplied inputs are
  declared **inputs**, never pipeline products.
- **Identity and format conventions are fixed and non-negotiable.** Conda purls carry the
  channel qualifier; the `cfe:*` property namespace is preserved; versions compare by PEP 440;
  percentiles are stored on one scale; all timestamps normalize to epoch seconds **at the
  dataset boundary** (millisecond repodata values convert once). Canonical join keys are
  `conda_name` (plus feedstock attribution where it applies), `pypi_name`, and
  `(conda_name, advisory_id)`; the name-mapping dataset is the only bridge; **purls are
  interchange identity and never internal join keys**. Full identity table: `catalog-contract.md`.
- **Dataset schema evolution is additive-first.** New columns are nullable; a breaking change
  to a persisted dataset requires, in the same story, a catalog version note plus a migration
  node or re-materialization plus updated contracts and fixtures. No global schema-version
  constant returns.
- **Three degradation markers, never interchanged:** `stale` (dataset freshness) · `unresolved`
  (a resolver could not run) · `not-applicable` (nothing existed to assess). The policy mapping
  is fixed: `not-applicable` reports not-applicable; `unresolved` or stale-beyond-contract
  routes to `indeterminate`. Full projection and the Warden boundary: `degradation-contract.md`.
- **Conda-forge-only, pixi-managed, py3.14-floored provisioning.** Every component is
  conda-forge-sourced, pixi-managed, and scaffolded by the project generator; no standalone
  binaries and no JVM. Two PyPI-sourced components are **recorded exceptions** with packaging
  them as a candidate task — no further PyPI additions without the same recorded treatment. The
  package ships its own lean environment so loop worktrees never materialize the repo's fat
  environment, and any dependency change updates the library catalog in the same change.
- **Tracked config versus local config is a hard boundary.** Base configuration is tracked;
  local configuration holds credentials and is gitignored. Explicit environment or run-config
  always beats a profile default.
- **This Spec governs its code surface.** A change under the declared surface that does not
  move this Spec's memlog is a checker finding — the migration's code cannot drift out from
  under its contract. Behavioral change flows through this project's BMAD chain (stories,
  correct-course), and the chain companions above carry the per-requirement detail this
  contract compresses.
- **Conda-forge work inside this surface is skill-governed.** Any story touching recipe code or
  the packaging skill invokes the `conda-forge-expert` skill, and an effort closes with its
  retrospective — the repo's standing Rules 1 and 2, which this contract does not override.

### Satellite: Unity Data Stack constraints

Retired 2026-11-10 by operator ruling, never built. History: it binds nothing, and anything built in this estate takes the 3.14 floor (CAP-72).

> Folded in verbatim 2026-08-02 from `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-unity-data-stack/SPEC.md`,
> with `AD-n` renumbered to match the merged `ARCHITECTURE-SPINE.md`.

- **One authoritative lock (AD-25):** exactly one Workspace Lock (conda+PyPI together) is authoritative and committed; every other lock artifact (Exported Lock, Offline Bundle) is generated from it and drift-checked against one pinned commit SHA per release — never hand-edited, never a second resolution input.
- **Materialized coverage, never inferred (AD-26):** for every declared platform × every deployable Environment, a gate materializes the Environment from the lock and fails if it cannot; coverage is reported per platform, never as a single boolean.
- **One-way dependency direction (AD-30):** dependencies flow shared → platform-infrastructure → domain, never upward or sideways between Domains; a Domain consumes another Domain's *published* Data Product/API only, never its Package or datastore directly; a cycle detector runs in the Quality Gate.
- **Every Mandate machine-classified (AD-31):** each Constitution Mandate carries a stable identifier and a classification of exactly `platform-invariant` or `domain-default`; an unclassified Mandate, or a check with no declared Mandate, fails the Quality Gate.
- **Tasks, not inline commands (AD-32):** every gate check is a named task with a globally unique name; CI invokes task names only — no inline tool invocation, no inline installation, no environment mutation; a parity check and a name-uniqueness check both run in the gate.
- **Host-scoped credentials (AD-33):** credentials live only in the credential store or masked runner inputs; no committed file contains a credential-bearing URL in any form; no process receives a credential as a command-line argument; a request attaches a credential only when its host matches.
- **Lean-by-declaration Environments (AD-36):** every deployable Environment inherits no default dependency set and composes only what it names; installed size is measured against a recorded ceiling and a regression fails the gate (exempt: the FR-7 compatibility-detection Environment, explicitly non-deployable).
- **One accountable station per plane (AD-40):** each plane and cross-cutting concern resolves to exactly one pyforge-crew station (Marshal / Atlas / Warden / Mason / Steward / Doctor / Scribe / Herald); an unowned capability, or one claimed by two stations, is a defect — full map in the architecture-spine companion.
- **The Constitution's 14 Articles are the requirement spine.** Every FR traces to an Article or to its explicit disposition; 8 amendments are required before re-ratification. Full Article map and the 8 amendments are in `constitution-provenance.md` — not restated here.
- **The intake toolchain spec's flagship lock command does not exist:** `pdm export --format pylock --override-platform=...` has no such flag on `pdm export` (verified 2026-07-25); that exact mechanism cannot be reused as written, and PEP 751 itself does not guarantee multi-platform coverage — this is the empirical grounding for AD-25/AD-26 replacing an unverified format guarantee with gate-verified materialization. Detail in `constitution-provenance.md`.
- **Compliance by integration, not reimplementation (AD-29):** the compliance capability is `pyforge-warden`, consumed as a CLI in its own lean, isolated Environment — never imported as a library, never invoked only in CI; the gate's exit code derives from its Compliance Report file.
- **Python targets revised (Constitution Art. XIV amendment):** primary targets are 3.13 and 3.14; 3.12 is legacy-consumer-only (security-phase upstream); 3.15 first-releases 2026-10-01 and must be planned for inside this horizon.

### Satellite: Wasm Analytics Stack constraints

Retired 2026-11-10 by operator ruling, never built. History: it binds nothing, and anything built in this estate takes the 3.14 floor (CAP-72).

> Folded in verbatim 2026-08-02 from `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-wasm-analytics-stack/SPEC.md`,
> with `AD-n` renumbered to match the merged `ARCHITECTURE-SPINE.md`.

- **Maturity verdict (the project's central scoping fact):** DuckDB's native engine has no WASI build and no WASI roadmap upstream, so `dlt`, `dbt-duckdb`, and DuckDB itself cannot run inside a genuine WASI component today. The WASI sandbox is therefore scoped narrowly to the pure-Python upload-validation step only; a future `wasm32-wasi` build target for ingestion or transform requires an ADR amendment citing new upstream evidence, not an incremental extension of this project.
- **AD-47, trust-boundary data shape:** the validation component's WIT interface accepts and returns only primitive/record types (strings, numbers, booleans, lists, records) — never a host-shared-memory or buffer type. No Arrow buffers, no raw Excel bytes cross the WIT boundary; Excel bytes are parsed into rows entirely outside the sandbox, before the WIT call.
- **AD-48, denylist is a build gate:** `pixi run build` runs a static-import-scan against the validation component's source and its resolved dependency closure, failing the build — not merely a policy or PR-review expectation — on any denylisted import, direct or transitive.
- **AD-50, the isolation gate must be non-hollow:** it ships with a meta-test from its first version — deliberately widening the component's declared WIT capabilities without a matching interface change must make the gate fail — and it runs on every build.
- **AD-51, one trace-ID field:** `upload_trace_id` is always the bare 32-hex-character W3C trace-id (never the full `traceparent` string, never a UUID, never dashed), minted once at FastAPI ingress, and is never conflated with OpenLineage's own separately-minted `runId`.
- **AD-52, one securityContext, two consumers:** a single canonical security-context definition is authored once under `deploy/`; the Helm chart and the Podman compose file both consume it via a generation step, neither hand-authors its own copy.
- **AD-53, DuckDB single-writer:** each validated upload triggers exactly one `dlt` load followed by exactly one `dbt run` scoped to that load — 1:1, never batched — both invoked sequentially by the same owning process; a move to concurrent or batched transforms is a scope change requiring an ADR amendment.
- **AD-54, air-gap-routable dependency fetch:** every build-time fetch (Pixi packages, DuckDB extensions, the `componentize-py`/Wasmtime toolchain) routes through the configured channel/mirror; no build script hardcodes a public URL.
- **AD-55, synchronous upload:** `POST /upload/excel` blocks through parsing, WASI validation, and returns the full per-row result in one HTTP response; the returned trace ID is a correlation handle for observability/lineage lookups, not a polling handle — there is no V1 polling endpoint.
- **AD-56, authentication at the ingress boundary:** OIDC token validation happens at a sidecar/gateway boundary in front of `apps/api/`, never embedded per-request inside the application code itself.

### Reconciliation notes (2026-08-02 consolidation)

Retired 2026-11-10 by operator ruling, never built. History: it binds nothing, and anything built in this estate takes the 3.14 floor (CAP-72).

No contradiction was found between the primary Atlas contract and either
satellite's non-goals/constraints — the three bodies of work govern
disjoint code surfaces (Atlas: `src/shared/packages/pyforge-atlas/**`;
Unity: `constitution.md`/`config/**`/`templates/**` at an as-yet-unbuilt
repository root; Wasm: `apps/**`/`deploy/**` at an as-yet-unbuilt repository
root), so no rule in one binds code the other two own. One difference is
worth naming explicitly rather than leaving implicit: **the three bodies of
work commit to three different Python floors** — Atlas is conda-forge-only,
pixi-managed, and **py3.14-floored** (exact-minor pinned, shipped); Unity's
Constitution Art. XIV amendment targets **primary 3.13/3.14, 3.12
legacy-consumer-only**; Wasm's host/pipeline processes pin **3.12** as a
deliberately conservative, explicitly revisitable stability floor (nothing
in its pinned dependency set forces it). This is not a conflict to resolve
— each project owns its own environment and dependency closure — but a
reader of this merged Spec should not assume one floor applies across all
three.

## Non-goals

- **A public, versioned API tier** — access is agent-mediated (MCP + `a2a`) and
  no HTTP surface exists. **Deferred, not refused**: it is committed as a real
  future capability, tracked as **DC-1** in the PRD § 6.4. Non-goal *for this
  scope*, not forever.
- **Live production bring-ups** — Dagster daemon, PostgreSQL servers and an
  RWX-capable storage class, live Wagtail, agno LLM synthesis, and the production
  `vss` retriever each ship a seam and run against local/embedded defaults.
  *(Storage kind re-pointed 2026-09-09, batch § 2.3 C16 / row atlas-B6: this line
  read "MinIO/PostgreSQL servers", a phrase inherited from atlas's own DW-H1 ledger
  heading rather than chosen here. `docs/dreams/pyforge-unifying-strategy.md:406-408`
  — "No MinIO as a fourth core kind", re-affirmed 2026-09-05. The Non-goal itself is
  unchanged: this Spec provisions no servers.)* Tracked as **DC-2…DC-6** in the
  PRD § 6.4. *(Each was properly deferred at build time — `DW-C1-1`/`DW-G3`,
  `DW-H1`…`DW-H4`. The live Tier-3 ledger is truncated to 9 and gitignored, but the
  complete set of **52** is consolidated and tracked at
  `planning-artifacts/deferred-work-ledger.md`; DC-2…DC-6 are the contract-level
  re-statement of the six that outlived the migration.)*

- **A separate graph, vector, or dataframe engine** — one engine, by decision, not by omission.
- **Continued SQLite and hand-rolled checkpoint-table orchestration.**
- **Standalone binaries or JVM dependencies**, and any non-conda-forge provisioning path
  outside the two recorded exceptions.
- **An alternative agent framework** — the BMAD method governs execution.
- **New external data sources beyond the committed set**, and any candidate-feed promotion
  without measured evidence. Do not ship "more sources" to look busier.
- **A metadata backend swap to the upstream GraphQL API** (a recorded hook only, for the
  deferred full yanked-status detection).
- **A public OSV-format export feed and public dashboard productization** — demand is feeds over
  pages; the single factory-status page is the intentionally narrow public surface and does not
  grow.
- **Enterprise manifest generation as a deliverable** — the graph enables it; this does not
  build it.
- **Spreadsheet tabs and project boards as SBOM-intake formats.**
- **Building the compliance-report schema** — it is Warden's contract, consumed by import.
- **Rewriting the recipe-authoring skill itself.**
- **Chasing cold-start wall-clock**, raising the autonomy share by weakening gates, growing the
  signal count for its own sake, or growing dashboard breadth — the four standing anti-metrics.
- **Live authoring-time fetches as pipeline data** — transactional by nature, and pipeline
  snapshots never substitute for the authoring loop's live re-verification.
- **The upstream-discovery surface** — trending and org-audit ingestion is a separate Spec in
  this project (`spec-upstream-discovery`) and was never absorbed into this migration's stories.
- **A unified observation view** across the loop TUI, the BMAD artifact dashboards, and the
  pipeline UIs — three deliberately unjoined planes.

### Satellite: Unity Data Stack non-goals

Retired 2026-11-10 by operator ruling, never built. History: it binds nothing, and anything built in this estate takes the 3.14 floor (CAP-72).

> Folded in verbatim 2026-08-02 from `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-unity-data-stack/SPEC.md`.

- Unity is not an Internal Developer Portal — no catalog UI, no service-discovery portal; it emits catalog-consumable facts, an adopter running Backstage integrates rather than migrates.
- Unity is not a build-graph engine — no attempt to out-cache Pants, Bazel, or Nx on fine-grained caching or remote execution; orthogonal and unwinnable.
- Unity does not maintain a second registry of truth — manifests are the source; catalogs, ownership maps, and portal feeds are all derived.
- Unity is not a product to be sold — it is a platform an enterprise runs.
- Unity does not replace a Domain's judgement about its own data models — global interoperability concerns are Platform Invariants, local modelling is a Domain Default.
- Unity does not target SLSA Build L3 in v1 — L1 mandatory, L2 goal; L3 needs hardened builders, deferred.
- Unity does not perform data-content inspection in v1 — Data Classification is enforced at the configuration boundary only (which datastore, which network), not content-level PII detection/masking/deletion.
- Unity is not a general-purpose polyglot monorepo — Python-first by mandate.
- Bootstrapping new Unity instances — depends on `pyforge-genesis`, unbuilt; a v2 dependency.
- Local Kubernetes development — the required cluster tool isn't available through the mandated channel on every platform; the intake root's documented stub stands.

### Satellite: Wasm Analytics Stack non-goals

Retired 2026-11-10 by operator ruling, never built. History: it binds nothing, and anything built in this estate takes the 3.14 floor (CAP-72).

> Folded in verbatim 2026-08-02 from `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-wasm-analytics-stack/SPEC.md`.

- A general-purpose Wasm-sandboxing framework for arbitrary third-party logic — the WASI boundary in v1 is scoped exclusively to the Excel-upload validation step.
- Running `dlt`, `dbt`, or DuckDB itself inside a WASI Preview 2 sandbox — blocked at the DuckDB-dependency level per the technical research, not a scoping choice to revisit without new upstream evidence.
- Apache Arrow buffers as the host↔WASI-component interchange format — deferred pending a confirmed `pyarrow`-in-WASI path or an Arrow-maintained WASM/WASI interchange primitive.
- A browser-side query/dashboard surface onto Gold tables — v2, would reuse the `pyforge-atlas` G1 DuckDB-WASM/Pyodide pattern directly rather than reinvent it.
- A general ingestion platform for arbitrary source types — Excel upload is the only ingestion path in v1.
- Multi-tenant Unity Data Stack platform integration — a kinship, not a v1 commitment.
- Migration to `dbt Fusion` (the Rust engine) — blocked until it gains a DuckDB adapter; a watch item, not scheduled.

## Success signal

An agent adds a new signal by writing a node, declaring its datasets, and attaching a
contract — and inherits checkpointing, TTL, backoff, scheduling, validation, lineage, and
tracing without writing one line of any of them. That is the whole bet, and it is proven
mechanically rather than asserted.

Six deterministic, non-credentialed, fixture-based gates hold the contract, each shipped as its
wave's first deliverable and never weakened afterward: `kedro-test` (unit and contract
fixtures, including the namespace-package import smoke), `kedro-catalog-check` (the catalog
resolves; **no inline IO** survives in node bodies; the import-direction ban holds; the 20
override points and per-host credential scoping are asserted), `parity-diff` (fixture mode
in-loop, credentialed full run at the attended boundary), `dagster-dryrun` (definitions load;
jobs, schedules, and sensors enumerate without live execution), `bsl-metric-check` (declared
metrics answer as the legacy CLIs did), and `wasm-smoke` (a headless browser loads the built
artifact, asserts zero non-loopback requests, and fails on an in-page error). Beside them: a
grep gate proving no SQLite path survives the migrated surface, exit-code and schema fixtures on
the policy gate, a byte-identical-seed test on the read-only suggesters, and one fixture per
named measurement failure mode on the new signals.

The shipped evidence: **32 of 32 stories across Waves 0 and A–H, merged through PRs #69–#102,
2026-07-17/18** (#74 and #89 in that range belong to other efforts; #103 is the CFE Rule-2 retro
closeout and #105 a follow-up review sweep) — the parity **harness** delivered and
fixture-green, three new
signals landed through declared machinery with zero hand-written checkpoint code, and every
loop-driven story executed without a gate being removed to get there.

**What `shipped` does and does not mean** *(added 2026-07-27, `AUD-ATLAS-047` / `AUD-ATLAS-049`)*.
`status: shipped` meant, while this Spec described the 2026-07-18 migration alone, that **the migration's
32 stories had merged** — not that every attended boundary event had been discharged. The station Spec
is `ready` since the 2026-09-17 one-chain rebase, and each capability's marker says what is built, open
or retired. Three remained outstanding as of 2026-07-27:

- **The credentialed parity run, operator sign-off, and legacy retirement have not occurred.**
  `conda_forge_atlas.py` remains live at ~402 KB; the retirement gate refuses fixture mode by
  design (`DW-B4-2`). This section previously read "parity recorded and signed before the legacy
  orchestrator retired" — that was an overclaim.
- **The F1 cold/warm benchmark was never run** (`DW-F1-1`). The DuckDB-singularity half of F1
  shipped; the performance half did not. Per SM-3 the pass threshold must be fixed in the story
  spec *before* the benchmark runs.
- **The live Dagster daemon has never ticked** a schedule or sensor (`DW-C1-1`, `DW-G3`,
  `DW-H4`); definitions build and validate offline only.

### Satellite: Unity Data Stack success signal

Retired 2026-11-10 by operator ruling, never built. History: it binds nothing, and anything built in this estate takes the 3.14 floor (CAP-72).

> Folded in verbatim 2026-08-02 from `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-unity-data-stack/SPEC.md`
> (status: planning-complete, unscheduled — no epics/stories/code yet; SM-n
> below is local to `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/prds/prd-unity-data-stack-2026-07-25/prd.md`).

Onboarding: a new engineer reaches a running local stack with a passing package test using only written documentation, in under an hour, single-digit commands (SM-1). Cross-team reuse — the innersource proof — trends up (contributions merged into Packages the contributor doesn't own) while the internal-fork counter-metric does not rise in step (SM-2 vs. SM-C1); if it stays near zero, the platform has failed at its premise regardless of technical quality. Reproducibility is verified, not assumed: 100% of declared platforms materialize every Environment from the lock, online and offline (SM-4). Compliance latency — time from vulnerability publication to a determination of estate impact — is measured in minutes, ahead of the EU CRA's 2026-09-11 reporting-obligation deadline (SM-5). Air-gap parity reaches 100% of enumerated capabilities, with any exception explicitly declared, never silently degraded (SM-6).

### Satellite: Wasm Analytics Stack success signal

Retired 2026-11-10 by operator ruling, never built. History: it binds nothing, and anything built in this estate takes the 3.14 floor (CAP-72).

> Folded in verbatim 2026-08-02 from `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-wasm-analytics-stack/SPEC.md`
> (status: planning-complete, unscheduled — no epics/stories/code yet; SM-n
> below is local to `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/prds/prd-wasm-analytics-stack-2026-07-25/prd.md`; `CAP-27`
> below was `CAP-1` in the standalone document).

The seed use case — Excel upload → WASI-validated → DuckDB Bronze → Silver/Gold via `dbt`, traced end-to-end — runs correctly and identically under `podman --read-only --user 1001` locally and under real OpenShift Restricted SCC, with the WASI validation component's sandboxing mechanically verified, not just asserted (SM-1). The Isolation-Verification Gate passes on every build and demonstrably fails when the component's declared capability surface is deliberately widened without a corresponding WIT change — the non-hollow-gate proof (SM-2). The project ships zero claims beyond what the technical research verified as buildable today. Two counter-metrics guard against gaming the primary signals: growing workaround complexity in the denylist (SM-C1) is a signal to reconsider the WASI-sandboxing bet, not a target to minimize by weakening the boundary; and upload-validation latency must never be optimized by moving checks out of the sandbox back into the trusted process (SM-C2), which would defeat CAP-27's entire purpose.

## Assumptions

- The 2026-07-18 migration's story set was **complete** at 32 of 32; the station has added epics
  since, so this contract is written in the present tense as a standing description of what Atlas is,
  not a plan for building it, and each capability's marker says what is built, open or retired.
- The stack bets remain current: a 2026-07-25 currency review found every component actively
  maintained with no deprecations. The orchestration binding's single-maintainer bus factor is a
  confirmed **watch item**, not an active problem — the recorded exit ramps are the standing
  mitigation, and the replaceable-glue constraint is what makes them cheap.
- Scope discipline — conda-forge-only, one operator plus an agent workforce — is a deliberate
  design choice validated against the general-purpose cross-ecosystem comparables, not a gap.
  Those platforms are architectural reference points only; Atlas is internal and non-commercial.
- Several capabilities ship their **decision logic and seams** with live bring-up deliberately
  deferred and recorded: the persistent orchestration daemon, the object-store and database
  servers behind the factory layer, the live CMS transport, agent-LLM synthesis in the crews,
  and the production embedding retriever. Each is injectable, offline by default, and gated by
  fixtures — the contract is that the seam exists and defaults safe, not that the service is
  running.
- The prototype DAG mirror inside the surface is **generated, not hand-maintained**; it moves
  only when the real pipeline structure moves, which is exactly when this contract should move
  too.

### Satellite: Unity Data Stack assumptions

Retired 2026-11-10 by operator ruling, never built. History: it binds nothing, and anything built in this estate takes the 3.14 floor (CAP-72).

> Folded in verbatim 2026-08-02 from `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-unity-data-stack/SPEC.md`.
> `AD-25` below (was `AD-2`) is renumbered to match the merged
> `ARCHITECTURE-SPINE.md`; unresolved items are carried to
> § Open Questions (satellites) below.

- **Pixi-primary lock architecture:** the Workspace Lock (`pixi.lock`) is authoritative; `pylock.toml` is a derived PEP 751 export; offline deployment uses `pixi-pack`/`pixi-unpack`. Conda-native resolution is the differentiator and the alternative (PDM/PEP-751-primary) would discard it. This is the architecture's resolution (AD-25) but see § Open Questions (satellites) — it still needs explicit human ratification.
- V1 targets SLSA Build L1 mandatory, L2 (signed provenance from a hosted build platform) as the goal; L3 is out of scope.
- V1 delivers the Domain pattern plus one worked reference Domain (`customer`); the remaining ten Domains are adoption work, not build work — see § Open Questions (satellites), this changes MVP effort by an order of magnitude if wrong.
- Data Classification is enforced at the configuration boundary; content-level inspection is deferred to v2.
- Primary Python targets are 3.13 and 3.14; 3.12 is legacy-only; 3.15 (2026-10-01) must be planned for inside this horizon.

### Satellite: Wasm Analytics Stack assumptions

Retired 2026-11-10 by operator ruling, never built. History: it binds nothing, and anything built in this estate takes the 3.14 floor (CAP-72).

> Folded in verbatim 2026-08-02 from `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-wasm-analytics-stack/SPEC.md`.

- Python 3.12 is chosen as a conservative stability floor for host/pipeline processes, even though nothing in the pinned dependency set (`dlt`/`dbt-core`/`dbt-duckdb`/`duckdb` all support through 3.14) forces it — revisitable.
- Marquez's actual deployed image/version needs re-verification at implementation time; its last GitHub release tag (0.50.0, 2024-10-24) is stale relative to active repo development, and Marquez ships primarily via Docker/Maven rather than GitHub release tags.
- No cost ceiling, no air-gap-routing detail beyond the general `enterprise-airgap` posture, and no SLA/RTO/RPO commitment is stated in the founding Dream or brief; none should be assumed by downstream work until resolved.

## Resolved questions

All four closed **2026-07-25**; `open_questions[]` is empty. Recorded here rather
than deleted, so the disposition is auditable. (This section covers the
**primary** Atlas Spec only — the two satellites carry their own,
still-open questions; see § Open Questions (satellites) at the end of this
document.)

- **Does Atlas expose a public, versioned API tier?** → **Yes, eventually.**
  Deferred as a real capability, *not* closed as a non-goal. Tracked **DC-1**
  (PRD § 6.4). Today: MCP (11 tools) + `a2a`, both agent-mediated; no HTTP
  surface exists. Landed in § Non-goals as a scope-bounded non-goal.
- **Where does an upstream-maintenance signal live?** → **A Warden axis**, not an
  Atlas feed. Resolved from the Warden contract itself; no operator decision was
  needed. Landed in § Constraints.
- **What closes the deferred live bring-ups?** → **Tracked deferral.** The five
  become **DC-2…DC-6** (PRD § 6.4) — owned and visible, not scheduled. Landed in
  § Non-goals. *Correction on the record:* the first pass claimed they appeared in
  no ledger. They did — `DW-C1-1`/`DW-G3`/`DW-H1`…`DW-H4`. The Tier-3 ledger is
  **truncated to 9** and gitignored, so the deferrals were honest and their *live*
  record was lost — but the full set was recovered into Tier-2. *Second correction
  (2026-07-27):* the run log's index of "54" double-counted two aliases
  (`DW-A2-P4` → `DW-B5-3`, `DW-D2` → `DW-D2-2`). The true count is **52**, all
  present in `planning-artifacts/deferred-work-ledger.md`. Nothing was lost.
- **Do the 8 optional per-epic retrospectives run?** → **They run.** Not waived.
  Sprint-status carries 9 retro entries — 8 `optional`, 1 `done` (epic-9). The
  CFE Rule-2 retro landed separately as v8.79.0; these 8 are additive. Process
  disposition only — bends no design decision, so it lands in no kernel field.

## Open Questions (satellites)

Unlike the primary Atlas Spec's `open_questions[]` (empty — all resolved,
see § Resolved questions above), both satellites carry genuinely open
questions, honestly preserved rather than silently resolved by this
2026-08-02 consolidation. Neither is invented away here.

### Satellite: Unity Data Stack open questions

Retired 2026-11-10 by operator ruling, never built. History: it binds nothing, and anything built in this estate takes the 3.14 floor (CAP-72).

> Folded in verbatim 2026-08-02 from `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-unity-data-stack/SPEC.md`.
> `AD-25`/`AD-31` below (was `AD-2`/`AD-8`) are renumbered to match the
> merged `ARCHITECTURE-SPINE.md`.

- **Lock authority (blocks everything):** is the Workspace Lock authoritative with the PEP 751 export derived, or the reverse, or split by tier? The architecture (AD-25) already resolves this as workspace-lock-primary and this Spec carries it as an assumption, but it still requires explicit **human confirmation** before any build work begins — it has not yet been independently ratified.
- **V1 Domain count (order-of-magnitude sizing):** does v1 ship the pattern plus one worked Domain, or all eleven? Carried as an assumption above but not confirmed at sign-off.
- **Platform Invariant vs. Domain Default classification:** AD-31 supplies the classification *mechanism*, but which specific Mandates get which classification is an unresolved sign-off decision — it directly determines whether Unity is genuinely federated/innersource (Data Mesh principle 4) or centrally imposed in practice.
- **Governance boundary:** where does the Constitution's spec-kit governance end and this repo's BMAD planning chain begin? Both are live simultaneously; unresolved, and the two risk drifting independently without an explicit decision.

### Satellite: Wasm Analytics Stack open questions

Retired 2026-11-10 by operator ruling, never built. History: it binds nothing, and anything built in this estate takes the 3.14 floor (CAP-72).

> Folded in verbatim 2026-08-02 from `archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-wasm-analytics-stack/SPEC.md`.
> `AD-55` below (was `AD-9`) is renumbered to match the merged
> `ARCHITECTURE-SPINE.md`.

- **Upload size / latency budget:** exact maximum upload file size and the expected weekly row-count/latency budget for the "within seconds" claim — needed before Architecture can size the validation component's performance envelope; a large-enough file may force revisiting the synchronous-upload design (AD-55) via ADR amendment.
- **Named regulatory framework:** which specific framework(s), if any, this deployment must satisfy beyond Restricted SCC + OIDC (HIPAA, PCI-DSS, SOX, none) — a named framework would likely add audit-log retention and encryption-at-rest requirements not yet captured.
- **`componentize-py` rule-configuration redesign:** does the build-time-only import restriction force a redesign of the validation component's rule-configuration mechanism, if rules were meant to be dynamically loaded per file-type?
- **Operational ownership:** who is on-call for this pipeline in production, and what SLA (if any) applies to validation/ingestion latency — needed before Architecture commits to a specific deployment topology.
- **Data classification and retention:** no scheme (PII, confidential) is defined for Bronze/Silver/Gold or Marquez's lineage history; if the seed use case's actual data (headcount/cost) carries PII, this adds retention/access-control requirements not currently specified.

## Currency pass — 2026-09-09

**Status holds.** `status: shipped` and the owner Dream's `realized` both survive the exercised
realization gate: the pipelines, the MCP face, the BSL models and the Vizro board all run. Two
body claims were behind the station and are re-grounded above — the story count (see
`shipped_scope_note`) and the deferred 28-CLI page inventory (CAP-8; DW-D2-1 is closed).

**CLI⇄tool parity gate → Story 24.3.** An incoming cross-station claim (decision batch § 2.3 C10,
marshal-A finding E6 → mason/atlas): atlas's MCP tools — like the 46 conda-forge-expert tools —
have **no CLI⇄tool parity gate**. The governed front door is the HTTP station face
(`mcp_http.py:137`, `POST /stations/atlas/mcp`) with stdio servers as local adapters, but nothing
asserts that every `pyforge atlas …` verb has a tool and vice versa. It lands as **Epic 24 Story
24.3** (minted as 25.3; rekeyed 2026-09-17, `rekey-2026-09-17.md`), "Atlas's MCP tools pass the
CLI⇄tool parity gate" (ledger `backlog` on 2026-09-09; `done` since PR #1115, 2026-09-10), not as an Epic 23
rider.

Grounding found while minting it, worth keeping: atlas is the ONE station the unified front door
cannot AST-introspect — `pyforge.core.dispatch.PREPARATORY_UNINTROSPECTABLE['atlas']`
(`core/dispatch.py:29`) points at steward's `spec-22-prep-atlas-kedro-cli-introspection`
(`status: ready`, never minted as a ledger key), whose own Approach says "a later story must
generate the CAP-5 parity matrix for atlas verbs from Kedro's own command surface, still without
reimplementing pipelines in core". **Story 24.3 IS that story.** The one-line `pyforge-core` edit
it implies is steward's surface — split it, or land a steward memlog line first, or
`spec-surface-check` reds at merge. C10's other half, the 46 CFE tools, stays mason's.

## Open Questions — 2026-10-14 (CAP-62, CAP-63)

Two questions the mint of 2026-10-14 leaves to the operator; both sit on `.memlog.md` as `(question by claude)`.

- **CAP-62:** which duty moves the `kedro-viz-publish` registry row from `paused-manually` to `live` once the workflow
  carries `PAUSE_KEDRO_VIZ_PUBLISH`? As landed on 2026-10-14, steward's `run_resume` (`ci.py`) accepts only a row whose
  state is `paused` and which names one switch, and this row reads `paused-manually` with `switch: null` — so the move
  needs a steward story that lets `ci resume` accept a re-enabled hand-disabled workflow, or an operator hand edit of
  the row with `gh workflow enable`. Named as Story 30.1's operator gate until decided. *(Answered 2026-10-16: the
  operator's "unpause everything" (#2247) re-enabled the workflow with `gh workflow enable` and set the row `live`
  by hand; the producer's run `39019867740` uploaded `kedro-viz-export` after atlas Story 32.1, and Pages run
  `39020410506` mounted it.)*
- **CAP-63:** does the Vizro producer run as a second job on `kedro-viz-publish.yml` (one atlas producer workflow, one
  registry row) or as its own workflow with its own row? One owner per workflow holds either way. Story 30.2 is written
  for the second job and names the alternative.

## Open Questions — 2026-10-18 (CAP-66, CAP-68)

Two questions the mint of 2026-10-18 leaves to the operator; both sit on `.memlog.md` as `(question)`.

- **CAP-66:** does the Basilisk population run unattended on every plain run (public, about 35 batched requests over
  the universe) or only on an operator opt-in (DW-B8-3 recorded the full population run as attended)? To settle before
  Story 36.1. *(Answered 2026-10-18: the advisory endpoints now answer 401 and need a bearer token; only the package
  listing is public. The listing refreshes unattended; the advisories and details run under the opt-in with a
  Basilisk token (`PYFORGE_ATLAS_BASILISK_TOKEN`, Story 36.1) and stay stale until the operator adds one. CAP-66 is amended; Story 36.1 carries both halves.)*
- **CAP-68:** which platform OLTP table or tables does the estate source extract (canopy FR-47 Mode B names "heavy
  tables"; the model today is a `sku`/`units` toy), and through which seam does atlas read them
  (`pyforge.core.station_port`, a steward export)? To settle before Story 36.3. *(Answered 2026-10-18: deferred.
  Story 36.3 stays blocked until a steward story exports the platform tables through `pyforge.core.station_port`;
  atlas never reads platform OLTP directly.)* *(2026-11-01: still deferred, by operator ruling. No steward Dream
  entry, CAP or story owns the export yet; the gap is the steward row `DW-steward-egm-2026-11-1`, and unblocking
  Story 36.3 is a cross-station decision (EGM finding ATL-D-R1, deferred).)*
