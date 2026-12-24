"""Canonical path resolution for conda-forge-expert scripts (Rule-2 retro, Story 5.5; steward Story 164.12).

Every script takes the repository root, the skill root and the data directory from this module alone, and
nothing in ``scripts/`` counts parents from its own file. The Rule-2 retro found ~30 hand-rolled
``Path(__file__)`` parent-walks in three shapes, two of them at the wrong depth (``feedstock_context.py`` and
``feedstock_lookup.py`` computed ``.claude/skills/data/conda-forge-expert``). Since steward Story 164.9 the
skill is a real folder under ``.agents/skills/`` and ``.claude/skills/conda-forge-expert`` is a link to it, so a
four-parent walk from a script's own file named ``.claude/data/conda-forge-expert`` when the script was reached
through the link and ``.agents/data/conda-forge-expert`` when it was reached by its real path: 33 scripts walked,
and they no longer agreed. Steward Story 164.12 moved every one of them here.

This module resolves its own file, finds the repository root by a marker walk, and names the data directory from
that root. The data directory is ``.claude/data/conda-forge-expert/`` (it is not a skill, so it did not move with
the skills). The skill root is the nearest resolved ancestor of this file that holds ``SKILL.md``.
``tests/meta/test_one_data_directory.py`` holds all of this: it imports every resolver through the link and
through the real path, and it fails on a planted script that counts parents.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

#: The data directory, relative to the repository root.
DATA_DIR_REL = Path(".claude") / "data" / "conda-forge-expert"
#: The skill's real folder, relative to the repository root (steward Story 164.9).
SKILL_REL = Path(".agents") / "skills" / "conda-forge-expert"


def get_repo_root() -> Path | None:
    """Return the monorepo root -- the nearest ancestor of this file that
    carries BOTH ``pixi.toml`` and a ``.claude/`` directory -- or ``None`` if no
    ancestor does (a symlink loop, or this module relocated outside any
    checkout).

    A marker walk over this file's resolved path, never a fixed-depth
    ``parents[N]``: this module is copied verbatim into the compiled CFE
    slices (two levels deeper), where ``parents[4]`` landed one level short --
    the "known path-depth bug" the slice-2 equivalence harness pinned on
    ``gen_yml_reference.py``; and the resolved path is the same whichever
    folder a caller reached the skill through (``.claude/skills/`` is a link
    to ``.agents/skills/``). Requiring both markers keeps the walk from
    stopping at a station package (``src/shared/packages/*`` carry a
    ``pixi.toml`` but no ``.claude/``); a nested worktree under
    ``.claude/worktrees/<x>/`` resolves to its own root, as before.

    Computed lazily, per call — never at import time — so a resolution
    failure surfaces only to a caller that actually calls this function, not
    as an import-time crash for every script that merely imports this module.

    **``None`` is a real return value, not a theoretical one: every caller
    must handle it.** It is never raised, so nothing downstream catches it
    for you — an unguarded ``get_data_dir() / "x"`` at module scope is a
    ``TypeError`` at import, which is the very crash the lazy contract exists
    to avoid. A caller that binds a path at module scope takes
    `data_dir_or_cwd()` or `repo_root_or_cwd()` instead. Each caller of the
    ``None``-returning forms handles it explicitly: ``feedstock_context.py``/
    ``feedstock_lookup.py`` disable their (optional) on-disk cache, and
    ``bootstrap_data.py`` and ``failure_catalog_generator.py`` exit with a
    diagnostic, for example.
    """
    try:
        for candidate in Path(__file__).resolve().parents:
            if (candidate / "pixi.toml").is_file() and (candidate / ".claude").is_dir():
                return candidate
        return None
    except (IndexError, OSError):
        return None


def get_data_dir() -> Path | None:
    """Return the skill-scoped data directory: ``.claude/data/conda-forge-expert/``,
    or ``None`` if `get_repo_root()` could not resolve."""
    root = get_repo_root()
    return None if root is None else root / DATA_DIR_REL


def repo_root_or_cwd() -> Path:
    """The repository root, or the current working directory when `get_repo_root()` cannot resolve one.

    For a path bound at module scope, where ``None`` would be a ``TypeError`` at import. Outside a checkout
    (this module copied somewhere with no ``pixi.toml`` and ``.claude/`` above it) the folder a command runs
    in stands for the repository; inside one the two forms agree.
    """
    return get_repo_root() or Path.cwd()


def data_dir_or_cwd() -> Path:
    """The data directory, ``.claude/data/conda-forge-expert/`` under `repo_root_or_cwd()`; never ``None``."""
    return repo_root_or_cwd() / DATA_DIR_REL


def get_skill_root() -> Path:
    """The skill's own folder: the nearest resolved ancestor of this file that holds ``SKILL.md``.

    A marker walk, so the answer is the real folder (``.agents/skills/conda-forge-expert`` in this
    repository) whichever folder a caller reached the skill through, and the skill's own files
    (``config/``, ``data/``, ``reference/``, ``pypi_conda_mappings/``) resolve the same outside a checkout.
    Raises ``RuntimeError`` when no ancestor holds ``SKILL.md``: this module is then not inside the skill.
    """
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "SKILL.md").is_file():
            return candidate
    raise RuntimeError(f"conda-forge-expert: no SKILL.md above {here}; _paths.py is not inside the skill")


def get_pinning_config() -> Path:
    """The conda-forge pinning file (``conda_build_config.yaml``) of the environment this process runs in.

    ``conda-forge-pinning`` materialises it at the environment's prefix. The recipe factory runs in ``cfe``
    (steward Story 159.2, spec-pyforge-steward CAP-190), and ``pyforge-mason`` and ``pyforge-guild`` carry the
    package too, so a build reads the pinning of the environment that runs it -- never another environment's
    prefix, which on a fresh worktree is not installed. The interpreter's own prefix (``sys.prefix``), never
    ``$CONDA_PREFIX``, which names whatever environment the calling shell activated (the review of steward Epic
    159); the shell scripts, which have no interpreter, read ``$CONDA_PREFIX``. The path may not exist (an
    environment without the package); every caller keeps its documented fallback for that case.
    """
    return Path(sys.prefix) / "conda_build_config.yaml"


#: Set to ``1`` to make every rattler-build build of the skill pass ``--no-config``.
RATTLER_NO_CONFIG_ENV = "CFE_RATTLER_NO_CONFIG"


def rattler_no_config_args() -> list[str]:
    """``["--no-config"]`` when ``CFE_RATTLER_NO_CONFIG`` is ``1``, else ``[]``.

    rattler-build loads the shared rattler configuration (``~/.config/rattler/config.toml`` and the system
    file) and its own unless it is told not to, so a mirror or a default channel there changes what a build
    resolves against. It does not read pixi's ``~/.pixi/config.toml`` (0.81.0, run on 2026-12-23; its
    ``--help`` says otherwise). Where a rattler configuration carries a mirror, that is the only route to
    conda-forge behind a firewall, so the switch is off by default (operator decision of 2026-12-23). A
    build that has to match conda-forge, such as the one before a submission, sets it. ``local_builder.py``,
    ``refresh_wave.py`` and the MCP server's ``trigger_build`` call this; the shell wrappers
    ``native-build.sh`` and ``cross-build.sh`` read the same variable themselves.
    """
    return ["--no-config"] if os.environ.get(RATTLER_NO_CONFIG_ENV) == "1" else []
