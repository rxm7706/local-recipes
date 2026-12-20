"""Where the planning store is: the one resolver (CORE-CAP-16; marshal Story 139.1).

After the move to BMAD v7 the estate's planning store is one program, ``program-pyforge``, under
``_bmad-output/``. It holds one initiative for each of the eight stations and a ninth, the guild's, which holds the
four governance Specs and is no station (operator rulings 2026-12-07 (ah), (ai) and (bf)). Every station asks this
module where its initiative is, for a checkout root it passes, and builds any path under the initiative from
``initiative_dir``; ``tests/scripts/test_planning_store_has_one_resolver.py`` reds any other file that holds the
program's folder name, the initiative prefix or the script's relative path, outside its reasoned pins.

The module opens no file. It never reads ``core.active_initiative``, one value for a checkout while eight stations
share one, nor a marker or a config: the station comes from the caller or from ``BMAD_ACTIVE_PROJECT``. It holds no
path for a Spec's companions (``contract.md``, ``glossary.md`` and the rest): where they sit is steward Story 164.4's
rule, and a reader composes ``initiative_dir`` with the folder its own read of that rule gives. Like every module of
the leaf it imports only the standard library and ``pyforge.core``, so a script with no installed package loads it
from the tree with ``src/shared/packages/pyforge-core/src`` on ``sys.path``.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path

from pyforge.core.errors import PyforgeError
from pyforge.core.roster import STATIONS, long_form

_OUTPUT = "_bmad-output"
_PROGRAM = "program-pyforge"
_TICKETS = "tickets"
_INITIATIVE_PREFIX = "initiative-pyforge-"
_GUILD = "guild"
_TICKETS_SCRIPT = "_bmad/method/scripts/tickets.py"
_PROJECTS = "projects"
_EXECUTION = "implementation-artifacts"
_ENV_ACTIVE_PROJECT = "BMAD_ACTIVE_PROJECT"


class PlanningStoreError(PyforgeError):
    """A name that is no station of the roster and not ``guild`` where the resolver needs one."""


def _station(name: str) -> str | None:
    """The short form of a roster station given in its short or its ``pyforge-`` form, else ``None``."""
    if name in STATIONS:
        return name
    for station in STATIONS:
        if name == long_form(station):
            return station
    return None


def store_root(repo_root: Path) -> Path:
    """The program folder of the checkout at ``repo_root``: ``<repo_root>/_bmad-output/program-pyforge``."""
    return Path(repo_root) / _OUTPUT / _PROGRAM


def initiative_dir(repo_root: Path, station: str) -> Path:
    """The initiative folder of ``station``: ``<store_root>/tickets/initiative-pyforge-<station>``.

    ``station`` is a station of ``pyforge.core.roster.STATIONS`` in its short or its ``pyforge-`` form, or ``guild``,
    the ninth initiative. Any other name raises ``PlanningStoreError``. The folder may not exist."""
    short = _GUILD if station == _GUILD else _station(station)
    if short is None:
        raise PlanningStoreError(
            f"{station!r} names no initiative: give a station of {', '.join(STATIONS)} (short or pyforge- form) or "
            f"{_GUILD!r}"
        )
    return store_root(repo_root) / _TICKETS / f"{_INITIATIVE_PREFIX}{short}"


def initiatives() -> tuple[str, ...]:
    """The nine initiatives by name: the eight stations in roster order, then ``guild``."""
    return (*STATIONS, _GUILD)


def active_station(environ: Mapping[str, str] | None = None) -> str | None:
    """The station ``BMAD_ACTIVE_PROJECT`` names in ``environ`` (default ``os.environ``), in its short form.

    The value is stripped; unset or empty answers ``None``. A station in its short or its ``pyforge-`` form answers
    that station; any other value raises ``PlanningStoreError``, ``guild`` and ``pyforge-guild`` among them, since no
    Story of the move runs a station's automation as the guild initiative (a caller that reads it names it)."""
    value = (os.environ if environ is None else environ).get(_ENV_ACTIVE_PROJECT, "").strip()
    if not value:
        return None
    station = _station(value)
    if station is None:
        raise PlanningStoreError(f"{_ENV_ACTIVE_PROJECT}={value!r} names no station of {', '.join(STATIONS)}")
    return station


def tickets_script(repo_root: Path) -> Path:
    """The ticket tree's own script v7 lays in the checkout: ``<repo_root>/_bmad/method/scripts/tickets.py``."""
    return Path(repo_root) / _TICKETS_SCRIPT


def execution_dir(repo_root: Path, station: str) -> Path:
    """A station's gitignored Tier-3 folder, ``<repo_root>/_bmad-output/projects/pyforge-<station>/`` and in it
    ``implementation-artifacts``.

    It stays where it is (operator ruling 2026-12-07 (ae)) and may be absent, as on a fresh clone: this function
    neither creates it nor raises for that. ``station`` is a station in either form; ``guild`` has no Tier-3 folder and
    raises ``PlanningStoreError``, as any other name does."""
    short = _station(station)
    if short is None:
        raise PlanningStoreError(
            f"{station!r} names no station with a Tier-3 folder: give one of {', '.join(STATIONS)} (short or "
            "pyforge- form)"
        )
    return Path(repo_root) / _OUTPUT / _PROJECTS / long_form(short) / _EXECUTION
