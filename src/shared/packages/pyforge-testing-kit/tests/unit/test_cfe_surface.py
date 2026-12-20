"""Unit tests for ``pyforge.testing_kit.cfe_surface`` (Story 83.19; the real tree, steward Story 164.9)."""

import pytest

from pyforge.testing_kit.cfe_surface import (
    CFE_CHANGELOG_PATH,
    CFE_CHANGELOG_PATHS,
    CFE_GIT_PATHSPECS,
    CFE_PRE_MOVE_FILES,
    CFE_PRE_MOVE_PREFIX,
    CFE_SURFACE_FILES,
    CFE_SURFACE_PREFIXES,
    is_cfe_commit_path,
    is_cfe_surface_path,
)

HARNESS_SKILL_FOLDERS = (".claude/skills", ".devin/skills")
#: The server where a commit made before steward Story 168.1 names it; joined from segments, a record of history.
OLD_SERVER = "/".join((".claude", "tools", "conda_forge_server.py"))


@pytest.mark.parametrize(
    ("path", "on_surface"),
    [
        (".agents/skills/conda-forge-expert/SKILL.md", True),
        (".agents/skills/conda-forge-expert/CHANGELOG.md", True),
        (".agents/skills/conda-forge-expert/scripts/_http.py", True),
        (".agents/scripts/conda-forge-expert/foo.sh", True),
        # Steward Story 168.1: the server and its shell client moved from .claude/tools/ to the neutral .agents/mcp/;
        # the server stays on the surface at its new path and nothing is on it at the old one.
        (".agents/mcp/conda_forge_server.py", True),
        (OLD_SERVER, False),
        (".agents\\skills\\conda-forge-expert\\SKILL.md", True),
        # Steward Story 164.9: each harness folder holds a link to the skill; git tracks the link as one file at its
        # own path, and a change of the link changes the skill that harness loads.
        (".claude/skills/conda-forge-expert", True),
        (".devin/skills/conda-forge-expert", True),
        # git tracks nothing below a link, so a path there is never a change git reports.
        (".claude/skills/conda-forge-expert/SKILL.md", False),
        (".claude/skills/conda-forge-expert/CHANGELOG.md", False),
        (".devin/skills/conda-forge-expert/SKILL.md", False),
        (".agents/skills/conda-forge-expert-other/SKILL.md", False),
        (".claude/skills/conda-forge-expert-other", False),
        (".agents/mcp/conda_forge_server.py.bak", False),
        # Review of Story 168.1, L9: the shell client of the server is on the surface beside it (the skill tests run it)
        (".agents/mcp/mcp_call.py", True),
        (".agents/mcp/servers.toml", False),
        ("src/shared/packages/pyforge-marshal/src/pyforge/marshal/foo.py", False),
    ],
)
def test_is_cfe_surface_path(path: str, on_surface: bool) -> None:
    assert is_cfe_surface_path(path) is on_surface


def test_the_git_pathspecs_cover_exactly_the_classified_surface() -> None:
    # A pathspec a guard passes to git and the prefix/file classifier dispatch uses must name
    # the same surface, or a commit could be excluded by one and missed by the other.
    assert set(CFE_GIT_PATHSPECS) == {p.rstrip("/") for p in CFE_SURFACE_PREFIXES} | CFE_SURFACE_FILES
    assert CFE_CHANGELOG_PATH.startswith(CFE_SURFACE_PREFIXES[0])


def test_the_surface_is_on_the_real_tree() -> None:
    """Steward Story 164.9: every skill is a real folder under ``.agents/skills/``; a harness folder holds only links.

    A prefix or pathspec below a harness link names a path git never tracks, so a guard keyed on it sees nothing."""
    for entry in (*CFE_SURFACE_PREFIXES, *CFE_GIT_PATHSPECS, CFE_CHANGELOG_PATH):
        folder = "/".join(entry.split("/")[:2])
        if folder in HARNESS_SKILL_FOLDERS:
            assert entry.count("/") == 2, f"{entry!r} lies below a harness link, where git tracks nothing"


@pytest.mark.parametrize(
    ("path", "in_a_commit"),
    [
        (f"{CFE_PRE_MOVE_PREFIX}SKILL.md", True),
        (f"{CFE_PRE_MOVE_PREFIX}CHANGELOG.md", True),
        (".agents/skills/conda-forge-expert/scripts/_http.py", True),
        (".agents/scripts/conda-forge-expert/foo.sh", True),
        # Steward Story 168.1: a commit made before the server moved to .agents/mcp/ names it under .claude/tools/.
        (".agents/mcp/conda_forge_server.py", True),
        (".agents/mcp/mcp_call.py", True),
        (OLD_SERVER, True),
        (OLD_SERVER.replace("conda_forge_server", "mcp_call"), False),
        (CFE_PRE_MOVE_PREFIX.rstrip("/"), True),  # the harness link today
        (f"{CFE_PRE_MOVE_PREFIX.rstrip('/')}-other/SKILL.md", False),
        ("src/shared/packages/pyforge-marshal/src/pyforge/marshal/foo.py", False),
    ],
)
def test_a_commit_path_is_read_before_the_move_and_after_it(path: str, in_a_commit: bool) -> None:
    """Steward Story 164.11: a commit made before Story 164.9 names the skill's files in its old folder, where the
    harness link is now; a reader of history (a guard over a branch, the landed-retro scan) reads both folders."""
    assert is_cfe_commit_path(path) is in_a_commit


def test_the_changelog_is_named_at_both_paths_and_the_old_folder_is_the_harness_link() -> None:
    assert CFE_CHANGELOG_PATHS == (CFE_CHANGELOG_PATH, f"{CFE_PRE_MOVE_PREFIX}CHANGELOG.md")
    assert CFE_CHANGELOG_PATH.startswith(CFE_SURFACE_PREFIXES[0])
    assert CFE_PRE_MOVE_PREFIX.rstrip("/") in CFE_SURFACE_FILES
    assert not is_cfe_surface_path(f"{CFE_PRE_MOVE_PREFIX}SKILL.md")


def test_the_server_before_its_move_is_a_commit_path_and_not_a_surface_path() -> None:
    """Steward Story 168.1: a history reader (a guard over a branch cut before the move, the mason per-commit scan)
    still sees an old commit's edit of the server; the pathspecs and the surface name only where git tracks it now."""
    assert CFE_PRE_MOVE_FILES == frozenset({OLD_SERVER})
    assert CFE_PRE_MOVE_FILES.isdisjoint(CFE_SURFACE_FILES)
    assert CFE_PRE_MOVE_FILES.isdisjoint(CFE_GIT_PATHSPECS)
