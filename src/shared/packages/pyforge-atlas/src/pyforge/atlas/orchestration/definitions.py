"""Dagster ``Definitions`` for the migrated conda_forge_atlas orchestrator (Story C1, FR-6).

This module (``pyforge.atlas.orchestration.definitions``) is the **replaceable
orchestration glue** (AD-1 / AD-6): it is the only module in ``pyforge.atlas``
permitted to import ``dagster`` / ``kedro_dagster``. The subpackage is named
``orchestration`` (not ``dagster``) to avoid shadowing the top-level
``dagster`` dependency. It compiles the Kedro project into Dagster via
:class:`kedro_dagster.KedroProjectTranslator` and layers on the four things
kedro-dagster does not provide natively but Story C1 requires:

1. **Schedules** encoding the ``guides/atlas-operations.md`` cadence table
   (:data:`SCHEDULED_JOBS` + :data:`BOOTSTRAP`), each targeting a node-subset
   job of the migrated DAG.
2. **Three bootstrap profiles** (maintainer / admin / consumer) as named run
   configs with the guide's override precedence — explicit run-config/env beats
   profile defaults (:func:`resolve_profile_config`).
3. **Retry policy + observability tags** so runs/retries surface in the UI.
4. **Per-node timeouts** — every op carries its OWN ``dagster/max_runtime``
   budget (:data:`NODE_TIMEOUTS`), where conda-forge-expert's ``bootstrap_data.py`` puts one
   ``1800s`` ``conda_forge_atlas_core`` monolithic timeout over its core phases.

AD-23 — ONE execution plane: the ops are kedro-dagster's translated ops, which run
each Kedro node through the ``kedro_run`` resource and fire the project's
``settings.HOOKS`` around them; this glue only *wraps* that plane (subset, tag,
schedule) — it never adds a second one. (Precisely: kedro-dagster calls ``Node.run()``
directly and invokes the hooks itself from dedicated ops, so what the three planes
actually share is the kedro HOOK MANAGER, not ``KedroSession.run``.)

The base job uses the ``in_process`` executor declared in ``conf/base/dagster.yml``,
which serializes ops *within* a single run — that alone is still **not** cross-run
admission. Cross-run admission is now enforced UPSTREAM of the executor, by
``pyforge.atlas.admission.RunAdmissionHooks`` registered in ``settings.HOOKS``
(Story 10.6, closing ``DW-AD23-1`` / audit ``AUD-ATLAS-046``): one OS file lock per
output dataset, taken in ``before_pipeline_run``, so a second run over an overlapping
output set is rejected — or, with an explicitly requested bounded wait, retried to a
finite deadline (a poll, NOT an ordered queue) — before
any node executes. Because it rides the hook manager, it covers the CLI and the MCP
``run_*`` tools, and the Dagster plane wherever kedro-dagster's two hook ops run. No job this
module defines holds those ops (see ``build_definitions``), so today it covers no Dagster run
of an atlas job (``DW-atlas-6-3``). Two caveats live with it for the day one does, both recorded in
``admission.py``: the ``in_process`` executor is load-bearing here (a multiprocess
executor would exit the hook op's subprocess and drop the lock before the first node
ran), and release on this plane is process-local (``DW-AD23-2``).

Dagster's own run queue is not wasted by this. Once ``DW-C1-1``'s daemon lands,
``QueuedRunCoordinator`` remains a complementary nicety for Dagster-originated runs;
the hook-level lock stays the actual safety property for MCP and CLI triggers, and for a
Dagster run from the day a job holds the hook ops (``DW-atlas-6-3``).

**Offline / dryrun**: building these definitions performs NO network IO — the
Kedro catalog datasets take injected fetchers that default to offline (Wave B),
and the ``local`` env resolves only placeholder credentials. The
``dagster-dryrun`` gate (``tests/unit/orchestration/test_definitions_dryrun.py``) imports
this module, builds :data:`defs`, and asserts schedules enumerate + jobs
resolve + each op has an independent timeout — with NO live execution.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path
from typing import TYPE_CHECKING

import dagster as dg

if TYPE_CHECKING:
    from dagster._core.definitions.unresolved_asset_job_definition import UnresolvedAssetJobDefinition
from kedro_dagster import KedroProjectTranslator
from pyforge.core.flags import read_boolean

from pyforge.atlas.factory.crews import CompileCrew, LintCrew
from pyforge.atlas.factory.wiki import WikiLayout, scaffold_wiki
from pyforge.atlas.orchestration.event_source import (
    EventSource,
    evaluate_events,
    offline_event_source,
)
from pyforge.atlas.orchestration.fleet_inventory_sensor import (
    FLAG_KEY as DEPENDENCY_HISTORY_SENSOR_FLAG,
)
from pyforge.atlas.orchestration.fleet_inventory_sensor import (
    InventorySource,
    evaluate_fleet_inventory_from_raw,
    offline_fleet_inventory_source,
)
from pyforge.atlas.orchestration.wiki_events import (
    WikiScanDecision,
    evaluate_raw_scan,
    scan_raw_docs,
)

# --------------------------------------------------------------------------- #
# Kedro project location (this package's project root — has conf/, settings.py,
# pipeline_registry.py). Resolved from THIS file so it is cwd-independent.
# --------------------------------------------------------------------------- #
PROJECT_PATH = Path(__file__).resolve().parents[4]

# The Kedro env used to translate. ``local`` layers conf/local/credentials.yml
# (placeholder stubs) on top of ``base`` so credential-scoped catalog entries
# resolve offline; overridable via KEDRO_ENV for real deployments.
DEFAULT_ENV = os.environ.get("KEDRO_ENV", "local")

# --------------------------------------------------------------------------- #
# Phase -> node(-op) mapping.
#
# kedro-dagster names each op after its Kedro node (``format_node_name`` is the
# identity for these already-valid names). Phases span pipelines; a cadence job
# is an op-subset of the single migrated ``__default__`` DAG, so cross-pipeline
# phases (E+J+M) compose without a procedural driver (FR-2 / AD-3).
# --------------------------------------------------------------------------- #

# Phase P (PyPI monthly downloads via BigQuery) — admin-config-only, NEVER on a
# default schedule (AC-6). Credentialed + attended (NFR-2). It is reachable
# ONLY through the :data:`PHASE_P_JOB_NAME` job under the ``admin`` profile;
# the weekly ``bootstrap_data`` job EXCLUDES it by construction.
PHASE_P_OPS: tuple[str, ...] = ("fetch_pypi_downloads",)
PHASE_P_JOB_NAME = "phase_p_pypi_downloads"

# Cadence schedules encoding guides/atlas-operations.md § "Cron schedules".
# Each entry: (job_name, [ops], cron, cadence_label, phase_label).
SCHEDULED_JOBS: tuple[tuple[str, list[str], str, str, str], ...] = (
    # daily
    (
        "phase_f_anaconda_downloads",
        ["compute_downloads", "compute_version_download_history"],
        "0 3 * * *",
        "daily",
        "Phase F (anaconda.org download counts)",
    ),
    (
        "phase_h_pypi_versions",
        ["fetch_pypi_current_versions", "snapshot_pypi_serials"],
        "0 3 * * *",
        "daily",
        "Phase H (PyPI current versions / behind-upstream)",
    ),
    (
        "phase_g_vdb_summary",
        # Story 37.5: each summary appends its snapshot, and the cve-watcher's diff follows it
        ["summarize_vdb_vulns", "snapshot_vulnerability_rollup", "diff_vulnerability_snapshots"],
        "0 4 * * *",
        "daily",
        "Phase G (vdb risk summary — runs after vdb-refresh)",
    ),
    (
        "phase_e5_archived_feedstocks",
        ["detect_archived_feedstocks"],
        "0 3 * * *",
        "daily",
        "Phase E.5 (archived feedstocks via GraphQL)",
    ),
    (
        "phase_k_vcs_upstream",
        ["track_upstream_versions"],
        "0 3 * * *",
        "daily",
        "Phase K (VCS upstream — GitHub/GitLab/Codeberg)",
    ),
    (
        "phase_l_registries",
        ["track_registry_versions"],
        "0 3 * * *",
        "daily",
        "Phase L (npm/CRAN/CPAN/LuaRocks/crates/RubyGems/NuGet/Maven)",
    ),
    # every 6h
    (
        "phase_ejm_cfgraph",
        ["enrich_maintainers", "build_dependency_graph", "compute_feedstock_health"],
        "0 */6 * * *",
        "6h",
        "Phase E + J + M (cf-graph cached pull: maintainers, dep graph, health)",
    ),
    # hourly
    (
        "phase_n_live_health",
        ["fetch_live_health"],
        "0 * * * *",
        "hourly",
        "Phase N (live GitHub CI / issues / PRs — per maintainer)",
    ),
    # weekly refresh assets
    (
        "refresh_assets",
        [
            "refresh_vdb_store",
            "refresh_osv_offline_store",
            "export_pypi_conda_map",
            "refresh_vcs_github_store",
            "refresh_vcs_host_stores",
            "refresh_vcs_registry_stores",
            # Story 21.4 — the three weekly Tier-1 discovery-store triggers (single
            # writers of discovery_anaconda_dist_2026x_raw / discovery_basilisk_packages_raw /
            # discovery_aoss_premium_python_raw); without them here only the whole-DAG
            # bootstrap job would ever refresh those stores (review-pass 1).
            "refresh_anaconda_dist_2026x",
            "refresh_basilisk_packages",
            "refresh_aoss_premium_python",
            # Story 21.5 — the weekly Tier-2 discovery_about_maintainers_raw trigger
            # (single writer); without it here only the whole-DAG bootstrap job
            # would ever refresh that store (same gap Story 21.4's review-pass 1
            # fixed for its own siblings, above).
            "refresh_about_maintainers",
        ],
        "0 1 * * 0",
        "weekly",
        "refresh assets (vdb-refresh / update-cve-db / update-mapping-cache / "
        "GitHub+GitLab+Codeberg+registry live-fetch stores, Story 21.2 / "
        "Tier-1 discovery stores, Story 21.4 / Tier-2 discovery stores, Story 21.5)",
    ),
    (
        "upstream_discovery_trending",
        ["refresh_trending_candidates"],
        "0 5 * * *",
        "daily",
        "CAP-1 (GitHub-trending discovery ingest — Story 13.1, FR-64)",
    ),
)

# Weekly "everything" bootstrap = the whole migrated DAG EXCEPT Phase P.
# Story 34.14 (CAP-64): the DAG is the translated ``__default__``, which leaves out
# ``pipeline_registry.NAMED_RUN_ONLY_PIPELINES`` (``query_plane_cache``, ``universal_sbom``), so this job
# carries none of their ops; :data:`NODE_TIMEOUTS` keeps their budgets for a run that names them.
BOOTSTRAP_JOB_NAME = "bootstrap_data"
BOOTSTRAP_CRON = "0 2 * * 0"  # weekly, Sunday 02:00

# --------------------------------------------------------------------------- #
# Per-node timeouts (seconds) — each op's OWN budget (AC-4).
#
# This DICT stands where conda-forge-expert's ``bootstrap_data.py`` has one 1800s ``conda_forge_atlas_core``
# monolithic timeout. Two things replace the monolith, and it matters which does
# what (Reviewer-A F2 — do not overclaim runtime enforcement):
#
#  1. STRUCTURAL (here): instead of ONE timeout wrapping every phase, each node
#     carries an INDEPENDENT ``dagster/max_runtime`` tag — there is no single
#     job/run-level timeout anywhere (``test_timeouts_are_not_a_single_monolith``).
#     NB: ``dagster/max_runtime`` is Dagster's run-monitoring tag, enforced by the
#     daemon at LIVE bring-up (DW-C1) — at dryrun it is a structural budget, not a
#     runtime guard. Per-op *runtime* capping is deferred with the bring-up.
#  2. OPERATIVE ISOLATION (schedules): a cold Phase-R overrun cannot abort Phase
#     F/K/N because those run as SEPARATE scheduled jobs (see SCHEDULES) — Phase R
#     (``enrich_pypi_intelligence``) has no schedule and rides only the weekly
#     ``bootstrap_data`` run. That job separation, not the tag, is what guarantees
#     F/K/N are untouched by an R overrun today.
#
# Values are grounded in the atlas-operations.md warm/cold cost notes (Phase R's
# cold 5,000-candidate JSON pull is ~15 min -> its own 1800s; the cheap
# ingest/report nodes are ~30s-5m). Every migrated node appears here explicitly so
# "each op has its own timeout" is true by construction, not by a shared default.
# --------------------------------------------------------------------------- #
NODE_TIMEOUTS: dict[str, int] = {
    # -- core -------------------------------------------------------------- #
    "enumerate_conda_packages": 600,
    "enumerate_anaconda_main_packages": 300,  # Story 21.4 — Anaconda main channeldata materializer
    "attribute_feedstocks": 300,
    "detect_latest_status": 300,
    "compute_downloads": 600,  # Phase F
    "compute_version_download_history": 600,  # Phase I (rides F fetch)
    "build_dependency_graph": 600,  # Phase J
    "compute_feedstock_health": 300,  # Phase M
    # -- pypi_intelligence ------------------------------------------------- #
    "map_pypi_conda": 600,  # Phase C (+ D's name coincidence; loads the cf-graph, Story 34.11)
    "match_source_urls": 600,  # Phase C.5
    "enumerate_pypi_universe": 900,  # Phase D
    "fetch_pypi_current_versions": 900,  # Phase H
    "snapshot_pypi_serials": 300,  # Phase D serial snapshot
    "fetch_pypi_downloads": 1800,  # Phase P (BigQuery, admin-only)
    "flag_cross_channel": 300,  # Phase Q
    "enrich_pypi_intelligence": 1800,  # Phase R (cold ~15m — its OWN budget)
    "score_pypi_readiness": 600,  # Phase R scoring
    "export_pypi_conda_map": 120,  # update-mapping-cache export shim
    "classify_mapping_gap": 300,  # Story 37.9 — the mapping gap over ~920k PyPI names, in memory
    "refresh_pypi_json_store": 1800,  # Story 27.2 — bounded live fan-out refresh
    "refresh_discovery_homebrew_store": 600,  # Story 23.1 — one public index GET each (Story 34.5)
    "refresh_discovery_nixpkgs_store": 600,  # Story 23.1 — 10 MB brotli, 403 MB byte scan (34.5)
    "refresh_discovery_spack_store": 600,  # Story 23.1
    "refresh_discovery_debian_store": 600,  # Story 23.1
    "refresh_discovery_fedora_store": 600,  # Story 23.1
    "flag_tier3_channels": 120,  # Story 23.1 (pure in-memory pivot, no network)
    "assemble_and_gate": 600,
    "compose_semantic_packages": 300,
    "extract_estate_to_cache": 600,
    "run_dependency_hygiene": 300,
    # -- vulnerability ----------------------------------------------------- #
    "refresh_vdb_store": 5400,  # vdb-refresh (~16m cold) + the per-version extract (Story 34.7)
    "refresh_osv_offline_store": 600,  # update-cve-db
    "ingest_cisa_kev": 300,
    "ingest_epss": 300,
    "ingest_cwe_catalog": 300,
    "summarize_vdb_vulns": 300,  # Phase G
    "snapshot_vulnerability_rollup": 120,  # Story 37.5 — stamp the rollup, append it to the store
    "diff_vulnerability_snapshots": 300,  # Story 37.5 — the cve-watcher's diff of two snapshots
    "per_version_vulns": 900,  # Phase G'
    "refresh_basilisk_population": 900,  # Story 36.1 — ~35 querybatch POSTs (credentialed)
    "ingest_basilisk_advisories": 600,  # FR-19
    "refresh_basilisk_details": 1800,  # Story 36.1 — one GET per matched advisory
    "fetch_basilisk_details": 600,  # FR-19
    # -- vcs_health -------------------------------------------------------- #
    "refresh_vcs_github_store": 10800,  # Story 35.3 — Phases K, N, E.5 (~1,400 POSTs); live 2026-10-18: K 32 min, N 1 h 54 min one at a time (39 min of it Retry-After waits)
    "refresh_vcs_host_stores": 900,  # Story 21.2 — GitLab + Codeberg refresh
    "refresh_vcs_registry_stores": 900,  # Story 21.2 — 8-registry refresh
    "enrich_maintainers": 300,  # Phase E
    "detect_archived_feedstocks": 300,  # Phase E.5
    "track_upstream_versions": 900,  # Phase K
    "track_registry_versions": 900,  # Phase L
    "fetch_live_health": 600,  # Phase N
    "derive_release_velocity": 300,  # FR-20
    "drive_migration_status": 900,  # Story 34.8 — five category GETs, then one per migration
    "classify_migration_readiness": 300,  # FR-21
    "build_repo_dependency_history": 900,  # Story 25.1 / 25.2 sensor target (CAP-61)
    # -- universal_sbom ---------------------------------------------------- #
    "normalize_intake_to_cyclonedx": 300,
    "match_against_universe": 900,
    # -- derived_artifacts ------------------------------------------------- #
    "compose_distribution_breakdown": 120,  # Story 37.3 -- pure concat of three download cuts
    "build_universe_sbom": 900,
    "build_inventory_universe": 300,  # Story 23.8 -- 9-way in-memory union, no network
    "build_inventory_verified_packages": 300,  # Story 23.4 -- full-inventory derive
    "build_inventory_aoss_free_queue": 120,  # Story 23.4 -- set-difference queue
    "build_identity_complete_export": 300,  # Story 23.5 -- four-way complete export join
    "project_behind_upstream": 300,  # Story 37.4 -- one PEP 440 comparison per enumerated package
    "project_live_catalog_coverage": 120,  # Story 37.4 -- 17 column counts over the export
    "project_universe_sbom_summary": 300,  # Story 37.4 -- one row per BOM component
    "export_purl_artifacts": 600,  # Story 37.8 — six purl artifacts; reads the cf-graph for recipe URLs
    "score_alternative_candidates": 900,  # Story 37.7 — an inverted-index Jaccard pass per archived package
    "project_release_cadence": 900,  # Story 37.6 — loads seven full repodata.json.zst (~250 MB), streamed
    "project_graph_archived_feedstocks": 300,  # Story 38.1 — one pass over the cf-graph frame
    "project_version_downloads": 600,  # Story 38.1 — a join over ~450k version rows and the upload store
    "derive_basilisk_vuln_rollup": 300,  # in-memory rollup of the Basilisk advisories
    "assign_inventory_priority": 120,  # in-memory ranking, no network
    # -- seed_gaps (read-only suggesters) ---------------------------------- #
    "report_lts_registry_gap": 120,
    "report_cwe_seed_gap": 120,
    "report_spdx_schema_gap": 120,
    "report_license_map_gap": 120,
    # -- upstream_discovery -------------------------------------------------- #
    "refresh_trending_candidates": 600,  # CAP-1 (3 HTML pages + Search API fallback)
    "classify_trending_candidates": 120,  # CAP-2 (pure in-memory join, no network)
    "load_org_audit_candidates": 30,  # CAP-4 (pure in-memory params->DataFrame, no network)
    "classify_org_audit_candidates": 120,  # CAP-4 (reuses CAP-2's classifier, no network)
    "refresh_anaconda_dist_2026x": 300,  # Story 21.4 — one HTML page + tracked-seed fallback
    "refresh_basilisk_packages": 1200,  # Story 21.4 — ~171 paginated GETs under the rate limit
    "refresh_aoss_premium_python": 300,  # Story 21.4 — one live doc page
    "refresh_about_maintainers": 300,  # Story 21.5 — one unauthenticated GitHub-raw GET
    "join_enterprise_conda_maintainers": 120,  # Story 21.5 (pure in-memory join, no network)
    "refresh_purl_associator_mappings": 300,  # Story 21.6 — one public GET (Story 34.6)
    "refresh_ot_board": 1200,  # Story 21.6/36.2 — ~100 GraphQL pages, credentialed opt-in (one of 12 min, 2026-10-18)
    "refresh_staged_recipes_prs": 2400,  # Story 36.2 — ~350 pages + ~1,200 files GETs; 19 min live 2026-10-18
    "build_identity_packages_primary": 300,  # Story 21.6 (pure in-memory join, no network)
    "build_identity_export_parquet": 120,  # Story 21.6 (pure in-memory shaping, no network)
    # -- artifactory_downloads --------------------------------------------- #
    "fetch_artifactory_downloads": 600,  # Story 15.3 CAP-4 (network-capable once configured; inert by default)
    "join_artifactory_identity": 120,  # Story 15.3 CAP-4 (pure in-memory join, no network)
    "format_artifactory_purl_export": 120,  # Story 15.3 CAP-4 (pure in-memory formatting, no network)
    "project_artifactory_names": 30,  # Story 21.5 (pure in-memory column projection, no network)
    "fetch_artifactory_consumption": 600,  # network-capable once configured; inert by default
    "build_enterprise_jfrog_consumption": 120,  # pure in-memory join, no network
    # -- catalog_index (Story 37.10: after a build, never inside __default__) -- #
    "report_catalog_index_health": 300,  # Story 34.14 — every registered node has a budget; one stat per entry
}

# Fallback for kedro-dagster's synthetic pipeline-run hook ops (they are cheap
# instrumentation, but still get their OWN budget — never a shared monolith).
HOOK_OP_TIMEOUT = 120
# Any not-explicitly-mapped op (defensive; every real node IS mapped above).
DEFAULT_TIMEOUT = 600

# Default per-op retry policy (AC-3 — retries surface in the UI). Applied per
# NodeInvocation so retries are observable per op, not once for the whole run.
DEFAULT_RETRY = dg.RetryPolicy(max_retries=2, delay=5, backoff=dg.Backoff.EXPONENTIAL)

# Job-level observability tags (AC-3 — phase state observable in the UI).
JOB_TAGS = {"pyforge/orchestrator": "conda_forge_atlas", "pyforge/phase_state": "observable"}

# --------------------------------------------------------------------------- #
# Event-driven sensors (Story G3, FR-6, § 5.9).
#
# Each entry maps an upstream RSS/poll feed to an EXISTING C1 job (AD-23 — the
# sensor yields a RunRequest for that job; it defines NO second execution plane)
# whose datasets are TTL-gated ``IncrementalParquetDataset`` (AD-5 — the sensor
# only TRIGGERS; the incremental re-fetch-only-stale-rows is the dataset's job,
# never a re-fetch-everything). The two feeds chosen are exactly the two upstream
# job surfaces whose catalog entries A3 flipped to the incremental dataset:
#   Phase H (``pypi_version_fetched_at``) and Phase K (``github_version_fetched_at``).
#
# Each: (sensor_name, target_job_name, run_key_prefix, description).
# --------------------------------------------------------------------------- #
# Story 25.2 — fleet inventory poll cursor → Story 25.1 dependency-history job (CAP-61).
FLEET_INVENTORY_SENSOR_NAME = "dependency_history_fleet_sensor"
DEPENDENCY_HISTORY_JOB_NAME = "vcs_repo_dependency_history"
DEPENDENCY_HISTORY_RUN_KEY_PREFIX = "dependency_history"

UPSTREAM_SENSORS: tuple[tuple[str, str, str, str], ...] = (
    (
        "pypi_release_sensor",
        "phase_h_pypi_versions",
        "pypi",
        "PyPI new-release feed (RSS/poll) → incremental Phase H "
        "(fetch_pypi_current_versions; re-fetch is TTL-gated by the dataset, AD-5).",
    ),
    (
        "vcs_release_sensor",
        "phase_k_vcs_upstream",
        "vcs",
        "VCS upstream-release feed (GitHub/GitLab/Codeberg releases.atom) → "
        "incremental Phase K (track_upstream_versions; TTL-gated re-fetch, AD-5).",
    ),
)

# Sensors ship STOPPED (never auto-start) — mirrors the schedules' no-auto-start
# stance (DW-C1-1). Turning them RUNNING against a live feed is the attended
# daemon bring-up (DW-G3).
SENSOR_DEFAULT_STATUS = dg.DefaultSensorStatus.STOPPED

# --------------------------------------------------------------------------- #
# Wave-H factory layer (Story H4, FR-22(d)/FR-6): the agno wiki crews run on the
# SAME Dagster plane as the data pipeline (AD-6/AD-23 — one execution plane, no
# second scheduler). Crew ASSETS enumerate under one group; a SENSOR fires the
# compile crew on a new raw doc; a weekly SCHEDULE fires the lint crew (§ 7.2).
# The crews write ONLY the wiki tree (AD-22) — never an atlas dataset.
# --------------------------------------------------------------------------- #
# The wiki root is resolved from env (host-agnostic, AD-2), defaulting to a
# ``wiki/`` dir beside the project. The crews are offline; the live wiki lives
# wherever DW-H1 provisions it.
WIKI_ROOT_ENV = "ATLAS_WIKI_ROOT"
WIKI_ASSET_GROUP = "factory_wiki"
WIKI_COMPILE_JOB_NAME = "wiki_compile_job"
WIKI_LINT_JOB_NAME = "wiki_lint_job"
WIKI_RAW_SENSOR_NAME = "wiki_raw_file_sensor"
# Weekly linting cron (§ 7.2: "Weekly Schedule to fire the Linter/QA agents").
WIKI_LINT_CRON = "0 6 * * 1"


def resolve_wiki_root(env: Mapping[str, str] | None = None) -> Path:
    """The wiki root (``ATLAS_WIKI_ROOT`` or ``<project>/wiki``) — env-driven, no host baked in."""
    env_map: Mapping[str, str] = os.environ if env is None else env
    override = (env_map.get(WIKI_ROOT_ENV) or "").strip()
    return Path(override) if override else (PROJECT_PATH / "wiki")


def _wiki_layout() -> WikiLayout:
    # scaffold_wiki is idempotent + non-destructive — ensures the raw/compiled/outputs tree
    # exists so a crew never fails on a missing dir (AD-22: only ever creates under the root).
    return scaffold_wiki(resolve_wiki_root())


# --------------------------------------------------------------------------- #
# Bootstrap profiles (AC-2) — named run configs with the guide's override
# precedence. The profiles set per-phase scoping; the BINDING contract the gate
# checks is the precedence: explicit run-config/env beats profile defaults.
# --------------------------------------------------------------------------- #
PROFILES: dict[str, dict[str, str]] = {
    # recommended default — Phase E + N auto-scoped to the maintainer's own
    # feedstocks; Phase P disabled.
    "maintainer": {
        "scope": "maintainer",
        "phase_e": "auto-scoped",
        "phase_n": "auto-scoped",
        "phase_p": "disabled",
        "read_only": "false",
    },
    # channel-wide; Phase P reachable (credentialed, attended).
    "admin": {
        "scope": "channel-wide",
        "phase_e": "channel-wide",
        "phase_n": "channel-wide",
        "phase_p": "enabled",
        "read_only": "false",
    },
    # air-gapped / read-only; no Phase N, no Phase P, Phase F via S3 parquet.
    "consumer": {
        "scope": "consumer",
        "phase_e": "cached",
        "phase_n": "disabled",
        "phase_p": "disabled",
        "read_only": "true",
    },
}

# env-override prefix for profile keys (explicit env beats profile default).
_PROFILE_ENV_PREFIX = "PYFORGE_ATLAS_"


def resolve_profile_config(
    profile: str,
    *,
    env: Mapping[str, str] | None = None,
    overrides: dict[str, str] | None = None,
) -> dict[str, str]:
    """Resolve a bootstrap profile's config with the guide's precedence.

    Precedence (lowest -> highest), matching the ``bootstrap-data --profile``
    override rule in ``guides/atlas-operations.md``:

    1. profile defaults (:data:`PROFILES`);
    2. environment (``PYFORGE_ATLAS_<KEY>``) — explicit env beats the default;
    3. explicit run-config ``overrides`` — beats both.

    Parameters
    ----------
    profile:
        One of ``maintainer`` / ``admin`` / ``consumer``.
    env:
        Environment mapping (defaults to ``os.environ``). A key
        ``PYFORGE_ATLAS_SCOPE`` overrides the ``scope`` profile default, etc.
    overrides:
        Explicit run-config values; highest precedence.

    Returns
    -------
    dict[str, str]
        The resolved config for the profile.
    """
    if profile not in PROFILES:
        raise KeyError(f"unknown profile {profile!r}; expected one of {sorted(PROFILES)}")
    env_map: Mapping[str, str] = os.environ if env is None else env
    resolved = dict(PROFILES[profile])  # layer 1: profile defaults
    for key in list(resolved):  # layer 2: explicit env beats profile default
        env_val = env_map.get(f"{_PROFILE_ENV_PREFIX}{key.upper()}")
        if env_val:
            resolved[key] = env_val
    if overrides:  # layer 3: explicit run-config beats env + profile
        resolved.update(overrides)
    return resolved


# --------------------------------------------------------------------------- #
# Definitions builder.
# --------------------------------------------------------------------------- #


# kedro-dagster synthesizes the pipeline-run hooks as ops named
# ``{before,after}_pipeline_run_hook___default__``. Match on the STABLE prefix,
# not the fragile ``_hook_`` infix — the infix matched only because the
# ``___default__`` pipeline suffix happened to supply a trailing underscore, so a
# hook op emitted without that suffix would silently fall through (Reviewer-B F2).
_HOOK_OP_PREFIXES = ("before_pipeline_run_hook", "after_pipeline_run_hook")


def _is_hook_op(op_name: str) -> bool:
    return op_name.startswith(_HOOK_OP_PREFIXES)


def _timeout_for(op_name: str) -> int:
    if op_name in NODE_TIMEOUTS:
        return NODE_TIMEOUTS[op_name]
    if _is_hook_op(op_name):  # kedro-dagster before/after pipeline-run hook ops
        return HOOK_OP_TIMEOUT
    return DEFAULT_TIMEOUT


def _with_per_op_budgets(graph: dg.GraphDefinition) -> dg.GraphDefinition:
    """Rebuild ``graph`` attaching each op its OWN ``dagster/max_runtime`` tag
    and the default retry policy — per NodeInvocation, so no single monolithic
    timeout wraps the DAG (AC-4). Dependency structure is preserved verbatim."""
    rekeyed = {
        dg.NodeInvocation(
            name=inv.name,
            alias=inv.alias,
            tags={**(inv.tags or {}), "dagster/max_runtime": str(_timeout_for(inv.name))},
            hook_defs=inv.hook_defs,
            retry_policy=DEFAULT_RETRY,
        ): dep
        for inv, dep in graph.dependencies.items()
    }
    return dg.GraphDefinition(
        name=graph.name,
        node_defs=graph.node_defs,
        dependencies=rekeyed,
        input_mappings=graph.input_mappings,
        output_mappings=graph.output_mappings,
        config=graph.config_mapping,
    )


def build_upstream_sensor(
    *,
    name: str,
    job: dg.JobDefinition,
    run_key_prefix: str,
    description: str,
    event_source: EventSource = offline_event_source,
) -> dg.SensorDefinition:
    """Build one upstream-event sensor over an EXISTING C1 ``job`` (Story G3).

    The sensor polls ``event_source`` (an RSS/poll feed snapshot — offline no-op
    by default, injectable for the gate), dedupes against the Dagster cursor, and:

    * yields ONE :class:`dagster.RunRequest` for ``job`` when there are new events
      (AD-23 — it triggers the SAME job machinery C1 built; it never defines a
      second execution plane), advancing the cursor;
    * yields a :class:`dagster.SkipReason` when there are no new events, a
      duplicate tick, only malformed payloads, or the source itself raises
      (degrade — a flaky feed must NOT crash the sensor daemon).

    Incrementality is the target job's ``IncrementalParquetDataset`` (AD-5): the
    sensor only triggers; the run re-fetches solely the TTL-stale rows.
    """

    @dg.sensor(
        name=name,
        job=job,
        description=description,
        default_status=SENSOR_DEFAULT_STATUS,
    )
    def _sensor(context: dg.SensorEvaluationContext):
        try:
            raw = list(event_source())
            decision = evaluate_events(raw, context.cursor, run_key_prefix=run_key_prefix)
        except Exception as exc:  # noqa: BLE001 — degrade, never crash the daemon
            yield dg.SkipReason(f"sensor evaluation error: {type(exc).__name__}: {exc}")
            return
        if decision.run:
            context.update_cursor(decision.new_cursor)
            yield dg.RunRequest(
                run_key=decision.run_key,
                tags={
                    "pyforge/trigger": "sensor",
                    "pyforge/event_count": str(len(decision.events)),
                    "pyforge/sensor": name,
                },
            )
        else:
            # Leave the cursor exactly as-is on a skip (nothing advanced).
            yield dg.SkipReason(decision.skip_reason)

    return _sensor


def build_fleet_inventory_sensor(
    *,
    job: dg.JobDefinition,
    inventory_source: InventorySource = offline_fleet_inventory_source,
    run_key_prefix: str = DEPENDENCY_HISTORY_RUN_KEY_PREFIX,
    flags_path: Path | str | None = None,
) -> dg.SensorDefinition:
    """Poll Warden's fleet inventory export and trigger the dependency-history job (Story 25.2)."""

    @dg.sensor(
        name=FLEET_INVENTORY_SENSOR_NAME,
        job=job,
        description=(
            "Warden fleet inventory head-SHA poll → incremental dependency-history "
            "refresh (Story 25.1 job; coalesced run per tick, AD-6)."
        ),
        default_status=SENSOR_DEFAULT_STATUS,
    )
    def _sensor(context: dg.SensorEvaluationContext):
        if not read_boolean(DEPENDENCY_HISTORY_SENSOR_FLAG, flags_path=flags_path):
            yield dg.SkipReason("flag off")
            return
        try:
            raw = inventory_source()
        except Exception as exc:  # noqa: BLE001 — degrade, never crash the daemon
            yield dg.SkipReason(f"inventory source error: {type(exc).__name__}: {exc}")
            return
        decision = evaluate_fleet_inventory_from_raw(
            raw,
            context.cursor,
            run_key_prefix=run_key_prefix,
        )
        if decision.run:
            context.update_cursor(decision.new_cursor)
            yield dg.RunRequest(
                run_key=decision.run_key,
                tags={
                    "pyforge/trigger": "sensor",
                    "pyforge/sensor": FLEET_INVENTORY_SENSOR_NAME,
                    "pyforge/moved_repos": str(len(decision.moved_repos)),
                },
            )
        else:
            if decision.new_cursor is not None and decision.new_cursor != context.cursor:
                context.update_cursor(decision.new_cursor)
            yield dg.SkipReason(decision.skip_reason)

    return _sensor


