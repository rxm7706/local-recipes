---
type: initiative
title: "pyforge-atlas"
parent: program-pyforge
sources: [_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/prd-pyforge-atlas-2026-07-17/prd-pyforge-atlas-2026-07-17.md, ../../../../../../docs/dreams/pyforge-atlas.md]
companions: [_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/architecture-pyforge-atlas-2026-07-17/architecture-pyforge-atlas-2026-07-17.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/signals.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-contract.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/degradation-contract.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/gate-contract.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/constitution-provenance.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/live-sources.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/catalog-sources.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/glossary.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/tier-taxonomy.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/complete-export-contract.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/contract.md, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/capabilities-pyforge-atlas/capabilities-pyforge-atlas.md]
after: []
status: in-progress
risk: low
surface:
  pyforge-atlas: [src/shared/packages/pyforge-atlas/**, src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/, src/shared/packages/pyforge-atlas/conf/base/catalog.yml, src/shared/packages/pyforge-atlas/conf/base/globals.yml, src/shared/packages/pyforge-atlas/src/pyforge/atlas/datasets/**, src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/upstream_discovery/**, src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/pypi_intelligence/**, src/shared/packages/pyforge-atlas/src/pyforge/atlas/pipelines/core/**, src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/**, .github/workflows/kedro-viz-publish.yml, src/shared/packages/pyforge-atlas/src/pyforge/atlas/, scripts/dashboard_serve.py, scripts/conda-forge-packaging-inventory-operations_metrics.py, scripts/tests/test_conda_forge_packaging_inventory_operations_metrics.py, scripts/tests/fixtures/inventory_universe/generate_fixtures.py, scripts/tests/fixtures/inventory_universe/mini-workbook.xlsx, scripts/tests/fixtures/inventory_universe/catalog/derived/inventory_universe/inventory_universe.parquet, scripts/tests/fixtures/inventory_universe/catalog/intermediate/core_packages_enumerated/core_packages_enumerated.parquet, scripts/tests/fixtures/inventory_universe/catalog/intermediate/pypi_universe/pypi_universe.parquet, scripts/tests/fixtures/inventory_universe/catalog/primary/pypi_conda_mapping/pypi_conda_mapping.parquet, scripts/tests/fixtures/inventory_universe/catalog/raw/ot_project_1_board_raw/ot_project_1_board.parquet, scripts/tests/fixtures/inventory_universe/catalog/derived/inventory_verified_packages/inventory_verified_packages.parquet, scripts/tests/fixtures/inventory_universe/catalog/derived/inventory_aoss_free_queue/inventory_aoss_free_queue.parquet, scripts/tests/fixtures/inventory_universe/expected_report.md.sha256, scripts/tests/fixtures/inventory_universe/expected_report.csv.sha256, scripts/tests/test_inventory_from_scratch_fixture.py, src/shared/packages/pyforge-atlas/tests/unit/pipelines/derived_artifacts/test_derived_artifacts_e2e.py, scripts/tests/test_quartet_no_xlsx_surface.py, scripts/conda-forge-packaging-inventory-operations_ot_identity.py, scripts/conda-forge-packaging-inventory-operations_priority.py, scripts/ot_identity_dashboards.py, conf/conda-forge-packaging-inventory-operations.local.env.example, conf/conda-forge-packaging-inventory-operations_curated_groups.json, src/shared/packages/pyforge-atlas/src/pyforge/atlas/factory/lasuite.py, src/shared/packages/pyforge-atlas/tests/unit/factory/test_lasuite.py, _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/deferred-work-ledger.md, src/shared/packages/pyforge-atlas/tools/lasuite_bringup.py, src/shared/packages/pyforge-atlas/tests/unit/factory/test_lasuite_live_rehearsal.py]
surface-drift-exclude:
  pyforge-atlas: [src/shared/packages/pyforge-atlas/pixi.toml, src/shared/packages/pyforge-atlas/pyproject.toml, src/shared/packages/pyforge-atlas/src/pyforge/atlas/dashboard/__init__.py, src/shared/packages/pyforge-atlas/src/pyforge/atlas/mcp/parity.py, src/shared/packages/pyforge-atlas/tests/integration/dashboard/test_dashboard_dryrun.py, src/shared/packages/pyforge-atlas/tests/meta/test_cli_tool_parity.py, src/shared/packages/pyforge-atlas/tests/tools/test_live_artifactory_transport.py, src/shared/packages/pyforge-atlas/tests/unit/catalog/test_no_inline_io.py, src/shared/packages/pyforge-atlas/tests/unit/singularity/test_duckdb_sole_engine.py, src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_app.py, src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_data.py, src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_factory_status.py, src/shared/packages/pyforge-atlas/tests/unit/test_dashboard_identity_gist.py, src/shared/packages/pyforge-atlas/tools/live_artifactory_transport.py]
owner-dream:
  pyforge-atlas: docs/dreams/pyforge-atlas.md
covers-dreams:
  pyforge-atlas: [docs/dreams/pyforge-atlas.md, archive/docs/dreams/artifactory-download-intelligence.md, archive/docs/dreams/atlas-kedro-catalog-expansion.md, archive/docs/dreams/atlas-query-dashboards.md, archive/docs/dreams/conda-forge-packaging-inventory-operations.md, archive/docs/dreams/enterprise-data-models-and-apis.md, archive/docs/dreams/kedro-org-tooling-adoption.md, archive/docs/dreams/microsoft-org-sweep.md, archive/docs/dreams/pyforge-atlas-intelligence-platform.md, archive/docs/dreams/unity-data-stack.md, archive/docs/dreams/upstream-discovery.md, archive/docs/dreams/wagtail-corporate-brain.md, archive/docs/dreams/wasm-analytics-stack.md]
---

# pyforge-atlas

## Description

pyforge-atlas, converted from its v6 planning folder.

## Outcome

(the PRD states no summary)

## Requirements

- ATLAS-REQ-1 (FR-1): Atlas's Kedro pipelines shall access every source and output through declared datasets in the Kedro Data Catalog ← ATLAS-CAP-2
- ATLAS-REQ-2 (FR-2): Atlas shall run its phases as modular pipelines whose execution order resolves from the DAG ← ATLAS-CAP-1
- ATLAS-REQ-3 (FR-3): The `IncrementalParquetDataset` class shall preserve TTL gating ← ATLAS-CAP-3
- ATLAS-REQ-4 (FR-4): Atlas shall remove `phase_state` and resume interrupted runs from the Kedro runner and persisted Parquet ← ATLAS-CAP-3, ATLAS-CAP-7
- ATLAS-REQ-5 (FR-5): Atlas shall use DuckDB in place of SQLite and all fragmented compute proposals ← ATLAS-CAP-6
- ATLAS-REQ-6 (FR-6): Atlas shall orchestrate its schedules and retries in Dagster through `kedro-dagster` ← ATLAS-CAP-4, ATLAS-CAP-5, ATLAS-CAP-15
- ATLAS-REQ-7 (FR-7): Atlas shall preserve its MCP surface, authored over Kedro APIs, with kedro-mcp never load-bearing ← ATLAS-CAP-9
- ATLAS-REQ-8 (FR-11): Atlas shall provide an A2A interface for collaboration between its analytical agent and the recipe-authoring agent ← ATLAS-CAP-10
- ATLAS-REQ-9 (FR-8): Atlas shall declare its metrics in a Boring Semantic Layer over the catalog (Ibis → DuckDB) ← ATLAS-CAP-8
- ATLAS-REQ-10 (FR-9): Atlas shall migrate its read surface from 28 CLIs to Vizro and Vizro-AI ← ATLAS-CAP-8
- ATLAS-REQ-11 (FR-10): Atlas shall halt a run on a data-quality contract violation, with pandera contracts first ← ATLAS-CAP-11
- ATLAS-REQ-12 (FR-12): Atlas shall emit lineage through OpenLineage and traces through OpenTelemetry for its nodes, runs and queries ← ATLAS-CAP-12
- ATLAS-REQ-13 (FR-13): Atlas shall ingest every supported manifest format and normalize it to CycloneDX ← ATLAS-CAP-13
- ATLAS-REQ-14 (FR-16): Atlas shall provide a dependency-hygiene scan node that runs deptry ← ATLAS-CAP-13
- ATLAS-REQ-15 (FR-17): Atlas shall extend its SBOM intake with transitive resolution and the universe BOM ← ATLAS-CAP-13, ATLAS-CAP-15
- ATLAS-REQ-16 (FR-18): Atlas shall provide one unified CI policy gate whose exit code CI consumes ← ATLAS-CAP-13
- ATLAS-REQ-17 (FR-14): Atlas shall run its intelligence surface in a browser through WASM, against a static host ← ATLAS-CAP-16
- ATLAS-REQ-18 (FR-15): Atlas shall source every component from conda-forge, manage it in `pixi.toml` and scaffold it with `nebi` ← ATLAS-CAP-72
- ATLAS-REQ-19 (FR-19): Atlas shall ingest conda-native vulnerability advisories from Basilisk (prefix.dev) ← ATLAS-CAP-14
- ATLAS-REQ-20 (FR-20): Atlas shall compute a release-to-availability velocity signal guarded against rebuild cadence ← ATLAS-CAP-14
- ATLAS-REQ-21 (FR-21): Atlas shall ingest migration readiness from the conda-forge-bot-data status datasets ← ATLAS-CAP-14
- ATLAS-REQ-22 (FR-22): Atlas shall deliver the Karpathy wiki, its agent crews, the CMS sync and the Dagster triggers ← ATLAS-CAP-17
- ATLAS-REQ-23 (FR-23): The pre-commit hooks shall mirror a subset of the gate
- ATLAS-REQ-24 (FR-24): The Workspace shall let a developer execute the CI workflows locally before pushing
- ATLAS-REQ-25 (FR-25): The Workspace shall support a behavioural test tier whose slices a developer selects by tag
- ATLAS-REQ-26 (FR-26): The Constitution shall classify every Mandate as a Platform Invariant or a Domain Default
- ATLAS-REQ-27 (FR-27): The platform shall require a recorded decision for every Domain Default override
- ATLAS-REQ-28 (FR-28): An automated check that fails a Mandate shall name the Constitution clause that the violation breaks
- ATLAS-REQ-29 (FR-29): The platform shall report which Mandates have no enforcing automated check
- ATLAS-REQ-30 (FR-30): The Constitution shall change only through a governed, versioned amendment process
- ATLAS-REQ-31 (FR-31): Contributors shall record each significant architecture decision as a decision record
- ATLAS-REQ-32 (FR-32): Every major directory shall carry the documentation that the Constitution requires
- ATLAS-REQ-33 (FR-33): Every Package shall name a Trusted Committer
- ATLAS-REQ-34 (FR-34): The Workspace shall document one contribution path for outside contributors to a Package they do not own
- ATLAS-REQ-35 (FR-35): The Workspace shall enforce its branch and commit conventions automatically
- ATLAS-REQ-36 (FR-36): The Workspace shall state each merge gate explicitly and automate its check
- ATLAS-REQ-37 (FR-37): The Workspace shall provide scaffolding templates for new Packages and Data Products
- ATLAS-REQ-38 (FR-38): The platform shall measure contribution and reuse across teams over time
- ATLAS-REQ-39 (FR-39): The build shall attach a versioned SBOM to every built artifact
- ATLAS-REQ-40 (FR-40): The platform shall produce a runtime-scoped SBOM and a full SBOM variant for each artifact
- ATLAS-REQ-41 (FR-41): Each SBOM shall carry a dependency graph, not a flat component list
- ATLAS-REQ-42 (FR-42): Every built artifact shall carry a Build Provenance attestation
- ATLAS-REQ-43 (FR-43): The platform shall gate continuously on vulnerabilities, using exploitation status
- ATLAS-REQ-44 (FR-44): The compliance gate shall emit one schema-validated Compliance Report
- ATLAS-REQ-45 (FR-45): The gate shall let a team baseline and grandfather existing findings while new findings still fail
- ATLAS-REQ-46 (FR-46): The gate shall enforce a declared licence policy on component licences
- ATLAS-REQ-47 (FR-47): The platform shall propose dependency remediations automatically, only on opt-in
- ATLAS-REQ-48 (FR-48): Each Data Product shall belong to exactly one Domain whose boundary the platform enforces
- ATLAS-REQ-49 (FR-49): Every Data Product shall declare its Layer as `Raw`, `Curated` or `Consumption`
- ATLAS-REQ-50 (FR-50): The gate shall enforce the Asset naming convention `<domain>_<layer>_<entity>_<verb>`
- ATLAS-REQ-51 (FR-51): Every Asset shall declare owner, domain, layer and update frequency as structured metadata
- ATLAS-REQ-52 (FR-52): Each Data Product shall publish a schema contract with a compatibility policy that versions breaking changes
- ATLAS-REQ-53 (FR-53): Every Asset shall have tests for input validation, transformation logic, output schema, edge cases and upstream integration
- ATLAS-REQ-54 (FR-54): The Workspace shall ship one Reference Domain, implemented end to end as the pattern for others
- ATLAS-REQ-55 (FR-55): Air-Gap Mode shall offer every capability that is available with public network access
- ATLAS-REQ-56 (FR-56): The platform shall deploy from declared state and promote it between Stages under each Stage's policy
- ATLAS-REQ-57 (FR-57): The platform shall keep secrets out of version control and check their presence at process start
- ATLAS-REQ-58 (FR-58): The platform shall enforce each Stage's Data Classification on the data and controls that Stage allows
- ATLAS-REQ-59 (FR-59): The Workspace shall let a developer start, stop and inspect the local stack, and each service, with single commands
- ATLAS-REQ-60 (FR-60): The Workspace shall name a small public task API and keep it stable
- ATLAS-REQ-61 (FR-61): Atlas shall audit the kedro-skills guidance against its architecture invariants and adopt only the passing content ← ATLAS-CAP-70
- ATLAS-REQ-62 (FR-62): Atlas shall publish a DAG view of the real package, rebuilt whenever its pipelines change ← ATLAS-CAP-41, ATLAS-CAP-62
- ATLAS-REQ-63 (FR-63): Atlas shall record a dated adopt-or-defer verdict on `vscode-kedro` ← ATLAS-CAP-71
- ATLAS-REQ-64 (FR-64): Atlas shall ingest GitHub-trending packaging candidates on a schedule ← ATLAS-CAP-53
- ATLAS-REQ-65 (FR-65): Atlas shall classify each candidate into a packaging tier by declared rules ← ATLAS-CAP-54
- ATLAS-REQ-66 (FR-66): Atlas shall answer what is worth packaging next through a read-only `trending-candidates` command and MCP tool ← ATLAS-CAP-55
- ATLAS-REQ-67 (FR-67): Atlas shall audit a declared candidate list, re-verifying each candidate's current state before it proposes the candidate ← ATLAS-CAP-56
- ATLAS-REQ-68 (FR-68): Atlas shall hand a selected candidate to Mason's packaging flow as structured data ← ATLAS-CAP-57
- ATLAS-REQ-69 (FR-69): Atlas shall keep each scanned repo's dependency history ← ATLAS-CAP-61
- ATLAS-REQ-70 (FR-70): Atlas's producer workflow shall hand the DAG export to the Pages build as a workflow artifact ← ATLAS-CAP-62 (amends ATLAS-CAP-41; FR-62's producer)
- ATLAS-REQ-71 (FR-71): Atlas shall publish the Vizro boards as static exports under `/dashboard/vizro/` ← ATLAS-CAP-63
- ATLAS-REQ-72 (FR-72): A plain Atlas run shall fill every dataset that a public source serves ← ATLAS-CAP-64
- ATLAS-REQ-73 (FR-73): Atlas shall run its VCS and registry fetches over the full universe, with credentials only on opt-in ← ATLAS-CAP-65
- ATLAS-REQ-74 (FR-74): Atlas shall run the Basilisk population through driver nodes ← ATLAS-CAP-66
- ATLAS-REQ-75 (FR-75): Atlas shall fill the OT identity sources only on opt-in ← ATLAS-CAP-67
- ATLAS-REQ-76 (FR-76): A named Atlas node shall produce the query-plane estate source ← ATLAS-CAP-68
- ATLAS-REQ-77 (FR-77): The Vizro boards shall read the datasets that the pipelines write ← ATLAS-CAP-69
- ATLAS-REQ-78 (FR-78): Atlas shall record its public contract beside the Spec and hold the record to the code ← ATLAS-CAP-73
- ATLAS-REQ-79 (FR-79): Atlas's dashboard shall build and render every page on the `vizro` the lock holds, with no error notification on a page load ← ATLAS-CAP-8
- ATLAS-REQ-80 (FR-80): Atlas shall run its pipelines and its MCP runner on the `kedro` the lock holds, with no deprecated Kedro call ← ATLAS-CAP-9
- ATLAS-REQ-81 (FR-81): Where a PyForge Pipeline Workbench address and token are set, atlas shall report each Kedro run there through the product's client ← ATLAS-CAP-12
- ATLAS-REQ-82 (FR-82): When a Kedro run of atlas starts, atlas shall add one line to a count file of its own, without the workbench ← ATLAS-CAP-12
- ATLAS-REQ-83 (FR-83): Where atlas's pipeline engine is not installed, atlas's CLI shall answer its version, its help and its verb list, and run a verb in `-e pyforge-atlas` or say how to install the engine ← ATLAS-CAP-74
- ATLAS-CAP-1: Atlas shall run each unit of ingestion or compute as a pure function with declared inputs and outputs, ordered by the dependency graph
- ATLAS-CAP-2: Atlas shall keep data-access logic out of node functions and send each credential only to the host it belongs to
- ATLAS-CAP-3: Atlas shall make freshness, resumption and re-fetch decisions in its dataset classes, never in a node
- ATLAS-CAP-4: Atlas shall give the operator scheduled, retried, per-node-budgeted runs to watch, with every entry point on identical machinery
- ATLAS-CAP-5: Atlas shall let upstream release activity pull the pipeline forward incrementally instead of waiting for the next scheduled tick
- ATLAS-CAP-6: Atlas shall run analytical compute, graph traversal and semantic retrieval in the same store, over the same canonical files
- ATLAS-CAP-7: Atlas shall retire the legacy orchestrator only against evidence that a human signed
- ATLAS-CAP-8: Atlas shall define metric logic in exactly one place and route every read surface (page, natural-language query, agent read) through it
- ATLAS-CAP-9: Atlas shall let an authoring or execution agent run a named pipeline and read its dataset without a load-bearing plugin
- ATLAS-CAP-10: Atlas shall move insights, contract violations and policy breaches between the analytical agent and the recipe-authoring agent as structured payloads, never prose
- ATLAS-CAP-11: Atlas shall stop a run on a malformed upstream payload rather than let the payload land in the store quietly
- ATLAS-CAP-12: Atlas shall record lineage and traces so that an operator diagnoses a failure or a slow run without reading source
- ATLAS-CAP-13: Atlas shall give CI one schema-validated artifact and one exit code, so CI never scrapes CLI text
- ATLAS-CAP-14: Atlas shall carry a newly ingested signal to the read surface without renegotiating parity scope or repeating a known measurement error
- ATLAS-CAP-15: Atlas shall run reports and exports as downstream nodes of the rebuild, so a consumer never reads an old one silently
- ATLAS-CAP-16: The intelligence surface of Atlas shall be portable to a browser against a static host
- ATLAS-CAP-17: Atlas's agent crews shall compile, lint, publish and answer over a wiki built from pipeline outputs, without writing pipeline data
- ATLAS-CAP-18: The Workspace shall let an engineer declare one root from which Environments compose from named Features, every Package having an owner (retired, never built)
- ATLAS-CAP-19: The Workspace shall produce one authoritative lock of native and Python packages, with derived exports, an offline bundle and host-scoped credentials (retired, never built)
- ATLAS-CAP-20: The Workspace shall give a developer one command that executes every check CI executes, with pre-commit mirroring a subset (retired, never built)
- ATLAS-CAP-21: The Constitution shall classify every Mandate machine-readably as a Platform Invariant or a Domain Default, naming the clause a violation breaks (retired, never built)
- ATLAS-CAP-22: Every Package shall name a Trusted Committer, with a documented contribution path and enforced branch, commit and merge conventions (retired, never built)
- ATLAS-CAP-23: Every built artifact shall carry a versioned SBOM and a build-provenance attestation, gated on vulnerabilities through one schema-validated Compliance Report (retired, never built)
- ATLAS-CAP-24: Each Domain shall own Data Products layered Raw, Curated and Consumption, with enforced naming, metadata and schema contracts and one reference Domain (retired, never built)
- ATLAS-CAP-25: The platform shall offer each capability available with public network access in Air-Gap Mode, or declare why it cannot (retired, never built)
- ATLAS-CAP-26: The Workspace shall let a developer start, stop and inspect the local stack with single commands, and keep a stable task API (retired, never built)
- ATLAS-CAP-27: The OIDC-authenticated FastAPI endpoint shall check an uploaded `.xlsx` file in a WASI Preview 2 sandbox before any row reaches ingestion (retired, never built)
- ATLAS-CAP-28: `dbt-duckdb` shall transform Bronze into schema-declared Silver and Gold models, with column-level lineage and a failing `dbt test` blocking promotion (retired, never built)
- ATLAS-CAP-29: One W3C trace ID, minted at the browser or API boundary, shall correlate OTel spans and OpenLineage facets across every pipeline stage (retired, never built)
- ATLAS-CAP-30: An automated, non-hollow gate shall prove the WASI validation component reaches nothing beyond its WIT-declared surface, blocking denylisted imports (retired, never built)
- ATLAS-CAP-31: One Pixi toolchain shall build every artifact the pipeline needs, with one security context under Podman and OpenShift Restricted SCC (retired, never built)
- ATLAS-CAP-32: An AQL adapter shall query an Artifactory instance's telemetry, resolving virtual repositories to their backing repositories and aggregating download counts by package name and version
- ATLAS-CAP-33: Adapter results shall join the identity space that Phase C already maintains, so an Artifactory-observed package resolves to the same PyPI or conda-forge identity
- ATLAS-CAP-34: Atlas shall flag a package pulled from Artifactory with no public PyPI counterpart as internal or private
- ATLAS-CAP-35: Atlas shall ship the Artifactory work as the Kedro pipeline `artifactory_downloads`, which follows the phase conventions and writes five Parquet datasets under the data root
- ATLAS-CAP-36: On the Kedro path, a fresh clone shall run the documented Kedro bootstrap on `PYFORGE_ATLAS_DATA_ROOT` without `CONDA_FORGE_ATLAS_DB` or legacy `.claude/data/`
- ATLAS-CAP-37: Atlas shall declare every live source of the inventory verification matrix in `catalog.yml`, fetch it at the dataset layer and materialize it as Parquet
- ATLAS-CAP-38: Kedro ingest of the PURL Associator, OT board, overlays and identity export shall replace the identity script's parallel HTTP and GraphQL fetches
- ATLAS-CAP-39: The inventory scripts shall stop owning public-index fetch and identity join, and orchestrate only ranking, JFROG telemetry, dashboard canvases and optional issue creation
- ATLAS-CAP-40: After bootstrap, the Vizro dashboard shall let operators inspect index health, identity export quality and live-catalog verification coverage through BSL measures over catalog Parquet
- ATLAS-CAP-41: The static Kedro-Viz export shall republish when catalog or dataset code changes, not only on pipeline Python edits
- ATLAS-CAP-42: Vizro shall replace the three Cursor Canvas identity views in parallel, with the same ranked data, and the canvases stay until parity is proven
- ATLAS-CAP-43: Atlas shall materialize every inventory data slice as Kedro Parquet under `PYFORGE_ATLAS_DATA_ROOT`, with one canonical `identity_complete_export.parquet` superseding the merge passes
- ATLAS-CAP-44: Atlas shall first ship a curated catalog of views that mirror the existing CLIs, each a static query rendered as an HTML fragment (retired 2026-09-09)
- ATLAS-CAP-45: Atlas shall layer interactive views (filter, drill, re-sort live) on Bokeh's WebSocket protocol through any chosen ASGI host (retired 2026-09-09)
- ATLAS-CAP-46: Atlas shall keep widget types pluggable behind a registry, where a view declares its query and a widget-type name (retired 2026-09-09)
- ATLAS-CAP-47: Bokeh and Panel asset URLs shall resolve to locally served or mirrored assets, for static fragments and WebSocket apps alike (retired 2026-09-09)
- ATLAS-CAP-48: The query plane shall serve its library face behind one pixi-sourced boot script and raise the HTTP face only when the platform stack is up
- ATLAS-CAP-49: A named downstream plane pipeline shall derive the composed semantic stores that the dashboard pages bind to, leaving the seven closed pipelines sealed
- ATLAS-CAP-50: Atlas shall complete the Vizro page inventory, porting the remaining 19 of 28 CLI pages BSL-routed once the CIS two-spine specs exist
- ATLAS-CAP-51: Atlas shall regenerate the packaging inventory on a clean workspace from live indexes and curated feeds materialized as Parquet, with an inspectable ranking
- ATLAS-CAP-52: Atlas shall give each OT-universe library that lacks an `OT_Issue_URL` one tracking issue, and each ranked row its Mason handoff
- ATLAS-CAP-53: The dataflow shall ingest GitHub-trending Python repos by HTML scrape with a GitHub Search API fallback, and never fail the pipeline on scrape drift
- ATLAS-CAP-54: A classifier node shall join each ingested repo against atlas signals and label it per the tier taxonomy, with a reason on every row
- ATLAS-CAP-55: Atlas shall let an operator or agent query the tiered candidate list read-side, offline-safe and idempotent, as a CLI and an MCP tool
- ATLAS-CAP-56: Atlas shall generalize its discover, triage, tier and package flow from the trending feed to a fixed candidate source, reusing the classifier
- ATLAS-CAP-57: Every surviving candidate of tier 1 or 2 shall pass a health screen before Atlas hands it to the packaging factory, never auto-submitted
- ATLAS-CAP-58: A minimal live Wagtail or La Suite instance shall satisfy the `LaSuiteClient` REST contract, with Bearer-token auth and the four routes the client calls
- ATLAS-CAP-59: A real httpx-backed `Opener`, constructed outside package code, shall replace the mock at the module's sole network seam
- ATLAS-CAP-60: The live acceptance shall be the round-trip and idempotency semantics that `test_lasuite.py` already proves against the mock
- ATLAS-CAP-61: Atlas shall hold, for every repo Warden scans, the history of its declared dependencies across commits, so Warden can see when a vulnerable dependency arrived
- ATLAS-CAP-62: The Kedro-Viz publish workflow shall upload the staged DAG export as the workflow artifact `kedro-viz-export`, with no step that commits or pushes
- ATLAS-CAP-63: The `vizro-static-export` task shall build the Dashboard that `dashboard-dryrun` builds and write one static page per board, plus a board index
- ATLAS-CAP-64: On a fresh data root, `pyforge-atlas-bootstrap` then a plain `pyforge atlas run` shall fill every dataset whose source is public and unauthenticated
- ATLAS-CAP-65: The GitHub, GitLab, Codeberg and registry fetches shall draw their population from the actionable conda-forge universe, not the OT identity subset
- ATLAS-CAP-66: Atlas shall refresh the Basilisk package listing unattended and query its advisories for the conda PURL population through driver nodes
- ATLAS-CAP-67: The OT project board and the staged-recipes PR list shall fetch with `github_token` under `PYFORGE_ATLAS_CREDENTIALED=1`, beside the public identity lists
- ATLAS-CAP-68: A named Atlas node shall write `query_plane_estate_source`, so the estate cache builds from data rather than a test fixture
- ATLAS-CAP-69: The dashboard shall read, from the data root that Kedro writes, the dataset behind each board whose content a pipeline produces
- ATLAS-CAP-70: Atlas shall audit every piece of `kedro-skills` guidance, run pinned against the real project, against its AD-invariants before it lands in `.agents/skills/`
- ATLAS-CAP-71: Atlas shall commit an explicit adopt-or-defer decision on `vscode-kedro`, with its reason, where the next reader finds it
- ATLAS-CAP-72: An operator or agent shall provision every atlas component from conda-forge through `pixi.toml`, scaffolded by `nebi`, on the Python 3.14 floor, including air-gapped
- ATLAS-CAP-73: Atlas's Spec folder shall let a reader who has only that folder name everything that atlas exposes
- ATLAS-CAP-74: Atlas shall install as its front alone, with its pipeline engine as an extra beside it

## Constraints

- **Atlas measures; Warden judges.** An upstream-maintenance signal (OpenSSF-Scorecard class) is a **Warden axis**, never an Atlas gate — Atlas may join and expose it as a feed, but the verdict is not Atlas's to render. `pyforge-warden` already names six axes (hygiene · security · license · currency · provenance · **maintenance**), gating the first four in v1. This is the Charter's *the hand that builds is never the gate that judges* applied to signals: it rules out scoring or thresholding any maintenance metric here. *(Resolved 2026-07-25 from the Warden contract; no operator decision required.)*
- **The DAG is the single source of truth; every orchestration and surface plugin is replaceable glue.** Pipeline structure, node logic, and dataset declarations live only in the Kedro project. The Dagster binding, the MCP plugin, and the semantic-layer binding are thin adapters a single story could swap without touching nodes or catalog — the named exit ramps are recorded. No node, dataset, hook, or MCP module may import the orchestrator's or the plugin's APIs, enforced by an import-direction meta-test shipped with the catalog gate. This is why a single-maintainer plugin is an acceptable dependency and not an existential one.
- **One execution plane.** Budgets (per-node timeout and retry), validation hooks, lineage and trace instrumentation, and profile definitions are declared in run configuration, so every entry point — scheduled job, sensor, MCP trigger, CLI — executes the identical named pipeline with identical machinery; an MCP trigger names a profile explicitly or inherits `maintainer`. **Run admission IS implemented** *(shipped 2026-07-29, Story 10.6, closing `DW-AD23-1` / `AUD-ATLAS-046`; it was correctly recorded as unimplemented between 2026-07-27 and then)*. A dataset has one writing run at a time: `pyforge.atlas.admission.RunAdmissionHooks`, registered in `settings.HOOKS`, takes one OS file lock per output dataset in `before_pipeline_run` and releases in both `after_pipeline_run` and `on_pipeline_error`. Two concurrent triggers of the same dataset set — an MCP trigger racing a CLI run, or two MCP triggers — are rejected without waiting, with a typed error naming the holder, or retried to a finite deadline if the run explicitly asked for a bounded wait (a poll on the lock — no queue, no ordering or fairness guarantee) (`--params admission_wait_seconds=<n>`); they are never interleaved. Granularity is the pipeline's declared output set — concretely `pipeline.all_outputs()`, a deliberate superset that includes in-run intermediates because over-locking fails safe — so genuinely disjoint pipelines still run concurrently. The `in_process` executor in `conf/base/dagster.yml` remains what serializes ops *within* a single run — a different property, and on the Dagster plane a load-bearing one (`DW-AD23-2`). Four boundaries stand: file locks are single-machine (NFS `flock` is unreliable); release on the Dagster plane is process-local, and a *failed* Dagster run releases nothing in-process at all (its `on_pipeline_error` fires in the daemon, not the run worker); because kedro calls `before_pipeline_run` outside its `try` with admission dispatched first, a later before-hook that raises leaves the locks held until the process exits — as does a non-`Exception` exit from the runner, which kedro's `except Exception` does not catch and which therefore reaches neither `on_pipeline_error` nor `after_pipeline_run` — an availability wedge for the long-lived MCP server, not a correctness hole; and unlinking a lock file out from under its holder does not free that holder's flock, so the next acquirer takes a fresh inode at the same path — two writers, silently. That last one is a property of `flock`, not a configuration choice, and `DW-AD23-3` removed the routine way to trigger it: the store is the data tree's SIBLING (`<data_root>.locks`), not its child, so `rm -rf data/` cannot reach it, and a `PYFORGE_ATLAS_LOCK_ROOT` that would put it back inside is refused. Admission's first-dispatch position is enforced by `@hook_impl(tryfirst=True)`, not by its place in the `settings.HOOKS` tuple, which entry-point plugins would otherwise outrank.
- **No data-access logic in a node body, ever.** Sources, outputs, credentials, endpoints, and physical layout are catalog concerns; nodes are pure functions taking and returning dataframes. Credentials attach to a dataset's destination host only. Nodes carry no retries, no backoff, and no checkpointing — those are dataset and orchestrator concerns.
- **Offline degradation is skip-and-mark-stale, never raise.** When its endpoint is unreachable, an external-source node skips, **keeps the last-good dataset intact** (it never writes an empty dataset over it), and stamps a machine-readable staleness marker in dataset metadata. Consumers surface the marker and apply the freshness contract: data stale beyond its bound degrades the affected read or policy axis to `indeterminate`, never a silent pass. The consumer profile is fully offline by design. New external sources bind the standard rate-limit discipline: concurrency cap, `Retry-After` plus jittered backoff, remaining quota surfaced to the schedule.
- **New-signal datasets are additive riders and are excluded from the parity gate.** Parity compares legacy-surface outputs only; the conda-native vulnerability, velocity, and migration-readiness datasets are never parity-gated, and a parity delay does not block them. Their correctness is held instead by fixture-enforced binding guards — one per measured failure mode. The three riders and their pinned failure modes: `signals.md`.
- **Velocity qualifies on a 90-day window and computes against first availability.** A version-unchanged package whose upstream release is older than 90 days is excluded (`release_lag_qualifies = false`) — the guard against the false "half the channel is behind" reading. Lag is computed against the **minimum per-build repodata timestamp** for the matched version, never the latest upload, so a rebuild of the same version inside the window cannot shift the measurement. Both failure modes are fixture-pinned.
- **`version_status.v2.json` is deliberately excluded** from the migration-readiness ingest. Readiness is driven by the upstream `status/` category lists plus per-migration detail, so a new upstream migration requires zero code change; the aggregate file is not a source, and `not-in-tracker` membership is always labeled **inferred**, never reported as confirmed tracker status.
- **Seven closed domain pipelines; the producer owns the dataset.** The pipeline set is fixed. Each dataset has exactly one producing pipeline; a new signal joins its assigned pipeline, never a new ad-hoc one. Two pipelines writing one dataset is the failure this rules out. Allocation, every declared TTL, and the two freshness clocks: `catalog-contract.md`. *(Amended 2026-11-11, Story 46.2: 'fixed' binds the migration surface, as spine AD-3 reads it. The closed set is the seven sealed domain pipelines; five governed additions (`upstream_discovery`, `artifactory_downloads`, `semantic_packages`, `query_plane_cache`, `catalog_index`) are registered beside them, each entered through its own chain, and each dataset still has one producing pipeline (ATLAS-CAP-1).)*
- **One store, one engine.** Partitioned Parquet is canonical and DuckDB is the only compute, graph, and vector engine — no separate graph, vector, or dataframe engine is reintroduced, and no dual store survives. Performance claims stay honestly scoped: incremental re-materialization is the headline; cold-start is benchmarked, never promised.
- **The legacy behavioral contracts bind the ports.** The shipped, fixture-guarded behaviors port intact with their fixtures green — the two-layer query-cost gate, the single-worker token bucket, provenance discipline on download sources, the serial gate, dedicated-feedstock attribution, no-clobber writeback, the KEV overlay and score-type unwrap, the `cfe:*` namespace and channel qualifier (never stripped), percentile normalization, view-validity discipline, and the single-write-path property. A story instruction never overrides these. The per-phase port map and the four contracts most often misread: `signals.md`.
- **The semantic layer is the single translation interface.** Metrics and dimensions are declared once; read surfaces consume them and never write raw SQL against the store. Catalog dataset passthrough for agent reads is not a metric surface and computes nothing. MCP tool bodies carry no metric or business logic — metric semantics live in exactly one place per era, with the parity gate anchoring the handover.
- **Validation is validator-agnostic and version-capped by policy.** Inline dataframe contracts are the primary layer; the boundary validator participates only behind the same hook and only at its pinned version — the cap is a policy statement, not merely a pin, and no story may depend on features above it. The validator-integration plugins are banned. A contract violation raises a native exception; the policy gate fails with identical semantics.
- **One frozen exit-code convention, one report producer.** Exit 0 pass / 1 policy-fail / 2 error over the closed enum `{0, 1, 2, 130}`, with `indeterminate` projecting to 1, everywhere a CLI or gate exits. The compliance report is Warden's four-axis schema **unmodified and consumed by import** through an optional extra — never a vendored copy, so drift is impossible by construction. Exactly one terminal node assembles every report; upstream pipelines produce inputs and never assemble. Absent the extra, the gate node fails with an explicit install hint while every other pipeline runs. *(Amended 2026-11-11, Story 46.2: one exception, attended only. The La Suite bring-up script `tools/lasuite_bringup.py` (ATLAS-CAP-58..ATLAS-CAP-60) returns 0 to 4: 0 only after it reached the CMS, 1 not configured, 2 a CMS failure or an HTTP client it could not build, 3 nothing pushed, 4 an unreadable or unwritable wiki tree; `tests/unit/factory/test_lasuite_live_rehearsal.py` pins each.)*
- **Exactly one cross-package code edge, and it points one way.** This project may depend on `pyforge-warden` only through the optional gate extra; `pyforge-warden` never imports this package. Warden's consumption of atlas *data* is data-level and optional-if-present. Both tools install and run independently.
- **Gates are fixtures, never credentials — and are never weakened.** Every wave's first deliverable is its own deterministic gate; all gates are fixture-based, non-credentialed, run frozen, and live in the tracked test tree, never in the gitignored runtime data directory. The verify set grows and never shrinks. Gates are never weakened, removed, or demoted from attended to unattended to raise the autonomy share — attended boundary events are features, not friction. Credentialed runs are attended-only. The enumerated set — what each gate proves and what each refuses to do: `gate-contract.md`.
- **Public sources live by default; credentials only on the operator's opt-in** *(2026-10-18)*. A dataset whose source is public and unauthenticated fetches live in a plain run. A request that carries a credential runs only when the operator sets `PYFORGE_ATLAS_CREDENTIALED=1` for that run; no gate, loop path or CI job sets it, so with it unset no request carries a credential. Gates stay fixture-based and network-free. *(Amended 2026-11-01, Story 35.5 and operator ruling 2026-11-01: the rule holds whichever state `pyforge.atlas.live_vcs_universe` reads; a staging or production run that means a credentialed request sets the switch explicitly for that run.)* *(Amended 2026-11-11, Story 46.2: 'live by default' is the dev default. A public refresher wired from Story 34.4 on fetches only with `pyforge.atlas.live_public_sources` on: the tree default is off, the dev and staging overlays set it on (an unset `PYFORGE_ENVIRONMENT` resolves to dev), production reads it off, and a missing or unreadable flag tree reads off. The fetches wired before it, the three core sources, the CISA KEV, EPSS and CWE feeds and ATLAS-CAP-65's VCS and registry fetches do not read it (ATLAS-CAP-64, ATLAS-CAP-65).)*
- **Pipeline snapshots are advisory, never authoritative for authoring.** Before acting, the recipe-authoring loop re-verifies live; no surface may position its datasets as a substitute for that check, and payloads feeding authoring decisions carry their build timestamp.
- **The factory layer consumes; it never writes atlas data.** Wiki and CMS components read pipeline outputs through the catalog and semantic layer and write only the wiki tree and the CMS; wiki outputs carry their source datasets' staleness markers forward, so republication never launders freshness.
- **Scope is closed at the committed source set.** New external data sources beyond the committed set are out of the migration's universe; candidate feeds are recorded, never committed, and promotion requires measured evidence becoming a requirement and a story. Static seeds, template trees, live authoring-time fetches, and user-supplied inputs are declared **inputs**, never pipeline products.
- **Identity and format conventions are fixed and non-negotiable.** Conda purls carry the channel qualifier; the `cfe:*` property namespace is preserved; versions compare by PEP 440; percentiles are stored on one scale; all timestamps normalize to epoch seconds **at the dataset boundary** (millisecond repodata values convert once). Canonical join keys are `conda_name` (plus feedstock attribution where it applies), `pypi_name`, and `(conda_name, advisory_id)`; the name-mapping dataset is the only bridge; **purls are interchange identity and never internal join keys**. Full identity table: `catalog-contract.md`.
- **Dataset schema evolution is additive-first.** New columns are nullable; a breaking change to a persisted dataset requires, in the same story, a catalog version note plus a migration node or re-materialization plus updated contracts and fixtures. No global schema-version constant returns.
- **Three degradation markers, never interchanged:** `stale` (dataset freshness) · `unresolved` (a resolver could not run) · `not-applicable` (nothing existed to assess). The policy mapping is fixed: `not-applicable` reports not-applicable; `unresolved` or stale-beyond-contract routes to `indeterminate`. Full projection and the Warden boundary: `degradation-contract.md`.
- **Conda-forge-only, pixi-managed, py3.14-floored provisioning.** Every component is conda-forge-sourced, pixi-managed, and scaffolded by the project generator; no standalone binaries and no JVM. Two PyPI-sourced components are **recorded exceptions** with packaging them as a candidate task — no further PyPI additions without the same recorded treatment. The package ships its own lean environment so loop worktrees never materialize the repo's fat environment, and any dependency change updates the library catalog in the same change.
- **Tracked config versus local config is a hard boundary.** Base configuration is tracked; local configuration holds credentials and is gitignored. Explicit environment or run-config always beats a profile default.
- **This Spec governs its code surface.** A change under the declared surface that does not move this Spec's memlog is a checker finding — the migration's code cannot drift out from under its contract. Behavioral change flows through this project's BMAD chain (stories, correct-course), and the chain companions above carry the per-requirement detail this contract compresses.
- **Conda-forge work inside this surface is skill-governed.** Any story touching recipe code or the packaging skill invokes the `conda-forge-expert` skill, and an effort closes with its retrospective — the repo's standing Rules 1 and 2, which this contract does not override.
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

## Boundaries

- Non-goal: **A public, versioned API tier** — access is agent-mediated (MCP + `a2a`) and no HTTP surface exists. **Deferred, not refused**: it is committed as a real future capability, tracked as **DC-1** in the PRD § 6.4. Non-goal *for this scope*, not forever.
- Non-goal: **Live production bring-ups** — Dagster daemon, PostgreSQL servers and an RWX-capable storage class, live Wagtail, agno LLM synthesis, and the production `vss` retriever each ship a seam and run against local/embedded defaults. *(Storage kind re-pointed 2026-09-09, batch § 2.3 C16 / row atlas-B6: this line read "MinIO/PostgreSQL servers", a phrase inherited from atlas's own DW-H1 ledger heading rather than chosen here. `docs/dreams/pyforge-unifying-strategy.md:406-408` — "No MinIO as a fourth core kind", re-affirmed 2026-09-05. The Non-goal itself is unchanged: this Spec provisions no servers.)* Tracked as **DC-2…DC-6** in the PRD § 6.4. *(Each was properly deferred at build time — `DW-C1-1`/`DW-G3`, `DW-H1`…`DW-H4`. The live Tier-3 ledger is truncated to 9 and gitignored, but the complete set of **52** is consolidated and tracked at `planning-artifacts/deferred-work-ledger.md`; DC-2…DC-6 are the contract-level re-statement of the six that outlived the migration.)*
- Non-goal: **A separate graph, vector, or dataframe engine** — one engine, by decision, not by omission.
- Non-goal: **Continued SQLite and hand-rolled checkpoint-table orchestration.**
- Non-goal: **Standalone binaries or JVM dependencies**, and any non-conda-forge provisioning path outside the two recorded exceptions.
- Non-goal: **An alternative agent framework** — the BMAD method governs execution.
- Non-goal: **New external data sources beyond the committed set**, and any candidate-feed promotion without measured evidence. Do not ship "more sources" to look busier.
- Non-goal: **A metadata backend swap to the upstream GraphQL API** (a recorded hook only, for the deferred full yanked-status detection).
- Non-goal: **A public OSV-format export feed and public dashboard productization** — demand is feeds over pages; the single factory-status page is the intentionally narrow public surface and does not grow.
- Non-goal: **Enterprise manifest generation as a deliverable** — the graph enables it; this does not build it.
- Non-goal: **Spreadsheet tabs and project boards as SBOM-intake formats.**
- Non-goal: **Building the compliance-report schema** — it is Warden's contract, consumed by import.
- Non-goal: **Rewriting the recipe-authoring skill itself.**
- Non-goal: **Chasing cold-start wall-clock**, raising the autonomy share by weakening gates, growing the signal count for its own sake, or growing dashboard breadth — the four standing anti-metrics.
- Non-goal: **Live authoring-time fetches as pipeline data** — transactional by nature, and pipeline snapshots never substitute for the authoring loop's live re-verification.
- Non-goal: **The upstream-discovery surface** — trending and org-audit ingestion is a separate Spec in this project (`spec-upstream-discovery`) and was never absorbed into this migration's stories.
- Non-goal: **A unified observation view** across the loop TUI, the BMAD artifact dashboards, and the pipeline UIs — three deliberately unjoined planes.
- Non-goal: Unity is not an Internal Developer Portal — no catalog UI, no service-discovery portal; it emits catalog-consumable facts, an adopter running Backstage integrates rather than migrates.
- Non-goal: Unity is not a build-graph engine — no attempt to out-cache Pants, Bazel, or Nx on fine-grained caching or remote execution; orthogonal and unwinnable.
- Non-goal: Unity does not maintain a second registry of truth — manifests are the source; catalogs, ownership maps, and portal feeds are all derived.
- Non-goal: Unity is not a product to be sold — it is a platform an enterprise runs.
- Non-goal: Unity does not replace a Domain's judgement about its own data models — global interoperability concerns are Platform Invariants, local modelling is a Domain Default.
- Non-goal: Unity does not target SLSA Build L3 in v1 — L1 mandatory, L2 goal; L3 needs hardened builders, deferred.
- Non-goal: Unity does not perform data-content inspection in v1 — Data Classification is enforced at the configuration boundary only (which datastore, which network), not content-level PII detection/masking/deletion.
- Non-goal: Unity is not a general-purpose polyglot monorepo — Python-first by mandate.
- Non-goal: Bootstrapping new Unity instances — depends on `pyforge-genesis`, unbuilt; a v2 dependency.
- Non-goal: Local Kubernetes development — the required cluster tool isn't available through the mandated channel on every platform; the intake root's documented stub stands.
- Non-goal: A general-purpose Wasm-sandboxing framework for arbitrary third-party logic — the WASI boundary in v1 is scoped exclusively to the Excel-upload validation step.
- Non-goal: Running `dlt`, `dbt`, or DuckDB itself inside a WASI Preview 2 sandbox — blocked at the DuckDB-dependency level per the technical research, not a scoping choice to revisit without new upstream evidence.
- Non-goal: Apache Arrow buffers as the host↔WASI-component interchange format — deferred pending a confirmed `pyarrow`-in-WASI path or an Arrow-maintained WASM/WASI interchange primitive.
- Non-goal: A browser-side query/dashboard surface onto Gold tables — v2, would reuse the `pyforge-atlas` G1 DuckDB-WASM/Pyodide pattern directly rather than reinvent it.
- Non-goal: A general ingestion platform for arbitrary source types — Excel upload is the only ingestion path in v1.
- Non-goal: Multi-tenant Unity Data Stack platform integration — a kinship, not a v1 commitment.
- Non-goal: Migration to `dbt Fusion` (the Rust engine) — blocked until it gains a DuckDB adapter; a watch item, not scheduled.

## References

- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/prd-pyforge-atlas-2026-07-17/
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/architecture-pyforge-atlas-2026-07-17/
- companion — signals.md
- companion — catalog-contract.md
- companion — degradation-contract.md
- companion — gate-contract.md
- companion — constitution-provenance.md
- companion — live-sources.md
- companion — catalog-sources.md
- companion — glossary.md
- companion — tier-taxonomy.md
- companion — complete-export-contract.md
- companion — contract.md
- companion — capabilities-pyforge-atlas/capabilities-pyforge-atlas.md

## Notes

- Converted from `_bmad-output/program-pyforge/tickets/initiative-pyforge-atlas/` by `scripts/bmad_v7_convert.py` (steward Story 164.3); the v6 tracking sources are in `archive-v6/`.
- Dropped: ATLAS-REQ-23, ATLAS-REQ-24, ATLAS-REQ-25, ATLAS-REQ-26, ATLAS-REQ-27, ATLAS-REQ-28, ATLAS-REQ-29, ATLAS-REQ-30, ATLAS-REQ-31, ATLAS-REQ-32, ATLAS-REQ-33, ATLAS-REQ-34, ATLAS-REQ-35, ATLAS-REQ-36, ATLAS-REQ-37, ATLAS-REQ-38, ATLAS-REQ-39, ATLAS-REQ-40, ATLAS-REQ-41, ATLAS-REQ-42, ATLAS-REQ-43, ATLAS-REQ-44, ATLAS-REQ-45, ATLAS-REQ-46, ATLAS-REQ-47, ATLAS-REQ-48, ATLAS-REQ-49, ATLAS-REQ-50, ATLAS-REQ-51, ATLAS-REQ-52, ATLAS-REQ-53, ATLAS-REQ-54, ATLAS-REQ-55, ATLAS-REQ-56, ATLAS-REQ-57, ATLAS-REQ-58, ATLAS-REQ-59, ATLAS-REQ-60 — the Unity Data Stack satellite these FR-23 to FR-60 requirements came from is retired and was never built, so their text binds nothing (PRD `prd-pyforge-atlas-2026-07-17.md` line 3654, "Retire both", 2026-11-10); operator ruling 2026-12-19 (dt), 'Dropped (Recommended)', recorded on `docs/dreams/pyforge-steward.md`.
- Assumption: The 2026-07-18 migration's story set was **complete** at 32 of 32; the station has added epics since, so this contract is written in the present tense as a standing description of what Atlas is, not a plan for building it, and each capability's marker says what is built, open or retired.
- Assumption: The stack bets remain current: a 2026-07-25 currency review found every component actively maintained with no deprecations. The orchestration binding's single-maintainer bus factor is a confirmed **watch item**, not an active problem — the recorded exit ramps are the standing mitigation, and the replaceable-glue constraint is what makes them cheap.
- Assumption: Scope discipline — conda-forge-only, one operator plus an agent workforce — is a deliberate design choice validated against the general-purpose cross-ecosystem comparables, not a gap. Those platforms are architectural reference points only; Atlas is internal and non-commercial.
- Assumption: Several capabilities ship their **decision logic and seams** with live bring-up deliberately deferred and recorded: the persistent orchestration daemon, the object-store and database servers behind the factory layer, the live CMS transport, agent-LLM synthesis in the crews, and the production embedding retriever. Each is injectable, offline by default, and gated by fixtures — the contract is that the seam exists and defaults safe, not that the service is running.
- Assumption: The prototype DAG mirror inside the surface is **generated, not hand-maintained**; it moves only when the real pipeline structure moves, which is exactly when this contract should move too.
- Assumption: **Pixi-primary lock architecture:** the Workspace Lock (`pixi.lock`) is authoritative; `pylock.toml` is a derived PEP 751 export; offline deployment uses `pixi-pack`/`pixi-unpack`. Conda-native resolution is the differentiator and the alternative (PDM/PEP-751-primary) would discard it. This is the architecture's resolution (AD-25) but see § Open Questions (satellites) — it still needs explicit human ratification.
- Assumption: V1 targets SLSA Build L1 mandatory, L2 (signed provenance from a hosted build platform) as the goal; L3 is out of scope.
- Assumption: V1 delivers the Domain pattern plus one worked reference Domain (`customer`); the remaining ten Domains are adoption work, not build work — see § Open Questions (satellites), this changes MVP effort by an order of magnitude if wrong.
- Assumption: Data Classification is enforced at the configuration boundary; content-level inspection is deferred to v2.
- Assumption: Primary Python targets are 3.13 and 3.14; 3.12 is legacy-only; 3.15 (2026-10-01) must be planned for inside this horizon.
- Assumption: Python 3.12 is chosen as a conservative stability floor for host/pipeline processes, even though nothing in the pinned dependency set (`dlt`/`dbt-core`/`dbt-duckdb`/`duckdb` all support through 3.14) forces it — revisitable.
- Assumption: Marquez's actual deployed image/version needs re-verification at implementation time; its last GitHub release tag (0.50.0, 2024-10-24) is stale relative to active repo development, and Marquez ships primarily via Docker/Maven rather than GitHub release tags.
- Assumption: No cost ceiling, no air-gap-routing detail beyond the general `enterprise-airgap` posture, and no SLA/RTO/RPO commitment is stated in the founding Dream or brief; none should be assumed by downstream work until resolved.
- Decision: 2026-12-26 — canonical alignment: the ticket's lines take the ruled names; the memlog holds the decision.
