"""Steward Story 246.1 (STEWRD-CAP-223): duplicate and finished gates go.

Each case names a path the Story lists. Fixture tests of the remaining detectors stay.
Mason Story 54.1 keeps mason's three CFE retro-guard copies and the two mason CFE live-tree tests.
"""

from __future__ import annotations

import ast
import json
import tomllib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

IMPORT_GUARD_FILES = (
    "src/shared/packages/pyforge-atlas/tests/meta/test_skf_skill_and_persona.py",
    "src/shared/packages/pyforge-doctor/tests/meta/test_portal_fleet_pulse.py",
    "src/shared/packages/pyforge-doctor/tests/meta/test_skf_domain_skill.py",
    "src/shared/packages/pyforge-doctor/tests/meta/test_station_persona.py",
    "src/shared/packages/pyforge-herald/tests/meta/test_skf_skill_and_persona.py",
    "src/shared/packages/pyforge-marshal/tests/meta/test_27_2_portal_loop_homes.py",
    "src/shared/packages/pyforge-marshal/tests/meta/test_skf_domain_skill.py",
    "src/shared/packages/pyforge-marshal/tests/meta/test_station_persona.py",
    "src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py",
    "src/shared/packages/pyforge-mason/tests/meta/test_portal_last_diagnose.py",
    "src/shared/packages/pyforge-mason/tests/meta/test_skf_mason_skill.py",
    "src/shared/packages/pyforge-scribe/tests/meta/test_first_portal_slice.py",
    "src/shared/packages/pyforge-scribe/tests/meta/test_skf_skill_ownership.py",
    "src/shared/packages/pyforge-scribe/tests/meta/test_station_persona.py",
    "src/shared/packages/pyforge-steward/tests/meta/test_first_portal_slice_provision_list.py",
    "src/shared/packages/pyforge-steward/tests/meta/test_skf_domain_skills.py",
    "src/shared/packages/pyforge-steward/tests/meta/test_skf_steward_skill.py",
    "src/shared/packages/pyforge-steward/tests/meta/test_station_persona.py",
    "src/shared/packages/pyforge-steward/tests/meta/test_steward_persona.py",
    "src/shared/packages/pyforge-warden/tests/meta/test_portal_audit_start_get.py",
    "src/shared/packages/pyforge-warden/tests/meta/test_skf_domain_skill.py",
    "src/shared/packages/pyforge-warden/tests/meta/test_station_persona.py",
)

RETRO_GUARD_GONE = (
    "src/shared/packages/pyforge-atlas/tests/meta/test_skf_skill_and_persona.py",
    "src/shared/packages/pyforge-marshal/tests/meta/test_skf_domain_skill.py",
    "src/shared/packages/pyforge-steward/tests/meta/test_skf_steward_skill.py",
)

RETRO_GUARD_MASON = (
    "src/shared/packages/pyforge-mason/tests/meta/test_persona_consults_cfe.py",
    "src/shared/packages/pyforge-mason/tests/meta/test_skf_mason_skill.py",
    "src/shared/packages/pyforge-mason/tests/meta/test_portal_last_diagnose.py",
)

