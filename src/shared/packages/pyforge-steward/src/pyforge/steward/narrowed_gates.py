"""Story 246.1 (STEWRD-CAP-223): whether the duplicate and finished gates still run.

``pyforge.steward.narrowed_gates`` is ON everywhere by default. ON: those gates do not run.
OFF: the fallback, the duplicate and finished gates still run.
"""

from __future__ import annotations

from pyforge.core.flags import read_boolean

FLAG_KEY = "pyforge.steward.narrowed_gates"


def narrowed_gates_on() -> bool:
    return read_boolean(FLAG_KEY, default=True)


def duplicate_gates_run() -> bool:
    return not narrowed_gates_on()