# --------------------------------------------------------------------------- #
# Wave-H crew assets + factory sensor (Story H4).
# --------------------------------------------------------------------------- #


@dg.asset(
    name="compiled_wiki",
    group_name=WIKI_ASSET_GROUP,
    description="Run the Compiler+Linker crew: wiki/raw/*.md -> wiki/compiled/*.md, forwarding "
    "source staleness (AD-13/AD-22). Writes ONLY the wiki tree.",
)
def compiled_wiki_asset(context) -> list[str]:
    result = CompileCrew().run(_wiki_layout())
    context.add_output_metadata(
        {
            "compiled": len(result.compiled),
            "stale_forwarded": len(result.stale_forwarded),
            "failed": len(result.failed),
        }
    )
    return result.compiled


@dg.asset(
    name="wiki_lint_report",
    deps=[compiled_wiki_asset],
    group_name=WIKI_ASSET_GROUP,
    description="Run the Linter/QA crew over wiki/compiled/, reporting violations "
    "(missing-frontmatter / broken-link / laundered-staleness / …). Read-only over the wiki.",
)
def wiki_lint_report_asset(context) -> list[dict]:
    report = LintCrew().run(_wiki_layout())
    context.add_output_metadata({"violations": len(report.violations)})
    return [{"doc": v.doc, "rule": v.rule, "detail": v.detail} for v in report.violations]


