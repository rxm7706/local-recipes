"""Stories 76.1 / 76.2 / 96.3 -- the shipped flag tree, ``src/platform/config/flags.json``, and its overlay document.

What every flag in the repository's own tree must say: its metadata clock, derived from the registry
itself (Story 96.3, DOCTOR-CAP-124). These tests read the repository outside this package, so the module
carries ``pytestmark = pytest.mark.live_tree`` and runs in the core suite's live-tree half (Story 117.7,
CORE-CAP-14); the flag reader's own tests, on synthetic trees, are in ``test_flags_reader.py``.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from pyforge.core import cutover_root, flags
from pyforge.core.flags import read_boolean

pytestmark = pytest.mark.live_tree


@pytest.fixture(autouse=True)
def _no_ambient_environment(monkeypatch):
    """A developer's or CI's own PYFORGE_ENVIRONMENT must not decide these reads."""
    monkeypatch.delenv(flags.ENV_ENVIRONMENT, raising=False)


# --- Story 76.1: the repository's own tree and overlay compose in every environment ---------


def test_the_shipped_overlay_composes_against_the_shipped_tree_in_every_environment():
    """A durable invariant of the repo's own pair (skips when the tree is not in this checkout)."""
    config = Path(__file__).resolve().parents[6] / "src" / "platform" / "config"
    tree, overlays = config / "flags.json", config / flags.OVERLAYS_FILE_NAME
    if not tree.is_file():
        pytest.skip("src/platform/config/flags.json is not in this checkout")
    assert overlays.is_file(), "the tree's value-only overlay document is missing"
    payload = json.loads(tree.read_text(encoding="utf-8"))
    document = flags.load_overlays(overlays)
    assert set(document) <= set(flags.ENVIRONMENTS)
    for environment in flags.ENVIRONMENTS:
        composed = flags.compose(payload, document, environment)
        assert set(composed["flags"]) == set(payload["flags"])  # an overlay defines nothing
        assert json.loads(flags.render(environment, flags_path=tree)) == composed


def _shipped() -> tuple[dict, dict]:
    config = Path(__file__).resolve().parents[6] / "src" / "platform" / "config"
    tree = config / "flags.json"
    if not tree.is_file():
        pytest.skip("src/platform/config/flags.json is not in this checkout")
    return json.loads(tree.read_text(encoding="utf-8")), flags.load_overlays(config / flags.OVERLAYS_FILE_NAME)


def _boolean_keys(payload: dict) -> list[str]:
    return [
        key
        for key, entry in payload["flags"].items()
        if all(isinstance(value, bool) for value in entry["variants"].values())
    ]


def test_every_flag_in_the_shipped_tree_carries_the_five_string_fields():
    payload, overlays = _shipped()
    for key, entry in payload["flags"].items():
        metadata = entry["metadata"]
        assert tuple(metadata) == flags.METADATA_FIELDS, key  # exactly the five, in the documented order
        assert all(isinstance(value, str) for value in metadata.values()), key
    flags.check_metadata(payload["flags"], overlays)


def test_the_shipped_tree_clocks_are_derived_from_the_registry():
    """Each running clock is the registry's own cleanup_by; check_metadata already ties it to on_everywhere."""
    payload, overlays = _shipped()
    flags.check_metadata(payload["flags"], overlays)
    for key, entry in payload["flags"].items():
        cleanup_by = entry["metadata"]["cleanup_by"]
        if cleanup_by and cleanup_by != "permanent":
            assert entry["metadata"]["on_everywhere"], key