LIVE_TREE_FILES = {
    "tests/scripts/test_cap_citation_check.py": ("test_the_check_exits_0_on_this_checkout",),
    "tests/scripts/test_older_skill_name_check.py": ("test_the_check_exits_0_on_this_checkout",),
    "tests/scripts/test_failure_catalog_check.py": (
        "test_real_committed_catalog_is_clean_and_reports_null_rows",
        "test_cli_against_live_repo_exits_zero",
    ),
    "tests/scripts/test_flag_gate_check.py": (
        "test_every_key_the_live_tree_holds_is_read_in_src_or_scripts",
        "test_the_live_tree_has_no_unknown_exemption_no_landed_key_missing_and_no_orphan",
    ),
    "tests/scripts/test_governance_currency_check.py": ("test_main_exits_zero_on_live_tree",),
    "tests/scripts/test_llms_full_check.py": ("test_real_repo_station_manifests_all_resolve",),
    "tests/scripts/test_lock_parity_check.py": ("test_the_live_lock_holds_parity_on_the_three_platforms",),
    "tests/scripts/test_memlog_fidelity_check.py": ("test_this_checkout_holds_its_seed",),
    "tests/scripts/test_mint_lint_check.py": ("test_this_tree_passes",),
    "tests/scripts/test_pixi_version_check.py": ("test_live_repo_is_clean",),
    "tests/scripts/test_platform_ci_test_requirements_check.py": ("test_live_repo_is_clean",),
    "tests/scripts/test_realization_register_check.py": ("test_register_passes_on_tree",),
    "tests/scripts/test_solve_group_edge_check.py": ("test_the_live_edge_list_matches_pixi_toml",),
    "tests/scripts/test_story_covers_check.py": ("test_this_tree_passes",),
    "tests/scripts/test_upstream_todos_check.py": (
        "test_live_registry_passes",
        "test_main_exits_zero_on_live_tree",
        "test_main_network_patched_still_passes_live_registry",
        "test_the_live_registry_names_what_bmad_loop_must_release_while_its_row_holds_no_module_record",
    ),
    "tests/scripts/test_v6_planning_path_check.py": (
        "test_the_guard_exits_0_with_its_baseline_on_this_checkout",
    ),
    "tests/scripts/test_ci_surface_gates.py": ("test_live_tree_offline_check_exits_zero",),
    "tests/scripts/test_bmad_estate_check.py": ("test_committed_catalog_matches_its_sources",),
    "tests/scripts/test_pin_policy_check.py": (
        "test_render_command_main",
        "test_stale_pointer_finding",
    ),
}

FIXTURE_TESTS_STAY = (
    ("tests/scripts/test_cap_citation_check.py", "test_exits_1_naming_file_and_line_on_each_planted_form"),
    ("tests/scripts/test_older_skill_name_check.py", "test_a_skill_that_names_an_older_skill_is_a_finding"),
    ("tests/scripts/test_failure_catalog_check.py", "test_run_clean_fixture_zero_findings"),
    ("tests/scripts/test_flag_gate_check.py", "test_a_post_rule_feature_with_neither_exits_1_with_one_fail_naming_the_spec_and_the_missing_block"),
    ("tests/scripts/test_governance_currency_check.py", "test_gemini_md_stale_skill_reference_is_a_finding"),
    ("tests/scripts/test_llms_full_check.py", "test_run_flags_a_station_only_dep_as_undocumented"),
    ("tests/scripts/test_lock_parity_check.py", "test_one_member_at_another_version_fails_naming_the_package_and_the_environments"),
    ("tests/scripts/test_memlog_fidelity_check.py", "test_a_ticket_without_its_memlog_is_a_finding"),
    ("tests/scripts/test_mint_lint_check.py", "test_facts_without_the_linter_run_fail"),
    ("tests/scripts/test_pixi_version_check.py", "test_planted_caps_fail_the_check"),
    ("tests/scripts/test_platform_ci_test_requirements_check.py", "test_detects_resurrected_base"),
    ("tests/scripts/test_realization_register_check.py", "test_missing_bmad_loop_row_fails"),
    ("tests/scripts/test_solve_group_edge_check.py", "test_an_environment_outside_with_no_row_fails"),
    ("tests/scripts/test_story_covers_check.py", "test_a_declared_cover_the_epic_lacks_fails"),
    ("tests/scripts/test_upstream_todos_check.py", "test_duplicate_id"),
    ("tests/scripts/test_v6_planning_path_check.py", "test_a_planted_reference_exits_1_naming_file_and_line"),
    ("tests/scripts/test_ci_surface_gates.py", "test_registry_validates_against_schema"),
    ("tests/scripts/test_bmad_estate_check.py", "test_missing_sources_are_could_not_run_never_green"),
    ("tests/scripts/test_pin_policy_check.py", "test_check_undeclared_cap"),
)

