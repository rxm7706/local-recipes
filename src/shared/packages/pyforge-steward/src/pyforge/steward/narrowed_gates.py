"""Story 246.1 and 246.2 (STEWRD-CAP-223): whether duplicate gates run and remaining checks narrow.

``pyforge.steward.narrowed_gates`` is ON everywhere by default. ON: duplicate and finished
gates do not run, and remaining checks judge only what they need. OFF: the fallback, those
gates still run and remaining checks keep their earlier reach.
"""

from __future__ import annotations

from pyforge.core.flags import read_boolean

FLAG_KEY = "pyforge.steward.narrowed_gates"


def narrowed_gates_on() -> bool:
    return read_boolean(FLAG_KEY, default=True)


def duplicate_gates_run() -> bool:
    return not narrowed_gates_on()


def remaining_checks_narrowed() -> bool:
    return narrowed_gates_on()