def test_the_shipped_tree_reads_each_boolean_from_the_registry(monkeypatch):
    """Metadata is inert to evaluation: each boolean reads the value compose() derives for that environment."""
    payload, overlays = _shipped()
    config = Path(__file__).resolve().parents[6] / "src" / "platform" / "config" / "flags.json"
    for environment in flags.ENVIRONMENTS:
        monkeypatch.setenv(flags.ENV_ENVIRONMENT, environment)
        composed = flags.compose(payload, overlays, environment)
        for key in _boolean_keys(payload):
            entry = composed["flags"][key]
            expected = False if entry.get("state") == "DISABLED" else bool(entry["variants"][entry["defaultVariant"]])
            assert read_boolean(key, not expected, flags_path=config) is expected, (environment, key)
        assert cutover_root.read_cutover_root(config) == "local-recipes", environment
        rendered = json.loads(flags.render(environment, flags_path=config))
        assert {k: e["defaultVariant"] for k, e in rendered["flags"].items()} == {
            k: e["defaultVariant"] for k, e in composed["flags"].items()
        }


# Flag-gate reads this file as text for landed stories whose Verification names it.
_FLAG_GATE_KEYS = (
    "pyforge.cutover_root",
    "pyforge.steward.ghe_fleet_credentials",
    "pyforge.steward.object_store_consumer",
    "pyforge.steward.sync_github_only_marker",
    "pyforge.steward.workspace_preserve_tag",
    "pyforge.steward.herald_webhook_sidecar",
    "pyforge.steward.stations_index",
    "pyforge.marshal.verify_fix_loop",
    "pyforge.marshal.preserve_refs",
    "pyforge.marshal.landing_ci_pauses",
    "pyforge.marshal.egm_challenge",
    "pyforge.marshal.egm_policy_block",
    "pyforge.marshal.egm_dispatch_readiness",
    "pyforge.marshal.egm_retro_drift",
    "pyforge.marshal.egm_audit",
    "pyforge.marshal.egm_resolve_bridge",
    "pyforge.atlas.dependency_history_sensor",
    "pyforge.atlas.dependency_history",
    "pyforge.atlas.viz_export_artifact",
    "pyforge.atlas.vizro_static_boards",
    "pyforge.atlas.live_public_sources",
    "pyforge.atlas.basilisk_population",
    "pyforge.atlas.identity_live_sources",
    "pyforge.atlas.live_vcs_universe",
    "pyforge.atlas.board_projections",
    "pyforge.warden.fix_target_resolution",
    "pyforge.warden.fix_manifest_edit",
    "pyforge.herald.deck_publish",
    "pyforge.herald.deck_viewer",
    "pyforge.herald.ci_surfaces_tile",
    "pyforge.herald.site_shell",
    "pyforge.herald.status_pages",
    "pyforge.herald.deck_export_native",
    "pyforge.warden.fix_draft_pr_estate",
    "pyforge.warden.fleet_scan",
    "pyforge.warden.fleet_inventory",
    "pyforge.warden.fleet_project_items",
    "pyforge.warden.fleet_fix_proposals",
    "pyforge.warden.non_python_ecosystems",
    "pyforge.warden.pypi_manifests",
    "pyforge.herald.deck_history",
    "pyforge.warden.sast_opengrep",
    "pyforge.warden.tea_test_review",
    "pyforge.steward.ledger_query_postgres_sync",
    "pyforge.steward.ledger_query_dossier_export",
    "pyforge.steward.ledger_query_vizro_dataset",
    "pyforge.steward.ledger_query_herald_facts",
    "pyforge.steward.ledger_query_jira_github_matrix",
    "pyforge.steward.glass_export",
    "pyforge.steward.estate_refresh",
    "pyforge.steward.ci_pause_control",
    "pyforge.steward.pages_duty",
    "pyforge.steward.preflight_ci_arbitrates",
    "pyforge.steward.marketplace_pages",
    "pyforge.marshal.front_door_environment",
    "pyforge.marshal.front_door_rerun",
    "pyforge.marshal.loop_homes",
    "pyforge.marshal.supervised_runs",
    "pyforge.marshal.gate_evaluate",
    "pyforge.marshal.fleet_status",
    "pyforge.marshal.policy_composition",
    "pyforge.marshal.seed_explain",
    "pyforge.marshal.managed_regions",
    "pyforge.marshal.seed_adopt",
    "pyforge.marshal.seed_check",
    "pyforge.marshal.adapter_fanout",
    "pyforge.marshal.genesis_state_file",
    "pyforge.marshal.supervisor_shell_finalize",
    "pyforge.marshal.watch",
    "pyforge.marshal.completion_from_facts",
    "pyforge.marshal.verify_before_landing",
    "pyforge.marshal.dispatch_lands_via_land",
    "pyforge.marshal.one_in_flight_per_station",
    "pyforge.marshal.branch_merged_divergence",
    "pyforge.marshal.single_followup_review",
    "pyforge.marshal.context_pipeline",
    "pyforge.marshal.promotion_on_landing",
    "pyforge.marshal.dispatch_only_fleet_rows",
    "pyforge.marshal.guild_env_shellouts",
    "pyforge.marshal.refresh_proven_push",
    "pyforge.marshal.followup_review_to_ledger",
    "pyforge.marshal.ledger_promotion_to_origin",
    "pyforge.marshal.switch_script_placement",
    "pyforge.marshal.seed_check_rendered_paths",
    "pyforge.marshal.drain_followup_review",
    "pyforge.marshal.dispatch_codegraph_index",
    "pyforge.marshal.landing_memlog_union",
    "pyforge.marshal.model_list_refresh",
    "pyforge.marshal.recall_dev_pass",
    "pyforge.marshal.recall_review_pass",
    "pyforge.marshal.recall_context_layer",
    "pyforge.marshal.recall_miss_injects_nothing",
    "pyforge.steward.budget",
    "pyforge.steward.frame_upstream_check",
    "pyforge.steward.workspace_clean",
    "pyforge.steward.workspace_own_worktrees_only",
    "pyforge.steward.deploy_perimeter",
    "pyforge.steward.setup_hooks",
    "pyforge.steward.workspace_full_refs",
    "pyforge.steward.station_client_identity",
    "pyforge.atlas.agent_pipeline_tools",
    "pyforge.atlas.manifest_inventory",
    "pyforge.scribe.bmad_estate_catalog",
    "pyforge.steward.preflight_critical_path",
    "pyforge.steward.nkp_deploy",
    "pyforge.steward.nkp_packs",
    "pyforge.steward.nkp_gitops_branch",
    "pyforge.steward.start_tool_cli",
    "pyforge.steward.start_loop_dispatch",
    "pyforge.steward.cutover_ledger_write",
    "pyforge.steward.machine_baseline",
    "pyforge.herald.deck_refresh",
    "pyforge.doctor.permanent_flags",
    "pyforge.doctor.multi_key_flags",
    "pyforge.doctor.derived_flag_checks",
    "pyforge.doctor.narrowed_docs_checks",
    "pyforge.doctor.parallel_planning",
    "pyforge.herald.gate.roadmap",
    "pyforge.steward.narrowed_gates",
    "pyforge.mason.gate.cfe_seam",
    "pyforge.steward.derived_registries",
    "pyforge.steward.gate.summary_checks",
    "pyforge.steward.gate.prove_rows",
    "pyforge.steward.gate.detectors_sweep",
    "pyforge.steward.gate.pre_push",
    "pyforge.steward.gate.checkout_portability_check",
    "pyforge.steward.parallel_perf_kit",
    "pyforge.scribe.gate.instruction_parity",
    "pyforge.scribe.gate.team_memory",
    "pyforge.scribe.gate.bmad_estate",
    "pyforge.steward.lane_cache",
    "pyforge.steward.lane_cache_producers",
    "pyforge.steward.gate_flags",
    "pyforge.marshal.gate.story_status",
    "pyforge.marshal.gate.loop_stall_check",
    "pyforge.marshal.gate.index_freshness_check",
    "pyforge.marshal.gate.missing_preserve_check",
    "pyforge.marshal.gate.bmad_loop_baseline_drift_check",
)
