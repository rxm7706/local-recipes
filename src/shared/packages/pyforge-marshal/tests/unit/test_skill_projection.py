"""Unit tests for ``core.skill_projection`` (Story 6.2, FR-41, AD-12/AD-36)
-- pure, no filesystem, no ``HarnessPort``/``FsPort``."""

from __future__ import annotations

from pyforge.marshal.core.skill_projection import (
    CANONICAL_SKILL_TREE_REL,
    PROJECTION_MECHANISM_BY_PLATFORM,
    ProjectionPlan,
    TreeProjectionAction,
    mechanism_for_platform,
    plan_projection,
)


def test_canonical_constant_is_declared():
    assert CANONICAL_SKILL_TREE_REL == ".agents/skills"


def test_mechanism_table_has_a_posix_row():
    assert PROJECTION_MECHANISM_BY_PLATFORM["posix"] == "symlink"


def test_mechanism_for_platform_posix():
    assert mechanism_for_platform("posix") == "symlink"


def test_mechanism_for_platform_unknown_returns_none():
    assert mechanism_for_platform("nt") is None
    assert mechanism_for_platform("bogus") is None


def test_plan_projection_no_adapters_configured():
    plan = plan_projection({}, platform_name="posix")
    assert plan == ProjectionPlan(
        canonical=CANONICAL_SKILL_TREE_REL,
        platform_mechanism="symlink",
        to_project=(),
        to_remove=(),
        unsupported_trees=(),
    )


def test_plan_projection_adapters_matching_canonical_need_no_projection():
    skill_trees = {"codex": ".agents/skills", "opencode-http": ".agents/skills"}
    plan = plan_projection(skill_trees, platform_name="posix")
    assert plan.to_project == ()
    assert plan.to_remove == ()


def test_plan_projection_groups_multiple_adapters_sharing_one_tree():
    skill_trees = {
        "claude": ".claude/skills",
        "opencode": ".claude/skills",
        "codex": ".agents/skills",
        "gemini": ".agents/skills",
    }
    plan = plan_projection(skill_trees, platform_name="posix")
    assert plan.to_project == (
        TreeProjectionAction(
            tree=".claude/skills",
            adapters=("claude", "opencode"),
        ),
    )
    assert plan.to_remove == ()


def test_plan_projection_first_sync_creates_everything_desired():
    skill_trees = {"claude": ".claude/skills"}
    plan = plan_projection(skill_trees, previously_projected=(), platform_name="posix")
    assert [action.tree for action in plan.to_project] == [".claude/skills"]
    assert plan.to_remove == ()


def test_plan_projection_source_change_moves_old_tree_to_removal():
    # A project-local overlay used to declare .other/skills for "claude";
    # it now declares .claude/skills instead.
    skill_trees = {"claude": ".claude/skills"}
    plan = plan_projection(skill_trees, previously_projected={".other/skills"}, platform_name="posix")
    assert [action.tree for action in plan.to_project] == [".claude/skills"]
    assert plan.to_remove == (".other/skills",)


def test_plan_projection_converged_state_is_still_reported_as_desired():
    # A tree already projected AND still desired: plan_projection still
    # names it in to_project (whether it is a filesystem no-op is decided
    # by cli/adapters.py comparing live symlink state, not by this pure
    # function -- see this module's own docstring).
    skill_trees = {"claude": ".claude/skills"}
    plan = plan_projection(skill_trees, previously_projected={".claude/skills"}, platform_name="posix")
    assert [action.tree for action in plan.to_project] == [".claude/skills"]
    assert plan.to_remove == ()


def test_plan_projection_unsupported_platform_takes_no_action():
    skill_trees = {"claude": ".claude/skills"}
    plan = plan_projection(skill_trees, previously_projected={".stale/skills"}, platform_name="nt")
    assert plan.platform_mechanism is None
    assert plan.to_project == ()
    assert plan.to_remove == ()  # conservative: removal is skipped too
    assert plan.unsupported_trees == (".claude/skills",)


def test_plan_projection_unsupported_platform_with_nothing_desired_reports_nothing():
    plan = plan_projection({"codex": ".agents/skills"}, platform_name="nt")
    assert plan.platform_mechanism is None
    assert plan.unsupported_trees == ()


def test_plan_projection_desired_trees_sorted_deterministically():
    skill_trees = {"gemini": ".claude/skills", "zzz-custom": ".zzz/skills"}
    plan = plan_projection(skill_trees, platform_name="posix")
    assert [action.tree for action in plan.to_project] == [".claude/skills", ".zzz/skills"]


def test_plan_projection_removal_set_sorted_deterministically():
    plan = plan_projection({}, previously_projected={".z/skills", ".a/skills"}, platform_name="posix")
    assert plan.to_remove == (".a/skills", ".z/skills")


# --- Story 136.4 (AD-36 amended, CAP-6 amended): the per-skill layout -----------------------------------------------


def test_per_skill_layout_is_decided_from_live_state_alone():
    """The layout of a projected tree comes from its live state alone, never from the platform: absent or a symlink is
    ``directory`` (today's one directory symlink), a real directory holding a skill's link is ``per-skill``, and any
    other real occupant is ``conflict`` (``MRS-ADP-007``, as before)."""
    import inspect

    from pyforge.marshal.core import skill_projection

    decide = skill_projection.decide_tree_layout
    assert decide(is_symlink=False, exists=False, is_dir=False, has_skill_link=False) == "directory"
    assert decide(is_symlink=True, exists=True, is_dir=True, has_skill_link=False) == "directory"
    assert decide(is_symlink=True, exists=False, is_dir=False, has_skill_link=False) == "directory"
    assert decide(is_symlink=False, exists=True, is_dir=True, has_skill_link=True) == "per-skill"
    assert decide(is_symlink=False, exists=True, is_dir=True, has_skill_link=False) == "conflict"
    assert decide(is_symlink=False, exists=True, is_dir=False, has_skill_link=False) == "conflict"
    assert "platform_name" not in inspect.signature(decide).parameters
    assert skill_projection.PROJECTION_MECHANISM_BY_PLATFORM == {"posix": "symlink"}


