"""Every station's command tree, walked live where every station is installed (steward Story 22.3, UNIFY-CAP-5).

`pyforge-guild` carries all eight roster stations, so this module runs there (the `scripts-lib-test` lane). Each
station's primary console script is walked once, in a fresh child, by ``pyforge.core.cli_tree``; the parity matrix
holds every top-level command reachable through ``pyforge <station>``. A roster station with no console script here,
or one the walker cannot read, fails: nothing is skipped.
"""

from __future__ import annotations

import functools
import re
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


#: Levels below the station: `<station> <verb>` or `<station> <noun> <verb>`, and one more where a noun has its own.
GRAMMAR_MAX_DEPTH = 3
_KEBAB = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")


def grammar_findings(station: str, tree: Command) -> list[str]:
    """Every command of ``tree`` that breaks the grammar, one line each naming it (steward Story 22.4)."""
    findings: list[str] = []
    for command in tree.walk():
        if not command.path:
            continue
        where = " ".join((station, *command.path))
        if len(command.path) > GRAMMAR_MAX_DEPTH:
            findings.append(
                f"{where}: {len(command.path)} levels below the station; at most {GRAMMAR_MAX_DEPTH}"
            )
        if not _KEBAB.match(command.path[-1]):
            findings.append(f"{where}: {command.path[-1]!r} is not kebab-case")
        if not command.help.strip():
            findings.append(f"{where}: no help line")
    return findings


def test_every_station_command_follows_the_grammar() -> None:
    findings = [
        line
        for station, (_, tree) in walked().items()
        for line in grammar_findings(station, tree)
    ]
    assert not findings, "\n".join(findings)


def test_the_grammar_names_a_command_too_deep_off_kebab_case_or_without_help() -> None:
    tree = Command(
        (),
        children=(
            Command(("good",), "Fine."),
            Command(
                ("keys",),
                "Keys.",
                children=(
                    Command(
                        ("keys", "a"),
                        "A.",
                        children=(
                            Command(
                                ("keys", "a", "b"),
                                "B.",
                                children=(Command(("keys", "a", "b", "c"), "C."),),
                            ),
                        ),
                    ),
                ),
            ),
            Command(("rotate_all",), "Snake."),
            Command(("Status",), "Capital."),
            Command(("silent",), ""),
        ),
    )

    assert grammar_findings("demo", tree) == [
        "demo keys a b c: 4 levels below the station; at most 3",
        "demo rotate_all: 'rotate_all' is not kebab-case",
        "demo Status: 'Status' is not kebab-case",
        "demo silent: no help line",
    ]


_REAL_FRONTS = """
import click
import typer


@click.group(help="A click front.")
def front():
    pass


@front.group(help="Keys.")
def keys():
    pass


@keys.command("rotate-all", help="Rotate every key.")
def rotate_all():
    pass


app = typer.Typer(help="A typer front.")
notes = typer.Typer(help="Notes.")
app.add_typer(notes, name="notes")


@notes.command("list", help="List notes.")
def list_notes():
    pass


@app.command("status", help="Show status.")
def status():
    pass


def click_main():
    front()


def typer_main():
    app()
"""


def test_a_real_click_or_typer_front_is_walked_through_its_intercepted_help(
    tmp_path,
) -> None:
    (tmp_path / "fixture_fronts.py").write_text(_REAL_FRONTS, encoding="utf-8")

    click_tree = walk_script("fixture_fronts:click_main", cwd=tmp_path)
    typer_tree = walk_script("fixture_fronts:typer_main", cwd=tmp_path)

    assert [(c.path, c.help) for c in click_tree.leaves()] == [
        (("keys", "rotate-all"), "Rotate every key.")
    ]
    assert [(c.path, c.help) for c in typer_tree.leaves()] == [
        (("notes", "list"), "List notes."),
        (("status",), "Show status."),
    ]