V6_SKILL_NAMES = (
    "bmad-build-auto",
    "bmad-dev-auto",
    "bmad-quick-dev",
    "bmad-sprint-planning",
    "bmad-create-epics-and-stories",
    "bmad-create-story",
    "bmad-spec",
    "bmad-architecture",
)

EXECUTION_BRANCH_LIVING = (
    "test_the_page_exists_with_its_frontmatter",
    "test_the_page_states_every_part_of_the_procedure",
    "test_the_page_has_its_sections_in_order",
    "test_every_command_the_page_names_exists",
    "test_the_page_has_its_row_in_the_docs_map",
)

REMOVED_GATE_MARKERS = (
    "scripts/platform_ci_test_requirements_check.py",
    "platform-ci-test-requirements-check",
    "scripts/cap_citation_check.py",
    "cap-citation-check",
    "scripts/older_skill_name_check.py",
    "older-skill-name-check",
    "docs-map-render-test",
    "docs-gen-test",
)


def _functions(rel: str) -> set[str]:
    tree = ast.parse((REPO_ROOT / rel).read_text(encoding="utf-8"))
    return {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}


def _source(rel: str) -> str:
    return (REPO_ROOT / rel).read_text(encoding="utf-8")


def _pixi_tasks() -> dict:
    data = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    return data["feature"]["guild-tasks"]["tasks"]


def test_requirements_check_does_not_run_in_detectors_ci_or_ci() -> None:
    tasks = _pixi_tasks()
    detectors_ci = tasks["detectors-ci"]["cmd"]
    assert "platform_ci_test_requirements_check" not in detectors_ci
    workflow = (REPO_ROOT / ".github" / "workflows" / "platform-ci.yml").read_text(encoding="utf-8")
    assert "scripts/platform_ci_test_requirements_check.py" not in workflow
    detectors_yml = (REPO_ROOT / ".github" / "workflows" / "detectors.yml").read_text(encoding="utf-8")
    assert "platform_ci_test_requirements_check.py" not in detectors_yml
    listed = _detector_names()
    assert "platform_ci_test_requirements_check" not in listed


def _detector_names() -> set[str]:
    import sys

    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import detectors

    found, _gaps = detectors.discover()
    return {row["name"] for row in found}


def test_docs_lanes_are_absent_from_the_preflight_lane_list() -> None:
    depends = _pixi_tasks()["pr-preflight-lanes"]["depends-on"]
    names = []
    for item in depends:
        names.append(item if isinstance(item, str) else item["task"])
    assert "docs-map-render-test" not in names
    assert "docs-gen-test" not in names


def test_squash_denial_stays() -> None:
    roster = json.loads((REPO_ROOT / "docs" / "governance" / "guild-roster.json").read_text(encoding="utf-8"))
    ids = [row["id"] for row in roster["session_denials"]]
    assert "gh-pr-merge-squash" in ids


def test_freeze_and_spent_scripts_tests_are_absent() -> None:
    assert not (REPO_ROOT / "tests/scripts/test_agents_md_holds_no_planning_freeze_line.py").exists()
    assert not (REPO_ROOT / "tests/scripts/test_spent_bmad_v7_scripts_have_left.py").exists()


def test_execution_branch_finished_cases_are_absent_and_living_cases_stay() -> None:
    names = _functions("tests/scripts/test_bmad_v7_execution_branch_page.py")
    assert "test_the_planning_freeze_check_is_retired_with_its_page_section" not in names
    for living in EXECUTION_BRANCH_LIVING:
        assert living in names, living


def test_the_twenty_two_import_guard_copies_are_gone() -> None:
    leftover = []
    for rel in IMPORT_GUARD_FILES:
        text = _source(rel)
        if "test_story_does_not_add_pyforge_under_src_platform" in text or "pyforge_import_offenders" in text and "src/platform" in text:
            leftover.append(rel)
    assert leftover == []


