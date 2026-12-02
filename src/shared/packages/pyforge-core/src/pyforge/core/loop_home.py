"""Where bmad-loop homes live: the one resolver (spec-pyforge-core:CAP-15, AD-67; marshal Story 136.1).

A loop home is a git worktree of the repository on ``loop/<slug>``, under one root. ``BMAD_LOOP_HOME_ROOT`` overrides
that root; unset, it is ``~/.bmad-loops``. Before Story 136.1 fourteen files resolved the root four different ways,
ten of them ignoring the override, so ``marshal init`` provisioned homes under an override that steward, doctor and the
runtime scripts never looked in. Every caller now asks this module, and ``tests/scripts/test_loop_home_has_one_resolver.py``
reds any other file that holds the name.

Kept out of this leaf: which children of the root count as homes, and what a caller does in them (each caller keeps
its own enumeration), and any home-directory default for a caller that must never read one (django-pyforge's front
door asks ``loop_home_root_override`` alone).
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path

ENV_LOOP_HOME_ROOT = "BMAD_LOOP_HOME_ROOT"
LOOP_HOME_DIRNAME = ".bmad-loops"


def loop_home_root_override(environ: Mapping[str, str] | None = None) -> Path | None:
    """The root ``BMAD_LOOP_HOME_ROOT`` names in ``environ`` (default ``os.environ``), or ``None``.

    The value is stripped; empty or unset reads as ``None``. Otherwise ``~`` is expanded and a relative value is
    anchored at the working directory, once, here: ``git -C <repo> worktree add`` resolves a relative path against the
    repository while a file write resolves it against the working directory, so a relative root left as it is would
    put one home in two places."""
    value = (os.environ if environ is None else environ).get(ENV_LOOP_HOME_ROOT, "").strip()
    if not value:
        return None
    root = Path(value).expanduser()
    if not root.is_absolute():
        root = Path.cwd() / root
    return root


def loop_home_root(environ: Mapping[str, str] | None = None) -> Path:
    """The loop-home root: the override (``loop_home_root_override``), else ``Path.home() / LOOP_HOME_DIRNAME``.

    When neither resolves, ``Path.home()``'s ``RuntimeError`` passes through unchanged; ``environ={}`` asks for the
    default root alone, whatever the process environment holds."""
    override = loop_home_root_override(environ)
    if override is not None:
        return override
    return Path.home() / LOOP_HOME_DIRNAME
