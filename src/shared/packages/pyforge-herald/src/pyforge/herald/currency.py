"""``herald deck currency`` -- the author's wrapper over the currency check
(spec-pyforge-herald CAP-66, pyforge-herald:AD-24).

The check itself is ``scripts/deck_currency.py``: one clone-pure script that
imports only the standard library and PyYAML, so doctor's advisory source
(spec-pyforge-doctor CAP-101) and the operator's weekly routine run it with no
pixi environment. This module adds nothing to its judgement. It finds the
script, runs it once with this interpreter, lets its report reach the terminal
unchanged, and hands back its exit code: ``0`` on a ``current`` or ``drifted``
verdict, ``2`` when the check cannot run. Any other code means the script
itself broke (an interpreter without PyYAML, say), and is a ``HeraldError``,
exit ``1``, so the wrapper stays inside herald's closed exit-code set
(``contract.md`` § *Exit codes*).

The script is looked for in the checkout the wrapper runs from (the nearest
directory at or above the working directory that holds
``scripts/deck_currency.py``), then in ``--root``. ``--root`` defaults to that
checkout: the tree judged is the tree the author is standing in.
"""

from __future__ import annotations

import sys
from collections.abc import Sequence
from pathlib import Path

from pyforge.core.process import PosixProcess, ProcessError

from . import errors

#: The one process launcher (``pyforge.core.process``, the kernel's subprocess seam);
#: a test replaces it with a recorder.
PROCESS = PosixProcess()

SCRIPT_REL = Path("scripts") / "deck_currency.py"
"""Where the check lives in a checkout of this repository."""

PASSED_THROUGH = frozenset({0, 2})
"""The script's own exit codes, both inside herald's closed set: ``0`` on
either verdict, ``2`` when it cannot run."""


def find_checkout(start: Path) -> Path | None:
    """The nearest directory at or above ``start`` that holds
    ``scripts/deck_currency.py``, or ``None``."""
    start = start.resolve()
    for candidate in (start, *start.parents):
        if (candidate / SCRIPT_REL).is_file():
            return candidate
    return None


def resolve(root: Path | None, *, cwd: Path) -> tuple[Path, Path]:
    """``(script, root)`` for one run: the script from the checkout at or above
    ``cwd`` (else from ``root``), and ``root`` defaulting to that checkout.

    Raises ``errors.HeraldError`` when neither holds the script."""
    checkout = find_checkout(cwd)
    if checkout is not None:
        return checkout / SCRIPT_REL, (root if root is not None else checkout)
    if root is not None and (root / SCRIPT_REL).is_file():
        return root / SCRIPT_REL, root
    where = f"at or above {cwd}" + (f" or in --root {root}" if root is not None else "")
    raise errors.HeraldError(f"cannot run the currency check: no {SCRIPT_REL.as_posix()} {where}")


def argv(script: Path, root: Path, *, json_output: bool, decks: Sequence[str]) -> list[str]:
    """The one command the wrapper runs: this interpreter over the script."""
    out = [sys.executable, str(script), "--root", str(root)]
    if json_output:
        out.append("--json")
    for deck in decks:
        out += ["--deck", deck]
    return out


def run(root: Path | None, *, cwd: Path, json_output: bool = False, decks: Sequence[str] = ()) -> int:
    """Run the check once, its stdout and stderr going straight to this
    process's, and return its exit code (``0`` or ``2``).

    Raises ``errors.HeraldError`` when the script cannot be found or started,
    or exits with a code outside ``PASSED_THROUGH``."""
    script, resolved_root = resolve(root, cwd=cwd)
    command = argv(script, resolved_root, json_output=json_output, decks=decks)
    try:
        # inherit_stdio: the script's report reaches the terminal as it prints it, unchanged.
        completed = PROCESS.run(command, cwd=cwd, inherit_stdio=True)
    except ProcessError as exc:
        raise errors.HeraldError(f"cannot run the currency check: {exc}") from exc
    if completed.returncode not in PASSED_THROUGH:
        raise errors.HeraldError(
            f"the currency check {SCRIPT_REL.as_posix()} exited {completed.returncode}, outside its own 0/2 "
            "(an interpreter without PyYAML, or a crash before its own error handling)"
        )
    return completed.returncode