WIKI_CREW_ASSETS = [compiled_wiki_asset, wiki_lint_report_asset]

#: A raw-doc lister returns the current ``wiki/raw/`` doc names — the injectable seam for the
#: compile sensor (mirrors G3's ``EventSource``). Default scans the resolved wiki root offline.
RawLister = "Callable[[], Sequence[str]]"  # documented alias (typed loosely to avoid a new import)


def _default_raw_lister() -> tuple[str, ...]:
    return scan_raw_docs(resolve_wiki_root() / "raw")


def build_wiki_compile_sensor(
    *,
    job: dg.JobDefinition | UnresolvedAssetJobDefinition,
    raw_lister=_default_raw_lister,
) -> dg.SensorDefinition:
    """Build the new-raw-file sensor that fires the compile crew (Story H4, § 7.2, FR-6).

    Each tick lists the raw docs (via the injectable ``raw_lister`` — offline scan by default),
    dedupes against the Dagster cursor (:func:`evaluate_raw_scan`), and yields ONE
    :class:`dagster.RunRequest` for ``job`` (the compile-asset job — SAME plane, AD-23) when a NEW
    raw doc appeared, advancing the cursor; otherwise a :class:`dagster.SkipReason`. A failing
    lister degrades to a skip (never crashes the daemon). Ships STOPPED — turning it RUNNING against
    the live wiki store is the attended bring-up (DW-H4)."""

    @dg.sensor(
        name=WIKI_RAW_SENSOR_NAME,
        job=job,
        description="New raw wiki doc detected -> run the compile crew (compiled_wiki asset).",
        default_status=SENSOR_DEFAULT_STATUS,
    )
    def _sensor(context: dg.SensorEvaluationContext):
        try:
            current = list(raw_lister())
        except Exception as exc:  # noqa: BLE001 — degrade, never crash the daemon
            yield dg.SkipReason(f"raw-doc lister error: {type(exc).__name__}: {exc}")
            return
        decision: WikiScanDecision = evaluate_raw_scan(current, context.cursor)
        if decision.run:
            context.update_cursor(decision.new_cursor)
            yield dg.RunRequest(
                run_key=decision.run_key,
                tags={
                    "pyforge/trigger": "sensor",
                    "pyforge/sensor": WIKI_RAW_SENSOR_NAME,
                    "pyforge/new_docs": str(len(decision.new_docs)),
                },
            )
        else:
            yield dg.SkipReason(decision.skip_reason)

    return _sensor


