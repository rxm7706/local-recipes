"""The CLI's Kedro adapter (atlas Story 33.3, ATLAS-CAP-74): the one CLI module that imports the pipeline engine.

``__main__`` hands a verb here only when the ``kedro`` extra is installed; without it ``cli_front`` answers. A second
engine would be a second adapter beside this one, and a second extra.
"""

import os
import sys
from pathlib import Path
from typing import Any

from .cli_front import EXIT_USAGE

# The member dir (the Kedro project root), the same root the MCP face pins in
# `mcp/session.py`: .../pyforge-atlas/src/pyforge/atlas/engine_kedro.py
#     parents[0]=atlas  [1]=pyforge  [2]=src  [3]=pyforge-atlas
PROJECT_ROOT = Path(__file__).resolve().parents[3]


def discover_cli_verbs() -> frozenset[str]:
    """Return Kedro project command names for ``pyforge.atlas`` at runtime.

    Story 25.3: the atlas CLI⇄tool parity gate derives its verb inventory from
    Kedro's own project command surface — never from a hand-typed list or a
    copied Click group in ``pyforge-core``.
    """
    from kedro.framework.cli.project import project_group
    from kedro.framework.project import configure_project

    package_name = __package__ or "pyforge.atlas"
    configure_project(package_name)
    return frozenset(project_group.commands.keys())


# Epic 42 (FTFLAG-CAP-7): the switches `run` reads, spelled literally. The MCP face reads the
# same keys in `mcp/tools.py`; both go through `pyforge.core.flags`.
AGENT_PIPELINE_TOOLS_FLAG_KEY = "pyforge.atlas.agent_pipeline_tools"  # CAP-9, Story 42.1
MANIFEST_INVENTORY_FLAG_KEY = "pyforge.atlas.manifest_inventory"  # CAP-13, Story 42.2
MANIFEST_INVENTORY_PIPELINE = "universal_sbom"
RETROFIT_DEFAULT = True


# `run`'s own short help, read once: the listing is recomputed from it on every call, so a marker never sticks
# to Kedro's module-level command after its switch reads ON again, and never doubles.
_RUN_SHORT_HELP: dict[int, str] = {}


def _names_manifest_pipeline(cli_args: list[str]) -> bool:
    """Whether the invocation names the `universal_sbom` pipeline, in any spelling Click accepts.

    ``--pipeline universal_sbom``, ``--pipeline=universal_sbom`` and comma lists (``--pipelines=a,universal_sbom``).
    """
    for token in cli_args:
        for piece in token.replace("=", ",").split(","):
            if piece.strip() == MANIFEST_INVENTORY_PIPELINE:
                return True
    return False


def _retrofit_refusal(cli_args: list[str], project_group: Any) -> str | None:
    """The flag-off message for this invocation, or None; marks `run`'s help when a switch is OFF.

    No tree (``resolve_flags_path`` finds none) reads every switch ON with no read.
    """
    from pyforge.core.cutover_root import resolve_flags_path
    from pyforge.core.flags import disabled_help, kill_switch_on

    tree = resolve_flags_path()
    run_command = project_group.commands.get("run")
    if run_command is not None:
        original = _RUN_SHORT_HELP.setdefault(id(run_command), run_command.get_short_help_str())
        run_command.short_help = original
    if tree is None:
        return None
    wants_help = any(token in {"-h", "--help"} for token in cli_args)
    if wants_help and run_command is not None:
        text = _RUN_SHORT_HELP[id(run_command)]
        for key in (AGENT_PIPELINE_TOOLS_FLAG_KEY, MANIFEST_INVENTORY_FLAG_KEY):
            text = disabled_help(text, key, RETROFIT_DEFAULT, flags_path=tree)
        run_command.short_help = text
        return None
    if cli_args[:1] != ["run"]:
        return None
    keys = [AGENT_PIPELINE_TOOLS_FLAG_KEY]
    if _names_manifest_pipeline(cli_args[1:]):
        keys.append(MANIFEST_INVENTORY_FLAG_KEY)
    for key in keys:
        if not kill_switch_on(key, flags_path=tree):
            return f"flag {key} is off"
    return None


def launch(cli_args: list[str], *args: Any, **kwargs: Any) -> Any:
    """Run ``pyforge-atlas <cli_args>`` through Kedro's project command group; ``args`` and ``kwargs`` are Click's."""
    from kedro.framework.cli.project import project_group
    from kedro.framework.startup import bootstrap_project

    # Epic 42 (FTFLAG-CAP-7, Q3): `run` is the CLI face of
    # CAP-9 (Story 42.1) and, with `universal_sbom`, of CAP-13 (Story 42.2). With a
    # switch OFF the verb stays listed in `--help` marked disabled and refuses with
    # exit 2 -- usage, inside the frozen `{0, 1, 2, 130}` domain -- before Kedro runs.
    refusal = _retrofit_refusal(list(cli_args), project_group)
    if refusal is not None:
        print(f"pyforge-atlas: {refusal}", file=sys.stderr)
        return EXIT_USAGE

    # Story 33.1: dispatch to Kedro's project command group (`ipython`,
    # `package`, `run`) -- the group `discover_cli_verbs` reads for the
    # parity gate -- not to the bare `run` command `find_run_command`
    # returns, which made `pyforge atlas run …` an unexpected extra argument.
    # `bootstrap_project` configures the dotted `pyforge.atlas` package from
    # `[tool.kedro]` and hands back the metadata the group's commands take
    # as their Click `obj`. `KedroSession.create` finds its project from the
    # cwd, so the cwd moves to the member dir: from the repo root it would
    # otherwise read the repo root's own `conf/`, not atlas's catalog. The
    # caller's cwd comes back afterwards, so an in-process caller (a test, a
    # REPL) is left where it was.
    metadata = bootstrap_project(PROJECT_ROOT)

    interactive = hasattr(sys, "ps1")
    kwargs["standalone_mode"] = not interactive
    kwargs.setdefault("prog_name", "pyforge-atlas")
    # Always the project's metadata: the group's commands read it as their
    # `obj`, and no caller has another to give.
    kwargs["obj"] = metadata

    caller_cwd = os.getcwd()
    os.chdir(PROJECT_ROOT)
    try:
        return project_group(*args, **kwargs)
    finally:
        os.chdir(caller_cwd)
