"""Every station's command tree, walked live where every station is installed (steward Story 22.3, UNIFY-CAP-5).

`pyforge-guild` carries all eight roster stations, so this module runs there (the `scripts-lib-test` lane). Each
station's primary console script is walked once, in a fresh child, by ``pyforge.core.cli_tree``; the parity matrix
holds every top-level command reachable through ``pyforge <station>``. A roster station with no console script here,
or one the walker cannot read, fails: nothing is skipped. On the same trees, the grammar check (Story 22.4) holds every
command's name, depth and help line, and the output check (Story 22.5) holds every leaf's ``--format`` and ``--json``.
In ``pyforge-ci``, which carries no station, the whole module skips on its guard.
"""

from __future__ import annotations

import functools
import re
from collections.abc import Callable, Iterable, Mapping
from pathlib import Path

import pytest
from pyforge.core import dispatch
from pyforge.core.cli_tree import Command, walk_script
from pyforge.core.roster import STATIONS

pytest.importorskip("pyforge.steward")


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
_KEBAB = re.compile(r"[a-z][a-z0-9]*(-[a-z0-9]+)*")


def grammar_findings(station: str, tree: Command) -> list[str]:
    """Every command of ``tree`` that breaks the grammar, one line each naming it (steward Story 22.4).

    The station's root is not judged: it has no name of its own, and its help is the script's. The walker records no
    argparse alias, no subcommand whose help is suppressed and no hidden click command, so none of those is judged.
    """
    findings: list[str] = []
    for command in tree.walk():
        if not command.path:
            continue
        where = " ".join((station, *command.path))
        if len(command.path) > GRAMMAR_MAX_DEPTH:
            findings.append(
                f"{where}: {len(command.path)} levels below the station; at most {GRAMMAR_MAX_DEPTH}"
            )
        if not _KEBAB.fullmatch(command.path[-1]):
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
            Command(("3d",), "Digit first."),
            Command(("rotate--all",), "Double hyphen."),
            Command(("rotate-",), "Trailing hyphen."),
            Command(("status\n",), "Newline."),
            Command(("silent",), ""),
            Command(("blank",), "  "),
        ),
    )

    assert grammar_findings("demo", tree) == [
        "demo keys a b c: 4 levels below the station; at most 3",
        "demo rotate_all: 'rotate_all' is not kebab-case",
        "demo Status: 'Status' is not kebab-case",
        "demo 3d: '3d' is not kebab-case",
        "demo rotate--all: 'rotate--all' is not kebab-case",
        "demo rotate-: 'rotate-' is not kebab-case",
        "demo status\n: 'status\\n' is not kebab-case",
        "demo silent: no help line",
        "demo blank: no help line",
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


#: Both output flags every leaf takes, unless it is exempt below or still a known gap.
OUTPUT_FLAGS = ("--format", "--json")
#: The leaves that lack them today, one "station command" per line; each station's conversion Story removes its rows.
KNOWN_GAPS = (
    Path(__file__).resolve().parent / "fixtures" / "command_output" / "known-gaps.txt"
)
#: A leaf whose output is not a report of its own, each with the reason. Atlas's commands are read from its verb
#: table, which records no options, so a new atlas command is exempt here or a known gap until that table carries them.
OUTPUT_EXEMPT: dict[str, str] = {
    "atlas ipython": "An interactive shell: its output is a session, not a report.",
    "atlas package": "It hands its command line to Kedro, whose output is Kedro's own.",
    "atlas run": "It hands its command line to Kedro, whose output is Kedro's own.",
    "marshal factory attach": "It execs bmad-loop attach on this terminal, interactive by design.",
    "marshal factory dispatch-attach": "It execs tail on the session log, whose output is that log.",
    "marshal login": "It prints only the bearer file's path, after an interactive browser login under --pkce.",
    "steward keys exec": "It runs another program, whose output is that program's own stream.",
}


def read_known_gaps(path: Path) -> list[str]:
    lines = (line.strip() for line in path.read_text(encoding="utf-8").splitlines())
    return [line for line in lines if line and not line.startswith("#")]


def output_findings(
    trees: Mapping[str, Command], exempt: Mapping[str, str], gaps: Iterable[str]
) -> list[str]:
    """Every leaf takes both output flags, is exempt with a reason, or is a known gap; stale entries are named too."""
    gaps = list(gaps)
    leaves = {
        " ".join((station, *leaf.path)): leaf
        for station, tree in trees.items()
        for leaf in tree.leaves()
    }
    groups = {
        " ".join((station, *command.path))
        for station, tree in trees.items()
        for command in tree.walk()
        if command.path and command.children
    }

    def absent(name: str) -> str:
        return (
            "it is a group, not a leaf"
            if name in groups
            else "no station has that command"
        )

    findings: list[str] = []
    for name, leaf in leaves.items():
        missing = [flag for flag in OUTPUT_FLAGS if flag not in leaf.options]
        if name in exempt and name in gaps:
            findings.append(f"{name}: both exempt and a known gap; keep one")
        elif name in exempt:
            if not missing:
                findings.append(
                    f"{name}: takes --format and --json, so its exemption goes"
                )
        elif name in gaps:
            if not missing:
                findings.append(
                    f"{name}: takes --format and --json now; remove it from {KNOWN_GAPS.name}"
                )
        elif missing:
            findings.append(
                f"{name}: lacks {' and '.join(missing)}; add them, or exempt it with a reason (the known gaps only shrink)"
            )
    for name, reason in exempt.items():
        if not reason.strip():
            findings.append(f"{name}: exempt with no reason")
        if name not in leaves:
            findings.append(f"{name}: exempt, but {absent(name)}")
    findings.extend(
        f"{name}: a known gap, but {absent(name)}"
        for name in gaps
        if name not in leaves
    )
    findings.extend(
        f"{name}: listed twice in {KNOWN_GAPS.name}"
        for name in sorted({g for g in gaps if gaps.count(g) > 1})
    )
    if gaps != sorted(gaps):
        findings.append(f"{KNOWN_GAPS.name}: its rows are not sorted")
    return findings


def test_every_station_leaf_takes_format_and_json_or_is_exempt_or_a_known_gap() -> None:
    trees = {station: tree for station, (_, tree) in walked().items()}
    findings = output_findings(trees, OUTPUT_EXEMPT, read_known_gaps(KNOWN_GAPS))
    assert not findings, "\n".join(findings)


def test_the_output_check_names_an_unlisted_leaf_a_listed_leaf_that_conforms_and_a_bare_exemption() -> (
    None
):
    both = ("--format", "--json")
    tree = Command(
        (),
        children=(
            Command(("ok",), "Ok.", both),
            Command(("bare",), "Bare."),
            Command(("half",), "Half.", ("--format",)),
            Command(("fixed",), "Fixed.", both),
            Command(("waiting",), "Waiting."),
            Command(("login",), "Login."),
            Command(("shell",), "Shell."),
            Command(("needless",), "Needless.", both),
            Command(("twice",), "Twice."),
            Command(
                ("keys",), "Keys.", children=(Command(("keys", "list"), "List.", both),)
            ),
        ),
    )
    exempt = {
        "demo login": " ",
        "demo shell": "An interactive shell.",
        "demo needless": "Once had no flags.",
        "demo twice": "Both.",
        "demo gone": "Removed.",
        "demo keys": "A group.",
    }
    gaps = [
        "demo fixed",
        "demo waiting",
        "demo twice",
        "demo missing",
        "demo keys",
        "demo waiting",
    ]

    assert output_findings({"demo": tree}, exempt, gaps) == [
        "demo bare: lacks --format and --json; add them, or exempt it with a reason (the known gaps only shrink)",
        "demo half: lacks --json; add them, or exempt it with a reason (the known gaps only shrink)",
        f"demo fixed: takes --format and --json now; remove it from {KNOWN_GAPS.name}",
        "demo needless: takes --format and --json, so its exemption goes",
        "demo twice: both exempt and a known gap; keep one",
        "demo login: exempt with no reason",
        "demo gone: exempt, but no station has that command",
        "demo keys: exempt, but it is a group, not a leaf",
        "demo missing: a known gap, but no station has that command",
        "demo keys: a known gap, but it is a group, not a leaf",
        f"demo waiting: listed twice in {KNOWN_GAPS.name}",
        f"{KNOWN_GAPS.name}: its rows are not sorted",
    ]
