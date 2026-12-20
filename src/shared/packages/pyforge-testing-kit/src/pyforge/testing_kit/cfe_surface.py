"""The conda-forge-expert (CFE) surface, defined once beside ``branch_diff_guard`` (Story 83.19).

The CFE skill tree, its scripts tree and the CFE MCP server, which lives in the neutral ``.agents/mcp/`` folder since
steward Story 168.1 (it was under ``.claude/tools/``). ``branch_diff_guard.unsanctioned_commits``
takes it as ``pathspec=CFE_GIT_PATHSPECS, changelog_path=CFE_CHANGELOG_PATH``.

On the real tree (steward Story 164.9): every skill is a real folder under ``.agents/skills/``, and the
harness folders ``.claude/skills/`` and ``.devin/skills/`` hold only links to it. git tracks nothing below
a link, so the skill's prefix is ``.agents/skills/conda-forge-expert/``; each harness link is tracked as one
file at its own path, and it is on the surface because a change of the link changes the skill that harness
loads. ``scripts/mason_cfe_surface_check.py``, ``scripts/cfe_rebuild_guard_check.py`` and
``scripts/commit_msg_hook.py`` load this module from the tree (steward Story 164.11), so the four matchers steward's
lane owns take the surface from here.

A commit made before the move names the skill's files in its old folder, where the harness link is now, and the server
at its old path, where git tracks nothing now. A reader of history (a guard over a branch cut before the move, the scan
of landed retros, the per-commit scan of mason's history) reads those paths too: ``is_cfe_commit_path`` and
``CFE_CHANGELOG_PATHS``; ``changelog_paths`` gives any skill's changelog at both paths.

Marshal's dispatch keeps a runtime mirror (``pyforge.marshal.core.dispatch_cfe_commit``)
because a production station never depends on this test-time kit; marshal's unit suite
fails when that mirror differs from the definitions here.
"""

from __future__ import annotations

#: Every skill's real folder since steward Story 164.9, and where it was before the move.
SKILL_ROOT = ".agents/skills/"
PRE_MOVE_SKILL_ROOT = ".claude/skills/"

CFE_CHANGELOG_PATH = ".agents/skills/conda-forge-expert/CHANGELOG.md"

#: The skill's folder before the move (a harness link since): a commit made before it names the skill's files here.
CFE_PRE_MOVE_PREFIX = ".claude/skills/conda-forge-expert/"

#: The changelog today and before the move: a sanctioned ``retro(cfe):`` commit moved one of them.
CFE_CHANGELOG_PATHS: tuple[str, ...] = (CFE_CHANGELOG_PATH, CFE_PRE_MOVE_PREFIX + "CHANGELOG.md")

CFE_SURFACE_PREFIXES: tuple[str, ...] = (
    ".agents/skills/conda-forge-expert/",
    ".agents/scripts/conda-forge-expert/",
)

# The MCP server and its shell client (steward Story 168.1), and the two harness links to the skill (each one tracked file).
CFE_SURFACE_FILES: frozenset[str] = frozenset(
    {
        ".agents/mcp/conda_forge_server.py",
        ".agents/mcp/mcp_call.py",
        ".claude/skills/conda-forge-expert",
        ".devin/skills/conda-forge-expert",
    }
)

#: Files the surface named before they moved (steward Story 168.1: the server left ``.claude/tools/`` for
#: ``.agents/mcp/``). A commit made before the move names them here; a path guard keyed on the surface never does.
#: Joined from segments: the name is a record of history, not a path git tracks.
CFE_PRE_MOVE_FILES: frozenset[str] = frozenset({"/".join((".claude", "tools", "conda_forge_server.py"))})

# Git pathspecs covering the whole surface (``git log`` / ``git diff``).
CFE_GIT_PATHSPECS: tuple[str, ...] = (
    ".agents/skills/conda-forge-expert",
    ".agents/scripts/conda-forge-expert",
    ".agents/mcp/conda_forge_server.py",
    ".agents/mcp/mcp_call.py",
    ".claude/skills/conda-forge-expert",
    ".devin/skills/conda-forge-expert",
)


def is_cfe_surface_path(path: str) -> bool:
    """True when the repo-relative ``path`` is on the CFE surface."""
    normalized = path.replace("\\", "/")
    return normalized in CFE_SURFACE_FILES or normalized.startswith(CFE_SURFACE_PREFIXES)


def is_cfe_commit_path(path: str) -> bool:
    """True when a path a commit names is on the CFE surface, in a commit made after the move or before it."""
    normalized = path.replace("\\", "/")
    return (
        is_cfe_surface_path(normalized)
        or normalized in CFE_PRE_MOVE_FILES
        or normalized.startswith(CFE_PRE_MOVE_PREFIX)
    )


def changelog_paths(changelog_path: str) -> frozenset[str]:
    """``changelog_path``, and for a skill's changelog its path before the move (steward Story 164.11)."""
    if changelog_path.startswith(SKILL_ROOT):
        return frozenset({changelog_path, PRE_MOVE_SKILL_ROOT + changelog_path[len(SKILL_ROOT) :]})
    return frozenset({changelog_path})