def build_definitions(
    env: str = DEFAULT_ENV,
    project_path: Path | None = None,
    event_sources: Mapping[str, EventSource] | None = None,
    wiki_raw_lister=None,
) -> dg.Definitions:
    """Compile the Kedro project into Dagster ``Definitions`` (offline).

    Builds the base job via :class:`~kedro_dagster.KedroProjectTranslator`
    (the single execution plane — its ops call ``Node.run()`` and fire the hooks
    themselves; see the module docstring), injects per-op timeouts + retry, and derives the
    cadence + bootstrap + Phase-P jobs as op-subsets, each with its own
    schedule (Phase P deliberately gets none — AC-6).

    Story G3 layers on **event-driven sensors** (:data:`UPSTREAM_SENSORS`): each
    targets an existing incremental job by reference (AD-23) and fires a
    ``RunRequest`` on a simulated/real upstream feed event. ``event_sources`` maps
    a sensor name to an injected :data:`EventSource` (defaults to the offline
    no-op — the live feed poller is the deferred daemon bring-up, DW-G3).
    """
    translator = KedroProjectTranslator(env=env, project_path=project_path or PROJECT_PATH)
    translator.initialize_kedro()
    code_location = translator.to_dagster()

    # The single base job is the translated ``__default__`` (whole migrated DAG);
    # kedro-dagster prefixes it with the env (e.g. ``local____default__``). Select
    # it explicitly rather than by insertion order so an added dagster.yml job can
    # never silently swap the base out from under the cadence derivation.
    base_candidates = [job for name, job in code_location.named_jobs.items() if name.endswith("__default__")]
    if len(base_candidates) != 1:
        raise RuntimeError(
            f"expected exactly one translated '__default__' base job, got {sorted(code_location.named_jobs)}"
        )
    base_job = base_candidates[0]
    resource_defs = dict(base_job.resource_defs)
    executor_def = base_job.executor_def
    budgeted_graph = _with_per_op_budgets(base_job.graph)

    # ops in the migrated DAG (excluding kedro-dagster's synthetic hook ops). Every Kedro job below is a selection
    # of `node_ops`, so NO job atlas defines holds `before_pipeline_run_hook_*` or `after_pipeline_run_hook_*`: on a
    # Dagster run of an atlas job the node hooks fire and no pipeline hook does — no admission lock, no pipeline
    # span (measured 2026-12-24, Story 6.3; tests/unit/orchestration/test_pipeline_hook_ops.py holds it). Why adding
    # them is a decision, not a one-line change: admission.py's first Dagster boundary, and DW-atlas-6-3.
    all_ops = {n.name for n in base_job.graph.nodes}
    node_ops = {n for n in all_ops if not _is_hook_op(n)}

    def _make_job(name: str, op_selection: list[str]) -> dg.JobDefinition:
        return budgeted_graph.to_job(
            name=name,
            op_selection=sorted(op_selection),
            resource_defs=resource_defs,
            executor_def=executor_def,
            tags={**JOB_TAGS, "pyforge/job": name},
        )

    jobs: list[dg.JobDefinition] = []
    schedules: list[dg.ScheduleDefinition] = []

    # weekly bootstrap "everything" — the whole DAG EXCEPT Phase P (AC-6).
    bootstrap_ops = sorted(node_ops - set(PHASE_P_OPS))
    bootstrap_job = _make_job(BOOTSTRAP_JOB_NAME, bootstrap_ops)
    jobs.append(bootstrap_job)
    schedules.append(
        dg.ScheduleDefinition(
            name=f"{BOOTSTRAP_JOB_NAME}_schedule",
            job=bootstrap_job,
            cron_schedule=BOOTSTRAP_CRON,
            execution_timezone="UTC",
            description="Weekly complete refresh of every phase except Phase P (admin-only).",
        )
    )

    # per-cadence phase jobs + schedules.
    for job_name, ops, cron, cadence, phase_label in SCHEDULED_JOBS:
        job = _make_job(job_name, ops)
        jobs.append(job)
        schedules.append(
            dg.ScheduleDefinition(
                name=f"{job_name}_schedule",
                job=job,
                cron_schedule=cron,
                execution_timezone="UTC",
                description=f"{cadence}: {phase_label}",
            )
        )

    # Phase P job — admin-config-only, NO schedule (AC-6).
    jobs.append(_make_job(PHASE_P_JOB_NAME, list(PHASE_P_OPS)))

    # Story 25.1 dependency-history job (CAP-61) — single-op subset for the fleet sensor.
    dependency_history_op = "build_repo_dependency_history"
    if dependency_history_op in node_ops:
        jobs.append(_make_job(DEPENDENCY_HISTORY_JOB_NAME, [dependency_history_op]))

    # Event-driven sensors (Story G3) — each targets an EXISTING job above by
    # object reference (AD-23: same execution plane; the sensor only triggers).
    # The event source is injectable (``event_sources[name]``); it defaults to the
    # offline no-op (DW-G3 — the live feed poller is the attended daemon bring-up).
    jobs_by_name = {j.name: j for j in jobs}
    sources = event_sources or {}
    sensors: list[dg.SensorDefinition] = []
    for sensor_name, target_job, run_key_prefix, description in UPSTREAM_SENSORS:
        if target_job not in jobs_by_name:
            raise RuntimeError(
                f"sensor {sensor_name!r} targets unknown job {target_job!r}; known jobs: {sorted(jobs_by_name)}"
            )
        sensors.append(
            build_upstream_sensor(
                name=sensor_name,
                job=jobs_by_name[target_job],
                run_key_prefix=run_key_prefix,
                description=description,
                event_source=sources.get(sensor_name) or offline_event_source,
            )
        )

    if DEPENDENCY_HISTORY_JOB_NAME in jobs_by_name:
        sensors.append(build_fleet_inventory_sensor(job=jobs_by_name[DEPENDENCY_HISTORY_JOB_NAME]))

    # Wave-H factory layer (Story H4): the crew ASSETS + their asset-jobs, a weekly LINT schedule,
    # and the new-raw-file compile SENSOR — all on this same Dagster plane (AD-6/AD-23).
    wiki_compile_job = dg.define_asset_job(WIKI_COMPILE_JOB_NAME, selection=[compiled_wiki_asset])
    wiki_lint_job = dg.define_asset_job(WIKI_LINT_JOB_NAME, selection=[wiki_lint_report_asset])
    schedules.append(
        dg.ScheduleDefinition(
            name="wiki_lint_schedule",
            job=wiki_lint_job,
            cron_schedule=WIKI_LINT_CRON,
            execution_timezone="UTC",
            description="Weekly: fire the Linter/QA crew over the compiled wiki (§ 7.2).",
        )
    )
    sensors.append(
        build_wiki_compile_sensor(
            job=wiki_compile_job,
            raw_lister=wiki_raw_lister or _default_raw_lister,
        )
    )

    return dg.Definitions(
        assets=WIKI_CREW_ASSETS,
        jobs=jobs + [wiki_compile_job, wiki_lint_job],
        schedules=schedules,
        sensors=sensors,
        resources=resource_defs,
    )


# Top-level Dagster object (``dagster dev -m pyforge.atlas.orchestration.definitions``
# / ``dagster definitions validate``). Built at import time — this is the
# offline dryrun surface; NO live execution occurs from building it.
defs = build_definitions()
