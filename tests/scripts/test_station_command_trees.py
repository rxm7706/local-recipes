"""Every station's command tree, walked live where every station is installed (steward Story 22.3, UNIFY-CAP-5).

`pyforge-guild` carries all eight roster stations, so this module runs there (the `scripts-lib-test` lane). Each
station's primary console script is walked once, in a fresh child, by ``pyforge.core.cli_tree``; the parity matrix
holds every top-level command reachable through ``pyforge <station>``. A roster station with no console script here,
or one the walker cannot read, fails: nothing is skipped.
"""

from __future__ import annotations

import functools
from collections.abc import Callable, Mapping

import pytest
from pyforge.core import dispatch
from pyforge.core.cli_tree import Command, walk_script
from pyforge.core.roster import STATIONS


def walk_stations(
    stations: tuple[str, ...],
    script_map: Mapping[str, str],
    walk: Callable[[str], Command],
) -> dict[str, tuple[str, Command]]:
    """Each station's primary console script and its walked tree; an AssertionError names every station missing."""
    missing = [s for s in stations if s not in script_map]
    assert not missing, (
        f"roster station(s) with no console script in this environment: {missing}"
    )
    return {s: (script_map[s], walk(script_map[s])) for s in stations}


@functools.cache
def walked() -> dict[str, tuple[str, Command]]:
    return walk_stations(STATIONS, dispatch.resolve_script_map(), walk_script)


def test_every_roster_station_is_walked_and_each_top_level_command_is_reachable() -> (
    None
):
    trees = walked()
    mapping = dispatch.resolve_script_map()
    for station, (script, tree) in trees.items():
        assert tree.children, f"{station} ({script}) walked to no command"
        for command in tree.children:
            verb = command.path[0]
            assert dispatch.dispatch_argv(
                ["pyforge", station, verb], script_map=mapping
            ) == [script, verb]


def test_a_roster_station_without_a_console_script_fails_the_walk() -> None:
    with pytest.raises(
        AssertionError, match=r"no console script in this environment: \['ghost'\]"
    ):
        walk_stations(
            ("doctor", "ghost"), {"doctor": "doctor"}, lambda script: Command(())
        )


def test_the_front_door_keeps_no_waiver_for_a_station_it_cannot_read() -> None:
    assert not hasattr(dispatch, "PREPARATORY_UNINTROSPECTABLE")