def test_canonical_import_guard_and_platform_contract_stay() -> None:
    assert (REPO_ROOT / "src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py").is_file()
    assert (REPO_ROOT / "src/platform/tests/meta/test_no_pyforge_import.py").is_file()
    assert "src/platform" in _source(
        "src/shared/packages/pyforge-steward/tests/meta/test_object_store_seam_boundaries.py"
    )


def test_atlas_marshal_steward_retro_guards_are_gone() -> None:
    leftover = [rel for rel in RETRO_GUARD_GONE if "unsanctioned_commits" in _source(rel)]
    assert leftover == []


def test_mason_retro_guards_stay() -> None:
    missing = [rel for rel in RETRO_GUARD_MASON if "unsanctioned_commits" not in _source(rel)]
    assert missing == []


def test_nineteen_live_tree_passes_are_gone() -> None:
    leftover = []
    for rel, names in LIVE_TREE_FILES.items():
        present = _functions(rel)
        for name in names:
            if name in present:
                leftover.append(f"{rel}::{name}")
    assert leftover == []


def test_mason_cfe_live_tree_tests_stay() -> None:
    assert "test_live_repo_today_is_clean" in _functions("tests/scripts/test_cfe_rebuild_guard_check.py")
    assert "test_cli_against_live_repo_exits_zero" in _functions("tests/scripts/test_cfe_rebuild_guard_check.py")
    assert "test_live_repo_today_is_clean" in _functions("tests/scripts/test_mason_cfe_surface_check.py")
    assert "test_cli_against_live_repo_exits_zero" in _functions("tests/scripts/test_mason_cfe_surface_check.py")


def test_fixture_tests_of_those_detectors_stay() -> None:
    missing = [f"{rel}::{name}" for rel, name in FIXTURE_TESTS_STAY if name not in _functions(rel)]
    assert missing == []


def test_eight_bmad_v6_skill_names_are_in_canonical_names() -> None:
    text = (REPO_ROOT / "docs/governance/canonical-names.toml").read_text(encoding="utf-8")
    missing = [name for name in V6_SKILL_NAMES if name not in text]
    assert missing == []


def test_folded_detectors_are_not_discovered() -> None:
    names = _detector_names()
    assert "cap_citation_check" not in names
    assert "older_skill_name_check" not in names
    assert "ad_citation_check" in names
    assert "canonical_names_check" in names


def test_a_leftover_caller_of_a_removed_gate_is_named(tmp_path: Path) -> None:
    import sys

    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import removed_gate_callers as m

    planted = tmp_path / "pixi.toml"
    planted.write_text(
        '[feature.guild-tasks.tasks.detectors-ci]\ncmd = "python scripts/platform_ci_test_requirements_check.py"\n',
        encoding="utf-8",
    )
    callers = m.callers(tmp_path)
    assert callers, "a leftover caller must fail the check"
    assert any("platform_ci_test_requirements_check" in row for row in callers)


def test_a_depends_on_of_a_removed_gate_is_named(tmp_path: Path) -> None:
    """Review: a remaining depends-on of a removed gate is a leftover caller."""
    import sys

    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import removed_gate_callers as m

    planted = tmp_path / "pixi.toml"
    planted.write_text(
        "[feature.guild-tasks.tasks.sbom-laptop-gate]\n"
        'depends-on = ["lint-types", "platform-ci-test-requirements-check"]\n',
        encoding="utf-8",
    )
    callers = m.callers(tmp_path)
    assert callers, "a leftover depends-on must fail the check"
    assert any("platform-ci-test-requirements-check" in row for row in callers)
    assert any("sbom-laptop-gate" in row for row in callers)


def test_this_checkout_has_no_leftover_caller_of_a_removed_gate() -> None:
    import sys

    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    import removed_gate_callers as m

    assert m.callers(REPO_ROOT) == []