def test_a_link_into_a_versioned_skill_directory_is_identified_by_its_skill_md():
    """A link's identity is read from its target (finding B8): ``pyforge-x`` -> ``pyforge-x/active/pyforge-x`` is
    ``pyforge-x``'s link when that directory's ``SKILL.md`` names ``pyforge-x``; a target outside the canonical tree,
    or one whose ``SKILL.md`` names another skill, is not."""
    from pathlib import PurePosixPath

    from pyforge.marshal.core import skill_projection

    canonical = PurePosixPath("/h/.agents/skills")
    links = skill_projection.links_skill
    assert links(
        "a", resolved=canonical / "a", canonical=canonical, canonical_entry=canonical / "a", declared_name=None
    )
    versioned = canonical / "pyforge-x" / "0.1.0" / "pyforge-x"
    assert links(
        "pyforge-x",
        resolved=versioned,
        canonical=canonical,
        canonical_entry=canonical / "pyforge-x",
        declared_name="pyforge-x",
    )
    assert not links(
        "pyforge-x",
        resolved=versioned,
        canonical=canonical,
        canonical_entry=canonical / "pyforge-x",
        declared_name="pyforge-y",
    )
    assert not links(
        "a",
        resolved=PurePosixPath("/elsewhere/a"),
        canonical=canonical,
        canonical_entry=canonical / "a",
        declared_name="a",
    )
    assert not links("a", resolved=canonical, canonical=canonical, canonical_entry=canonical / "a", declared_name="a")


def test_skill_md_name_reads_the_frontmatter_name():
    from pyforge.marshal.core import skill_projection

    name = skill_projection.skill_md_name
    assert name("---\nname: pyforge-x\ndescription: d\n---\n# body\n") == "pyforge-x"
    assert name("---\nname: 'quoted'\n---\n") == "quoted"
    assert name("# no frontmatter\nname: x\n") is None
    assert name("---\ndescription: d\n---\nname: late\n") is None
    assert name(None) is None
    assert name("") is None


# --- Story 139.21 (MARSHL-CAP-6 amended 2026-12-07): a tree the repository tracks whole --------------------------------


def test_the_planner_reads_a_tree_git_tracks_whole():
    """A tree is tracked when git tracks its own path, or an entry in it for every skill git tracks in the canonical
    tree (at least one); an ignored extra in the tree does not change the answer, and a tree git tracks nothing of is
    not tracked."""
    from pyforge.marshal.core import skill_projection

    canonical = frozenset({"a", "b"})
    tracked = skill_projection.is_tracked_tree
    links = (".claude/skills/a", ".claude/skills/b")
    assert tracked(".claude/skills", tracked_paths=links, canonical_names=canonical)
    assert tracked(".claude/skills", tracked_paths=(".claude/skills",), canonical_names=canonical)
    assert not tracked(".claude/skills", tracked_paths=links[:1], canonical_names=canonical)
    assert not tracked(".claude/skills", tracked_paths=(), canonical_names=canonical)
    assert not tracked(".claude/skills", tracked_paths=(), canonical_names=frozenset())
    assert tracked(".gemini/skills", tracked_paths=(".gemini/skills/x",), canonical_names=frozenset())
    assert not tracked(
        ".claude/skills", tracked_paths=(".claude/skills-old/a", ".claude/skills-old/b"), canonical_names=canonical
    )
    names = skill_projection.tracked_entry_names
    assert names(".agents/skills", (".agents/skills/a/SKILL.md", ".agents/skills/b", ".agents/other")) == {"a", "b"}


def test_a_tree_of_tracked_links_plans_no_write():
    skill_trees = {"claude": ".claude/skills", "codex": ".agents/skills"}
    plan = plan_projection(
        skill_trees,
        previously_projected=(),
        tracked=(".claude/skills",),
        platform_name="posix",
    )
    assert plan.to_project == ()
    assert plan.to_remove == ()
    assert plan.tracked == (".agents/skills", ".claude/skills")


def test_a_recorded_tree_git_now_tracks_is_never_removed():
    """A home parked before the move recorded `.agents/skills` as projected; it is the canonical tree now, and the
    harness folder of links is tracked: neither is ever planned for removal."""
    plan = plan_projection(
        {"claude": ".claude/skills"},
        previously_projected={".agents/skills", ".claude/skills"},
        tracked=(".claude/skills",),
        platform_name="posix",
    )
    assert plan.to_project == ()
    assert plan.to_remove == ()
    assert plan.tracked == (".agents/skills", ".claude/skills")


def test_the_canonical_tree_is_never_planned_for_removal_even_where_git_tracks_nothing():
    plan = plan_projection({}, previously_projected={CANONICAL_SKILL_TREE_REL, ".old/skills"}, platform_name="posix")
    assert plan.to_remove == (".old/skills",)
    assert plan.tracked == (CANONICAL_SKILL_TREE_REL,)


def test_a_tracked_tree_needs_no_mechanism():
    plan = plan_projection(
        {"claude": ".claude/skills", "codex": ".agents/skills"}, tracked=(".claude/skills",), platform_name="nt"
    )
    assert plan.unsupported_trees == ()
    assert plan.tracked == (".agents/skills", ".claude/skills")
