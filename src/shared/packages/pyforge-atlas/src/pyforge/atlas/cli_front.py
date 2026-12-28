"""The CLI's front when the pipeline engine is not installed (atlas Story 33.3, ATLAS-CAP-74).

A plain ``pyforge-atlas`` install carries pyforge-core alone; Kedro and the libraries atlas's pipelines import are
the ``kedro`` extra. Without them ``--help`` and the bare listing answer from ``VERBS``, which a test holds to
Kedro's live project commands, and a verb runs in ``-e pyforge-atlas`` when that environment is installed in the same
pixi workspace (CORE-CAP-18's ``rerun_argv``, behind its kill switch), or is refused naming it. This module imports
nothing the extra brings; ``[tool.pyforge.install-split]`` and the dependency gate hold it to that.
"""

from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

from pyforge.core.dispatch import FRONT_DOOR_RERUN_FLAG_KEY, RERUN_GUARD_ENV, rerun_argv
from pyforge.core.flags import UnknownEnvironmentError, kill_switch_on
from pyforge.core.process import PosixProcess, ProcessError

ENGINE_MODULE = "kedro"
ENGINE_EXTRA = "kedro"
ENGINE_ENVIRONMENT = "pyforge-atlas"
EXIT_USAGE = 2

#: Kedro's project commands and their one-line help, as Kedro prints them
VERBS: dict[str, str] = {
    "ipython": "Open IPython with project specific variables loaded.",
    "package": "Package the Kedro project as a Python wheel and export the configuration.",
    "run": "Run the pipeline.",
}


def engine_installed() -> bool:
    try:
        return importlib.util.find_spec(ENGINE_MODULE) is not None
    except ImportError, ValueError:
        return False


def _listing() -> str:
    width = max(len(verb) for verb in VERBS)
    lines = [
        "Usage: pyforge-atlas [OPTIONS] COMMAND [ARGS]...",
        "",
        f"  The pipeline engine ({ENGINE_MODULE}) is not installed in this environment: the commands run in",
        f"  -e {ENGINE_ENVIRONMENT}, or after installing pyforge-atlas[{ENGINE_EXTRA}].",
        "",
        "Options:",
        "  --version  Show the version and exit.",
        "  --help     Show this message and exit.",
        "",
        "Commands:",
        *(f"  {verb.ljust(width)}  {summary}" for verb, summary in VERBS.items()),
    ]
    return "\n".join(lines)


def answer(cli_args: list[str]) -> int:
    """Answer ``pyforge-atlas <cli_args>`` without the engine; the exit code."""
    if not cli_args:
        print(_listing())
        return EXIT_USAGE
    if cli_args[0] in {"-h", "--help"}:
        print(_listing())
        return 0
    verb = cli_args[0]
    if verb not in VERBS:
        print(f"pyforge-atlas: no such command {verb!r}; commands: {', '.join(VERBS)}", file=sys.stderr)
        return EXIT_USAGE
    try:
        rerun = rerun_argv("atlas", cli_args) if kill_switch_on(FRONT_DOOR_RERUN_FLAG_KEY) else None
    except UnknownEnvironmentError as bad:
        print(str(bad), file=sys.stderr)
        return EXIT_USAGE
    if rerun is None:
        print(
            f"pyforge-atlas: {verb} needs the pipeline engine ({ENGINE_MODULE}), which is not installed in this "
            f"environment; it runs in -e {ENGINE_ENVIRONMENT}: pixi run -e {ENGINE_ENVIRONMENT} pyforge atlas "
            f"{' '.join(cli_args)}, or install pyforge-atlas[{ENGINE_EXTRA}]",
            file=sys.stderr,
        )
        return EXIT_USAGE
    print(
        f"pyforge-atlas: the pipeline engine is not installed here; running it in -e {ENGINE_ENVIRONMENT}",
        file=sys.stderr,
        flush=True,
    )
    sys.stdout.flush()
    try:
        result = PosixProcess().run(rerun, cwd=Path.cwd(), inherit_stdio=True, env={**os.environ, RERUN_GUARD_ENV: "1"})
    except ProcessError as exc:
        print(f"pyforge-atlas: {exc}", file=sys.stderr)
        return 1
    return result.returncode
